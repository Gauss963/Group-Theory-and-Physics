from pathlib import Path
for name,values in zip(['vertex-f','vertex-af','vertex-constant','vertex-alternating','vertex-f1','vertex-f2'],['-.-+','.-+-','++++','-+-+','++--','+--+']):
 t=r'''\begin{tikzpicture}[baseline=-.55ex,x=7mm,y=7mm,inner sep=1pt]
\draw[Guide!40,thin] (-.5,.5) rectangle (.5,-.5);
'''
 for (x,y),num,v in zip([(-.5,.5),(.5,.5),(.5,-.5),(-.5,-.5)],'4321',values):
  k={'-':'ForceRed','+':'BodyBlue','.':'Guide'}[v]
  t+=r'\node[fill=white,text=%s] at (%s,%s) {$\boldsymbol{%s}$};'%(k,x,y,v if v!='.' else r'\cdot')+'\n'
  if name in ('vertex-f','vertex-af'):t+=r'\node[font=\scriptsize] at (%s,%s) {%s};'%(x,y*2.3,num)+'\n'
 Path('figures/'+name+'.tex').write_text(t+'\\end{tikzpicture}\n')
