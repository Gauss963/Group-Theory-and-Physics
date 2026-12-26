from pathlib import Path
import re
root=Path('tmp/pdfs')
parts=list('12345ABCDEFG')+['reading','index']
starts=dict(zip(parts,[15,62,108,186,260,323,334,341,368,373,396,421,438,442]))
ends=dict(zip(parts,[n-1 for n in list(starts.values())[1:]]+[443]))
def texfile(c):
 c=str(c)
 return ('chapter'+c if c.isdigit() else 'appendix'+c if len(c)==1 else c)+'.tex'
def toc():
 for line in (root/'toc').read_text().splitlines()[2:]:
  n,name=line.split(' ',1);n=int(n)
  if n>=438:yield n,None,name;continue
  key,title=name.removeprefix('Appendix ').split(' ',1)
  key=key.replace('.l','.1')
  for a,b in [('SL(2, C)',r'$SL(2,\mathbb C)$'),('0(3)','$O(3)$'),('SU(2)','$SU(2)$'),('SO(3)','$SO(3)$'),('Shufs',"Schur's"),('Schufs',"Schur's"),('Wignefs',"Wigner's"),('Poincare','Poincaré'),('Peter-Weyl','Peter--Weyl'),('Clebsch-Gordan','Clebsch--Gordan'),('su⑵','$su(2)$'),('SU(ri)','$SU(n)$'),('Gl(V)','$Gl(V)$'),('Sl(V)','$Sl(V)$'),('r-fold','$r$-fold'),('HomSr (TrV, TrV)',r'$\Hom_{S_r}(T_r V,T_r V)$'),('TrV','$T_r V$'),('on UA',r'on $U_\lambda$'),('repre¬sentations','representations'),('Sl(d9 C)',r'$Sl(d,\mathbb C)$'),('Littlewood-Richardson','Littlewood--Richardson'),('Murnaghan-Nakayama','Murnaghan--Nakayama'),('the Sn','the $S_n$'),('19 th','19th')]:
   title=title.replace(a,b)
  if key=='5.5':title+=r' $W_\lambda$'
  yield n,key,title
sections={k:(p,t) for p,k,t in toc() if k}
