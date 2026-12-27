from base import *
for a,b in [(132,134),(139,141),(167,173),(206,208)]:
 block(a,b,'')
tabraw(180,196,47,'lcccc',r'\small\setlength{\tabcolsep}{5pt}',placement='!tbp')
edit(332,('Number of lattices in system & Bravais lattices & Number of arithmetical crystal classes in system',r'\shortstack{Number of lattices\\in system} & \shortstack{Bravais\\lattices} & \shortstack{Number of arithmetical\\crystal classes\\in system}'))
for n in pages:
 pages[n]=pages[n].replace('[htbp]','[!tbp]').replace("'seven crystal systems'","‘seven crystal systems’")
edit(324,(r'\quad (*)_j',r'\tag*{$(*)_j$}'))
edit(323,('group of translations which',r'group of \emph{translations} which'))
edit(332,('the same as for\n','the same as for%\n'))
edit(332,('the same as for%','the same as for'))
for i in list(pages):
 if i>333:del pages[i]
save()
