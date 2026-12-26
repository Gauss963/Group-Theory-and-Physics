from pathlib import Path
import re
for p in Path('figures').glob('*.tex'):
 if re.match(r'fig[1-5A-G]-',p.stem): continue
 s=p.read_text()
 if 'hypertarget' in s: continue
 i=s.rfind(r'\end{tikzpicture}')
 if i<0:print('need target',p);continue
 p.write_text(s[:i]+r'\node[inner sep=0pt,overlay] at (current bounding box.north) {\hypertarget{graph.'+p.stem+'}{}};\n'+s[i:])
