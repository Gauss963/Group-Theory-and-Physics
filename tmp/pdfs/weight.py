from base import *
from tiles import *
from fractions import Fraction as F
def q(a):
 return str(a) if a.denominator==1 else ('-' if a<0 else '')+r'\frac{%d}{%d}'%(abs(a.numerator),a.denominator)
def weights(k,a,b,seq):
 rows=[]
 for w in seq.split():
  i,j,l=[w.count(str(z)) for z in range(1,4)]
  v=F(i-j,2);y=F(i+j-2*l,3)
  t={F(0):'0',F(1,3):r'\frac{1}{2\cdot 3^{1/2}}',F(2,3):r'\frac{1}{3^{1/2}}',F(1):r'\frac{3^{1/2}}{2}',F(4,3):r'\frac{4}{3^{1/2}}'}[abs(y)]
  cells=[tile(247+k,w,'e'),f'({i},{j},{l})',q(v),q(y),('-' if y<0 else '')+t]
  rows.append(' & '.join('$'+val+'$' for val in cells))
 t=table(k,'','ccccc',raw.splitlines()[601][:-2],'\n'.join(rows),r'\setlength{\tabcolsep}{15pt}')
 t=t.replace(r'\\'+'\n$',r'\\[13pt]'+'\n$').replace(r'\frac',r'\dfrac')
 block(a,b,t)
weights(38,600,608,'1 2 3')
weights(39,629,637,'1/2 1/3 2/3')
weights(40,644,658,'11 12 22 13 23 33')
weights(41,665,683,'11/2 12/2 11/3 12/3 13/2 22/3 13/3 23/3')
def plot(k,sc,x,y,rs,num,marks,outline=''):
 t=r'''\begin{tikzpicture}[x=%scm,y=%scm,font=\small]
\draw[Guide] (-%s,0)--(%s,0) node[right] {$I_3$}
 (0,-%s)--(0,%s) node[above] {$T_8$};
'''%(sc,round(.8660254*sc,5),x,x,y,y)
 # Each coordinate below uses (2 I_3, 3 Y) integer units.
 def coord(i,j):return '(%g,%g)'%(i/2,j/3)
 if outline:t+=r'\draw[profile] '+'--'.join(coord(*map(int,p.split(','))) for p in outline.split())+'--cycle;\n'
 for m in marks.split():
  i,j,pos=m.split(',')
  i,j=int(i),int(j)
  loc=coord(i,j)
  txt=q(F(i,2))+','+q(F(j,3))
  if k==4 and (i,j)==(1,-3):txt='-'+txt
  if pos.startswith('*'):
   pos=pos[1:];t+=r'\draw[ForceRed,thick] '+loc+' circle[radius=5pt];\n'
  t+=r'\fill[FieldTeal] '+loc+' circle[radius=2.4pt];\n'
  if pos!='x':
   place={'r':'right','l':'left','a':'above','b':'below','ar':'above right','br':'below right','bl':'below left'}[pos]
   t+=r'\node[%s=2pt] at %s {$(%s)$};'%(place,loc,txt)+'\n'
 t+=r'\begin{scope}[shift={(%s,%s)},x=4mm,y=-4mm]'%(-x-.52,y)+'\n'
 for h,r in enumerate(rs):
  for v in range(r):t+=r'\draw[BodyBlue,semithick] (%s,%s) rectangle ++(.92,.92);'%(v,h)+'\n'
 t+=r'\node[below] at (%g,%s) {$%s$};'%(rs[0]/2,len(rs),num)+'\n\\end{scope}\n\\end{tikzpicture}\n'
 Path(f'figures/fig5-{k}.tex').write_text(t)
plot(1,4,1,1,[1],3,'-1,1,l 1,1,r 0,-2,r')
plot(2,4,1,1,[1,1],3,'-1,-1,l 1,-1,r 0,2,r')
plot(3,3.6,1.52,1.51,[2],6,'-2,2,l 2,2,r 0,2,ar -1,-1,l 1,-1,r 0,-4,r','-2,2 2,2 0,-4')
plot(4,3.5,1.18,1.14,[2,1],8,'-1,3,b 1,3,b -2,0,x 2,0,x -1,-3,a 1,-3,a')
plot(5,2.6,1.86,2.18,[3],10,'-3,3,a -1,3,a 1,3,a 3,3,a -2,0,bl 0,0,ar 2,0,br -1,-3,bl 1,-3,br 0,-6,b','-3,3 3,3 0,-6')
plot(6,2.88,2.03,2.1,[3,1],15,'-2,4,a 0,4,ar 2,4,a -3,1,l -1,1,*l 1,1,*r 3,1,r -2,-2,bl 0,-2,*br 2,-2,br -1,-5,b 1,-5,b','-2,4 2,4 3,1 1,-5 -1,-5 -3,1')
