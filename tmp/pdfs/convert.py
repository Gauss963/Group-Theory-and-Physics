from config import *
from bs4 import BeautifulSoup,NavigableString
import sys
def tex(s):
 for a,b in [('§',r'\S{}'),('–','--'),('—','---'),('…',r'\dots{}'),('&',r'\&'),('%',r'\%'),('#',r'\#'),('ﬁ','fi'),('ﬂ','fl'),('−','-'),('′',"'"),('\xad',''),('°',r'\textdegree{}'),('×',r'\(\times\)'),('\u00a0',' ')]:s=s.replace(a,b)
 s=re.sub(r'\b(i\.e\.|e\.g\.|cf\.|Fig\.|Figs\.|Eq\.|Eqs\.|Table|Chapter|Appendix|Example|Section|Theorem) (?=[0-9A-Z])',r'\1~',s)
 return s
def eq(s):
 s=s.strip().replace('−','-').replace('′',"'")
 for k,v in [('grad',r'\nabla '),('curl',r'\nabla\times '),('div',r'\nabla\cdot ')]:
  s=re.sub(r'(?:\\(?:operatorname|text|mathrm|mathbf)\{\s*'+k+r'\s*\}|(?<![a-zA-Z])\\?'+k+r'(?![a-zA-Z]))',lambda m:v,s)
 s=re.sub(r'\\(?:text|operatorname|mathrm)\{\s*(sin|cos|tan|cot|log|exp|lim|max|min|ln|tanh|sinh|cosh|ker|det|Tr|tr|Hom|Aut|End|sgn)\s*\}',r'\\\1 ',s)
 s=re.sub(r'\\(?:mathbf|boldsymbol)\{(\\[a-zA-Z]+)\}',r'\\bm{\1}',s)
 s=re.sub(r'\\(?:mathrm|text)\{\s*d\s*\}',r'\\dd ',s)
 s=re.sub(r'(?<![a-zA-Z_\\])d(?=\\(?:Omega|rho|varphi|phi|tau|omega|alpha|theta|sigma|lambda|chi|xi|psi|gamma|kappa|eta|beta|pi|nu|mu|ell|zeta|epsilon)\b)',r'\\dd ',s)
 s=re.sub(r'(?<![A-Za-z_\\])e\^(?=\{?[-+]?[\d ]*i(?![a-z]{2}))',r'\\e^',s)
 s=re.sub(r'(?<![a-zA-Z_\\])i(?=\\(?:omega|pi|phi|theta|alpha|hbar|sigma)\b|x_[12])',r'\\ii ',s)
 s=re.sub(r'\\pi\s*i\b',r'\\pi\\ii ',s)
 return s.strip()
def span(t):
 if isinstance(t,NavigableString):return tex(str(t))
 if t.name=='br':return ' '
 if t.name=='math':
  e=eq(t.get_text())
  if t.get('display')=='block':
   if r'\\' in e and r'\begin' not in e:
    a,sep,b=e.partition(r'\tag')
    e=r'\begin{gathered} '+a+r' \end{gathered}'+sep+b
   return r'\['+e+r'\]'
  return '$'+e+'$' if e else ''
 s=''.join(span(a) for a in t.children).strip()
 if not s:return ''
 if t.name=='i':return r'\emph{'+s+'}'
 if t.name=='b':
  if s.isalpha() and len(s)==1:return r'$\mathbf{'+s+'}$'
  return r'\textbf{'+s+'}'
 if t.name in ('sup','sub'):return r'\text'+('superscript' if t.name=='sup' else 'subscript')+'{'+s+'}'
 if t.name=='li':return r'\item '+s.lstrip('• ')+'\n'
 if t.name in ('ol','ul'):
  typ='itemize' if '•' in t.get_text() else 'description'
  return '\\begin{'+typ+'}\n'+s+'\n\\end{'+typ+'}'
 if t.name=='p':return s+'\n\n'
 if t.name=='tr':return ' & '.join(span(e) for e in t.find_all(['td','th']))+r' \\'+'\n'
 if t.name=='table':
  count=max((len(row.find_all(['td','th'])) for row in t.find_all('tr')),default=1)
  return '\\begin{tabular}{'+'c'*count+'}\n'+s+'\n\\end{tabular}'
 return s
def figure(tag):
 return r'''\begin{figure}[htbp]
  \centering\input{figures/fig%s}
  \caption{}\label{fig:%s}
\end{figure}'''%(tag.replace('.','-'),tag)
def page(i,c):
 raw=(root/'pages'/f'{i:03}.html').read_text()
 if not raw.rstrip().endswith('</div>'):print(i,'TRUNCATED:',raw[-48:])
 d=BeautifulSoup(raw,'html.parser')
 body=[];heads=[key for key,(n,t) in sections.items() if n==i and '.' in key]
 if i==starts[c]:
  if c in sections:body.append(r'\chapter{'+sections[c][1]+'}')
  else:body.append(r'\frontchapter{'+('Index' if c=='index' else 'Further reading')+'}')
 body.append(r'\origpage{'+str(i-14)+'}%')
 for b in d.find_all('div'):
  lab=b.get('data-label','')
  if lab in ('Page-Header','Page-Footer'):continue
  s=span(b).strip()
  if lab in ('Figure','Diagram','Image','Picture','Footnote','Table','Caption'):print(i,lab,b.get('data-bbox'),s[:55])
  if not s:continue
  if lab=="Caption" and re.match(r'Fig\. *~?[0-9A-G]+\.\d+',s):
   s=figure(re.search(r'[0-9A-G]+\.\d+',s)[0])
  elif heads and re.match(re.escape(heads[0])+r'(?:\s|$)',s):
   s=r'\section{'+sections[heads.pop(0)][1]+'}'
  elif lab=='Section-Header' or lab=='Title':
   if i==starts[c] and len(body)==2 and not s.startswith('Example'):
    print(i,'omitting title',s);continue
   print(i,lab,s[:70]);s=r'\topic{'+s+'}'
  elif lab not in ('Text','List-Group','Equation-Block','Caption','Table'):print(i,lab,s[:60])
  body.append(s)
 if heads: print(i,'missing:',heads)
 out=''
 for s in body:
  if out and not (s.startswith((r'\[',r'\begin',r'\origpage')) or out.endswith((r'\]',r'\end{figure}',r'\end{itemize}','%'))):out+='\n'
  out+='\n'+s
 return '% Source PDF '+str(i)+out+'\n'
if __name__=='__main__':
 c=sys.argv[1]
 text=''
 for i in range(starts[c],ends[c]+1):
  if not (root/'pages'/f'{i:03}.html').exists():break
  text+=page(i,c)
 (root/texfile(c)).write_text(text)
 print(c,'through',text.split('% Source PDF ')[-1].split('\n')[0])
