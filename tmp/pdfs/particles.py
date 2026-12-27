from pathlib import Path
def write(k,t):
 Path(f'figures/fig5-{k}.tex').write_text('\\begin{tikzpicture}[font=\\small]\n'+t+'\\end{tikzpicture}\n')
for k,title,tags,masses in [
 (14,'Y=B+S',r'\mathrm{n} \mathrm{p} \Sigma^- \Sigma^+ \Xi^- \Xi^0 \Lambda^0 \Sigma^0',r'939 \Lambda~1115 \Sigma~1192 1314'),
 (15,'Y',r'K^0 K^+ \pi^- \pi^+ K^- K^{\bar0} \pi^0 \eta',r'496 \eta~549 \pi~138 496'),
 (16,'',r'K^{*0} K^{*+} \rho^- \rho^+ K^{*-} K^{\overline{*0}} \rho^0 \omega',r'890 \omega~784 \rho~765 890'),
 (19,'',r'd\times\bar{s} u\times\bar{s} d\times\bar{u} u\times\bar{d} s\times\bar{u} s\times\bar{d}', '')]:
 t=r'\draw[Guide,semithick] (-4.55,0)--(4.55,0)'+(r' node[right] {$I_3$}' if k!=16 else '')+r' (0,-2.2)--(0,2.26)'+(' node[above] {$'+title+'$}' if title else '')+';\n'
 for j,(v,(x,y,dir)) in enumerate(zip(tags.split(),[(-1.85,1.8,'above'),(1.85,1.8,'above'),(-3.7,0,'above'),(3.7,0,'below'),(-.91,-1.58,'below'),(.91,-1.58,'below'),(0,0,'above left'),(0,0,'below right')])):
  if k==14:dir=['below','below','below','below','below','below','above right','below right'][j]
  if k==19:dir=['left','right','below','below','below','below'][j]
  if j<6:t+=r'\fill[FieldTeal] (%s,%s) circle (2.5pt);'%(x,y)+'\n'
  t+=r'\node[%s=3pt] at (%s,%s) {$%s$};'%(dir,x,y,v)+'\n'
 t+=r'''\draw[ForceRed,fill=white,thick] (0,0) circle (5pt);
\fill[ForceRed] (0,0) circle (2.4pt);
'''
 for y,v in zip([1.8,.48,-.48,-1.58],masses.split()):
  t+=r'\node[right,BodyBlue] at (5.75,%s) {$%s$};'%(y,v.replace('~',r'\quad '))+'\n'
 write(k,t)
write(17,r'''\draw[Guide,semithick] (-5,0)--(5,0) node[right] {$I_3$} (0,-3.65)--(0,3.3) node[above] {$Y$};
\foreach \x/\q in {-4.5/-\frac32,-3/-1,-1.5/-\frac12,1.5/\frac12,3/1,4.5/\frac32}
 \node[below=2pt] at (\x,0) {$\q$};
\foreach \y/\q in {1.68/1,-1.7/-1,-3.4/-2} \node[left] at (0,\y) {$\q$};
\foreach \x/\q in {-4.5/-, -1.5/0,1.5/+,4.5/++} \node[BodyBlue] at (\x,2.38) {$\Delta^{\q}$};
\foreach \x/\q in {-3/-,.62/0,3/+} \node[FieldTeal] at (\x,.45) {$\Sigma^{*\q}$};
\node[AngleInk] at (-2.35,-1.7) {$\Xi^*$};
\node[AngleInk] at (2.35,-1.7) {$\Xi^{*0}$};
\node[ForceRed,right] at (0,-3.4) {$\Omega^-$};
\foreach \y/\m in {2.38/1236,.45/1385,-1.7/1530} \node at (7.15,\y) {$\m$};
''')
def quarks(x,y,s):
 t=''
 for j,row in enumerate(s.split('/')):
  for i,a in enumerate(row):
   c={'u':'BodyBlue','d':'FieldTeal','s':'AngleInk'}[a]
   t+=r'\draw[%s,semithick,fill=%s!6] (%.2f,%.2f) rectangle ++(.61,.49) node[midway] {$\mathrm{%s}$};'%(c,c,x+i*.61-.61*len(s.split('/')[0])/2,y-j*.49-.245,a)+'\n'
 return t
t=''
for x,y,s,n in [(-3,2.4,'uu/d','p'),(3,2.4,'ud/d','n'),(-3,-2.24,'us/s',r'\Xi^0'),(3,-2.24,'ds/s',r'\Xi^-')]:
 t+=quarks(x,y,s)+r'\node[left] at (%s,%s) {$%s={}$};'%(x-.66,y-.2,n)+'\n'
for x,s in [(-5.2,'uu/s'),(-.86,'ud/s'),(.86,'us/d'),(5.2,'dd/s')]:t+=quarks(x,0,s)
for x,n in [(-5.2,r'\Sigma^+'),(0,r'\Sigma^0,\Lambda^0'),(5.2,r'\Sigma^-')]:
 t+=r'\node at (%s,1.17) {$%s$};'%(x,n)+'\n'+r'\node[rotate=90] at (%s,.57) {$=$};'%x+'\n'
write(18,t)
t=r'''\draw[Guide] (-7.25,0)--(7.25,0) (0,-3.3)--(0,3.1);
'''
for x,y,s,n,d in [(-5.18,1.58,'dud',r'\Delta^-',-1),(-1.48,1.58,'udd',r'\Delta^0',-1),(2.29,1.58,'uud',r'\Delta^+',-1),(5.25,1.58,'uuu',r'\Delta^{++}',1),(-3.7,-.93,'dds',r'\Sigma^{*-}',-1),(.95,-.93,'uds',r'\Sigma^{*0}',-1),(3.73,-.93,'uus',r'\Sigma^{*-}',1),(-2.4,-2.65,'dss',r'\Xi^{*-}',-1),(2.4,-2.65,'uss',r'\Xi^{*0}',1),(.95,-3.87,'sss',r'\Omega^-',-1)]:
 t+=quarks(x,y,s)
 t+=r'\node[%s,inner sep=1pt,fill=white] at (%.2f,%.2f) {$%s$};'%('left' if d<0 else 'right',x+d,y,n+'={}' if d<0 else '{}='+n)+'\n'
 a,b=x,y+(.52 if y<0 else -.52)
 if s=='uds':
  a,b=0,0
  t+=r'\draw[direction] (-.57,-.64) to[bend left=15] (0,0);'+'\n'
 if s=='sss':a=0
 t+=r'\fill[ForceRed] (%.2f,%.2f) circle (2.4pt);'%(a,b)+'\n'
write(20,t)
