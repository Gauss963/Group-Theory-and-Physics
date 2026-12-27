from base import *
for j in [242,323,1512]:line(j,lambda t:t.replace('$SO(3)$',r'\texorpdfstring{$SO(3)$}{SO(3)}').replace('$SU(2)$',r'\texorpdfstring{$SU(2)$}{SU(2)}').replace('$su(2)$',r'\texorpdfstring{$su(2)$}{su(2)}'))
line(436,lambda t:r'\[Y_0^0(\theta,\phi)=\frac{1}{(4\pi)^{1/2}}\qquad\text{is a basis of } H^0\]'+'\n'+r'\[\left.\begin{aligned} Y_1^1'+t.split('Y_1^1')[1].replace(r'} & \text',r'}\quad\text').replace('iy',r'\ii y').replace(r' \\ Y',r' \\[5pt] Y'))
line(441,lambda t:re.sub(r'\\text\{([^{}]+)\}',lambda m:'$'+m[1]+'$',t).replace('$$',''))
for i in range(187,194):
 pages[i]=re.sub(r'(?<![a-zA-Z\\])d([FxAaubv])\b|(?<![a-zA-Z\\])d(?=[AF]_|\(B|\\bar)',lambda m:r'\dd '+(m[1] or ''),pages[i])
edit(190,(' iz',r' \ii z'),(' iy',r' \ii y'))
for j in [119,122,124,125,126,129]:
 page(191,lambda t:t)
pages[191]=re.sub(r'(?<![a-zA-Z\\])i(?=[v d\\])',r'\\ii ',pages[191]).replace('d(',r'\dd (').replace(r' d\cos',r' \dd\cos')
edit(191,(r'\pi^2} \int_G',r'\pi^2} \int'))
edit(194,('ic_j',r'\ii c_j'),('ic_k',r'\ii c_k'),(r'mi\theta',r'm\ii\theta'))
edit(195,(r'si\theta',r's\ii\theta'))
edit(197,(r'\frac{z^{s+m}',r'\frac{z_1^{s+m}'),(r'\sum r_k^m(A) e^k(w)',r'\sum \overline{r_k^m(A) e^k(w)}'),('Clebsch-\n','Clebsch--Gordan\n'))
edit(198,('Gordan decomposition','decomposition'))
line(298,lambda t:t.replace(' & & ',r' &\quad ').replace(r' \\ s',r' \\[4pt] s'))
line(343,r'\[\begin{array}{cccccc}0 & 1 & 2 & 3 & 4 & 5 \\ \mathrm{S}&\mathrm{P}&\mathrm{D}&\mathrm{F}&\mathrm{G}&\mathrm{H}.\end{array}\]')
edit(200,(r'\Delta s^2',r'\Delta_{S^2}'))
edit(201,('iy)',r'\ii y)'))
edit(203,('of $U_i$', 'of $U_t$'),('= $rotations','$ = rotations'))
for n in range(205,209):
 pages[n]=re.sub(r'(?<![a-zA-Z\\])d(?=[rRxyz]|\^| L|u\})',r'\\dd ',pages[n])
for j in [502,504,507,508,509]:
 n=206 if j<505 else 207
 t=raw.splitlines()[j-1]
 edit(n,(t,re.sub(r'(?<![a-zA-Z])v(?![a-zA-Z])',r'\\nu',t)))
edit(207,('e^',r'\e^'))
edit(208,(' ix/',r' \ii x/'))
tabraw(556,570,30,'ccl',r'\setlength{\tabcolsep}{18pt}',pad='6pt')
edit(209,('\\end{table}\n'+raw.splitlines()[570],r'\par\smallskip$\rho=(z/a_0)r;\quad n\ge l+1$'+'\n'+r'\end{table}'),(r'\frac{2\rho}',r'\frac{2\rho}'))
pages[209]=pages[209].replace(r'\frac',r'\dfrac',6)
pages[209]=pages[209].replace('L_{n+1}', 'L_{n+l}').replace('L_{n+l}', 'L_{n+1}',1)
line(581,figure('4.2'))
line(589,figure('4.3'))
edit(209,(r'\dfrac',r'\frac'),(r'{ccl}',r'{cc>{\everymath{\displaystyle}}l}'),(r'$R_{n,l}$',r'\multicolumn{1}{c}{$R_{n,l}$}'))
edit(214,(r'\end{figure}',r'\end{figure}'+'\n'+figure('4.7')))
edit(203,('SO(2) $ = rotations',r'SO(2) ={}$rotations'))
for n in (215,216,217,218,219,220):
 pages[n]=pages[n].replace(r'\wedge^',r'\Lambda^')
edit(218,('2.3,',r'2{\cdot}3,'),('2.5,',r'2{\cdot}5,'),('2.7\\]',r'2{\cdot}7\]'),(r'V_0 \otimes V_{\frac{1}{2}}',r'V_0 \otimes V_{\frac{3}{2}}'))
edit(221,('use the symbol','use the symbol\n'+r'\[\input{figures/nitrogen}\]'))
line(790,r'\[\begin{aligned} V_0 \otimes V_{3/2} &= V_{3/2} \\ V_1 \otimes V_{1/2} &= V_{3/2} \oplus V_{1/2} \end{aligned}\]')
line(792,r'\[V_2 \otimes V_{1/2} = V_{5/2} \oplus V_{3/2}\]')
for n in (221,222):pages[n]=pages[n].replace(r'\wedge^',r'\Lambda^')
tabraw(842,852,31,opts=r'\setlength{\tabcolsep}{14pt}')
tabraw(854,870,32,opts=r'\setlength{\tabcolsep}{16pt}')
edit(203,('SO(2) ={}$rotations','SO(2) ={}$ rotations'))
line(889,r'''\begin{table}[htbp]\centering\caption{}\label{tab:33}
\input{figures/oscillator-splitting}
\end{table}''')
edit(227,('2ij',r'2\ii j'))
edit(228,(r'\end{pmatrix}.\]',r'\end{pmatrix}.\bigg)\]'),('u-v',r'u\leftarrow v'),(r'V_{\frac{1}{2}} \oplus',r'V_{\frac{3}{2}} \oplus'))
edit(229,(r'equivalent to $V_{\frac{1}',r'equivalent to $V_{\frac{3}'))
edit(230,(r'e^{3/2}(',r'e_{3/2}^{3/2}('),(r'$e^{1/2}',r'$e_{3/2}^{1/2}'),(r'= e^{1/2}',r'= e_{1/2}^{1/2}'),(r' + a b^2 (p',r'\\ &\quad + a b^2 (p'))
edit(232,('acting\n\non','acting on'),(' i &',r' \ii &'),('-i ',r'-\ii '))
edit(233,(r' &= A(',r' = A('),(r' p) &: ',r' p) : '),(r'\begin{aligned} \sigma(\pi^+ p \rightarrow \pi^+ p) :',r'\begin{aligned} &\sigma(\pi^+ p \rightarrow \pi^+ p) :'))
for i in range(227,234):
 pages[i]=re.sub(r'\\frac{(\d)}{(\d)}',r'\\tfrac{\1}{\2}',pages[i])
edit(234,(r'\pi \pi^-',r'p \pi^-'),('Clebsch-Gordan','Clebsch--Gordan'))
line(1030,lambda t:t.replace(r'_{\frac{1}',r'_{\frac{3}'))
edit(235,('2is',r'2\ii s'),(' 2s',' $2s$'))
edit(236,(r'\sum_{r_1}',r'\sum'),(r'\sum_r',r'\sum'))
for i in range(234,237):pages[i]=re.sub(r'\\frac{(\d)}{(\d)}',r'\\tfrac{\1}{\2}',pages[i])
import cg
edit(237,("$y'$","$y^r$"))
block(1172,1173,r'''\[\begin{array}{ccccc}
 & & J & J & \cdots\\ & & M & M & \cdots\\[2pt]\cline{1-2}
 m_1 & m_2 \\ m_1 & m_2 \\ \vdots & \vdots
\end{array}\]''')
for i in range(239,253):
 pages[i]=re.sub(r'(?<![\\A-Za-z])d(?=\\mu|p_\d|\\\||\^4|x\\|\*\\omega|g[.,= ]|g\\|t\}|\}\{dt)',lambda m:r'\dd ',pages[i])
 if i<=248:
  pages[i]=re.sub(r'(?<![\\a-zA-Z])i(?=p\b|p_|P_|\\theta|x_|\} \\gamma)',lambda m:r'\ii ',pages[i])
edit(241,(r'\dd *',r'\dd{*}'))
for j in [1318,1320,1322]:
 line(j,lambda t:t.replace(r'\begin{pmatrix} m & 0 \\ 0 & m \end{pmatrix} A^*',r'\left(A\begin{pmatrix} m & 0 \\ 0 & m \end{pmatrix} A^*\right)'))
edit(246,('& -b &',r'& -\bar b &'))
edit(247,(r'\quad (9.29)_+',r'\tag*{(9.29)$_+$}'),('$E_+$',r'$E_{\frac12}$'))
edit(249,('x_{ln}','x_{1n}'))
edit(250,(r'Y(\exp tX)',r'Y(\exp -tX)'))
for i in (253,257,258):
 pages[i]=re.sub(r'(?<![\\a-zA-Z_])i(?=[XYBDLA( /}\\])',lambda m:r'\ii ',pages[i])
edit(253,('direct computation shows that the following','direct computations shows that the following'))
line(1540,lambda t:r'\[\parbox{.76\linewidth}{'+t.replace(' (11.3)','')+r'}\tag{11.3}\]')
edit(256,('e^{t/2}',r'\e^{t/2}'),('e^{-t/2}',r'\e^{-t/2}'))
edit(257,(r'\Delta_{s^2}',r'\Delta_{S^2}'))
edit(258,(r'\ii \hbar',r'\ii h'))
for i in list(pages):
 if i>259:del pages[i]
for n in pages:
 pages[n]=pages[n].replace(r'\mathcal{F}',r'\mathscr{F}')
save()
