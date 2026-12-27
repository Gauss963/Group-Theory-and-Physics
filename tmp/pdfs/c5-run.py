from base import *
from tiles import *
pages[266]=re.sub(r'(?<![a-zA-Z\\])v(?![a-zA-Z])',lambda m:r'\nu',pages[266])
line(154,display(tile(266,'6431/421/1')))
line(162,r'\[\begin{array}{cccc}d&d+1&d+2&d+3\\ d-1&d&d+1&\\ d-2&&&\end{array}.\]')
def after(j,t):
 line(j,lambda l:l+'\n'+display(t))
after(165,r'\lambda='+tile(267,'----/---/-')+',')
after(169,r'\underset{\lambda}{'+tile(267,'---/-')+r'}\qquad\underset{\mu}{'+tile(267,'--/-')+r'}\quad\begin{matrix}1&1\\2&\end{matrix}.')
after(171,row(267,'---11/- ---1/-1 ---/-11 ---1/-/1 ---/-1/1','add',.94))
after(173,r'\qquad '.join(r'\underset{\text{'+label+'}}{'+tile(267,s,'add')+'}' for s,label in zip(['---112/-','---11/-2','----1/-12'],['discard','keep','keep']))+r'\qquad\cdots')
block(179,180,r'\[\begin{aligned}\lambda&='+tile(268,'--')+r'\\[4pt]\mu&='+tile(268,'-/-')+r'=\begin{matrix}1\\2\end{matrix}\end{aligned}\qquad\qquad '+row(268,'--1/2 --/1/2','add')+r'\]')
line(182,display('U_'+sub(268,'--')+r'\otimes U_'+sub(268,'-/-')+'=U_'+sub(268,'---/-')+r'\otimes U_'+sub(268,'--/-/-')+'.'))
edit(269,(r't = \frac{1}{3}',r't = '+tile(269,'12/3','',.59)),(r't = \frac{1}{2}',r't = '+tile(269,'13/2','',.59)))
line(248,display('t='+tile(271,'316/24/5')+','))
after(259,tile(271,'----/--/-'))
line(262,display(tile(271,'1234/56/7')+'.'))
block(271,277,display(tile(272,'1234/56/7','v')))
block(282,288,display(tile(272,'1112/22/3','v')))
line(291,display(r'\lambda='+tile(272,'--/-')+','))
block(293,301,display(r'\begin{gathered}'+row(272,'11/2 11/3 12/2 12/3','v')+r'\\[6pt]'+row(272,'13/2 12/3 22/3 23/3','v')+r'\end{gathered}'))
line(304,display('E_'+sub(272,'12/3')+'(T_3 V),'))
line(306,display('U_'+sub(272,'--/-')+'.'))
edit(270,(r'\frac{1}{3}^2',tile(270,'12/3','',.6)))
def tri(j,flip=False):
 rows=[['1' if i==k and i in [0,1,2,6] else r'\cdot' if i==k else '-' if k>i else '0' if (i,k)==(6,0) else '' for k in range(7)] for i in range(7)]
 if flip:rows=zip(*rows)
 line(j,display(r'N_+ = \left\{\begin{pmatrix}'+r'\\'.join('&'.join(r) for r in rows)+r'\end{pmatrix}\right\}'))
tri(317);tri(319,True)
edit(274,("C'_-^{-1}",r"C_-^{\prime-1}"),(r"\delta'^{-1}",r"\delta^{\prime-1}"))
for j,s in [(422,'12/3'),(424,'11/2'),(426,'11*1/2*2/!'),(434,'1*  1/2* 2/!/k*k')]:
 line(j,display(tile(278,s,'e')))
 if '*' in s:
  p=Path('figures/young-264-%s.tex'%count[278])
  t=re.sub(r'\\draw.*\n(?=\\node.*(?:\\cdots|\\cdot\$))','',p.read_text()).replace(r'\cdot$',r'\vdots$')
  p.write_text(t)
edit(278,(r'(a$ combination',r'($a combination'))
line(594,lambda t:re.sub(r'\\square.*?etc\.',lambda x:row(284,'- -- ---','',.66,', ')+', '+r'$\text{etc.}',t))
for i in range(260,262):pages[i]=pages[i].replace(r'\wedge^2',r'\Lambda^2')
edit(263,('n^2r','n^{2r}'))
edit(265,(r'\overline{T_r V}',r'\overline T_r V'))
edit(277,(r'\delta_1 & & & \mathbf{0} \\ & \ddots & & \\ \mathbf{0} & & & \delta_d',r'\delta_1 & & \mathbf{0} \\ & \ddots & \\ \mathbf{0} & & \delta_d'))
edit(279,(r'v(\delta',r'\nu(\delta'),('corresponding function $v$',r'corresponding function $\nu$'))
edit(281,(r'\frac{d}{dt}',r'\frac{\dd}{\dd t}'))
edit(282,('ad(X)',r'\operatorname{ad}(X)'))
edit(283,('E_{ij}]v)v','E_{ij}])v'))
edit(284,(r'\[\rho(E_{ij})v',r'\[\dot{\rho}(E_{ij})v'),(r'\[\rho(C)v',r'\[\dot{\rho}(C)v'))
edit(262,('XXXXXXXX/','XXXXXXX/'))
import weight
edit(285,(r'3^{\frac{1}{4}}',r'3^{1/2}'),(r'3^{\frac{1}{12}} Y',r'3^{1/2}'),('Table~39,\n\nand','Table~39, and'))
it=iter(['-/-','--','--/-'])
pages[285]=re.sub(r'\\square',lambda m:tile(285,next(it),'',.64),pages[285])
for n in range(286,290):
 pages[n]=pages[n].replace('[htbp]','[H]')
edit(290,(r'\oplus \mathbb{R}',r'\sprod \mathbb{R}'))
block(705,711,lambda t:r'\begin{quote}'+'\n'+t+'\n'+r'\end{quote}')
block(722,723,r'\[\begin{aligned}\pi^+\to{}&\mu^+ +\nu \\ &\lhook\joinrel\longrightarrow e^++\nu+\bar\nu\end{aligned}\]')
def phys(a,b,k):
 ls=raw.splitlines()
 z=ls[a-1].split('. ',1)[-1]
 rows=[x.removesuffix(r'\\').strip() for x in ls[a+2:b-1] if x.strip()]
 rows=[re.sub(r'(?<=& )([+-]\d)(?= &)',r'$\1$',x) for x in rows]
 head=ls[a+1].removesuffix(r'\\').strip().replace(r'\emph{I\textsubscript{3}}','$I_3$').replace(r'Mass (MeV/c\textsuperscript{2})',r'\shortstack{Mass\\(MeV/$c^2$)}').replace('Mass (MeV/',r'\shortstack{Mass\\(MeV/').replace(r'\shortstack{\shortstack{Mass',r'\shortstack{Mass').replace('c^2$) &','c^2$)} &')
 t=table(k,z,'c'*(head.count('&')+1),head,'\n'.join(rows),r'\setlength{\tabcolsep}{'+str({42:8,43:12,44:9,45:6}[k])+r'pt}\renewcommand{\arraystretch}{1.5}')
 t=t.replace(r'\frac{1}{2} \overline{1/2}',r'\frac{1}{2^{1/2}}').replace(r'$ $\rightarrow 5.2',r'$ \\ & & & & & & & $\rightarrow 5.2')
 block(a,b,t)
phys(737,749,42);phys(751,761,43);phys(805,823,44);phys(889,905,45)
edit(291,(r'(\frac{1}{8} \quad -\frac{9}{4})',r'\left(\begin{smallmatrix}1/2 & -0\\ 0&-1/2\end{smallmatrix}\right)'))
line(787,r'''\[\input{figures/associated-production}\]
Fig.~5.7 is a diagram drawn from a cloud chamber photograph of this interaction.

Now the fact that electrons are stable -- that they only disappear by mutual annihilation -- is usually expressed by saying that (or by ‘attributing’ the stability to) the conservation of electric charge. Thus, in 1953, Gell-Mann and Nishijwa suggested that'''.replace('Nishijwa','Nishijiwa'))
line(799,r'\[\Lambda^0\longrightarrow\quad\begin{gathered}p+\pi^-\\\text{or}\\n+\pi^0.\end{gathered}\]')
edit(293,('the anti-\n','the anti-particles\n'))
edit(294,('particles of one another','of one another'))
block(826,835,r'''\[\begin{array}{rccclccc}
& K^0+p & \to & K^++n & \qquad & \overline{K^0}+p &\not\to& K^++n\\
S={}&1+0&&1+0&&-1+0&&1+0
\end{array}\]
and
\[\begin{array}{rccclccc}
& K^0+n &\not\to& K^-+n &\qquad& \overline{K^0}+p &\to& K^-+n\\
S={}&1+0&&-1+0&&-1+0&&-1+0.
\end{array}\]''')
edit(294,('S = -1 & & +0 &','S = -1 +0 & &'))
edit(295,(r'2\frac{1}{2}',r'2^{1/2}'))
edit(296,('while $K^0$ and',r'while $\overline{K^0}$ and'))
edit(297,(r'a$\bar',r'$a\bar'))
edit(296,(r'while $\overline{K^0}$ and','while $K^0$ and'))
line(950,r'\[\begin{aligned}A\to B+{}&C\\ &\lhook\joinrel\longrightarrow D+E\end{aligned}\]')
edit(301,('V_3',r'V_{\frac32}'))
block(994,999,r'\[\input{figures/omega-decay}\]')
tabraw(1007,1021,46,'lcccccccc',r'\setlength{\tabcolsep}{9pt}\renewcommand{\arraystretch}{1.55}')
edit(303,(r'J & I & I\textsubscript{3} & B & S & Y & Q',r'$J$ & $I$ & $I_3$ & $B$ & $S$ & $Y$ & $Q$'),(' & -1 &',' & $-1$ &'),(r'T_{\square\square}','T_'+sub(303,'--/-')))
for s in ['up','down','strange']:edit(303,('(anti) '+s,r'(anti) $\overline{\mathrm{'+s+'}}$'))
after(1026,tile(303,'-/-','',.78)+'.')
line(1030,display('='+tile(303,'--/-','',.8)+'+'+tile(303,'-/-/-','',.8))+r'\[8+1.\]')
for i in [291,294,296,297,298,299,300,301,302,303,304]:
 pages[i]=pages[i].replace('[htbp]','[!tbp]')
for i in list(pages):
 if i>305:del pages[i]
for n in pages:
 s=pages[n].replace(r'\mathcal{F}',r'\mathscr{F}')
 s=re.sub(r'(?m)^\\(chapter|section)\{(.*)\}$',lambda m:'\\'+m[1]+'{'+re.sub(r'\$(.*?)\$',lambda z:r'\texorpdfstring{'+z[0]+'}{'+z[1].replace(r'\Hom','Hom').replace(r'\mathbb C','C').replace(r'\lambda','λ').replace('_','').replace('{','').replace('}','')+'}',m[2])+'}',s)
 pages[n]=s
save()
