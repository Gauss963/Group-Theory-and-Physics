from pathlib import Path
import fitz,re,csv
from PIL import Image,ImageDraw
d=fitz.open("main.pdf")
entries=[]
for r in csv.DictReader(open("proof/figures.tsv"),delimiter='\t'):
 if r['label'].startswith('Fig.'):
  for i in range({'Fig. 1.19':3,'Fig. 1.7':2}.get(r['label'],1)):
   p=d[int(r["pdf"])-1+i]
   name=r['label']
   boxes=p.search_for(name)
   if not boxes:
    boxes=p.search_for(r["label"][5:])
   if not boxes:print('no box',name);continue
   pos=max(boxes,key=lambda a:a.y0)
   ds=[a['rect'] for a in p.get_drawings() if a['rect'].y1<pos.y1 and a['rect'].width<450]
   bottom=pos.y1
   start=pos.y0
   for a in sorted(ds,key=lambda a:-a.y1):
    if a.y1<start-34:break
    start=min(start,a.y0)
   if pos.y1-start <40:start=pos.y1-160
   clip=fitz.Rect(55,max(start-23,60),540,bottom+4)
   im=p.get_pixmap(matrix=fitz.Matrix(1.5,1.5),clip=clip).pil_image()
   entries.append((name,im))
for k in range(0,len(entries),20):
 out=Image.new('RGB',(4*405,5*228),'#ddd')
 for j,(name,im) in enumerate(entries[k:k+20]):
  im.thumbnail((401,225))
  u=j%4*405;v=j//4*228
  out.paste(im,(u+(405-im.width)//2,v));ImageDraw.Draw(out).text((u+4,v+2),name,fill='#d13c10')
 out.save('tmp/pdfs/gallery%d.jpg'%k,quality=91)
