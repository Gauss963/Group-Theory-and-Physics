from base import *
edit(369,('(1 - i)',r'(1 - \ii)'),('$i/6$',r'$\ii/6$'))
pages[371]=re.sub(r'(?<![\\a-zA-Z])i(?![a-zA-Z])',lambda m:r'\ii',pages[371])
for n in pages:pages[n]=pages[n].replace(r'\mathcal{H}',r'\mathscr{H}')
for i in list(pages):
 if i>372:del pages[i]
from post import finish
finish(pages)
save()
