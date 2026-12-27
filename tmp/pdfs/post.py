from config import *
def finish(pages):
 for i,s in pages.items():
  s=re.sub(r'\\(?:q?quad|hfill)\s*\((?:\\text\{)?([D-G]\.\d+[ab]?)\}?\)(?=\s*\\\])',r'\\tag{\1}',s)
  s=re.sub(r'(?<!\w)\x27([A-Za-z ,-]+)\x27(?!\w)',r'‘\1’',s)
  pages[i]=s
