#!/usr/bin/env python3
"""Compile one chapter, appendix or other part using the main book preamble."""
from pathlib import Path
import argparse, subprocess
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('part',choices=['front',*'12345ABCDEFG','reading','index'])
n=parser.parse_args().part
root=Path(__file__).resolve().parents[1]
out=root/'build'
out.mkdir(exist_ok=True)
src=(root/'main.tex').read_text(encoding='utf-8')
pre=src.split(r'\begin{document}')[0]+'\\begin{document}\n'
if n=='front':
    pre=src.split(r'\mainmatter')[0]
elif n in ('reading','index'):
    pre+='\\backmatter\n\\input{'+n+'}\n'
else:
    pre+='\\mainmatter\n'
    if n.isdigit():
        part='chapter'+n
        k=int(n)-1
    else:
        pre+='\\appendix\n'
        part='appendix'+n
        k=ord(n)-65
    previous=src.split(r'\mainmatter')[1].split(r'\input{'+part+'}')[0]
    import re
    tables=sum((root/(i+'.tex')).read_text().count(r'\label{tab:') for i in re.findall(r'\\input\{([^}]+)\}',previous))
    pre+='\\setcounter{chapter}{%d}\n\\setcounter{table}{%d}\n\\input{%s}\n'%(k,tables,part)
driver=out/f'part-{n}.tex'
driver.write_text(pre+'\\end{document}\n',encoding='utf-8')
subprocess.run(['tectonic','-Z',f'search-path={root}','--keep-logs',str(driver)],cwd=root,check=True)
print(driver.with_suffix('.pdf'))
