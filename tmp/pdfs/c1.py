from base import *
between(16,'$e$ = identity','Now the group',r'''\begin{quote}
$e={}$identity (rotation through 0)\\
$a={}$counterclockwise rotation through $\pi/2$\\
$b={}$counterclockwise rotation through $\pi$\\
$c={}$counterclockwise rotation through $3\pi/2$ (clockwise rotation through $\pi/2$).
\end{quote}
''')
line(68,r'\[(\mathbf z,\mathbf w)=z_1\bar w_1+\cdots+z_n\bar w_n,\]')
between(18,'Table~1.','A complex',r'''\begin{table}[htbp]
\centering
\begin{minipage}[t]{.37\linewidth}
\centering\caption{}\label{tab:1}
\(\begin{array}{c|rr}
\hline\hline
  &1&-1\\\hline
 1&1&-1\\
-1&-1&1\\\hline\hline
\end{array}\)
\end{minipage}\hspace{1em}%
\begin{minipage}[t]{.37\linewidth}
\centering\caption{}\label{tab:2}
\(\begin{array}{c|ccc}
\hline\hline
 &1&\omega&\omega^2\\\hline
1&1&\omega&\omega^2\\
\omega&\omega&\omega^2&1\\
\omega^2&\omega^2&1&\omega\\\hline\hline
\end{array}\)
\end{minipage}
\end{table}
''')
edit(18,(r'\overline{A}^1',r'\overline{A^{\mathrm t}}'),(r'\det A^* = \det A',r'\det A^* = \overline{\det A}'))
edit(17,('A^t',r'A^{\mathrm t}'))
edit(20,('i.e that','i.e. that'),(r'$SL(2,\mathbb C)$',r'\texorpdfstring{$SL(2,\mathbb C)$}{SL(2,C)}'))
edit(21,("'Pauli matrices'",'‘Pauli matrices’'),('x^t',r'x^{\mathrm t}'))
for i in (21,23):edit(i,(r'-i \\ i &',r'-\ii \\ \ii &'))
line(201,lambda s:'\\begin{center}'+s+'\\end{center}')
line(218,lambda s:s.replace(r'\[V',r'\[\begin{aligned}V').replace(' = ',' &= ',1).replace(' = ',r'\\ &= ').replace(r'\]',r'\end{aligned}\]'))
line(232,lambda s:s.replace(r'\frac',r'\tfrac'))
line(236,lambda s:s.replace(r"\[x'_1 = x_1, \quad x'_2 = x_2, \quad ",r"\[\begin{gathered}x'_1 = x_1,\quad x'_2=x_2,\\ ").replace(r'\]',r'\end{gathered}\]'))
edit(24,('e^',r'\e^'))
edit(25,(r'\textbf{Lemma}','Lemma'))
line(273,lambda s:s.replace(r'1.\]',r'1.)\]'))
move(18,r'\begin{table}',r'\end{table}'+'\n',18,r'\topic{Example~5}')
move(19,r'\begin{figure}',r'\end{figure}'+'\n',19,r'\topic{Example~6}')
move(20,r'\begin{figure}',r'\end{figure}'+'\n',20,r'\section')
for i in (18,19,20):edit(i,('[htbp]','[H]'))
move(27,r'\begin{figure}',r'\end{figure}'+'\n',27,'As another example')
edit(27,('[htbp]','[H]'),(r'\{am | a',r'\{am \mid a'))
edit(29,('* See Section~8, Chapter~2.\n',''),('class*',r'class\footnote{See Section~8, Chapter~2.}'),(r'\begin{description}',r'\begin{enumerate}[label=(\arabic*)]'),(r'\end{description}',r'\end{enumerate}'),(r'\item (1)',r'\item'),(r'\item (2)',r'\item'))
edit(30,("'form'",'‘form’'),("'law of corresponding angles'",'‘law of corresponding angles’'),("'corresponding faces'",'‘corresponding faces’'))
move(30,r'\begin{figure}',r'\end{figure}'+'\n',30,'The group preserving')
edit(31,(r'\frac{1}{4}','1/2'),("'law'",'‘law’'),("'form'",'‘form’'),('\'A rigid definition of a form is "the assemblage of faces necessitated by the symmetry when one face is given."\'','‘A rigid definition of a form is “the assemblage of faces necessitated by the symmetry when one face is given.”’'))
edit(32,("'pure forms'",'‘pure forms’'))
between(32,r'\begin{figure}','interior of the circle','')
movefig=r'''\begin{figure}[htbp]
\centering
\begin{minipage}[c]{.49\linewidth}
\centering\input{figures/fig1-5}\caption{}\label{fig:1.5}
\end{minipage}\hfill
\begin{minipage}[c]{.49\linewidth}
\centering\input{figures/fig1-6}\caption{}\label{fig:1.6}
\end{minipage}
\end{figure}
'''
edit(32,('There are, of course',movefig+'\nThere are, of course'))
pages[33]='% Source PDF 33\n'
between(34,r'\origpage','the $(x, y, z)$ are integers','')
edit(34,('We can now pose',r'\input{figures/fig1-7}'+'\n\\clearpage\nWe can now pose'))
edit(35,(r'\quad (6.1)',r'\tag{6.1}'),(r'R_\theta^z',r'R_\theta^y'),('$SU(2)$ and $SO(3)$}',r'\texorpdfstring{$SU(2)$ and $SO(3)$}{SU(2) and SO(3)}}'))
edit(36,('R_n = B_n','Rn = Bn'),('_{B_n}','_{Bn}'),('iy_',r'\ii y_'),("'south pole'",'‘south pole’'),("'north pole'",'‘north pole’'))
move(37,r'\begin{figure}',r'\end{figure}'+'\n',38,r'\section')
edit(38,("'chosen at random'",'‘chosen at random’'),(r'\emph{G-morphism}',r'\emph{$G$-morphism}'))
line(501,r'\[\input{figures/projections}\]')
line(517,r'\[\input{figures/restrictions}\]')
line(519,r'\[\input{figures/fibres}\tag{*}\]')
edit(39,(' | ',r' \mid '))
edit(35,('[htbp]','[H]'))
edit(36,('[htbp]','[H]'))
edit(41,(r'a^\dagger',r'a^{\mathrm t}'),('of $SO(3)$}',r'of \texorpdfstring{$SO(3)$}{SO(3)}}'))
edit(42,('^t',r'^{\mathrm t}'))
between(42,r'\[n =','Then\n',r'''\[
\begin{aligned}
n&=\#G\\
r&=\#(\text{orbits of }G\text{ on }P)\\
n_i&=\#G_m,\quad\text{where } m\in i\text{th orbit.}
\end{aligned}
\]
''')
edit(43,(r'\dots \quad ',''),('(2, 2, k) Since',r'\medskip\noindent $(2,2,k)$\quad Since'),('(2, 3, 3) with $n = 12$ Then',r'\medskip\noindent \emph{$(2,3,3)$ with $n=12$}\quad Then'))
between(43,r'\[(2, 2, k)','Each of these',r'''\[
\begin{array}{ll}
(2,2,k)&n=2k,\ k\ge2,\ \text{arbitrary}\\[2pt]
(2,3,3)&n=12\\[2pt]
(2,3,4)&n=24\\[2pt]
(2,3,5)&n=60.
\end{array}
\]
''')
move(44,r'\begin{figure}',r'\end{figure}'+'\n',43,'The Schoenflies notation')
edit(44,('$(2, 3, 4)$ with $n = 24$ Then',r'\medskip\noindent\emph{$(2,3,4)$ with $n=24$}\quad Then'),('$(2, 3, 5)$ with $n = 60$ Then',r'\medskip\noindent\emph{$(2,3,5)$ with $n=60$}\quad Then'),('12$ Choose','12$. Choose'))
between(45,'Table~3.','implies that','')
edit(45,('We now point out',r'''\begin{table}[htbp]
\centering
\caption{\emph{Finite rotation groups}}\label{tab:3}
\begin{tabular}{@{}l@{\qquad\qquad}l@{\qquad\qquad}l@{}}
\toprule
Type & $\#G$ & Name\\
\midrule
$(n,n)$ & $n$ & $C_n$\\
$(2,2,k)$ & $2k$ & $D_k,\quad k\ge 2$\\
$(2,3,3)$ & $12$ & $T$\\
$(2,3,4)$ & $24$ & $O$\\
$(2,3,5)$ & $60$ & $I$\\
\bottomrule
\end{tabular}
\end{table}

We now point out'''))
line(660,r'\[\tr a\text{ is an integer.}\]')
edit(47,('of $O(3)$}',r'of \texorpdfstring{$O(3)$}{O(3)}}'))
move(48,r'\begin{figure}',r'\end{figure}'+'\n',48,'We can thus say')
move(48,r'\begin{figure}[htbp]\n  \centering\input{figures/fig1-13}'.replace(r'\n','\n'),r'\end{figure}'+'\n',48,'We conclude that')
edit(49,(r'\begin{description}',r'\begin{enumerate}[label=(\alph*)]'),(r'\end{description}',r'\end{enumerate}'),(r'\item (a)',r'\item'),(r'\item (b)',r'\item'))
note=pages[49].split('* The index')[1].strip()
pages[49]=pages[49].split('* The index')[0].rstrip()+'\n'
edit(49,('index*',r'index\footnote{The \emph{index}'+" "+note+'}'),('called $C_1$',r'called $C_{\mathrm i}$'),('but $C_1$',r'but $C_{\mathrm i}$'))
edit(50,(r'\textbf{xy}','$xy$'))
move(51,r'\begin{figure}',r'\end{figure}'+'\n',51,'We now construct')
between(52,r'\begin{figure}','Since $D_3$',r'''Fig.~1.15(c). The subscript $\mathrm d$ refers to the ‘diagonal’ reflection planes (broken lines) which bisect the angles between the rotation axes (solid lines).

''')
edit(52,('By multiplying the elements',r'''\begin{figure}[htbp]
  \centering\input{figures/fig1-15}
  \caption{}\label{fig:1.15}
\end{figure}

By multiplying the elements'''))
move(53,r'\begin{figure}',r'\end{figure}'+'\n',52,'By multiplying each element')
between(53,r'\begin{figure}','objects attached','')
edit(53,("'R' into 'L'",'‘R’ into ‘L’'),('By multiplying each',r'''\begin{figure}[htbp]
\centering
\begin{minipage}[b]{.45\linewidth}
\centering\input{figures/fig1-17}\caption{}\label{fig:1.17}
\end{minipage}\hfill
\begin{minipage}[b]{.45\linewidth}
\centering\input{figures/fig1-18}\caption{}\label{fig:1.18}
\end{minipage}
\end{figure}

By multiplying each'''))
for i in range(15,54):
 page(i,lambda s:re.sub(r'([TCO])_([dsh])\b',r'\1_{\\mathrm \2}',re.sub(r'([DC])_\{([2346])([dhv])\}',r'\1_{\2\\mathrm \3}',s)))
between(54,'Table~4.','This exhausts',r'''\begin{table}[htbp]
\centering
\caption{}\label{tab:4}
\renewcommand{\arraystretch}{1.13}
\begin{tabular*}{.96\linewidth}{@{\extracolsep{\fill}}cccccc@{}}
\toprule
\multicolumn{2}{c}{Rotation groups} &
\multicolumn{2}{c}{\shortstack{Non-rotation groups\\containing $-I$}} &
\multicolumn{2}{c}{\shortstack{Non-rotation groups\\not containing $-I$}}\\
\cmidrule(r){1-2}\cmidrule(lr){3-4}\cmidrule(l){5-6}
S & H--M & S & H--M & S & H--M\\
\midrule
$C_1$ & 1 & $C_{\mathrm i}$ & $\bar1$ &&\\
$C_2$ & 2 & $C_{2\mathrm h}$ & 2/m & $C_{\mathrm s}$ & m\\
$C_3$ & 3 & $S^6$ & $\bar3$ &&\\
$C_4$ & 4 & $C_{4\mathrm h}$ & 4/m & $S^4$ & $\bar4$\\
$C_6$ & 6 & $C_{6\mathrm h}$ & 6/m & $C_{3\mathrm h}$ & 3/m\\
$D_2$ & 222 & $D_{2\mathrm h}$ & mmm & $C_{2\mathrm v}$ & mm2\\
$D_3$ & 32 & $D_{3\mathrm d}$ & $\bar3 m$ & $C_{3\mathrm v}$ & 3m\\
$D_4$ & 422 & $D_{4\mathrm h}$ & 4/mmm & $C_{4\mathrm v}$ & 4mm\\
&&&& $D_{2\mathrm d}$ & $\bar4$2m\\
$D_6$ & 62 & $D_{6\mathrm h}$ & 6/mmm & $C_{6\mathrm v}$ & 6mm\\
&&&& $D_{3\mathrm h}$ & $\bar6$2m\\
$T$ & 23 & $T_{\mathrm h}$ & m3 &&\\
$O$ & 432 & $O_{\mathrm h}$ & m3m & $T_{\mathrm d}$ & $\bar4$3m\\
\bottomrule
\end{tabular*}
\end{table}

''')
edit(54,('$D_h$','$D_n$'),('H-M','H--M'),('$D_{nd}$',r'$D_{n\mathrm d}$'))
edit(54,('piezo-\n','piezo-%\n'))
pages[56]='% Source PDF 56\n\\clearpage\n\\input{figures/fig1-19}\n\\clearpage\n'
between(57,r'\origpage',r'\section','')
between(58,r'\origpage','12 pentagons.','')
edit(57,("'bonds'",'‘bonds’'))
edit(58,('zero-\n','zero-%\n'))
edit(60,('thr group','the group'),('of even permutations',r'of \emph{even} permutations'))
edit(61,('$I_h$',r'$I_{\mathrm h}$'))
edit(54,('[htbp]','[H]'))
save()
