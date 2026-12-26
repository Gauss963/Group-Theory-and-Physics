from pathlib import Path
import fitz,cv2,numpy as np
doc=fitz.open('Group Theory and Physics.pdf')
rows=r"""C_1=1|I|Rubidium\\ferrocyanide|253,78,352,248|25,-40
S_2=\bar1|I,-I|Potassium\\persulfate|254,299,366,399|26,-40;-20,41o
C_2=2|I,r_2|Tartaric\\acid|244,481,363,588|24,-43;24,44o
C_h=\mathrm m|I,\tau|Potassium\\tetrathionate|254,659,368,837|-22,-19;22,-19
C_{2h}=2/\mathrm m|I,r_2,-I,\tau_h|Gypsum|269,873,345,1000|-35,-26;35,-26;-35,23b;35,23b
C_{2v}=\mathrm{mm}2|I,r_2,\tau(xz),\tau(yz)|Struvite|236,1080,364,1181|-17,40;17,40;-17,-40;17,-40
D_2=222|I,r_2(x),r_2(y),r_2(z)|Epsomite|615,92,775,201|-17,40;17,40o;-17,-40o;17,-40
D_{2h}=\mathrm{mmm}|I,r_2(x),r_2(y),r_2(z);-I,\tau(xy),\tau(xz),\tau(yz)|Sulfur|628,290,742,407|-17,40b;17,40b;-17,-40b;17,-40b
C_3=3|I,r_3,r_3^2|Sodium periodate|634,494,736,565|0,48;-42,-24;42,-24
S_6=\bar3|I,r_3,r_3^2,-I,s_6,s_6^5|Dioptase|628,638,759,831|0,47;-39,24o;39,24o;-40,-23;40,-23;0,-46o
C_{3v}=3\mathrm m|I,3r_3,3\tau_v|Tourmaline|615,870,778,992|-30,27;-20,37;19,37;29,27;-7,-43;7,-43
D_{3d}=3\mathrm m|I,2r_3,3r_2;-I,2s_6,3\tau_d|Calcite|615,1080,771,1195|-11,42o;11,42o;-33,31;33,31;-43,10;43,10;-42,-12o;42,-12o;-30,-29o;30,-29o;-11,-39;11,-39
D_3=32|I,2r_3,3r_2|Quartz|210,84,407,202|18,40o;32,30;-45,14;-45,-5o;26,-35o;10,-42
C_4=4|I,r_4,r_4^2,r_4^3|Iodosuccinimide|192,287,410,392|-9,43;42,10;9,-43;-42,-10
S_4=\bar4|I,s_4,r_2,s_4^3|Cahnite|207,454,405,601|17,40o;-40,16;39,-17;-15,-41o
C_{4h}=4/\mathrm m|I,c_4,c_4^2,c_4^3;-I,s_4,\tau_h,s_4^3|Wulfenite|211,685,405,783|16,35b;-35,17b;35,-16b;-16,-35b
C_{4v}=4\mathrm{mm}|I,2r_4,r_4^2,2\tau_v,2\tau_d|Diaboleite|227,880,385,976|-12,40;-32,28;27,32;40,14;-41,-12;-27,-33;12,-40;34,-26
D_{2d}=\bar4 2\mathrm m|I,3r_2,2s_4,2\tau|Urea|583,94,777,183|-8,42;17,39o;43,5o;39,-18;7,-43;-18,-38o;-44,-11o;-42,15
D_4=42|I,2r_4,r_4^2,2r'_2,2r''_2|Methylammonium\\iodide|607,238,765,433|-15,35;9,37o;37,13;38,-11o;12,-37;-5,-39o;-38,-15;-40,5o
D_{4h}=4/\mathrm{mmm}|I,2r_4,r_4^2,2r'_2,2r''_2;-I,2s_4,\tau_h,2\tau_v,2\tau_d|Tetramethylammonium\\iodide|606,475,775,596|-10,37b;11,37b;-37,11b;37,11b;-37,-11b;37,-11b;-10,-37b;11,-37b
C_6=6|I,r_6,r_6^2,r_6^3,r_6^4,r_6^5|Leadantimonyl\\tartrate|595,675,770,794|0,24;-20,14;20,14;-20,-14;20,-14;0,-24
C_{3h}=3/\mathrm m|I,r_3,r_3^2,\tau_h,s_3,s_3^2|-||-14,39b;36,-5b;-31,-28b
C_{6h}=6/\mathrm m|I,r_6,r_6^2,r_6^3,r_6^4,r_6^5;-I,s_6,s_3,s_3^5,s_6^5,\tau_h|Apatite|298,111,435,211|hex1
C_{6v}=6\mathrm{mm}|I,2r_6,2r_6^2,r_6^3,3\tau_v,3\tau_d|Zincite|297,292,421,423|hex2
D_{3h}=\bar6 2\mathrm m|I,2r_3,3r_2,\tau_h,2s_3,3\tau_v|Benitotite|252,474,478,618|-28,32b;-38,11b;28,32b;38,11b;-11,-34b;11,-34b
D_6=62|I,2r_6,2r_6^2,r_6^3,3r'_2,3r''_2|Lithium iodate|311,672,407,817|hex3
D_{6h}=6/\mathrm{mmm}|I,2r_6,2r_6^2,r_6^3,3r'_2,3r_2;-I,2s_6,2s_3,\tau_h,3\tau_d,3\tau_v|Beryl|287,854,437,1021|hex4
T=23|I,4r_3,4r_3^2,3r_2|Sodium chlorate|655,62,777,259|cub1
T_h=\mathrm{m}3|I,4r_3,4r_3^2,3r_2;-I,4s_6,4s_6^3,3\tau_h|Pyrite|656,305,763,412|cub2
T_d=\bar4 3\mathrm m|I,8r_3,3r_2,6s_4,6\tau_d|Tetrahedrite|657,499,775,605|cub3
O=43|I,6r_4,3r_4^2,8r_3,6r_2|-||cub4
O_h=\mathrm{m}3\mathrm m|I,8r_3,6r_2,6r_4,3r_4^2;-I,6s_4,8s_6,3\tau_h,3\tau_d|Silver|645,864,788,1009|cub5""".splitlines()
def solid(page,box):
 p=doc[page-1];s=1300/p.rect.height
 pix=p.get_pixmap(matrix=fitz.Matrix(8.333333,8.333333),clip=fitz.Rect(*map(int,box.split(',')))*fitz.Matrix(1/s,1/s),colorspace=fitz.csGRAY)
 im=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width)
 cs,_=cv2.findContours((im<127).astype(np.uint8),cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
 paths=[cv2.approxPolyDP(c,2.25,True).reshape(-1,2) for c in cs if cv2.contourArea(c)>25 and not (page==58 and box.startswith(('252','645')) and cv2.boundingRect(c)[1]>pix.height-24)]
 x,y=np.vstack(paths).min(0);r,b=np.vstack(paths).max(0)
 if min(x,y,pix.width-r,pix.height-b)<6:print(page,box,x,y,pix.width-r,pix.height-b)
 a=min(2.63/(r-x),2.04/(b-y))
 t='\\fill[BodyBlue,even odd rule]\n'
 for c in paths:t+='  '+'--'.join('(%.3f,%.3f)'%(5.7+a*(u-(r+x)/2),a*((b+y)/2-v)) for u,v in c)+'--cycle\n'
 return t.rstrip()+';\n'
def proj(data):
 t=r'\draw[profile] (2,0) circle(1);'+'\n'
 pts=[]
 if data.startswith('hex'):
  j=int(data[-1])
  if j==4:t+=r'\draw[Guide,thin] (1,0)--(3,0) (2,-1)--(2,1);'+'\n'
  for k in range(6):
   for d,sym in zip([[0],[-8,8],[-11,11],[-14,14]][j-1],['b','xx','ox','bb'][j-1]):
    a=np.deg2rad((0 if j==2 else 90)+60*k+d)
    pts.append((40*np.cos(a),40*np.sin(a),sym))
 elif data.startswith('cub'):
  j=int(data[-1])
  for k in range(4):
   for x,y,sym in {1:[(15,16,'x'),(41,10,'x'),(28,40,'x')],2:[(15,16,'b'),(41,10,'b'),(28,40,'b')],
   3:[(10,15,'o'),(12,32,'o'),(26,35,'o'),(39,22,'o'),(33,9,'o'),(20,6,'o')],
   4:[(9,15,'x'),(9,30,'o'),(25,35,'x'),(38,23,'o'),(34,8,'o'),(18,6,'o')],
   5:[(7,19,'b'),(8,34,'b'),(24,38,'b'),(38,24,'b'),(34,8,'b'),(19,7,'b')]}[j]:
    for _ in range(k):x,y=-y,x
    if j==3 and k%2:sym='x'
    if j==4 and k%2:sym='o' if sym=='x' else 'x'
    if j==1 and k%2:sym='o' if sym=='x' else 'x'
    if j==2 and k%2:sym='o'
    pts.append((x,y,sym))
 else:
  for item in data.split(';'):
   sym=item[-1] if item[-1] in 'bo' else 'x'
   x,y=map(float,item.rstrip('bo').split(','))
   pts.append((x,y,sym))
 for x,y,sym in pts:
  pos='(%.3f,%.3f)'%(2+x/58,y/58)
  if sym=='b':t+=r'\draw[FieldTeal,fill=white,semithick] '+pos+' circle(2.84pt);\n'
  if sym=='o':t+=r'\draw[ForceRed,line width=.82pt,fill=white] '+pos+' circle(1.8pt);\n'
  else:t+=r'\fill[BodyBlue] '+pos+' circle(1.52pt);\n'
 return t
def cell(i,page):
 name,ops,cr,box,data=rows[i].split('|')
 letter=chr(97+i%26)+("'" if i>25 else '')
 t=r'''\begin{tikzpicture}[font=\footnotesize,inner sep=1pt,baseline=0pt]
\path[use as bounding box] (-.15,-1.91) rectangle (7.4,1.62);
\node[anchor=west] at (.06,1.34) {$(%s)\quad %s$};
'''%(letter,name)
 t+=proj(data)
 t+=r'\node[anchor=north,align=center,font=\scriptsize] at (2,-1.08) {$['+ops.replace(';',r',$\\$')+']$};\n'
 if box:
  t+=solid(page,box)
  t+=r'\node[anchor=north,align=center,font=\scriptsize] at (5.7,-1.08) {'+cr+'};\n'
 else:t+=r'\node[text width=2.6cm,align=left,font=\scriptsize] at (5.7,0) {No substance is definitely known to crystallize with this symmetry group};'+'\n'
 return t+'\\end{tikzpicture}'
t='% The 32 crystal classes. The panel notation follows the printed plate.\n'
for page,i,k in [(56,0,6),(57,12,5),(58,22,5)]:
 t+='\\begin{figure}[p]\n\\centering\n'
 if i:t+='\\ContinuedFloat\n'
 t+='\\origpage{'+str(page-14)+'}%\n'
 for j in range(k):
  t+=cell(i+j,page)+'\\hfill%\n'+cell(i+j+k,page)+'\\par\n'
  if j!=k-1:t+='\\vspace{1.6mm}\n' if i==0 else '\\vspace{7mm}\n'
 t+=('\\caption{}\\label{fig:1.19}' if not i else '\\caption[]{(cont.)}')+'\n\\end{figure}\n'
Path('figures/fig1-19.tex').write_text(t)
