from pathlib import Path
import re,fitz,numpy as np,cv2
q=Path('tmp/pdfs')
cov=next(Path('cover').glob('*.tex')).read_text()
Path('cover.tex').write_text(r'''% Adapted from the supplied A4 design in cover/.
\begingroup
\thispagestyle{empty}
''' + cov[cov.index('% TeX Gyre'):].replace(r'\begin{document}',r'\noindent%').replace(r'\end{document}',r'\par\endgroup'))
doc=fitz.open('Group Theory and Physics.pdf')
def emblem(page,box,name,w):
 p=doc[page-1]
 rect=fitz.Rect(*box)*fitz.Matrix(p.rect.width/1000,p.rect.height/1000)
 pix=p.get_pixmap(matrix=fitz.Matrix(3800/p.rect.width,3800/p.rect.width),colorspace=fitz.csGRAY,clip=rect)
 im=np.frombuffer(pix.samples,dtype=np.uint8).reshape(pix.height,pix.width)
 cs,_=cv2.findContours((im<127).astype(np.uint8),cv2.RETR_TREE,cv2.CHAIN_APPROX_SIMPLE)
 paths=[cv2.approxPolyDP(c,.85,True).reshape(-1,2) for c in cs if cv2.contourArea(c)>6]
 x,y=np.vstack(paths).min(0);r,b=np.vstack(paths).max(0);a=w/(r-x)
 print(name,len(cs),x,y,r,b,im.shape)
 txt=r'''%% Original contours, source PDF page %d
\begin{tikzpicture}[x=%.6fmm,y=-%.6fmm]
\fill[even odd rule]
'''%(page,a,a)
 for c in paths:txt+='  '+'--'.join('(%d,%d)'%(u-x,v-y) for u,v in c)+'--cycle\n'
 Path('figures/'+name+'.tex').write_text(txt.rstrip()+';\n\\end{tikzpicture}\n')
emblem(3,[330,889,399,945],'press-shield',11)
emblem(13,[797,936,976,970],'preface-signature',22)
txt=r'''\frontchapter{Preface}
'''
for i in range(9,14):
 s=(q/f'layer/{i:03}.txt').read_text().split('\n',1)[1]
 if i==13:s=s.rsplit('\n',1)[0]
 for v in ('The definition of an abstract','The theory of group representations','It is more difficult','The explicit recognition','It should not','As soon as this','Outrage, disgust','When I was a student','In 1962','Let me now','Chapter 2 presents','Chapter 3 discusses','Chapter 4 makes','Chapter 5 is','There are seven','Appendix B','Appendix C','Appendix D','Appendix E','Appendix F','Appendix G','A word about'):
  s=s.replace('\n'+v,'\n\n'+v)
 for v,t in [('Hélder','Hölder'),('Wey]','Weyl'),('— including','-- including'),('etc.—led','etc. -- led'),('Traité des substitutions',r'\emph{Traité des substitutions}'),("La Science et I’'Hypothese",r'\emph{La Science et l’Hypothese}'),('Gruppentheorie\nund Quantenmechanik',r'\emph{Gruppentheorie und Quantenmechanik}'),('60-2','60--2'),('Q~',r'$\Omega^-$'),('SI(2,C)',r'$Sl(2,\mathbb C)$'),('0(3)','$O(3)$'),('SU(2)','$SU(2)$'),('SO(3)','$SO(3)$'),('SU(3)','$SU(3)$'),('slain-this','slain -- this'),('—','--'),('Peter-Weyl','Peter--Weyl'),('1860-1920','1860--1920'),('Geometric Asymptotics',r'\emph{Geometric Asymptotics}'),('taken...','taken....'),("Slater's","Slater’s"),('It was at this point','\\begin{quotation}\\small\nIt was at this point'),('popular.\n\nOutrage','popular.\n\\end{quotation}\n\\noindent Outrage'),('auto-\nbiography','autobiography'),('rep-\nresentation','representation'),('repre-\nsentation','representation'),('crys-\ntallography','crystallography')]:s=s.replace(v,t)
 txt+='% Source PDF '+str(i)+'\n\\origpage{'+['ix','x','xi','xii','xiii'][i-9]+'}%\n'+s+'\n'
txt+=r'''
\begin{flushright}
\input{figures/preface-signature}
\end{flushright}
'''
Path('preface.tex').write_text(txt)
