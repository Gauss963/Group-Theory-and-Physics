from base import *
block(38,47,table(18,'','ccc','Eigenvalue & Eigenvector & Mode',r'''$0$ & $\begin{pmatrix}1\\1\\1\end{pmatrix}$ & uniform translation
$\dfrac{k}{m}$ & $\begin{pmatrix}1\\0\\-1\end{pmatrix}$ & symmetric vibration
$\dfrac{3k}{m}$ & $\begin{pmatrix}-1\\2\\-1\end{pmatrix}$ & anti-symmetric vibration''',r'\setlength{\tabcolsep}{16pt}').replace('translation \\\\',r'translation \\\addlinespace[6pt]').replace('vibration \\\\\n$',r'vibration \\\addlinespace[6pt]'+'\n$'))
line(102,r'\[\input{figures/three-displacements}\]')
line(90,lambda t:t.replace('(v)',r'(\mathbf v)').replace('$v ',r'$\mathbf v '))
edit(114,(r'a\pi(v) = \pi(av)',r'a\pi(\mathbf v) = \pi(a\mathbf v)'),('$v ',r'$\mathbf v '))
page(115,lambda t: re.sub(r'(?<![a-zA-Z\\])v(?=[_ ,$&])',r'\\mathbf{v}',t).replace('f_\\mathbf{v}',r'f_{\mathbf v}').replace('av_',r'a\mathbf{v}_').replace('f_{av}',r'f_{a\mathbf v}').replace(r'}v_{xi}',r'}\mathbf{v}_{xi}'))
block(162,175,table(19,'Character table of $T_d$','lccccc',r'$24T_d$ & $[e]$ & $8[r_3]$ & $3[r_2]$ & $6[s_4]$ & $6[\tau_d]$',r'''$\chi_1$ & 1 & 1 & 1 & 1 & 1
$\chi_2$ & 2 & $-1$ & 2 & 0 & 0
$\chi_3$ & 1 & 1 & 1 & $-1$ & $-1$
$\chi_4$ & 3 & 0 & $-1$ & 1 & $-1$
$\chi_5$ & 3 & 0 & $-1$ & $-1$ & 1''',r'\setlength{\tabcolsep}{10pt}'))
line(176,r'\emph{Frobenius fixed point character formula}:')
for n in [120,121,122]:
 pages[n]=pages[n].replace('f_u',r'f_{\mathbf u}').replace('f_w',r'f_{\mathbf w}')
edit(122,(r'^{i \rightsquigarrow}',r'^i \rightsquigarrow'))
edit(115,('f_v(y)',r'f_{\mathbf v}(y)'))
edit(119,(r'\times V_H',r'\underset{H}{\times} V'),(r'\quad (3.1)_r',r'\tag*{$(3.1)_r$}'),(r'\quad (3.1)_x',r'\tag*{$(3.1)_\chi$}'))
edit(122,(r'\phi_{g^{-1}\mathbf{u}}',r'\phi_{g^{-1}}\mathbf{u}'),(r'\begin{gathered} ',''),(r' \end{gathered}',''),(r'\sum_{\#G}',r'\sum'))
line(332,lambda t:t.replace('we may identify',r'\emph{we may identify').replace('(3.6). Let','(3.6)}. Let'))
edit(124,('$u$',r'$\mathbf u$'),('_u',r'_{\mathbf u}'),(')u',r')\mathbf u'),(') u',r') \mathbf u'),('Su.',r'S\mathbf u.'))
line(366,r'\[\input{figures/reciprocity}\]')
line(400,lambda t:t.replace(r'\hat{f}(b)',r'\hat{r}(b)'))
line(405,lambda t:r'\[\parbox{.8\linewidth}{'+t[:-6]+r'}\tag{3.8}\]')
line(459,lambda t:t[:-1]+r'\footnote{'+raw.splitlines()[478][2:]+'}')
line(479,'')
for i in [130,135]:edit(i,(' dx',r'\,\dd x'))
edit(133,('trans-\n','transformations\n'))
edit(134,('formations which','which'),(r'2\pi v',r'2\pi \nu'),('Ae^',r'A\e^'),('Be^',r'B\e^'))
for i in [133,134,135]:pages[i]=pages[i].replace('(-it',r'(-\ii t').replace('exp[i(',r'exp[\ii (')
edit(136,('dE_m',r'\dd E_m'),(r'd\omega',r'\dd\omega'))
line(622,r'''\[\begin{array}{@{}ccccccccc@{}}
\mathbb{C} & \oplus & V & \oplus & S^2(V) & \oplus & S^3(V) & \oplus & \cdots\\
\text{ground} && \text{fundamental} && \text{first harmonic} && \text{three-phonon}\\
\text{state} && \text{or one-phonon} && \text{or two-phonon} && \text{states}\\
&&\text{states}&&\text{states}
\end{array}\]''')
block(651,655,'')
block(662,670,table(20,'','lccc','Group & Number of eigenvalues & Infra-red & Raman',r'''$C_{2v}$ & 9 & 8 & 9
$C_{3v}$ & 6 & 6 & 6
$T_d$ & 4 & 2 & 4''',r'\setlength{\tabcolsep}{13pt}'))
edit(117,('these three-\n','these three-dimensional\n'))
edit(118,('\ndimensional subspaces','\nsubspaces'))
edit(139,(r'\origpage{125}%',''),(r'\begin{figure}[htbp]',r'\begin{figure}[p]\origpage{125}%'))
edit(140,(r'\origpage{126}%',r'\clearpage\origpage{126}%'))
edit(143,('Vib',r'\mathit{Vib}'))
for n in (144,145):
 pages[n]=re.sub(r'(?<![a-zA-Z\\])d([xyzt]|p_)',r'\\dd \1',pages[n]).replace(r'd\star',r'\dd\star').replace(r'd\Xi',r'\dd\Xi')
edit(146,(r'\exp i(',r'\exp \ii ('),('ik ',r'\ii k '),('v_{mn}',r'\nu_{mn}'))
line(820,lambda t:t.replace(r' |\langle',r' \overline{|\langle').replace(r'|^2\]',r'|^2}\]'))
line(821,lambda t:t.replace('---',r'$\overline{\phantom{xxxx}}$'))
edit(148,('v_{mn}',r'\nu_{mn}'),('hv',r'h\nu'),(r'\rho(v)',r'\rho(\nu)'))
line(858,r'\[\begin{pmatrix} A & v \\ 0 & 1 \end{pmatrix} \quad \begin{aligned} A &\in SO(3) \\ v &\in \mathbb{R}^3. \end{aligned}\]')
edit(151,('V_{x_',r'V_{\chi_'))
for n,t in [(152,r'\oplus N \subset G'),(153,r'\odot N')]:edit(n,(t,r'\mathbin{\ooalign{$\bigcirc$\cr\hfil\raise.1ex\hbox{$\scriptscriptstyle\mathrm{s}$}\hfil\cr}} N'+(r' \subset G' if n==152 else '')))
for a,b,k in [(950,960,21),(984,990,22),(1017,1023,23),(1025,1031,24),(1049,1055,25),(1057,1069,26),(1130,1144,27),(1183,1197,28)]:
 tabraw(a,b,k,opts=(r'\small\setlength{\arraycolsep}{2.4pt}\setlength{\tabcolsep}{3pt}' if k==26 else r'\setlength{\tabcolsep}{11pt}'),pad='5pt' if k>26 else '')
for n in (155,156):pages[n]=pages[n].replace('& -1 ','& $-1$ ')
for n in (153,154,156):
 pages[n]=re.sub(r'(?<![A-Za-z_\\])i(?=v_0|e_\d| |\\end|\$|\[)',r'\\ii ',pages[n])
edit(155,(r'\rho_1(\alpha_1)',r'\rho_i(\alpha_1)'))
edit(156,('Thus, as corresponds','Thus, $as$ corresponds'))
edit(157,('^{il',r'^{\ii l'))
edit(158,('ip_2',r'\ii p_2'))
for n in [159,161]:edit(n,('|m|i',r'|m|\ii'))
for n in [152,153]:pages[n]=pages[n].replace(r'\mathbin{\ooalign{$\bigcirc$\cr\hfil\raise.1ex\hbox{$\scriptscriptstyle\mathrm{s}$}\hfil\cr}}',r'\sprod')
edit(160,('iy$',r'\ii y$'),('be^',r'b\e^'),('|m|i',r'|m|\ii'),('i(\\theta',r'\ii (\theta'),('A^t',r'A^{\mathrm t}'))
edit(161,('^{in',r'^{\ii n'))
edit(166,(r'\mathcal{A}','A'))
edit(167,('[ml =','[mI ='),('SU(2) \\mathcal{L}^',r'SU(2)\quad\mathcal{L}^'))
edit(168,('U(2)',r'U(\mathscr Q)'))
for j in [1332,1336]:
 line(j,lambda t:r'\[\text{'+t[:-8]+r'}\tag{'+t[-6:-1]+r'}\]')
tabraw(1341,1347,29)
edit(169,('{ccc}',r'{@{}p{.284\linewidth}p{.304\linewidth}p{.35\linewidth}@{}}'),(r'\begin{tabular}',r'\small\setlength{\tabcolsep}{5pt}\begin{tabular}'),(r'\\'+'\nIf',r'\\[6pt]'+'\nIf'))
for n in range(162,173):
 pages[n]=pages[n].replace(r'\oplus \cdot',r'\sprod').replace(r'\oplus',r'\sprod').replace(r'\odot',r'\sprod')
for n in range(164,176):
 pages[n]=re.sub(r'\\mathcal\{([RPT]+)\}',r'\\mathscr{\1}',pages[n]).replace(r'\mathcal{L}',r'\mathscr{Q}').replace(r'\mathcal{2}',r'\mathscr{Q}')
from young import yy
edit(171,('(iv) Gravitational','\n(iv) Gravitational'))
line(1455,lambda t:t.replace(r'\begin{gathered} ','').replace(r' \end{gathered}',''))
line(1512,lambda t:r'\[\parbox{.78\linewidth}{'+t.split(' (11.9)')[0]+r'}\tag{11.9}\]')
line(1513,lambda t:t.replace("s''","s^n"))
for j in [1560,1562]:
 line(j,lambda t:t.replace(r'\[\dim',r'\[\begin{aligned}\dim').replace(' = ',' &= ').replace(r'\text{ with',r'\\ &\qquad\text{with').replace(r'\quad (11.',r'\end{aligned}\quad (11.'))
line(1564,r'\[\lambda = '+yy(166,1,'----/-')+r'\]')
line(1566,r'\[\hat{\lambda} = '+yy(166,2,'--/-/-/-')+r'\]')
line(1576,lambda t:r'\[\parbox{.81\linewidth}{'+t.replace(' (11.16)','')+r'}\tag{11.16}\]')
edit(181,(r'M_{\lambda}',r'M_{\hat{\lambda}}'))
line(1592,lambda t:t.replace(r'= F^\lambda',r'= F^{\hat{\lambda}}'))
line(1593,lambda t:t.replace(r"F^{\lambda'}",r'F^{\hat{\lambda}}'))
line(1607,lambda t:t.replace(r'-1 \\ -1',r'1 \\ -1'))
def chip(k,rows):
 s=yy(168,k,rows)
 p=Path(s[7:-1]+'.tex')
 p.write_text(p.read_text().replace('5.7mm','2.4mm').replace('semithick','thin'))
 return r'\chi_{\hbox{'+s+'}}'
line(1608,r'\[\chi_1 = '+chip(1,'--')+r' \quad\text{and}\quad \chi_2 = '+chip(2,'-/-')+r'.\]')
block(1624,1626,lambda t:t.splitlines()[-1]+'\nwhere')
edit(184,(r't(\varepsilon a, cb)',r't(ca, cb)'))
edit(167,('-i$',r'-\ii$'),(r'\pm i$',r'\pm\ii$'),(r'\pm i)',r'\pm\ii)'))
edit(169,(r'p{.284',r'>{\raggedright\arraybackslash}p{.284'),(r'p{.304',r'>{\raggedright\arraybackslash}p{.304'),(r'p{.35',r'>{\raggedright\arraybackslash}p{.35'))
for i in list(pages):
 if i>185:del pages[i]
for n in pages:
 pages[n]=pages[n].replace(r"{d^2",r"{\dd^2").replace(r"{dt",r"{\dd t").replace(r"\frac{d ",r"\frac{\dd ").replace(r"\mathcal{F}",r"\mathscr{F}")
save()
