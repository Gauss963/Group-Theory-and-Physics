from pathlib import Path
from collections import Counter
from young import yy
import re
count=Counter()
def tile(n,rows,kind='',scale=1,hook='',prefix='young'):
 count[n]+=1
 name='%s-%s-%s'%(prefix,n-14,count[n])
 s=yy(n-14,count[n],rows,hook)
 path=Path('figures/'+name+'.tex')
 t=path.read_text()
 if kind:
  if kind=='add':
   t=re.sub(r'\$([12])\$',lambda m:r'\color{'+('FieldTeal' if m[1]=='1' else 'ForceRed')+r'}$\mathbf{'+m[1]+'}$',t)
  else:t=re.sub(r'\$([a-z0-9])\$',lambda m:r'$\mathbf{'+kind+'}_'+m[1]+'$',t)
 if scale!=1:
  t=t.replace('[x=5.7','[scale='+str(scale)+',transform shape,x=5.7')
 path.write_text(t)
 return s
def sub(n,s,k=''):return '{'+tile(n,s,k,.53)+'}'
def row(n,s,k='',sc=1,sep=r'\quad '):return sep.join(tile(n,v,k,sc) for v in s.split())
def display(t):return '\\['+t+'\\]'
