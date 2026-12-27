from pathlib import Path
for num,layout,dx,kind,b,c in [(2,'PC',6,'Monoclinic',(1,1),(0,2)),(3,'PI',6,'Tetragonal',(1,.35),(0,2)),(4,'PCIF',4,'Orthorhombic',(.53,.85),(0,2)),(5,'PT',6,'Hexagonal',(1,1),(0,2))]:
 t=r'''\begin{tikzpicture}[x=.94cm,y=.94cm,edge/.style={BodyBlue,semithick},aux/.style={Guide,dashed,thin},vec/.style={-{Stealth[length=2.3mm]},ForceRed,very thick,shorten >=3pt}]
'''
 for i,q in enumerate(layout):
  a=(2,0)
  if q=='T':
   a=(1,1.1);b=(-.78,1.1);c=(-.26,1.23)
  t+='\\begin{scope}[xshift=%.3fcm]\n'%(i*dx*.94)
  verts={}
  for j,l in enumerate('OABDCFEG'):
   verts[l]=tuple(sum(v[k] for n,v in enumerate([a,b,c]) if j&(1<<n)) for k in [0,1])
  for l,xy in verts.items():t+='\\coordinate (%s) at (%.2f,%.2f);\n'%(l,*xy)
  t+=r'''\draw[edge] (O)--(A)--(D)--(G)--(E)--(C)--cycle (A)--(F)--(C) (F)--(G);
\draw[aux] (O)--(B)--(D) (B)--(E);
'''
  if q in 'CF' and num!=2:
   t+=r'''\draw[aux] (O)--(D) (B)--(A) (C)--(G) (E)--(F);
'''
  if q=='F':t+=r'''\draw[aux] (O)--(F) (A)--(C) (B)--(G) (D)--(E)
 (O)--(E) (C)--(B) (A)--(G) (F)--(D);
'''
  if q=='I':t+=r'''\draw[aux] (O)--(G) (A)--(E) (B)--(F) (D)--(C);
'''
  mids={'C':'OD CG','I':'OG','F':'OD CG OF BG OE AG'}.get(q,'')
  arms={'P':'A B C','I':'A B OG','C':'A B CG' if num==2 else 'C OD','F':'OD OF OE','T':'A B C'}[q]
  for v in arms.split():
   end='('+v+')' if len(v)==1 else '($('+v[0]+')!.5!('+v[1]+')$)'
   t+='\\draw[vec] (O)--'+end+';\n'
  if q=='C' and num==4:t+=r'\draw[vec] (O)--($(A)!.5!(O)+(.0,0)-(.265,.425)$);'+'\n'
  t+=r'\foreach \pt in {O,A,B,D,C,F,E,G} \fill[BodyBlue] (\pt) circle(2.25pt);'+'\n'
  for v in mids.split():t+='\\fill[FieldTeal] ($(%s)!.5!(%s)$) circle(2.6pt);\n'%tuple(v)
  label='Trigonal' if q=='T' else kind
  if num!=5:label+=' ($'+q+'$)'
  t+='\\node[font=\\%s] at (%.3f,%.2f) {(\\textit{%s}) %s};\n\\end{scope}\n'%('footnotesize' if num==4 else 'small',sum(verts['G'][:1])/2,-.91 if num==4 else -.7,'abcd'[i],label)
 Path('figures/figA-%d.tex'%num).write_text(t+'\\end{tikzpicture}\n')
