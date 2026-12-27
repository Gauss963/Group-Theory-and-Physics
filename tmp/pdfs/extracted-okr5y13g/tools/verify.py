"""Verify compiled content, source locations and links against this edition."""
import csv
import re
from collections import Counter
from pathlib import Path
import pymupdf as fitz

root = Path(__file__).resolve().parents[1]


def read(name):
    return (root / name).read_text(encoding='utf-8')


def load(name):
    return list(csv.DictReader(read('proof/' + name + '.tsv').splitlines(), delimiter='\t'))


def check(test, name):
    if not test:
        raise ValueError(name)


def verify():
    doc = fitz.open(root / 'main.pdf')
    ns = doc.resolve_names()
    pages = load('pages')
    chapters = load('chapters')
    sections = load('sections')
    figs, eqs, tables = map(load, ('figures', 'equations', 'tables'))
    check(len(doc) == 411, 'Pagination changed. Update concordances.')
    check(len(pages) == 443 and len(chapters) == 14, 'Original inventory')
    check([p.number+1 for p in doc if not (p.get_text() or p.get_drawings())] == [2, 4, 10, 16], 'Blank pages')
    check(not any(p.get_images() for p in doc), 'Unexpected bitmap')
    check(all(abs(p.rect.width-595.28) < 1 and abs(p.rect.height-841.89) < 1 for p in doc), 'A4')
    check(read('main.tex').count(r'\include{cover}') == 1 and r'\begin{tikzpicture}' in read('cover.tex'), 'Cover')
    check(doc.get_toc() == [[1, 'Preface', 11]] + [
        [2 if '.' in r['section'] else 1, r['title'], int(r['pdf'])] for r in sections], 'Bookmarks')
    for r in sections:
        scan = pages[int(r['scan'])-1]
        check(int(scan['first_pdf']) <= int(r['pdf']) <= int(scan['last_pdf']),r)
    check(len(sections) == 77, 'Contents')
    check({p for r in pages for p in range(int(r['first_pdf']), int(r['last_pdf'])+1)} == set(range(3,len(doc)+1)), 'Page coverage')
    files = [x['file'] for x in chapters] + ['publication.tex', 'preface.tex', 'main.tex']
    lines = {f: read(f).splitlines() for f in files}
    for n,r in enumerate(pages,1):
        check(n == int(r['scan']) and int(r['first_pdf']) <= int(r['anchor_pdf']) <= int(r['last_pdf']), n)
        if r['line']:
            check(lines[r['file']][int(r['line'])-1] == '% Source PDF '+str(n), n)
        if n > 14 or n in (1,3,4,9,10,11,12,13):
            check(ns['original.'+r['folio']]['page']+1 == int(r['anchor_pdf']), n)
    for r in chapters:
        check(int(r['last_pdf']) - int(r['first_pdf'])+1 == int(r['standalone_pages']), r['title'])
        check(sum(x['parent']==r['file'] for x in figs) == int(r['figures']), r['title'])
    src = '\n'.join(read(x['file']) for x in chapters)
    check(list(map(int,re.findall(r'% Source PDF (\d+)',src))) == list(range(15,444)), 'Scan order')
    links = [a for page in doc for a in page.get_links()]
    check(all(0 <= a.get('page',-1) < len(doc) for a in links), 'Broken PDF link')
    idx = [a['nameddest'][9:] for a in links if a.get('nameddest','').startswith('original.')]
    refs = re.findall(r'\\(?:ip\{|hyperlink\{original\.)(\d+)\}',read('index.tex'))
    check(len(idx) == 218 and Counter(refs) == Counter(idx), 'Index links')
    check(len(re.findall(r'^\\ix\b',read('index.tex'),re.M)) == 193, 'Index entries')
    check(len(figs)==317 and len(tables)==47 and len(eqs)==313, 'Concordance size')
    check({r['file'] for r in figs} == {p.relative_to(root).as_posix() for p in (root/'figures').glob('*.tex')}, 'Figure inventory')
    ams = sorted((int(k[4:]),v) for k,v in ns.items() if k.startswith('AMS.'))
    check(len(ams)==len(eqs), 'Formula anchors')
    words = [p.get_text('words') for p in doc]
    for row in figs+tables+eqs:
        page = int(row['pdf'])
        target = pages[int(row['scan'])-1]
        check(int(target['first_pdf']) <= page <= int(target['last_pdf']), row)
        source = lines[row.get('parent',row['file'])][int(row['line'])-1]
        text = re.sub(r'\s+','',doc[page-1].get_text())
        if 'number' in row:
            num = row['number']
            check(r'\label{tab:'+num+'}' in source and 'Table'+num in text,row)
        if 'parent' in row:
            name = Path(row['file']).stem
            check(r'\input{figures/'+name+'}' in source and r'\begin{tikzpicture}' in read(row['file']),name)
            if row['label'].startswith('Fig.'):
                check(row['label'].replace(' ','') in text, name)
            else:
                check(ns['graph.'+name]['page']+1 == page,name)
    for row,(_,v) in zip(eqs,ams):
        i = v['page']
        tag = row['tag']
        y = doc[i].rect.height - v['to'][1]
        mark, _, sub = tag.partition('_')
        expected = '(' + ('∗' if sub and mark=='*' else mark) + ')' + sub
        check(i+1 == int(row['pdf']) and any(w[4]==expected and w[2]>510 and abs(w[1]-y)<18 for w in words[i]),row)
        check(r'\tag' in lines[row['file']][int(row['line'])-1],row)
    print(f'OK. {len(doc)} pages, {len(pages)} scans, {len(eqs)} printed tags, {len(tables)} numbered tables, '
          f'{len(figs)} TikZ files, {len(links)} PDF links including {len(idx)} index links.')


if __name__ == '__main__':
    verify()
