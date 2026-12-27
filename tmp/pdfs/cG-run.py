from base import *
line(22,r'\[(f_2\circ f_1)^*=f_1^*\circ f_2^*\quad\text{and}\quad(f_2\circ f_1)_*=f_{2*}\circ f_{1*}.\tag{G.2}\]')
line(23,lambda t:t.replace(r"\rho_{U'}",r'\rho_U'))
edit(422,('dy/dx',r'\dd\underset{\sim}{y}/\dd\underset{\sim}{x}'),('$y$ denotes',r'$\underset{\sim}{y}$ denotes'),('and $x$ the coordinates',r'and $\underset{\sim}{x}$ the coordinates'))
edit(427,('C_o','C_0'))
edit(428,('l_*',r'\iota_*'),('(fi)',r'(f\iota)'),('$f_i$',r'$f\iota$'))
edit(429,('Z_*','Z*'))
edit(431,(r'\pi_{X \times X} *',r'\pi_{X \times X*}'),(r'\tilde{\pi}_G v:',r'\tilde{\pi}_G\iota:'))
edit(432,(r'\tilde{\pi}_G :',r'\tilde{\pi}_G\iota:'),('f_g^{-1}(x)','f_{g^{-1}}(x)'))
edit(433,('G^*','G*'),('Leschetz','Lefschetz'))
line(217,r'\[\chi(g)=\sum_{\substack{ax=x\\x=gH}}\frac{\sigma(g^{-1}ag)}{|\det(\text{id}-\operatorname{Ad}(g^{-1}a^{-1}g)_{TG_e/TH_e})|}\tag{G.21}\]')
edit(434,(r'\hat{\pi}_{G*}',r'\tilde{\pi}_{G*}'))
edit(436,(r'sa \dd \eta',r's\operatorname{ad}\eta'),(r'ad\eta',r'\operatorname{ad}\eta'))
edit(437,('Ad D',r'\operatorname{Ad}D'),(r'\lambda_m',r'\lambda_n'))
for n in pages:
 t=pages[n].replace(r'\text{Ad}',r'\operatorname{Ad}').replace(r'\text{Ad }',r'\operatorname{Ad}').replace('SL(n',r'\mathrm{SL}(n').replace('SO(n',r'\mathrm{SO}(n')
 t=t.replace(r'd\Delta',r'\dd\Delta').replace('udg',r'u\,\dd g').replace('kdx',r'k\,\dd x')
 t=re.sub(r'(?<![a-zA-Z\\])d([axyzghf])(?![a-zA-Z])',lambda m:r'\dd '+m[1],t)
 t=t.replace(r')\dd ',r')\,\dd ').replace(r']\dd ',r']\,\dd ')
 pages[n]=t
for i in list(pages):
 if i>437:del pages[i]
from post import finish
finish(pages)
save()
