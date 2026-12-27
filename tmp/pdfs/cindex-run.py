from base import *
lead=r'''\begingroup
\fontsize{10}{11.2}\selectfont
\setlength{\columnsep}{1.8em}
\newcommand{\ix}[2][0]{\par\noindent\hangindent=1.5em\hspace*{#1em}#2\par}
\newcommand{\ip}[1]{\hyperlink{original.#1}{\textcolor{BodyBlue}{#1}}}
'''
for n in pages:
 a=pages[n]
 s=a.split('}%\n',1)[-1]
 s=s.replace(r'\begin{description}','').replace(r'\end{description}','\n').replace('C_m','C_n').replace('Sl(2, C)',r'Sl(2,\mathbf C)').replace(r'\item orthorhombic','orthorhombic')
 s=re.sub(r'(?<=\d) (?=[a-zA-Z])','\n',s)
 t=a[:a.index('}%\n')+3]+(lead if n==442 else '')+r'\begin{multicols}{2}\raggedcolumns\raggedright'+'\n'
 last=''
 for k in s.splitlines():
  if not k:continue
  sub=k.startswith(r'\item')
  k=k.removeprefix(r'\item ')
  if k.startswith(('dihedral','primitive')):
   t+='\\columnbreak\n';last=''
  if not sub:
   if last and k[0].lower()!=last:t+='\\smallskip\n'
   last=k[0].lower()
  def link(m):
   x=m[1]
   if '--' in x:
    v,w=x.split('--')
    return r'\ip{'+v+r'}--\hyperlink{original.'+v[:-len(w)]+w+r'}{\textcolor{BodyBlue}{'+w+'}}'
   return r'\ip{'+x+'}'
  k=re.sub(r'(?<=, )(\d+(?:--\d+)?)',link,k)
  t+=r'\ix'+('[1]' if sub else '')+'{'+k+'}\n'
 t+='\\end{multicols}\n'
 if n==442:t+='\\clearpage\n'
 else:t+='\\endgroup\n'
 pages[n]=t
edit(442,(r'\begingroup',r'''\noindent\small\emph{Page numbers refer to the original edition. Select a number to go to the corresponding passage in this edition.}\par
\begingroup'''))
for i in list(pages):
 if i>443:del pages[i]
save()
