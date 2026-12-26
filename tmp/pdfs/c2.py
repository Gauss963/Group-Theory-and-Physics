from base import *
edit(62,(r'v \rightsquigarrow r(a)v',r'\mathbf v \rightsquigarrow r(a)\mathbf v'),('$av$',r'$a\mathbf v$'),('$v$',r'$\mathbf v$'),('r(a)v = av',r'r(a)\mathbf v = a\mathbf v'))
line(59,r'\[\kappa\equiv 1\quad\text{or}\quad\kappa(a)=\sgn(a)=\begin{cases}+1&\text{for rotations}\\-1&\text{for reflections.}\end{cases}\]')
between(65,r'\[1^2','that the three',r'''\[\underbrace{1^2+1^2+2^2}_{\substack{\text{(the sum of the squares}\\\text{of the dimensions)}}}=6=\#S_3\]
''')
edit(66,('r(c)u, r(c)v',r'r(c)\mathbf u, r(c)\mathbf v'),('(, )',r'(\,,\,)'))
edit(67,(r'(\cdot, \cdot)',r'(\,,\,)'))
for n in [117,119,121]:
 def matrix(s):
  a,b=s.split(' = ')
  return r'{\small\setlength{\arraycolsep}{3pt}\renewcommand{\arraystretch}{1.6}'+a+' = '+b.replace(r'\begin{pmatrix} 1 & 0 & 0 \\',r'\left(\begin{array}{c|cc} 1 & 0 & 0 \\ \hline').replace(r'\end{pmatrix}',r'\end{array}\right)')+'}'
 line(n,matrix)
edit(68,(r'^{\frac{1}{2}}',r'^{1/2}'))
edit(69,('$e_3$',r'$\mathbf e_3$'))
edit(70,(r'\sum_{a \in G} r_{kl}^2(a) s',r'\sum_{\substack{a\in G\\l,i}} r_{kl}^2(a) s'),('s_{ii}','s_{li}'),(r'\sum s_{li}',r'\sum s_{ii}'),(r'\frac{(1/n) \text{if } l = i, k = j}{0 \text{ otherwise.}}',r'\begin{cases}(1/n)&\text{if }l=i,k=j\\0&\text{otherwise.}\end{cases}'))
edit(71,('Table~5.\n',r'''\begin{table}[htbp]
\centering\caption{}\label{tab:5}
\setlength{\tabcolsep}{12pt}
'''),(r'{cccc}',r'{lccc}\toprule'),('dimensional \\\\',r'dimensional \\\midrule\addlinespace[5pt]'),(' & -1 &',' & $-1$ &'),(r'^{\frac{1}{2}}',r'^{1/2}'),('\\\\\n\n(','\\\\[10pt]\n('),('\\end{tabular}\n\n','\\bottomrule\\end{tabular}\n\\end{table}\n'),('r_{jl}^1','r_{ji}^1'),('r_{lj}^1','r_{ij}^1'),(r'\delta_{kl}\delta_{lj}',r'\delta_{ki}\delta_{lj}'))
line(237,lambda t:r'\[\parbox{.82\linewidth}{'+t[:-6]+r'}\tag{4.8}\]')
line(247,r'\[\phi\text{ is irreducible if and only if }(\phi,\phi)=1.\]')
for n,name in [(291,'f'),(293,'af'),(297,'constant'),(299,'alternating')]:
 line(n,r'\[\input{figures/vertex-'+name+r'}\]')
line(301,r'\[f_1=\input{figures/vertex-f1}\quad\text{and}\quad f_2=\input{figures/vertex-f2}\]')
edit(77,(r'T_{r^N \times M(a)K}',r'T_{r^{N \times M}(a)K}'))
edit(71,(r'\\[10pt]',r'\\\addlinespace[8pt]'))
edit(75,('$F(M)$',r'$\mathscr{F}(M)$'))
for i in range(74,78):pages[i]=pages[i].replace(r'\mathcal{F}',r'\mathscr{F}')
edit(77,(r'\rightarrow \mathscr',r'\to \mathscr'))
edit(77,(r'We claim that there is a natural isomorphism between',r'We claim that there is a natural isomorphism between'),(r'and $\Hom (\mathscr{F}(M), \mathscr{F}(N))$. Indeed',r'and $\Hom(\mathscr{F}(M),\!\mathscr{F}(N))$. Indeed'))
line(367,r'\[\input{figures/orbit-splitting}\]')
for n in range(380,391):
 if 'w' in raw.splitlines()[n-1]:
  line(n,lambda s:re.sub(r'(?<![a-zA-Z\\])w(?![a-zA-Z])|(?<=\))w(?![a-zA-Z])',lambda m:r'{\mathbf w}',s).replace(r'\langle v',r'\langle \mathbf v').replace('$v$',r'$\mathbf v$'))
edit(80,('and $V$. Recall',r'and $V$\footnote{See Appendix~B for a summary and presentation of the basic facts about tensor products.}. Recall'),(r'\sum_{a \in G} \chi^{r \otimes s}',r'\sum_{\substack{a \in G\\b \in H}} \chi^{r \otimes s}'),(r'(\cdot, \cdot)',r'(\,,\,)'),(r'\| \cdot \|',r'\|\,\|'))
line(417,lambda t:r'\begin{quote}'+t+r'\end{quote}')
line(421,'')
edit(81,('f_w',r'f_{\mathbf w}'))
between(81,r'\[\begin{aligned}'+'\n '+r'\dim \Hom','We know that',r'''\[\dim\Hom_{G\times G}(\mathscr F(G),\mathscr F(G))=\underbrace{1^2+\cdots+1^2}_{k\text{ times}}=k.\]
''')
line(467,lambda t:r'\begin{quote}'+t+r'\end{quote}')
line(473,lambda t:r'\[\parbox{.8\linewidth}{'+t.replace(' (6.3)','')+r'}\tag{6.3}\]')
edit(82,(r'$u \otimes',r'$\mathbf u \otimes'),('tr $AB$',r'$\tr AB$'),(')u',r')\mathbf u'),('f_u',r'f_{\mathbf u}'))
edit(83,(r'u \otimes l',r'\mathbf u \otimes l'),(r'\langle au',r'\langle a\mathbf u'),('f_u',r'f_{\mathbf u}'))
from chartables import tables
for n,tag in [(495,'6.6'),(499,'6.7')]:
 line(n,lambda t:r'\[\parbox{.85\linewidth}{'+t.replace(' ('+tag+')','')+r'}\tag{'+tag+r'}\]')
between(84,'Table~6.', 'says that the',tables[6])
for n,tag in [(561,'7.3'),(567,'7.4')]:
 line(n,lambda t:r'\[\parbox{.85\linewidth}{'+t.replace(' ('+tag+')','')+r'}\tag{'+tag+r'}\]')
between(85,'Table~7.', 'For $j = l',tables[7])
between(86,'Table~8.','be an irreducible',tables[8])
edit(86,('r(a)Wa',r'r(a)W,\ a'))
between(87,'Table~9.', 'To complete', ''.join(tables[n] for n in (9,10,11)))
between(88,'Table~12.',r'\begin{figure}',tables[12])
between(89,'Table~13.',r'\topic',tables[13])
for n in range(78,90):
 pages[n]=pages[n].replace(r'\mathcal{F}',r'\mathscr{F}')
from young import yy
line(704,r'\[\input{figures/hexagon-function},\]')
line(741,r'\[\begin{array}{@{}l@{}}\text{the number of elements}\\\text{in the conjugacy class}\\\text{given by }[v_1,\dots,v_n]\end{array}=\frac{n!}{1^{v_1}v_1!\,2^{v_2}v_2!\cdots n^{v_n}v_n!}.\]')
for n,p,rows in [(756,78,'---/--/-/-'),(759,79,'-----/--')]:
 line(n,lambda t:t+'\n\\['+yy(p,1,rows)+r'\]')
line(767,lambda t:t+'\n'+r'\[\input{figures/partitions-six}\]')
for n in [91,92,93]:
 pages[n]=re.sub(r'(?<![a-zA-Z\\])([2n]?)v(?=_|\$)',lambda m:m[1]+r'\nu',pages[n])
for k,rows in enumerate(['352/17/4/6','235/71/4/6','352/17/6/4'],1):
 line(771+2*k,lambda t:t.split(r'\left')[0]+r'\left\{\,'+yy(80,k,rows)+r'\,\right\}\]')
line(783,r'\[\{1,\dots,n\}\quad\text{or}\quad\bigl\{'+yy(80,4,'123*n')+r'\bigr\}.\]')
line(793,r'\[\mathscr{F}(M_{(n-2,2)})=\underbrace{\mathbb C}_{1}+\underbrace{T(F_{(n-1,1)})}_{n-1}+\underbrace{F_{(n-2,2)}}_{n(n-3)/2}.\]')
between(95,r'\begin{tabular}', 'is a $(3',r'\['+yy(81,1,'352/17/4/6')+'\\]\n')
line(822,lambda t:t+'\n\\['+yy(82,2,'--/-')+r'.\]')
between(96,r'\begin{description}','and the space',r'''\[\begin{aligned}
\{2,3\}\{1\}&\quad\text{(associated with 1)}\\
\{1,3\}\{2\}&\quad\text{(associated with 2)}\\
\text{and}\qquad\{1,2\}\{3\}&\quad\text{(associated with 3)}
\end{aligned}\]
''')
for p,k,n,rows in [(82,1,815,'352/17/4/6'),(82,3,837,'12/3'),(82,4,839,'32/1'),(82,5,843,'31/2'),(83,1,859,'12/3'),(83,2,861,'31/2'),(83,3,862,'13/2'),(83,4,864,'21/3'),(84,1,876,'1/2/!/!/!/n')]:
 line(n,lambda t:re.sub(r'\\begin\{array\}.*?\\end\{array\}',lambda m:yy(p,k,rows),t))
edit(97,(r'\pi_{\{t\}}',r'\pi\{t\}'),(r'\sigma_{\{t\}}',r'\sigma\{t\}'),(r'\rho_{\{\sigma t\}}',r'\rho\{\sigma t\}'),(r'\text{sign}',r'\operatorname{sign}'))
for n in range(94,99):pages[n]=pages[n].replace(r'\mathcal{F}',r'\mathscr{F}')
line(910,r'''\[A_t\delta_{\{s\}}=\begin{cases}
e_t&\text{if }\{s\}=\sigma\{t\},\quad\sgn(\sigma)=1\\
0&\text{if }\{s\}\ne\sigma\{t\}\\
-e_t&\text{if }\{s\}=\sigma\{t\},\quad\sgn(\sigma)=-1.
\end{cases}\]''')
edit(99,(r'(\cdot)',r'(\,,\,)'))
line(939,r'\[\lambda=(4)='+yy(86,1,'----')+r'.\]')
line(941,r'\[t='+yy(86,2,'1234')+r'.\]')
for p,k,n,rows in [(87,1,947,'---/-'),(87,5,955,'--/--'),(88,1,965,'--/-/-'),(88,5,973,'---/-'),(88,6,979,'---/-')]:
 line(n,lambda t:t+'\n\\['+yy(p,k,rows)+(r'.\]' if n!=979 else r'\]'))
for p,k,n,rows in [(87,2,950,'234/1'),(87,3,951,'324/1'),(87,4,952,'423/1'),(87,6,958,'34/12'),(87,7,959,'43/12'),(87,8,961,'24/13'),(88,2,970,'34/1/2'),(88,3,971,'43/1/2'),(88,4,972,'42/1/3')]:
 line(n,lambda t:re.sub(r'(?:\\boxed\{)?\\begin\{array\}.*?\\end\{array\}\}?',lambda m:yy(p,k,rows),t))
for n in range(99,103):pages[n]=pages[n].replace(r'\mathcal{F}',r'\mathscr{F}')
edit(100,('can be extended to an element of',r'can be extended to an element of'))
line(991,r'\[(1,1,1,1)\quad\text{or}\quad'+yy(89,1,'-/-/-/-')+r'.\]')
between(103,r'\begin{tabular}','Then,',r'\['+yy(89,2,'641/42/31/1')+'.\\]\n')
for k,(n,rows) in enumerate([(1012,'4321'),(1013,'421/1'),(1014,'32/21'),(1017,'41/2/1'),(1018,'4/3/2/1'),(1020,'6431/421/1')]):
 line(n,lambda t:r'\['+yy(89 if k<3 else 90,k+3 if k<3 else k-2,rows)+r'\qquad '+t[t.index(r'\dim'):])
for n,p,k,rows,hooks in [(1025,90,4,'----/----/---',['13 12 22 21','03 13 12 22']),(1033,90,6,'-----/----/----',['04 03 13 23 22','13 23 22 21 20']),(1038,91,1,'---/---/--',['02 12 11 21','12 11 21 20']),(1042,91,3,'-----/---',['04 03 02 12']),(1046,91,4,'--/-/-',['01 00 10']),(1050,91,5,'--/--',['01 11 10'])]:
 if n==1042: pages[105]=pages[105].replace('\nand\n','\nand\n\\['+yy(p,k,rows,hooks[0])+'\\]\n',1);continue
 line(n,lambda t:t+'\n\\['+(r'\qquad\text{and}\qquad' if n==1033 else r'\qquad').join(yy(p,k+j,rows,h) for j,h in enumerate(hooks))+r'\]')
edit(103,(r'\mathcal{F}',r'\mathscr{F}'))
between(106,'Table~14.','We list',r'\clearpage'+'\n'+''.join(tables[k] for k in range(14,17)))
between(107,'Table~17.',None,tables[17])
edit(104,(r'6 \cdot 4 \cdot 3 \cdot 2',r'6 \cdot 4 \cdot 4 \cdot 3 \cdot 2'))
save()
