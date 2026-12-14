# R92s.2 · Short homogeneous windows of mixed quadratic sums

**Paper proof.** As in [progressions.md](progressions.md), put \(m=p-1\), \(p\) an odd prime, \(\Gamma=\mathbb Z/m\), \(\xi\) a primitive root, \(c\ne0\), and
\[
 S(k,l;c)=\sum_{u\bmod m} e_m(ku^2+lu)e_p(c\xi^u),
 \qquad M(k)=\sum_{l\bmod m}|S(k,l;c)|^6.
\]
Translation of u shows that \(M(k)\) is independent of c. Let \(1\le R\), \(g=(2\alpha,m)\), and \(gR\le\sqrt p\); take any nonempty \(E\subset\{1,\ldots,R\}\) of size K. Then
\[
 \boxed{\quad\frac1K\sum_{t\in E}M(\alpha t)
 \ \ll\ p^{9/2}\left[p^{-1/2}+
   \left(\frac{R}{K^2}+\frac{g R^2}{K\sqrt p}\right)^{1/4}\right].\quad}      \tag{1}
\]
For example, take \(p^\epsilon\le R,\ gR\le p^{1/2-\epsilon}\) for a fixed \(0<\epsilon<1/4\). Even with \(K\ge R p^{-\epsilon/4}\), the bracket is \(O(p^{-\epsilon/8})\). With \(K=R\) the exponent is \(-\epsilon/4\); thus except for \(O(Rp^{-\epsilon/8})\) indices t, **all** \(l,c\) give \(|S(\alpha t,l;c)|\le p^{3/4-\epsilon/48}\). No average over primes or primitive roots is taken.

This complements the thick-line theorem for \(R\ge m^{1/2+\epsilon}\). Here we use the actual logarithmic curve, not an arbitrary Sidon set. We cannot shift these short windows by an arbitrary additive starting value in curvature. We do not claim an individual saving on any prescribed invertible curvature, a priority claim, or an estimate for twin primes.

## 1. A linear-complexity four-term estimate

Write \(G(\rho)=p^{-1/2}\sum_{x\ne0}\rho(x)e_p(x)\) for a multiplicative character, including the principal one. Let a,b,c,d be positive integers with \(a+b=c+d=s<p\) and \(\{a,b\}\ne\{c,d\}\) as multisets. For every nonzero \(\lambda\in\mathbb F_p\),
\[
 \left|\mathbb E_\rho \overline{\rho(\lambda)}
 G(\rho^a)G(\rho^b)\overline{G(\rho^c)G(\rho^d)}\right|
                      \ll s/\sqrt p.                                  \tag{2}
\]
Here c,d are exponents, not the parameters in S. The height matters: the general complexity estimate in the proof of [Rojas-León, Theorem 4, p.14](https://arxiv.org/pdf/2207.12439v3#page=14) would give degree-four rather than linear dependence in this application. We give the direct reducibility and genus checks.

Orthogonality and division of all four variables by the fourth turn the expression (before absolute values) into
\[
     p^{-2}\left[p N-r m^2\right],\quad
 N=\#\{u,v,z\ne0:u^a v^b=\lambda z^c,\ u+v=z+1\},                       \tag{3}
\]
where \(h=(a,b,c,d)\) and \(r=\#\{w\ne0:w^h=\lambda\}\). Indeed the sum over the fourth variable is p times the zero test minus 1. The monomial equation alone has \(rm^2\) triples by cyclicity. At \(z=-1\) at most s triples occur. Otherwise put \(x=u/(z+1),y=z/(z+1)\); both avoid 0 and 1. These substitutions are reversible. With \(a',b',c',d'\) the exponents divided by h and \(n=s/h\), the count is the disjoint union, over these r values w, of
\[
    f(x)=x^{a'}(1-x)^{b'}=w\,y^{c'}(1-y)^{d'}=j(y),\qquad
                             x,y\notin\{0,1\}.                        \tag{4}
\]

We prove that (4) is geometrically irreducible. Work over the algebraic closure, write \(K_0=\overline{\mathbb F}_p(t)\), and let \(L_x,L_y\) be the function fields of the maps \(t=f(x), t=j(y)\); let \(E_x,E_y\) be their Galois closures. Maps have degree \(n<p\), so are separable and the closures are tame (permutation subgroups of \(S_n\)). If the maps fail to give a field on tensoring over \(K_0\), both \(L_x\cap E_y\) and \(L_y\cap E_x\) are nontrivial extensions of \(K_0\), since trivial intersection with the other Galois closure would imply linear disjointness. The two maps have a unique pole, totally ramified. Any proper intermediate field for \(L_x/K_0\) gives a nontrivial polynomial decomposition \(f=F\circ B\): the intermediate curve is rational by Lüroth, and choosing its unique place above infinity as pole makes both functions polynomials. If F has two distinct roots then B is totally ramified above each, because f has exactly two distinct roots. This contradicts \(\deg B'<\deg B\) since \(2(\deg B-1)>\deg B-1\) and B is separable. Thus F is a translated power times a scalar. The intermediate field is \(K_0(t^{1/e})\), with \(e>1\) dividing both \(a',b'\). This cannot lie in \(E_y\): its ramification e at 0 would divide \({\rm lcm}(c',d')\), the order of tame inertia acting on all sheets of j. Each prime dividing e divides \(n=c'+d'\) and therefore cannot divide even one of \(c',d'\) without dividing all four exponents.

The same argument applies with the roles swapped. The two intersections would therefore have to be all of \(L_x,L_y\), giving \(E_x=E_y\). Put \(i=(a',b'),j_0=(c',d')\). Equality of inertia orders gives \(a'b'/i=c'd'/j_0\). As \(i\mid n\), it is coprime to \(c'd'\) by the preceding argument; the equality then forces \(i=1\), and similarly \(j_0=1\). Equal products and equal sums now contradict unequal multisets. This proves irreducibility of the generic fibre product, and hence of (4) (there are no vertical components).

For clarity, apply [tame Riemann–Hurwitz](https://stacks.math.columbia.edu/tag/0C1B) to the normalized degree \(n^2\) cover of the t-line; compare also [Ding–Zieve, relative Riemann–Hurwitz](https://arxiv.org/abs/2103.07921). At infinity the two n-cycles give n orbits on the product, total defect \(n^2-n\). At 0 the defect is at most \(n^2\), and there are at most \(2n\) points above it, by the sum of the four pairwise cycle gcds. Each polynomial has only one further simple ramification point: \(a'/n\) or \(c'/n\) by direct differentiation. Their total extra defect is at most \(2n\) (a simultaneous pair of transpositions moves at most \(4n\) sheets). Thus \(2g_{\rm curve}-2\le n\). Outside 0 and infinity the only possible singularity is the pair of simultaneous simple ramification points; it has two branches since \(p\ne2\), or directly by the product of two transpositions. Consequently [the Hasse–Weil bound, Serre's lectures p.4](https://www.math.rug.nl/~top/Serrelectures.pdf#page=4) counts each w in (4) by \(p+O(n\sqrt p)\) with an absolute constant, including the correction for the excluded points. Since \(r\le h\), (3) proves (2). Dropping the \(-rm^2\) in (3) would not do this.

## 2. Four moments with an arbitrary modulation depending on the normal

Fix a generating character \(\chi(\xi)=e_m(1)\), and write \(H=g\Gamma\), \(N_H=m/g\). For \(t\in E\), \(x,y\in H\), put
\[
 U_t(x,y)=G(\chi^{tx})G(\chi^{ty})\overline{G(\chi^{t(x+y)})}.
\]
For unequal multisets \(a,b;c,d\in E\) with \(a+b=c+d\), let \(F(x)=G(\chi^{ax})G(\chi^{bx})\overline{G(\chi^{cx})G(\chi^{dx})}\). By (2) and the g Fourier characters selecting H, every normalized Fourier coefficient of F on H is \(O(gR/\sqrt p)\) (for bounded p use a larger constant). Parseval and \(|F|\le1\) give
\[
 \left|\mathbb E_{x,y\in H}U_aU_b\overline{U_cU_d}\right|
     =\left|\mathbb E_{x,y\in H}F(x)F(y)\overline{F(x+y)}\right|
      \le\|\widehat F\|_\infty\|\widehat F\|_2^2\ll gR/\sqrt p.          \tag{5}
\]
For \(D_{x,y}(\beta)=K^{-1}\sum_{t\in E}U_t(x,y)e^{2\pi i t\beta}\), the squared polynomial has at most \(2R\) frequencies. Hence \(\sup_\beta |D|^4\le 2R\int_0^1 |D|^4\) by Cauchy. There are at most \(2K^2\) diagonal terms and \(K^3\) off-diagonal terms upon integration. Thus
\[
 \mathbb E_{x,y\in H}\sup_\beta|D_{x,y}(\beta)|
       \ll (R/K^2+gR^2/(K\sqrt p))^{1/4}.                             \tag{6}
\]
There was no union bound over \(m\) possible modulations.

## 3. Returning to curvature

For the Sidon set \(\mathcal P=\{(\log_\xi v,\log_\xi(1-v)):v\ne0,1\}\) of [progressions (8)](progressions.md), write \(J_t(x,y)=p^{-1/2}\sum_{P\in\mathcal P} e_m(t(x,y)\cdot P)\). By the Jacobi identity, \(J_t=U_t\) if \(t(x+y)\ne0\); this also holds if just one of \(tx,ty\) is zero. Indeed grouping the two Gauss factors by the sum of their variables contributes zero for sum 0 and the complete product character Gauss sum times the Jacobi sum otherwise. If \(t(x+y)=0\) and \(tx\ne0\), the Jacobi sum before normalization has magnitude 1 by the substitution \(v/(1-v)\); when both inputs are trivial use \(|J_t|\le\sqrt p\). Consequently
\[
 \mathbb E_{x,y\in H}|J_t-U_t|
 \ll t/N_H+\sqrt p(t/N_H)^2\ll p^{-1/2}.                               \tag{7}
\]
Now average (8) there over \(k=\alpha t\), dropping its nonpositive correction. The constant term costs \(O(p^4)\). For every ordered pair of distinct points \(P_0,P_1\), the normal \((x,y)=2\alpha(P_0-P_1)^\perp\) contributes the sum \(K^{-1}\sqrt p\sum_{t\in E}J_t(x,y)e_m(-t(x,y)\cdot P_0)\). Each normal in \(H^2\) occurs at most \(g^2\) times by distinct differences. Bound each **averaged** term by the supremum in (6) and the averaged errors in (7); the factor \(g^2\) disappears against \(|H|^2=m^2/g^2\). The outside factor mp gives exactly (1). The exception count is Markov's inequality. This is independent of the ring incidence estimate behind the long-window result.
