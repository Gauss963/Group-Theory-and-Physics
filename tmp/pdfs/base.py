from config import *
import sys
c=sys.argv[0].rsplit('/c',1)[-1].split('.')[0]
raw=(root/texfile(c)).read_text()
pages={int(i):'% Source PDF '+i+'\n'+t for i,t in re.findall(r'% Source PDF (\d+)\n(.*?)(?=% Source PDF |\Z)',raw,re.S)}
assert pages and list(pages)==list(range(starts[c],max(pages)+1))
def page(i,f):
 pages[i]=f(pages[i])
def edit(i,*pairs):
 for a,b in pairs:
  if a not in pages[i]:print('MISS',i,a[:80])
  pages[i]=pages[i].replace(a,b)
def line(n,v):
 l=raw.splitlines()[n-1]
 i=int(raw.splitlines()[0].split()[-1])+sum(a.startswith('% Source PDF') for a in raw.splitlines()[1:n])
 assert l and pages[i].count(l)==1,(n,i,l[:50])
 edit(i,(l,v(l) if callable(v) else v))
def save():
 s=''.join(pages.values())
 if c!='1':
  s=re.sub(r'\\q?quad\s*\(([0-9A-G]+\.\d+[a-z]?)\)(?=\\\])',r'\\tag{\1}',s)
  s=re.sub(r'\\topic\{\\textbf\{([^\n{}]+)\}\}',r'\\topic{\1}',s)
  s=re.sub(r'([.?!][\)$]?)\n(% Source PDF \d+\n\\origpage\{\d+\}%\n)(?=[A-Z])',r'\1\n\n\2',s)
  s=s.replace(r'\emph{Proof} ',r'\medskip\noindent\emph{Proof}\enspace ')
 Path(texfile(c)).write_text(s)
def between(i,left,right,new):
 s=pages[i]
 a=s.index(left)
 b=s.index(right,a) if right else len(s)
 pages[i]=s[:a]+new+s[b:]
def move(i,start,end,j,before):
 a=pages[i].index(start)
 b=pages[i].index(end,a)+len(end)
 t=pages[i][a:b]
 pages[i]=pages[i][:a]+pages[i][b:]
 a=pages[j].index(before) if before else len(pages[j])
 pages[j]=pages[j][:a].rstrip()+'\n\n'+t.strip()+'\n\n'+pages[j][a:].lstrip()
