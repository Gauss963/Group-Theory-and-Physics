from pathlib import Path
for k in range(6,11):
 s=r'''\begin{tikzpicture}[x=7.8mm,y=7.8mm,font=\small,
 box/.style={draw=BodyBlue,line width=.7pt,fill=BodyBlue!3,minimum width=6mm,minimum height=4.3mm,inner sep=0pt},
 spin/.style={-{Stealth[length=1.35mm,width=1.82mm]},line width=.75pt}]
'''
 def box(x,y,o):
  global s
  s+=rf'\node[box] at ({x},{y}) {{}};'+'\n'
  for r in o:
   a=round(x+(-.16 if r=='u' else .16)*(len(o)==2),2)
   v=.39 if r=='u' else -.39
   c='FieldTeal' if r=='u' else 'ForceRed'
   s+=rf'\draw[spin,{c}] ({a},{y}) ++(0,{-v/2})--++(0,{v});'+'\n'
 if k==10:
  for xx,yy,spin in [(0,4,['ud','u','']),(9,4,['u','u','u']),(4.5,0,['u','d','u'])]:
   box(xx,yy,'ud');box(xx,yy+.96,'ud')
   for j,o in enumerate(spin):box(xx+j+1,yy+1.92,o)
 else:
  s+=r'\draw[->,Guide,thick,>=Stealth] (-2.15,3.45)--(-2.15,5) node[black,rotate=90,anchor=west] {Energy};'+'\n'
  for x,levels in enumerate([[(1,0),(2,2.28),(3,4.56),(4,6.84),(5,9.12)],[(2,3),(3,5.28),(4,7.56),(5,9.84)],[(3,6.84),(4,9.12)],[(4,10.56)]]):
   orb='spdf'[x]
   for n,y in levels:
    s+=rf'\node[left] at ({x*x-.38},{y}) {{$ {n}{orb}$}};'+'\n'
    for j in range(2*x+1):
     o={7:{'3p2':'u'},8:{'4d0':'u','4p1':'u','4p2':'d'},9:{'1s0':'ud','2s0':'u'}}.get(k,{}).get(f'{n}{orb}{j}','')
     box(x*x+j,y,o)
  if k==9:s+=r'\node at (11,1.35) {$\mathrm{Li}\quad(1s)^2\,(2s)$};'+'\n'
 Path(f'figures/fig4-{k}.tex').write_text(s+'\\end{tikzpicture}\n')
