from pathlib import Path
import itertools as it, numpy as np, math
from scipy.spatial import HalfspaceIntersection
def orbit(v):
 return sorted({tuple(np.multiply(x,y)) for x in it.permutations(v) for y in it.product([-1,1],repeat=3)})
def coord(x):
 return '(%.4f,%.4f)'%tuple(x)
def crystal(ns,eye,size,labels=()):
 ns=np.array(ns,float)
 pts=HalfspaceIntersection(np.c_[ns,-np.ones(len(ns))],np.zeros(3)).intersections
 n=np.asarray(eye,float);n/=np.linalg.norm(n)
 right=np.cross([0,0,1],n);right/=np.linalg.norm(right)
 up=np.cross(n,right)
 xy=pts@np.stack([right,up]).T
 scale=size/np.ptp(xy,axis=0).max()
 xy*=scale
 t=''
 for normal in ns:
  if normal@n<1e-6:continue
  f=xy[abs(pts@normal-1)<1.e-6]
  if len(f)<3:continue
  m=f.mean(0)
  f=f[np.argsort(np.arctan2(*(f-m).T[::-1]))]
  hue=['BodyBlue','FieldTeal','AngleInk'][np.argmax(abs(normal))]
  tint=round(7+24*(1-n@normal/np.linalg.norm(normal)))
  if np.count_nonzero(normal)==3:hue='ForceRed'
  t+=r'\draw[draw=BodyBlue,line join=round,semithick,fill=%s!%d] '%(hue,tint)+'--'.join(map(coord,f))+'--cycle;\n'
  if tuple(normal) in labels:
   t+=r'\node[font=\scriptsize,inner sep=.6pt] at '+coord(m)+' {$'+idx(normal)+'$};\n'
 return t
def idx(v):
 return ''.join((r'\bar{'+str(int(abs(k)))+'}' if k<0 else str(int(k))) for k in v)
def fig4():
 t=r'''\begin{tikzpicture}
% Cubes intersected with |x|+|y|+|z| <= h. As h decreases the octahedral faces grow.
'''
 for i,h in enumerate([2.55,2,1.5,1.]):
  ns=orbit([1.,0,0])+orbit([1./h]*3)
  t+=r'\begin{scope}[xshift=%.2fcm]'%(3.78*i)+'\n'+crystal(ns,[1,.36,.22],3.14)+r'\node at (0,-1.96) {$(%s)$};'%chr(97+i)+'\n\\end{scope}\n'
 Path('figures/fig1-4.tex').write_text(t+'\\end{tikzpicture}\n')
fig4()
def stereo(i,v,r):
 pts=orbit(v)
 t=r'''\begin{scope}
\draw[profile] (0,0) circle(%.3f);
\draw[Guide,thin%s] (-%.3f,0)--(%.3f,0) (0,-%.3f)--(0,%.3f);
'''%(r,',dashed' if i==5 else '',r,r,r,r)
 if i in (1,2,3,5):
  for a in {1:[45,135],2:[45,135],3:[26.565,45,63.435,116.565,135,153.435],5:[26.565,63.435,116.565,153.435]}[i]:
   t+=r'\draw[Guide,thin] (%.4f:%.3f)--(%.4f:%.3f);'%(a,r,a+180,r)+'\n'
 if i in (1,2,3):
  for a in ([.5,1,2] if i==3 else [1]):
   for rot in ([0,90] if i==2 else [0]):
    for sign in (-1,1):
     t+=r'\draw[Guide,thin,rotate=%d] plot[samples=61,domain=-1:1] ({%.5f*\x},{%.5f*(sqrt(%.7f-\x*\x)-%.7f)});'%(rot,r,r*sign,1+a*a,a)+'\n'
 labels=''
 for x,y,z in pts:
  if z<0:continue
  px,py=r*np.array([y,-x])/(np.linalg.norm(v)+z)
  pt=coord((px,py))
  if z>0:t+=r'\draw[FieldTeal,semithick,fill=white] '+pt+' circle(4pt);\n'
  t+=r'\fill[BodyBlue] '+pt+' circle(2.05pt);\n'
  if i>=3 and (x<0 or y<0 or (i==6 and (x,y)!=(3,2))):continue
  if i==5 and x==0 and z==0:continue
  def lab(a,b,txt):
   return r'\node[fill=white,inner sep=.65pt,font=\scriptsize] at '+coord((a,b))+' {$'+txt+'$};\n'
  if not z:
   off=.39 if i!=5 else .42
   labels+=lab(px*(1+off/r),py*(1+off/r),idx([x,y,z]))
  else:
   ax=px
   ay=py
   if i==0:ax+=.49
   if i==2:ax+=.42*(1 if y>=0 else -1)
   if i in (3,4):
    if x>y:ay-=.53
    elif x==y and i==3:ax+=.51;ay-=.02
    elif x==y and i==4:ay-=.47
    else:ax+=.51
   if i==5:
    if y:ay+=.57
    else:ax+=.57
   if i==6:ax+=.54;ay+=.12
   off=.16 if (ax!=px or ay!=py) else .34
   labels+=lab(ax,ay+off,idx([x,y,z]))+lab(ax,ay-off,idx([x,y,-z]))
 return t+labels+'\\end{scope}\n'
def fig7():
 t='% One numbered plate in two parts. Coordinates use +x down and +y to the right.\n'
 for i,v in enumerate([(1,0,0),(1,1,1),(1,1,0),(1,2,2),(1,1,2),(1,2,0),(1,2,3)]):
  if i in (0,4):
   t+=r'\begin{figure}[p]'+'\n'+(r'\ContinuedFloat\origpage{20}%'+'\n' if i else r'\origpage{19}%'+'\n')+r'\centering'+'\n'
  t+='\\begin{tikzpicture}\n'
  r=[2.01,2.22,2.19,2.68,2.8,2.57,3.0][i]
  t+=stereo(i,v,r)
  t+=r'\begin{scope}[shift={(7,0)}]'+'\n'
  eye=[[1,.45,.26],[1,.29,.16],[1,.59,.27]][i] if i<3 else [1,.49,.25]
  t+=crystal(orbit(v),eye,[4.22,4.48,4.6,3.6,3.8,3.8,3.8][i],orbit(v) if i<3 else ())
  t+='\\end{scope}\n'
  t+=r'\node[font=\small] at (3.53,-%.2f) {$(%s)$};'%(r+.13,chr(i+97))+'\n\\end{tikzpicture}\\par\n'
  if i in (3,6):
   t+=('\\caption{}\\label{fig:1.7}' if i==3 else '\\caption[]{(cont.)}')+'\n\\end{figure}\n'
  else:t+='\\vspace{3mm}\n'
 Path('figures/fig1-7.tex').write_text(t)
fig7()
