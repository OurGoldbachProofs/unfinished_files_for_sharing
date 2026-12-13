# R83 · Independent interval route from #852

This gives a direct bound for the common-principal block in [the main calculation](conductors.md) using the actual [#852 sharp primitive large sieve](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/Goldbach/SharpMultiplicativeLargeSieve.lean#L36-L87). The later sharpening by collapsing arcs in that note is **alternative**, not an extra gain. The interval argument works even with complete-numerator half-widths up to \(4/(qN)\) without disjointness; in such a case it estimates a sum of integrals with multiplicity, not an identity for the whole circle. It does not claim the R82 low-conductor proof for arbitrary enlarged arcs.

## 1. What #852 pays

Retain the notation \(L,\ell,N\) of the main note. Take \(M\in[\sqrt X, X]\), \(1\le W\ll M,\ D\ge1\), \(Z=M/(WD^2)\gg1\) (here \(\gg1\) permits a small absolute constant). Coefficients \(a_n\) on \((M,2M]\) may be any fixed ones. Then
\[
 \int_{-W/M}^{W/M}\sum_{d\le D}\frac d{\phi(d)}
 \sum_{\chi(d)}^* \left|\sum_n a_n\chi(n)e(n\beta)\right|^2 d\beta
 \ll (1+1/Z)\sum |a_n|^2.                                          \tag{1}
\]
At each translating interval of length \(Y=M/(8W)\), #852 bounds the primitive energy of its integer points by \(O(Y+1+D^2)\) times their squared norm. Integrate over translations. The transform of the window \(1_{[0,Y]}\) has modulus \(\gg Y\) for \(|\beta|\le W/M\). Plancherel, and the length Y of the translations including each n, give (1). This uses primitive characters **only after separating the conductor**, not the full induced list. The sharp interval input is enough, without an extra prime-density claim.

If all supported n have least prime factor \(>X^{.16}\), the right hand side also admits
\[
                         \ll\frac{\ell}{\log(2+Z)}\sum |a_n|^2.       \tag{2}
\]
For completeness here is the additional argument behind this version; the saving is not part of the cited theorem. For Z bounded use (1). Otherwise take \(z=\min(X^{.1}, Z^{1/4})\) so \(z^2D^2<2Y\) for Z sufficiently large. Put squarefree Selberg coefficients \(\lambda_r\) on \(r\le z,\ \lambda_1=1\), minimizing
\[
 \sum_{r,s}\frac{\lambda_r\lambda_s}{[r,s]}
 =\sum_{k\le z}\phi(k)y_k^2,\qquad y_k=\sum_{k\mid r}\lambda_r/r.
\]
Möbius inversion gives \(\sum\mu(k)y_k=1\); Cauchy with equality shows that the minimum is \(1/\sum_{k\le z}\mu(k)^2/\phi(k)\ll1/\log z\). The sum in the denominator dominates \(\sum_{n\le z}1/n\) by grouping by radical.

Apply duality on one translated interval. Its rough indicator is majorized by \(w(n)(\sum_{r\mid n}\lambda_r)^2\), where \(w(x)=C\,{\rm sinc}^2((x-x_0)/(2Y))\), \(x_0\) the midpoint, \({\rm sinc}(x)=\sin(\pi x)/(\pi x)\), with absolute C large enough. Its integral is \(O(Y)\) and its transform is supported in \([-1/(2Y),1/(2Y)]\). Expand the square for the dual sum
\[
                 \sum_{d\le D}\sqrt{d/\phi(d)}
                         \sum_{\chi(d)}^* b_\chi\chi(n).
\]
On multiples of \(j=[r,s]\) a character vanishes if \((j,d)>1\); otherwise substitute \(n=j m\). By primitive Gauss expansion, each surviving d is supported on the reduced fractions of denominator d, permuted by j. Distinct fractions have circular distance at least \(D^{-2}\), greater than \(j/(2Y)\), so Poisson summation kills all cross frequencies exactly. The remaining diagonal has factor \(\int w/j\). The normalized Gauss coefficients for primitive characters of a fixed d are orthonormal on its reduced numerators, by \(|\tau(\chi)|=\sqrt d\) and character orthogonality (conductor 1 uses the zero frequency). Thus the total dual bound is
\[
 \left(\int w\right)\sum_{d,\chi} |b_\chi|^2
          \sum_{([r,s],d)=1}\frac{\lambda_r\lambda_s}{[r,s]} .
\]
The last quadratic form for each d is the expectation of the same nonnegative sieve square on a uniform complete period **conditioned** to avoid primes dividing d up to z. The conditioning event has probability at least \(\phi(d)/d\), so the cost is at most \(O(\ell/\log z)\) since \(d\ll\sqrt X\). Duality and the translating-window argument give (2); \(\log z\gg\log(2+Z)\) in this range.

## 2. True interval costs on both legs

For \(q\asymp Q\) dyadic, let \(W=4N/Q\). Enlarge the integration range to \(|\beta|\le W/X\). Retain only characters principal at an odd squarefree h with \(h\mid q,\ (h,q/h)=1\). In G the conductor d then divides \(q/h\). By orthogonality over u the energy at q is at most
\[
       \sum_{d\mid q/h}\frac d{\phi(q)}
          \sum_{\chi(d)}^*\left|L\sum_n c(n)\chi(n)e(n\beta)\right|^2.
\]
Here G uses primitive values even at nonunits. Write \(q=ds\). Since \(\phi(q)\ge\phi(d)\phi(s)\), summing the \(1/\phi(s)\) with \(s\asymp Q/d,\ h\mid s\) costs \(O(1/\phi(h))\). This follows from \(\sum_{j\asymp R}1/\phi(j)\ll1\) for any dyad. Apply (1) or (2) with \(M=X,\ D=2Q/h\), ignoring empty cases; then \(Z\ge Nh^2/(16Q)\). The true squared coefficient mass is \(O(XL)\). In particular this comparison holds on f' without viewing f' as a prime indicator.

On U fix its genuine prime \(r\mid q\), put \(v=q/r\), \(h_0=h/(h,r)\). There are at most three admissible r at q, so their energies may be summed at bounded cost. For each, characters lift from v to q; the number of lifts of one unit is \(\phi(q)/\phi(v)\le r\). The factor \(b(r,q)\) of R82b (2) is bounded by 2. As d now divides \(v/h_0\), the energy at q is bounded by
\[
    4r\sum_{d\mid v/h_0}\frac{d}{\phi(v)}
               \sum_{\chi(d)}^*\left|L\sum_{X/r<s\le2X/r,\ s\ {\rm prime}}
                             \chi(s)e(sr\beta)\right|^2.
\]
The Gauss expansion here is legitimate since \(s>v\). Substitute \(\beta'=r\beta\); the factor r cancels exactly. Repeat the preceding argument at \(M=X/r,\ D=2Q/(rh_0)\), where \(Z\ge Nr h_0^2/(16Q)\). The squared mass is \(O(XL/r)\). Finally
\[
 \sum_{X^{.161}<r\le N,\ r\ {\rm prime}}\frac1{r\phi(h_0)}
                       \ll 1/\phi(h);
\]
for \(r\nmid h\) this uses Mertens, and at most three r divide \(h\le N\). No assumption that every shifted integer is a unit has been made.

Summing these bounds over Q gives, separately on each leg,
\[
 \mathcal E_h\ll X L^2/\phi(h)\quad\text{from (1)},\qquad
 \mathcal E_h\ll X L\ell^2/\phi(h)\quad\text{from (2)}.
\]
For the second use \(\sum_{Q\le N,\ {\rm dyadic}}1/\log(2+N/Q)\ll\ell\). By (2), (4) of [the main note](conductors.md), the common omission \(m\ge T\) therefore costs \(O(XL^2/T)\) from #852 and the signed local projection alone, and \(O(XL\ell^2/T)\) with the extra sparse argument. For example \(T=L^2\ell\) already forces \(o(X)\) by the former, \(T=L\ell^3\) by the latter. Neither estimate uses #879 on prime weights. On the original disjoint arcs, direct projection improves the energy to \(O(XL/\phi(h))\), which is the bound actually used in the main result.
