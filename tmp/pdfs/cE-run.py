from base import *
for n in [374,375]:edit(n,('n,j','n_j'))
line(169,lambda t:t.replace(' w(g^{-1}b)',r' \overline{w(g^{-1}b)}').replace(' w(b)',r' \overline{w(b)}'))
edit(382,(r'W_{j,i}^1 \cap H_{j,i} = H_{j,i}^k',r'W_{j,i}^k \cap H_{j,i} = H_{j,i}^k'))
line(230,lambda t:re.sub(r'\\tilde\{[uv]\}',lambda m:r'\overline{'+m[0]+'}',t))
line(252,lambda t:t.replace('R_r','R_f'))
line(262,r'\[\parbox{.81\linewidth}{$r_{ij}^1 * r_{kl}^2 = 0$ \emph{if $r^1$ and $r^2$ are inequivalent irreducible finite-dimensional representations,}}\tag{E.11}\]')
line(264,r'\[r_{ij}*r_{kl}=(1/n)\,\delta_{jk}r_{il}\quad\textit{if $r$ is an irreducible representation of degree $n$.}\tag{E.12}\]')
line(270,r'\[P_i=\chi^i(e)R_{\bar\chi^i}\]')
line(278,lambda t:t.replace(r'n_k^\dagger',r'n_k^{1/2}').replace(r'\sum n_k \left',r'\sum_k n_k \left'))
for n in (283,285):line(n,lambda t:t.replace(r'R_{f^*}^k',r'R_f^{k*}'))
line(287,r'\[R_{f^*}=R_{\bar{\tilde f}},\quad\text{where }\bar{\tilde f}(g)=\overline{f(g^{-1})}\tag{E.17}\]')
line(289,r'\[\|f\|^2=\sum n_k \tr R_{\bar{\tilde f}*f}^k.\tag{E.18}\]')
line(293,r'\[\bar{\tilde f}*f*\chi^k=0.\]')
line(295,r'\[(\bar{\tilde f}*f*\chi^k)(e)=\tr R^k_{\hat f*f},\]')
edit(387,('of the form $r_a v','of the form $r_{a_j} v'),('r_a v, r_a v','r_{a_i} v, r_{a_j} v'))
edit(388,('h^* v','h * v'))
edit(392,(r'v(\phi)',r'\nu(\phi)'))
edit(393,('v(f)',r'\nu(f)'),(r'v = \mu',r'\nu = \mu'),(r'E = G \times V',r'E = G \times_H V'))
edit(394,('V$-\n','V$-%\n'))
for n in pages:
 pages[n]=re.sub(r'(?<![a-zA-Z\\])d([abgtx])(?![a-zA-Z])',lambda m:r'\,\dd '+m[1],pages[n])
 pages[n]=re.sub(r'(?<![a-zA-Z\\])i(?=\\(?:lambda|theta)|[kn]\\theta)',lambda m:r'\ii ',pages[n])
for i in list(pages):
 if i>395:del pages[i]
from post import finish
finish(pages)
save()
