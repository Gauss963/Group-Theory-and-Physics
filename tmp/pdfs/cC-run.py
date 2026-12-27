from base import *
from partition import *
def plus(j,t):line(j,lambda s:s+'\n'+t)
plus(4,display(r'\input{figures/incidence}'))
line(14,display('Y=M_'+sub(342,'----')+'=M_{(4)}'))
line(16,display('X=M_'+sub(342,'---/-')+'=M_{(3,1)}.'))
edit(342,(r'\begin{cases}',r'\left\{\begin{matrix}'),(r'\end{cases}',r'\end{matrix}\right\}'))
edit(343,('e_{cab}',r'e_{\substack{cab\\d\phantom{ab}}}'))
plus(58,display(tile(344,'--/-----/--')+'.'))
def tab(rows,ul=False):
 data=rows.split('/')
 return r'\begin{array}{'+'l'*max(map(len,data))+'}'+r'\\'.join('&'.join('10' if i=='0' else i for i in row)+(r'\\[-3pt]\cline{1-'+str(len(row))+'}' if ul else '') for row in data)+r'\end{array}'
block(60,61,raw.splitlines()[59]+"\n"+display(tab('52/39164/07')))
line(63,display(r'\begin{array}{lllll} 5&2\\ \cline{1-2}3&9&1&6&4\\ \hline 10&7\\ \cline{1-2}\end{array}'))
line(74,part('partition-pair',[(0,0,'4322','4211')]))
line(76,part('partition-operations',[(0,0,'33','31'),(5,0,'33','32'),(0,4,'51','31')],[(2.9,.5,4.2,.5,'a'),(0,1.8,0,3.2,'r')])+r'''
It will be convenient in carrying out induction arguments to always automatically replace $\lambda'_1$ by $\lambda_1$, that is automatically enclose all boxes on the first row. So we would replace the last partition pair $((3,1);(5,1))$ by $((5,1);(5,1))$ for example.

We introduce an ordering on partitions by saying that $\mu\geq\lambda$ if and only if $\sum_1^j\mu_i\geq\sum_1^j\lambda_i$ for all $j$. This is a partial order on the set of all partitions. We order the set of partition pairs by setting $(\mu',\mu)\geq(\lambda',\lambda)$ if $\mu\geq\lambda$, and, if $\mu=\lambda$, then $\mu'_i\geq\lambda'_i$ for all $i$. The operations $r$ and $a$ increase the order of a partition pair (or map into $(0;0)$). For example, starting with $((3,0);(3,3))$ and applying the operations $r$ and $a$ successively we obtain
'''+part('partition-order',[(x,0,'33','3'+str(i) if i else '3') for i,x in enumerate([0,7,13,18])]+[(0,4,'6','6'),(7,4,'51','51'),(13,4,'42','42')],[(0,1.8,0,3.2,'r'),(7,1.8,7,3.2,'r'),(13,1.8,13,3.2,'r'),(3.3,.2,5.9,.2,'a'),(10.3,.2,12.1,.2,'a'),(15.85,.2,17.25,.2,'a')]))
line(82,display('t='+tab('123/456')+r"\quad\text{and}\quad\lambda'=(3,1)"))
edit(346,(r'\sigma_{\underline{t}}',r'\sigma\underline{t}'),(r"Thus $F_{\mu', \mu} \subset",r"Thus $F_{\mu'', \mu} \subset"))
edit(347,('R_t',r'R\underline{t}'),(r'E_{\underline{s}}',r'E_t\underline{s}'),(r'$E\'s',r'$E\'s') if False else ("$E's",r"$E'\underline{s}"))
line(136,seq('sequence-short','31224112','bggbbggg',False)+r'''
Now move along the sequence and put each good entry as far to the left and each bad entry as far to the right as possible in the appropriate row. Thus
\[\begin{array}{lll}2&6&7\\3&8&4\\1&&\\5&&.\end{array}\]
Notice that there are three good 1's and two good 2's, no good 3's or 4's. By ‘as far as possible’ we mean without disturbing the assignments already made. So the number 6, in the above example, which is the entry of the second good 1, goes to the right if the 2 on the first row.''')
block(140,150,seq('sequence-long','321132142434312','bbggbggbgbggggg')+'\n'+part('enclosed',[(0,0,[[3,4,7,14],[6,9,15,2],[11,13,5,1],[12,10,8]],'4321')],size=7))
edit(349,('e_n, t','e_t, t'),(r"'standard inside $\lambda''$",r"‘standard inside $\lambda'$’"))
edit(350,(r'\quad (\text{C.1})',r'\tag{C.1}'),(r'e_t^{\mu, \mu}',r"e_t^{\mu', \mu}"))
line(177,r'''\[\begin{array}{@{}ccccc@{}}
\dim F_{r(\lambda',\lambda)} &+& \dim F_{a(\lambda',\lambda)} &\leq& \dim F_{\lambda',\lambda}\\
\rotatebox{-90}{$\geq$} && \rotatebox{-90}{$\geq$} && \rotatebox{-90}{$=$}\\
\#S(r(\lambda',\lambda)) &+& \#S(a(\lambda',\lambda)) &=& \#S(\lambda',\lambda).
\end{array}\]''')
block(181,183,display(r'\begin{array}{cc}'+r'\\[5pt]'.join(r'\;'.join(seq0)+'&'+tab(mat) for seq0,mat in zip('2211 2121 2112 1221 1212 1122'.split(),'34/21 24/31 23/41 14/23 13/24 12/34'.split()))+r'\end{array}'))
edit(348,("'bad'","‘bad’"),("'good'","‘good’"))
edit(350,('Before proving',r'\Needspace{9\baselineskip}Before proving'))
edit(351,('e_{3,4}',r'e_{\substack{3\;4\\2\;1}}'),("a'e_t +", "a'e_{t'} +"),('occurring in $e_t$',"occurring in $e_{t'}$"))
def st(a,b):return r'_{\substack{'+r'\;'.join(a)+r'\\'+r'\;'.join(b)+r'\phantom{'+'0'*(len(a)-len(b))+'}}}'
line(191,display(r'\quad '.join('Re'+st(p,q)+r"^{\lambda',\lambda}=e"+st(r,s) for p,q,r,s in [('24','31','241','3'),('23','41','231','4'),('14','23','143','2')])+'.'))
def texttag(x,k):return display(r'\parbox{.82\linewidth}{'+x+r'}\tag{C.'+str(k)+'}')
line(195,display(r"F_\lambda\ \text{\emph{is an intersection of }}\ker R\ \text{\emph{for suitable }}R\text{'s.}\tag{C.2}"))
line(197,display(r'\text{\emph{the elements }$e_t$, $t$ \emph{standard, form a basis of }}F_\lambda.\tag{C.3}'))
edit(352,(r'e_i = e_{\pi\ii }',r'e_t = e_{\pi t}'))
line(205,lambda t:texttag(t.replace(' (C.4)',''),4))
line(209,display(r'\text{all the entries in the character table of $S_n$ are integers.}\tag{C.5}'))
line(220,r'\[1\quad 1\quad(1))1(4(\enspace)(1.\]')
line(222,r'\[(\quad))((\quad)(\]')
line(230,r'\[\pi_0)\pi_1)\cdots\pi_{p-1})\pi_p(\pi_{p+1}(\pi_{p+2}\cdots(\pi_q\]')
edit(353,("all $l$'s","all 1's"))
line(265,diagram('lr-first',[(0,0,'!XX112/X'),(6,0,'XX11/X2'),(11,0,'XX11/X/2'),(16,0,'XX1/X12')]))
plus(267,diagram('lr-second',[(0,0,'!XX2/X1/1'),(13,0,'XX1/X1/2'),(1,4,'XX1/X2/1'),(5,4,'XX1/X/1/2'),(9,4,'XX/X1/12'),(13,4,'XX/X1/1/2')]))
block(269,355,diagram('lr-result',[(0,0,'XXXX/XX'),(5,1,'+'),(6.5,0,'XXXX/X/X'),(11.5,1,'+'),(13,0,'XXX/XXX'),(17,1,'+'),(0,4,'XXX/XX/X'),(3.5,5.5,'+'),(5,4,'XXX/XX/X'),(8.5,5.5,'+'),(10,4,'XXX/X/X/X'),(13.5,5.5,'+'),(15,4,'XX/XX/XX'),(-1.5,10.5,'+'),(0,9,'XX/XX/X/X')])+r'''
Thus
\[\begin{aligned}
O_{(2,1),(2,1)}(2,1)&=(4,2)+(4,1,1)+(3,3)+2(3,2,1)\\
 &\quad +(3,1,1,1)+(2,2,2)+(2,2,1,1).
\end{aligned}\]
We shall denote the operator $O_{\lambda,\lambda}$ by $O_\lambda$. Then we can formulate the Littlewood--Richardson rule:
'''+texttag(r'the representation of $S_{m+n}$ induced from $F_\mu\otimes F_\nu$ of $S_m\times S_n$ is given, as an element of $E_{m+n}$, by $O_\nu\mu$.',6)+r'''
Notice that rule (2) has no effect if $\lambda'=0$. All that remains are rules (1) and (3). Thus
\[O_{(0,\lambda)}=O_{\lambda_k}\cdot O_{\lambda_{k-1}}\cdot\dots\cdot O_{\lambda_1},\tag{C.7}\]
where $\lambda=(\lambda_1,\ldots,\lambda_k)$. We can formulate \emph{Young's rule}:
\[\mathscr{F}(M_\lambda)=O_{0,\lambda}(0)\ \text{\emph{as an element of }}E_m.\tag{C.8}\]
In fact, we shall prove the more general rule
\[F_{\lambda',\lambda}=O_{\lambda',\lambda}(0)\ \text{\emph{as an element of }}E_m.\tag{C.9}\]
All of these results will follow from the following consequence of our basic combinatorial lemma
\[O_{\lambda',\lambda}=O_{a(\lambda',\lambda)}+O_{r(\lambda',\lambda)}\tag{C.10}\]
\centerline{as elements of $\Hom(E_n,E_{n+m})$.}''')
line(359,display(r'\begin{array}{llllll} c-1 & 0&0&0&0&0\\ c&0&0&0\end{array}'))
line(361,display(r'\begin{array}{llllll} c-1 & c-1\cdots &c-1&0&0&0\\ c&c.&\underset{\uparrow}{c}&0\end{array}'))
line(365,texttag(r"$O_{\lambda',\lambda}=\sum a_\mu O_\mu$, where each $\mu$ is a proper partition of $m$ and the $a_\mu$ are integers. The $a_\mu=0$ unless $\mu\geq\lambda$. If $\lambda$ is proper then $a_\lambda=1$. Otherwise $a_\lambda=0$.",11))
line(367,display(r'\text{\emph{we can write }}O_\mu=\sum b^\mu_\beta O_{(0,\beta)}\ \text{\emph{with integer coefficients }} b^\mu_\beta\tag{C.12}'))
edit(355,('All of these results',r'\Needspace{6\baselineskip}All of these results'))
pages[357]=re.sub(r'(?<![a-zA-Z\\])v(?![a-zA-Z])',lambda m:r'\nu',pages[357])
edit(357,(r'\beta k - 1',r'\beta_{k-1}'),(r'\beta k',r'\beta_k'),(r'\beta 1',r'\beta_1'),(r'\dot{O}_{\gamma 1 - 1}',r'O_{\gamma_{l-1}}'),(r'O_{\gamma 1} \cdots',r'O_{\gamma_l} \cdots'),(r'O_{\gamma 1} O_',r'O_{\gamma_l} O_'),(r'\gamma 1',r'\gamma_1'))
edit(359,(r'\\ [',r'\\ {}['))
line(428,rim('rim-three','8642','(3.55,2)--(1,2)--(1,3)--(-.55,3)'))
line(432,rim('rim-two','8642','(5.45,1)--(3,1)--(3,2)--(1,2)--(1,3)--(-.45,3)')+r'''
This clearly leaves a diagram with $k-1$ rows, whose $(k-2)$nd row is 1 shorter than the $(k-1)$st row of $\lambda$ and whose $(k-1)$st row is 1 shorter than the $k$th row of $\lambda$. Indeed, the prescription is now clear. $M_i$ corresponds to the diagram obtained from $\lambda$ by starting at the end of the $i$th row and eliminating the entire portion of the rim from that position down. Thus the four diagrams in the above example are
'''+diagram('rim-minors',[(1,0,'XXXXX/XXX/X'),(8,0,'XXXXXXXX/XXX/X'),(0,4,'XXXXXXXX/XXXXXX/X'),(9,4,'XXXXXXXX/XXXXXX/XXXX')])+r'''
Let $\lambda^i$ denote the diagram corresponding to $M_i$. By our induction hypothesis, $\det M_i=[\lambda^i]$. Thus our column expansion becomes
\[[\lambda^k][h_{k1}]-\dots\pm[\lambda^1][h_{11}].\tag{C.16}\]
We must evaluate each term $[\lambda^i][h_{i1}]$ by the Littlewood--Richardson rule which says that we must add $h_{i1}$ 1's to the diagram $\lambda^i$ so that we get a proper diagram and subject to the constraint that no two added 1's lie in the same column, and add up all the diagrams obtained by replacing the 1's by X's. Now any diagram that is obtained in this way from $\lambda^i$ must have its rows at least as large as $\lambda^i$, and hence its first $i-1$ rows contain all the entries of the corresponding rows of $\lambda$. On the other hand, the $(i+1)$st row of such a diagram cannot be as large as the $(i+1)$st row of $\lambda$, since the last node in such a row would have to be filled by a 1 and we would also need a 1 to fill the corresponding position in the $i$th row of $\lambda^i$. Similarly, none of the later rows of any diagram obtained from $\lambda^i$ can be as large as those of $\lambda$. Thus the diagram $\lambda$ itself appears only in the terms coming from the last diagram $\lambda^k$, and is obtained by replacing all the terms we took off in constructing $\lambda^k$ from $\lambda$. (It is immediate that the number of terms on the rim removed in forming $\lambda^i$ from $\lambda$ is exactly equal to the hook length $h_{i1}$.) Thus $\lambda$ occurs once in the terms coming from the application of the Littlewood--Richardson rule to the summands in (C.15); in fact $\lambda$ comes from the last summand (and is the last diagram to''')
line(436,diagram('rim-return',[(0,0,'XXXXXXXX/XXXXXX/X111')]))
block(449,452,r'''\[\frac1{n!}\dim F_\lambda=\det\begin{pmatrix}
\dfrac1{(h_{11}-k+1)!}&\cdots&\dfrac1{(h_{11}-1)!}&\dfrac1{h_{11}!}\\[5pt]
\vdots&&\vdots&\vdots\\[3pt]
\dfrac1{(h_{k1}-k+1)!}&\cdots&\dfrac1{(h_{k1}-1)!}&\dfrac1{h_{k1}!}
\end{pmatrix}\]
\[=\frac1{h_{11}!\cdots h_{k1}!}\det\begin{pmatrix}
h_{11}(h_{11}-1)\cdots(h_{11}-k+2)&\cdots&h_{11}&1\\
\vdots&&&\vdots\\
h_{k1}(h_{k1}-1)\cdots(h_{k1}-k+2)&\cdots&h_{k1}&1
\end{pmatrix}.\tag{C.17}\]''')
block(460,463,r'''\[\frac1{h_{11}!\cdots h_{k1}!}\det\begin{pmatrix}
(h_{11}-1)\cdots(h_{i1}-k+1)&\cdots&h_{11}-1&1\\
(h_{k1}-1)\cdots(h_{i1}-k+1)&\cdots&h_{k1}-1&1
\end{pmatrix}\]
\[=\frac1{h_{11}\cdots h_{k1}}\det\begin{pmatrix}
\dfrac1{(h_{11}-k)!}&\cdots&\dfrac1{(h_{11}-1)!}\\[8pt]
\dfrac1{(h_{k1}-k)!}&\cdots&\dfrac1{(h_{k1}-k)!}
\end{pmatrix}.\]''')
edit(364,('legength','leg length'))
line(472,rim('skew-four','831','(4,0)--(7,0)',4)+r'''
Suppose that $r=\lambda_1-\lambda_2+1$. Then subtracting $r$ from the entries in the top row on the right of (C.14) will leave the top row equal to the second row, so the resulting determinant is zero. Also, in this case no skew hook of length $r$ can be removed from the top row.
'''+rim('skew-six','831','(2,0)--(7,0)',6)+r'''
Suppose that $\lambda_2=\dots=\lambda_p>\lambda_{p+1}$. In other words, suppose that the next $p-1$ rows, $p\geq 2$, are equal. Then if $\lambda_1-\lambda_2+1\leq r\leq\lambda_1-\lambda_p+p-1$ we get zero for the same reason: two rows of the matrix are equal, and similarly no skew hook of length $r$ can be''')
line(476,rim('skew-nine','94441','(8,0)--(3,0)--(3,3)',9)+r'''
From here we can proceed inductively if there are more rows. That is, subtracting a larger value of $r$ can be done in stages; if $r=r_1+r_2$ first subtract off $r_1$ and then $r_2$ if $r_1=\lambda_1-\lambda_2+p$; if $\lambda_1+k<r$ then the top row will have all zeros, and no skew hook can be removed. In all cases we have verified that the removal of $r$ skew hooks from the $i$th row (and multiplying by $(-1)^{\text{leg length}}$) is equivalent to subtracting $r$ from the $i$th row of the determinant. This proves the Murnaghan--Nakayama rule.

\section{Characters of \texorpdfstring{$Gl(V)$}{Gl(V)}}

In Chapter~5 we saw how to associate an irreducible representation, $U_\lambda$, of $Gl(V)$ to each Young diagram $\lambda$ (whose number of rows does not exceed $\dim V$). We also proved the following fact: regard $S_m\times S_n$ as a subgroup of $S_{m+n}$ and decompose the irreducible representation $F_\lambda$ of $S_{m+n}$, when restricted to $S_m\times S_n$ into irreducibles:
\[F_\lambda|_{S_m\times S_n}=\sum a^\lambda_{\mu\nu}F_\mu\otimes F_\nu\tag{C.22}\]
then
\[U_\mu\otimes U_\nu=\sum a^\lambda_{\mu\nu}U_\lambda.\tag{C.23}\]
Now by the Frobenius reciprocity theorem, (C.22) says that
\[(F_\mu\otimes F_\nu)\uparrow_{S_{m+n}}=\sum a^\lambda_{\mu\nu} F_\lambda.\tag{C.24}\]
We can therefore interpret (C.23) and (C.24) as follows. Make $R(Gl(V))$ into a ring by using the product induced from tensor products of representations. (Recall that $R(Gl(V))$ is the space of equivalence classes of representations of $Gl(V)$ made into an additive group by including the ‘negative’ or ‘virtual’ representations.) The assignment $F_\lambda\to U_\lambda$ defines a map of the generators, and hence of $E$ into $R(G)$. (We map diagrams with more than $\dim V$ rows into zero.) Then (C.23) and (C.24) say that this map is a ring homomorphism. We know from Chapter~5 that this map is \emph{onto} the ring $R(U(V))$. In some sense, we should regard $E$ as the ring $R(U(\infty))$ -- the representation ring of the''')
edit(367,(r'\frac{1}{0} \text{ if } \lambda_i + j - i \geq 0 \text{ if } \lambda_i + j - i < 0',r'\begin{cases}1&\text{if }\lambda_i+j-i\geq 0\\0&\text{if }\lambda_i+j-i<0\end{cases}'))
for i in pages:pages[i]=re.sub(r'\\quad \(\\text\{(C\.\d+)\}\)',r'\\tag{\1}',pages[i])
edit(363,('ccc|c','cccc'))
for i in list(pages):
 if i>367:del pages[i]
for n in pages:
 s=pages[n].replace(r'\mathcal{F}',r'\mathscr{F}')
 s=re.sub(r'(?<![a-zA-Z\\])v(?![a-zA-Z])',lambda m:r'\nu',s) if n>=344 and n<=350 or n==354 else s
 s=s.replace(r"\section{The ring of virtual representation of all the $S_n$}",r"\section{The ring of virtual representation of all the \texorpdfstring{$S_n$}{Sn}}")
 if n==341:s=re.sub("'([^']+)'",lambda m:'‘'+m[1]+'’',s.replace("Gel'fand","Gel’fand"))
 pages[n]=s
save()
