import fitz,csv
import numpy as np
from pathlib import Path
import re
d=fitz.open("main.pdf")
for r in csv.DictReader(open('proof/chapters.tsv'),delimiter='\t'):
 a=int(r['first_pdf'])-1
 b=fitz.open('tmp/pdfs/independent/build/part-'+r['chapter']+'.pdf')
 assert len(b)==int(r['standalone_pages'])
 bad=[]
 for j,p in enumerate(b):
  kw=dict(clip=fitz.Rect(0,65,595,781))
  x=np.frombuffer(p.get_pixmap(**kw).samples,np.uint8)
  y=np.frombuffer(d[a+j].get_pixmap(**kw).samples,np.uint8)
  if np.any(x!=y):bad.append((a+j+1,round(100*(x!=y).mean(),3)))
 print(r['chapter'],len(b),'mismatch',len(bad),bad[:7],flush=True)
from PIL import Image
for label,total in [('old',443),('new',411)]:
 for j in range(1,total+1):Image.open('proof/'+label+f'/{j:03}.png').verify()
print('All PNGs valid')
