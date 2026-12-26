from pathlib import Path
def young(name,rows,hook='',braces=False):
 labels=rows.split('/')
 t=r'''\begin{tikzpicture}[x=5.7mm,y=-5.7mm,baseline={([yshift=-.55ex]current bounding box.center)},inner sep=0pt,font=\small]
'''
 for i,row in enumerate(labels):
  for j,a in enumerate(row):
   if a==' ':continue
   body={'-':'','*':r'\cdots','!':r'\cdot'}.get(a,a)
   t+=r'\draw[BodyBlue,semithick%s] (%d,%d) ++(-.47,-.47) rectangle ++(.94,.94);'%(',fill=ForceRed!10' if str(i)+str(j) in hook.split() else '',j,i)+'\n'
   if body:t+=r'\node at (%d,%d) {$%s$};'%(j,i,body)+'\n'
 if hook:
  t+=r'\draw[ForceRed,line width=1.08pt,line cap=round,line join=round] '+'--'.join('('+a[1]+','+a[0]+')' for a in hook.split())+';\n'
 if braces:
  for x,y in [(-.64,-.64),(2.64,2.64)]:
   a,b=(-.47,3.47) if x<0 else (3.47,-.47)
   t+=r'\draw[decorate,decoration={brace,amplitude=4pt}] (%.2f,%.2f)--(%.2f,%.2f);'%(x,a,y,b)+'\n'
 Path('figures/'+name+'.tex').write_text(t+'\\end{tikzpicture}\n')
 return r'\input{figures/'+name+'}'
def yy(n,seq,rows,*a,**kw):
 return young('young-'+str(n)+'-'+str(seq),rows,*a,**kw)
