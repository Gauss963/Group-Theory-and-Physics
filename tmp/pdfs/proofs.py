from config import *
from collections import defaultdict
import csv,json,fitz,sys
from render import renders
pdf=Path(sys.argv[1] if len(sys.argv)>1 else 'main.pdf')
d=fitz.open(pdf);ns=d.resolve_names()
def target(name):return ns[name]['page']+1
def write(name,keys,rows):
 with open('proof/'+name+'.tsv','w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n')
  w.writerow(keys.split());w.writerows(rows)
aux=pdf.with_suffix('.aux').read_text()
loc={key:target(v) for key,v in re.findall(r'\\newlabel\{((?:fig|tab):[^}]+)\}.*?\{((?:figure|table)\.caption\.\d+)\}',aux)}
am=iter(sorted((int(k[4:]),v['page']+1) for k,v in ns.items() if k.startswith('AMS.')))
tocpdf=d.get_toc()[1:]
titles=iter(tocpdf)
last=max(int(k[9:])+14 for k in ns if re.fullmatch(r'original\.\d+',k))
show=[];secs=[];body={};eq=[];fig=[];tables=[];chap=[];gfx=defaultdict(list)
fm={'1.'+str(i):s for i,s in enumerate([19,20,27,30,32,32,33,35,36,37,44,48,48,51,52,53,53,53,56],1)}
tags=defaultdict(list)
def imgs(s,file,j,n):
 for x in re.findall(r'\\input\{figures/([^}]+)\}',s):
  source='figures/'+x+'.tex'
  if re.fullmatch(r'fig[1-5A-G]-\d+',x):
   i=x[3:].replace('-','.')
   p=loc['fig:'+i];m=fm.get(i,n);label='Fig. '+i
  else:
   p=target('graph.'+x);m=n;label=x
  fig.append([label,m,m-14 if m>14 else '',p,source,file,j,'TikZ'])
  gfx[m].append([label,p])
  for k in range(1,{'fig1-7':2,'fig1-19':3}.get(x,1)):
   gfx[m+k].append([label+' (cont.)',p+k])
for f in ['publication.tex','preface.tex']:
 for j,s in enumerate(Path(f).read_text().splitlines(),1):
  if s.startswith('% Source PDF '):n=int(s.split()[-1]);body[n]=[f,j,'','']
  imgs(s,f,j,n)
for c in parts:
 if starts[c]>last:break
 f=texfile(c)
 title0='';prior=len(eq);priorg=len(fig);sec=0;key=c
 for j,s in enumerate(Path(f).read_text().splitlines(),1):
  if s.startswith('% Source PDF '):
   n=int(s.split()[-1]);body[n]=[f,j,'',key]
  if s.startswith((r'\chapter{',r'\frontchapter{',r'\section{')):
   level,title,p=next(titles)
   if level==1:
    title0=title;first=p
   else:
    assert level==2
    sec+=1;key=c+'.'+str(sec)
    assert sections[key][0]==n,(key,sections[key],n)
   body[n][3]=key
   show.append([n,(key+' ' if key not in ('reading','index') else '')+title,p])
   secs.append([key,title,c,n,n-14,p,f,j])
  body[n][2]=title0
  for v in re.findall(r'\\tag\*?\{([^}]+)\}',s):
   v=v.replace('$','').replace(r'\chi','χ').replace('(','').replace(')','')
   p=next(am)[1];eq.append([v,key,n,n-14,p,f,j]);tags[n].append([v,p])
  for v in re.findall(r'\\label\{tab:([^}]+)\}',s):
   p=loc['tab:'+v];tables.append([v,n,n-14,p,f,j]);gfx[n].append(['Table '+v,p])
  imgs(s,f,j,n)
 assert n==min(ends[c],last)
 a=fitz.open(f'build/part-{c}.pdf')
 assert {k for k in a.resolve_names() if k.startswith('original.')}=={'original.'+str(i-14) for i in range(starts[c],n+1)}
 chap.append([c,title0,f,starts[c],n,first,len(d),len(eq)-prior,len(fig)-priorg,len(a)])
 if len(chap)>1:chap[-2][6]=first-1
assert next(am,None)==None
assert next(titles,None)==None
front=['Half title','Blank','Title','Copyright']+['Contents']*3+['Blank']+['Preface']*5+['Blank']
roman='i ii iii iv v vi vii viii ix x xi xii xiii xiv'.split()
pages=[]
for n in range(1,last+1):
 f,j,t,key=body.get(n,['main.tex','','',''])
 if n<=14:t=front[n-1];folio=roman[n-1]
 else:folio=n-14
 dest='original.'+str(folio)
 y=0
 if n==2:k=a=b=4
 elif 5<=n<=7:
  end=target('original.ix')-2
  a=k=min(7+n-5,end);b=a
 elif n==8:a=k=b=target('original.ix')-1
 elif n==14:a=k=b=target('chapter.1')-1
 else:
  k=a=target(dest);y=round(d[k-1].rect.height-ns[dest]['to'][1],1)
  if n<=4:b=a
  elif n<=12:b=target('original.'+roman[n])
  elif n==13:b=target('chapter.1')-2
  elif n==last:b=len(d)
  else:
   v='original.'+str(n-13);b=target(v)
   if b>k and (ns[v]['to'][1]>748 or (n+1) in starts.values()):b-=1
  if n in starts.values():k=a=next(row[5] for row in chap if row[3]==n)
 q=[a,b]+[row[5] for row in secs if row[3]==n]+[v for _,v in gfx[n]+tags[n]]
 pages.append([n,folio,t,key,k,min(q),max(q),f,j,','.join(v for v,_ in tags[n]),','.join(v for v,_ in gfx[n]),y])
write('pages','scan folio title section anchor_pdf first_pdf last_pdf file line tags drawings anchor_y_pt',pages)
write('sections','section title chapter scan folio pdf file line',secs)
write('chapters','chapter title file first_scan last_scan first_pdf last_pdf tags figures standalone_pages',chap)
write('figures','label scan folio pdf file parent line method',fig)
write('tables','number scan folio pdf file line',tables)
write('equations','tag section scan folio pdf file line',eq)
print('scans',last,'pdf',len(d),'tags',len(eq),'tables',len(tables),'figures',len(fig))
print('uncovered',set(range(3,len(d)+1))-{i for r in pages for i in range(r[5],r[6]+1)})
print('long',[(r[0],r[5],r[6]) for r in pages if r[6]-r[5]>2])
data=dict(pages=pages,sections=show,figures=[[name,n,'',v] for n in range(1,last+1) for name,v in gfx[n]],eqs=[[x[0],x[2],x[4]] for x in eq])
html=(root/'compare.tpl').read_text().replace('__SCANS__',str(last)).replace('__LENGTH__',str(len(d))).replace('__DATA__',json.dumps(data,ensure_ascii=False))
if last!=443:html=html.replace('href="main.pdf"','href="'+str(pdf)+'"').replace('新版 PDF ↗','編排中 PDF ↗')
Path('compare.html').write_text(html)
if 'norender' not in sys.argv:renders('new',pdf)
