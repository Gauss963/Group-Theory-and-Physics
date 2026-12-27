from base import *
block(163,171,r'''\begin{center}
\renewcommand{\arraystretch}{1.12}
\begin{tabular}{@{}llrl@{}}
\toprule
$\mathrm H_{\alpha}$ & ($C$ line) & 6562.10 & (red) \\
$\mathrm H_{\beta}$ & ($F$ line) & 4860.74 & (green) \\
$\mathrm H_{\gamma}$ & (near $G$ line) & 4340.10 & (blue) \\
$\mathrm H_{\delta}$ & ($h$ line) & 4101.2\phantom{0} & (violet). \\
\bottomrule
\end{tabular}
\end{center}''')
for n in (404,406,411,412,416,418):
 pages[n]=re.sub(r'(?<![a-zA-Z])v(?=[,$_^/ ])|(?<=[dalJh])v(?=[$_^/ ,])',lambda m:r'\nu',pages[n])
edit(406,(r'd\nu',r'\,\dd\nu'))
edit(407,(r'6 \cdot 625',r'6{.}625'))
edit(416,('dquilibrium','equilibrium'))
edit(419,(r'\textsuperscript{7}','’'))
for a,b in [(11,11),(15,17),(21,21),(40,40),(44,44),(48,48),(61,61),(65,65),(70,70),(76,76),(85,85),(89,89),(96,96),(107,110),(140,140),(149,149),(155,158),(209,209),(220,220),(244,244),(248,251),(277,285),(289,300)]:
 def wrap(m):
  global a,b
  t=m[0]
  if t.startswith("'"):t='‘'+t[1:]
  t=t.replace("\n\n'",'\n\n‘')
  if b==251:t=t.replace('\n(2) ','\n\n(2) ')
  return '\\begin{quote}\n'+t+'\n\\end{quote}'
 s=''.join(pages.values())
 f=raw.splitlines()[a-1];l=raw.splitlines()[b-1]
 if a==248:f=f.replace("dquilibrium","equilibrium")
 if b==300:l=l.replace(r'\textsuperscript{7}','’')
 assert f in s and l in s,(a,b)
 i=s.index(f);j=s.index(l,i)+len(l)
 s=s[:i]+wrap([s[i:j]])+s[j:]
 pages.update({int(i):'% Source PDF '+i+'\n'+t for i,t in re.findall(r'% Source PDF (\d+)\n(.*?)(?=% Source PDF |\Z)',s,re.S)})
for i in list(pages):
 if i>420:del pages[i]
from post import finish
finish(pages)
save()
