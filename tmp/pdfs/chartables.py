from base import *
import numpy as np
def chartab(n,head,rows='',weights=None):
 heads=head.split('|')
 t=r'''\begin{table}[htbp]
\centering
\caption{}\label{tab:%s}
\renewcommand{\arraystretch}{1.18}
\setlength{\tabcolsep}{%spt}
\begin{tabular}{l%s}\toprule
'''%(n,6 if n==12 else 11,'c'*(len(heads)-1))
 def row(x):return ' & '.join('$'+u+'$' for u in x)+r' \\'+'\n'
 t+=row(heads)+'\\midrule\n'
 if n==7:
  t+=r'''\chirow{1}{1}{1}{1}{1}
\chirow{2}{1}{\varepsilon}{\varepsilon^2}{\varepsilon^{n-1}}
\chirow{3}{1}{\varepsilon^2}{\varepsilon^4}{\varepsilon^{2(n-1)}}
$\vdots$ & $\vdots$ & $\vdots$ & $\vdots$ & $\ddots$ & $\vdots$ \\
\chirow{n}{1}{\varepsilon^{n-1}}{\varepsilon^{2(n-1)}}{\varepsilon^{(n-1)^2}}
'''
  t=re.sub(r'\\chirow\{(.+?)\}\{(\w+)\}\{(.*?)\}\{(.*?)\}\{(.*)\}\n',lambda m:row([r'\chi_'+m[1],m[2],m[3],m[4],r'\cdots',m[5]]),t)
 else:
  mat=[]
  for i,r in enumerate(rows.split(';'),1):
   mat.append([complex(np.exp(2j*np.pi/3)) if u=='e' else complex(np.exp(4j*np.pi/3)) if u=='f' else int(u) for u in r.split()])
   t+=row([r'\chi_'+str(i)]+[{'e':r'\varepsilon','f':r'\varepsilon^2'}.get(u,u) for u in r.split()])
  mat=np.array(mat)
  assert np.allclose(mat@np.diag(weights)@mat.T.conj(),sum(weights)*np.eye(len(mat))),n
 t+='\\bottomrule\n\\end{tabular}\n'
 if n==8:t+=r'\par\smallskip$\varepsilon=\exp 2\pi\ii/3$'+'\n'
 return t+'\\end{table}\n'
tables={
6:chartab(6,'6S_3|1C_1|3C_2|2C_3','1 1 1;2 0 -1;1 -1 1',[1,3,2]),
7:chartab(7,r'nC_n|1[e]|1[a]|1[a^2]|\cdots|1[a^{n-1}]'),
8:chartab(8,'12T|[e]|4[r_3]|4[r_3^2]|3[r^2]','1 1 1 1;1 e f 1;1 f e 1;3 0 0 -1',[1,4,4,3]),
9:chartab(9,'24O|[e]|6[r_4]|3[r_4^2]|8[r_3]|6[r_2]','1 1 1 1 1;2 0 2 -1 0;1 -1 1 1 -1;3 1 -1 0 -1;3 -1 -1 0 1',[1,6,3,8,6]),
10:chartab(10,'4D_2|[e]|[r_x]|[r_y]|[r_z]','1 1 1 1;1 1 -1 -1;1 -1 1 -1;1 -1 -1 1',[1]*4),
11:chartab(11,r'8D_4|[e]|2[r_4]|[r_4^2]|2[r_2+]|2[r_2\times]','1 1 1 1 1;1 1 1 -1 -1;1 -1 1 -1 1;1 -1 1 1 -1;2 0 -2 0 0',[1,2,1,2,2]),
12:chartab(12,r'12D_6|[e]|2[r_6]|2[r_6^2]|[r_6^3]|3[r_2]\text{ (solid line)}|3[r_2]\text{ (broken line)}','1 1 1 1 1 1;1 1 1 1 -1 -1;1 -1 1 -1 1 -1;1 -1 1 -1 -1 1;2 1 -1 -2 0 0;2 -1 -1 2 0 0',[1,2,2,1,3,3]),
13:chartab(13,r'12D_{3\mathrm d}|[e]|2[r_3]|3[r_2]|[-I]|2[s_6]|3[\tau_{\mathrm d}]','1 1 1 1 1 1;2 -1 0 2 -1 0;1 1 -1 1 1 -1;1 1 1 -1 -1 -1;2 -1 0 -2 1 0;1 1 -1 -1 -1 1',[1,2,3,1,2,3])
}
def sym(n,parts,heads,weights,rows):
 a=np.array([list(map(int,r.split())) for r in rows.split(';')])
 assert np.array_equal(a@np.diag(weights)@a.T,sum(weights)*np.eye(len(a))),(n,a)
 t=r'''\begin{table}[!htbp]
\centering\caption{$n=%d$}\label{tab:%d}
%s
\renewcommand{\arraystretch}{1.15}
\setlength{\tabcolsep}{%spt}
\begin{tabular}{@{}l%s@{}}
\toprule
 & \multicolumn{%d}{c}{Conjugacy class}\\
'''%(n,n+11,r'\small' if n==6 else '',{3:12,4:11,5:7,6:3}[n],'c'*len(a),len(a))
 def row(data):return ' & '.join('$'+str(x)+'$' if x!='' else '' for x in data)+' \\\\\n'
 def part(x):return '('+(','.join(x) if '^' not in x else x)+')'
 t+=row(['']+weights)+row(['']+list(map(part,heads.split())))+'\\midrule\nPartition'+' &'*len(a)+' \\\\\n'
 for k,r in zip(parts.split(),a):t+=row([part(k)]+list(r))
 return t+'\\bottomrule\n\\end{tabular}\n\\end{table}\n'
tables[14]=sym(3,'3 21 111','111 21 3',[1,3,2],'1 1 1;2 0 -1;1 -1 1')
tables[15]=sym(4,'4 31 22 211 1111','1111 211 31 22 4',[1,6,8,3,6],'1 1 1 1 1;3 1 0 -1 -1;2 0 -1 2 0;3 -1 0 -1 1;1 -1 1 1 -1')
tables[16]=sym(5,'5 41 32 311 221 2111 11111','11111 2111 311 221 41 32 5',[1,10,20,15,30,20,24],'1 1 1 1 1 1 1;4 2 1 0 0 -1 -1;5 1 -1 1 -1 1 0;6 0 0 -2 0 0 1;5 -1 -1 1 1 -1 0;4 -2 1 0 0 1 -1;1 -1 1 1 -1 -1 1')
tables[17]=sym(6,'6 51 42 411 3^2,3 321 222 3111 2211 2,1^4 1^6','1^6 2,1^4 3,1^3 2211 411 321 51 222 42 33 6',[1,15,40,45,90,120,144,15,90,40,120],'1 1 1 1 1 1 1 1 1 1 1;5 3 2 1 1 0 0 -1 -1 -1 -1;9 3 0 1 -1 0 -1 3 1 0 0;10 2 1 -2 0 -1 0 -2 0 1 1;5 1 -1 1 -1 1 0 -3 -1 2 0;16 0 -2 0 0 0 1 0 0 -2 0;5 -1 -1 1 1 -1 0 3 -1 2 0;10 -2 1 -2 0 1 0 2 0 1 -1;9 -3 0 1 1 0 -1 -3 1 0 0;5 -3 2 1 -1 0 0 1 -1 -1 1;1 -1 1 1 -1 -1 1 -1 1 1 -1')
