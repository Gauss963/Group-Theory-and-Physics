from base import *
for j,name in [(18,'universal'),(25,'second'),(33,'identity')]:
 block(j-1,j,lambda t:t+'\n'+r'\[\input{figures/tensor-'+name+r'}\]')
edit(335,('so $l_b:',"so $l_{b'}:"),("l_b'","l_{b'}"),('Thus $l_b$',"Thus $l_{b'}$"))
for j in (52,53,55,57,58,61,69,70):
 line(j,lambda t:re.sub(r'(?<![a-zA-Z])v(?!, w|[a-zA-Z])',lambda m:r'\nu',t))
edit(336,(r'\xrightarrow{l}',r'\xrightarrow{i}'))
edit(337,(r'\\ w &= w_1',r'\\ && w &= w_1'))
edit(339,('T_v^*','T_v^u'),(r'\rangle_v',r'\rangle v'))
for i in list(pages):
 if i>340:del pages[i]
save()
