from base import *
from fractions import Fraction as F
from math import sqrt
def cg(a,b,k,j,m,rows,pad):
 cap=raw.splitlines()[a-1].split('. ',1)[1]
 J=j.split()
 M=m.split()
 N=len(J)
 vs=[]
 lines=[]
 header=' & & $J$ & '+' & '.join('$'+x+'$' for x in J)+r' \\ $m_1$ & $m_2$ & $M$ & '+' & '.join('$'+x+'$' for x in M)
 for r in rows.splitlines():
  u,v,d,*w=r.split()
  terms=['']*int(d)+w
  assert len(terms)<=N
  terms+=['']*(N-len(terms))
  row=[]
  val=[]
  for idx,x in enumerate(terms):
   if not x:
    row.append('');val.append(0);continue
   assert F(u)+F(v)==F(M[idx])
   neg=x.startswith('-')
   s=x.lstrip('-')
   f=s
   if s.startswith('r'):y=sqrt(F(s[1:]));f='('+s[1:]+r')^{\frac12}'
   elif s=='t':y=sqrt(3)/2;f=r'\sqrt{3}/2'
   else:y=F(s)
   val.append(float(y)*(-1 if neg else 1))
   row.append('$'+('-' if neg else '')+f+'$')
  vs.append(val)
  lines.append('$'+u+'$ & $'+v+'$ & & '+' & '.join(row))
 for i,r in enumerate(zip(*vs)):
  for l,s in enumerate(zip(*vs)):
   assert abs(sum(x*y for x,y in zip(r,s))-(i==l))<1e-9
 block(a,b,table(k,cap,'ccc'+'c'*N,header,'\n'.join(lines),r'\small\setlength{\tabcolsep}{'+pad+'pt}'))
cg(1075,1089,34,'1 1 0 1','1 0 0 -1','''1/2 1/2 0 1
1/2 -1/2 1 r1/2 r1/2
-1/2 1/2 1 r1/2 -r1/2
-1/2 -1/2 3 1''','12')
cg(1091,1109,35,'3/2 3/2 1/2 3/2 1/2 3/2','3/2 1/2 1/2 -1/2 -1/2 -3/2','''1 1/2 0 1
1 -1/2 1 r1/3 r2/3
0 1/2 1 r2/3 -r1/3
0 -1/2 3 r2/3 r1/3
-1 1/2 3 r1/3 -r2/3
-1 -1/2 5 1''','8')
# The printed Table 36 ends with M = -1, leaving the last row empty.
cg(1123,1147,36,'2 2 1 2 1 0 2 1','2 1 1 0 0 0 -1 -1','''1 1 0 1
1 0 1 r1/2 r1/2
0 1 1 r1/2 -r1/2
1 -1 3 r1/6 r1/2 r1/3
0 0 3 r2/3 0 -r1/3
-1 1 3 r1/6 -r1/2 r1/3
0 -1 6 r1/2 r1/2
-1 0 6 r1/2 -r1/2
-1 -1 0''','4')
cg(1149,1171,37,'2 2 1 2 1 2 1 2','2 1 1 0 0 -1 -1 -2','''3/2 1/2 0 1
3/2 -1/2 1 1/2 t
1/2 1/2 1 t -1/2
1/2 -1/2 3 r1/2 r1/2
-1/2 1/2 3 r1/2 -r1/2
-1/2 -1/2 5 t 1/2
-3/2 1/2 5 1/2 -t
-3/2 -1/2 7 1''','5')
