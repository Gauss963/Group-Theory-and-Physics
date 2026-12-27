from tiles import *
def part(name,parts,edges=[],size=6):
 t=r'''\begin{tikzpicture}[x=%smm,y=-%smm,font=\small,inner sep=1pt,arr/.style={-{Stealth[length=2mm]},ForceRed,semithick}]
'''%(size,size)
 for x,y,rows,marks in parts:
  if type(rows)==str:rows=[['X']*int(r) for r in rows]
  if type(marks)==str:marks=[int(i) for i in marks]
  t+='\\begin{scope}[shift={(%s,%s)}]\n'%(x,y)
  for i,row1 in enumerate(rows):
   for j,v in enumerate(row1):
    if v==' ': continue
    color='BodyBlue' if i<len(marks) and j<marks[i] else 'black'
    body=str(v) if v=='X' else '$'+str(v)+'$'
    t+=r'\node[%s] at (%s,%s) {%s};'%(color,j,i,body)+'\n'
  if marks:
   path=['(%g,-.47)'%(marks[0]-.5)]
   for k,j in enumerate(marks):
    path.append('(%g,%g)'%(j-.5,k+.5))
    if k+1<len(marks):path.append('(%g,%g)'%(marks[k+1]-.5,k+.5))
   if len(marks)<len(rows) or marks[0]==4 and name=='enclosed':path.append('(-.5,%g)'%(len(marks)-.5))
   t+=r'\draw[FieldTeal,thick] '+'--'.join(path)+';\n'
  t+='\\end{scope}\n'
 for x,y,X,Y,txt in edges:
  t+=r'\draw[arr] (%s,%s)--node[%s] {$%s$} (%s,%s);'%(x,y,'above' if Y==y else 'left',txt,X,Y)+'\n'
 Path('figures/'+name+'.tex').write_text(t+'\\end{tikzpicture}\n')
 return display(r'\input{figures/'+name+'}')
def seq(name,ns,goods,number=True):
 s=r'''\begin{tikzpicture}[x=7.3mm,y=-5.5mm,font=\small,inner sep=1pt]
'''
 assert len(ns)==len(goods)
 for i,(n,g) in enumerate(zip(ns,goods)):
  if number:s+=r'\node[Guide] at (%s,-1) {%s};'%(i,i+1)+'\n'
  s+=r'\node at (%s,0) {%s};\node[%s] at (%s,1) {%s};'%(i,n,'ForceRed' if g=='b' else 'FieldTeal',i,g)+'\n'
 Path('figures/'+name+'.tex').write_text(s+'\\end{tikzpicture}\n')
 return display(r'\input{figures/'+name+'}')
def diagram(name,data,sc=5.7):
 t=r'\begin{tikzpicture}[x=%smm,y=-%smm,inner sep=.5pt,font=\small]'%(sc,sc)+'\n'
 for x,y,fig in data:
  rows=fig.strip('/!').split('/')
  for i,row in enumerate(rows):
   for j,v in enumerate(row):
    if v in ' .':continue
    col={'X':'BodyBlue','1':'FieldTeal','2':'AngleInk','+':'black'}.get(v,'black')
    body=v if v=='X' else '$'+v+'$'
    t+=r'\node[%s] at (%s,%s) {%s};'%(col,x+j,y+i,body)+'\n'
  if fig.startswith('!'):
   x1=x-.5;x2=x+max(map(len,rows))-.5;y1=y-.5;y2=y+len(rows)-.5
   t+=r'\draw[ForceRed,semithick] (%s,%s)--(%s,%s) (%s,%s)--(%s,%s);'%(x1,y1,x2,y2,x1,y2,x2,y1)+'\n'
 Path('figures/'+name+'.tex').write_text(t+'\\end{tikzpicture}\n')
 return display(r'\input{figures/'+name+'}')
def rim(name,rows,path,k=None):
 d=diagram(name,[(0,0,'/'.join('X'*int(i) for i in rows))])
 p=Path('figures/'+name+'.tex')
 data=r'\draw[ForceRed,line width=.95pt] '+path+';\n'
 if k:data+=r'\node[right] at (10,'+str(len(rows)-1)+') {$r='+str(k)+'.$};\n'
 p.write_text(p.read_text().replace(r'\end{tikzpicture}',data+r'\end{tikzpicture}'))
 return d
