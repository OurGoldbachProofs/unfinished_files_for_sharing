# R14b · Moving the two-label cutoff past every fixed stretched logarithm

Read [the AA proof](central-joint-parts.md). For each chosen fixed \(D>0\), its estimate (AA) also holds, on either or both axes, for
\[
 Z_*=\exp\!\left(\frac{L\log U}{C U}\right),\qquad
 U=\log L,\quad C=10^8(1+D),\quad L=\log X .
\]
In particular D=4 is enough for the signed deletion at scale \(H\asymp X/L^2\). The constant is deliberately wasteful and no finite-X threshold is implied. The exponent of X still tends to zero. All smaller thresholds are obtainable by grouping exact labels and applying the triangle inequality. The assertions use the same inputs as (AA).

**Rankin replacement for the degree cutoff.** Put \(\beta=.002\) and replace \(\mathcal U_z\) by the odd squarefree \(Z_*\)-smooth integers \(\le X^\beta\) in both u and r. If \(s_{Z_*}(j)\le X^\beta\), every divisor required for the outer inclusion-exclusion in \(j/u\) is included. The large repeated prime exception is \(O(X/Z_*)\). To bound the exceptional large smooth part use
\[
 \rho=\frac{\log U}{2\log Z_*}=\frac{C U}{2L}, \qquad
 \prod_{p\le Z_*}(1-p^{-1+\rho})^{-1}\le L^{1+o(1)} .
\]
Indeed \(\rho\to0\), so all higher-order terms in the logarithm of the product sum to \(O(1)\). The increment in the prime sum above Mertens is
\[
 \sum_{p\le Z_*}\frac{p^\rho-1}{p}
 \le \rho e^{\rho\log Z_*}\sum_{p\le Z_*}\frac{\log p}{p}
 \ll \sqrt U\log U=o(U).
\]
Consequently
\[
 \#\{j\le3X:s_{Z_*}(j)>X^\beta\}
 \le 3X\sum_{\substack{u>X^\beta\\P^+(u)\le Z_*}}\frac1u
 \ll X L^{1-\beta C/2+o(1)} .
\]
This is \(O(XL^{-2D-70000})\) since \(\beta C/2=10^5(1+D)\). The same total-variation Cauchy argument as in (AA) applies.

**Zero mode.** Use the moment \(\rho\) above in the proof of (Z); the large primes of \(t_0\le X^3\) cost \(\exp(O(L\sqrt U/Z_*))\). The tail after \(t>X^{1/8}\) now costs \(L^{-C/16+O(1)}\). To make the overhead explicit, in this tail the correction sum costs at most \(L^2\), the remaining harmonic sum \(O(L)\), the u,r sums at most \(O(L^3)\), and the other label's unsigned harmonic sum \(O(L^4)\), by the Euler products in (Z). Thus this is more than enough for the prescribed D; we do not claim arbitrary log savings at a single fixed C. Elsewhere \(\sqrt j/(at)\ge X^{3/8-\beta}\), so the ordinary Möbius PNT applies with arbitrary log savings.

**Nonzero modes.** The changes are \(k,l\ll X^{1/2+2\beta}\) and at most \(X^{2\beta}\) pairs u,v. For fixed u,k the same uniqueness of r,d gives coefficient derivative cost at most \(\tau(u)L^{O(1)}=X^{o(1)}\) for any fixed order. The previous high-frequency cutoff \(|h|>X^{.02}\) is still harmless as \(M_1M_2\ll X^{1+4\beta}\), with \(4\beta=.008<.02\). The partial summation and BC estimate, **including** the label cost, has exponents at most
\[
 .85(1+4\beta)+.25(.5+2\beta)+2\beta=.9868,\qquad
 .875(1+4\beta)+.125(.5+2\beta)+2\beta=.9490
\]
up to \(o(1)\) and an arbitrarily small fixed epsilon. This completes the transfer, including the hard approximation argument unchanged. For a restriction on labels at any smaller threshold, sum a disjoint family of original cells. Only the intersection with **both labels nontrivial** converts immediately to the prime-subtracted residual.
