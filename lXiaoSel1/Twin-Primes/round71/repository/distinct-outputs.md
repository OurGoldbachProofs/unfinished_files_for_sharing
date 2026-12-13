# R71r-c · Distinct outputs versus row counts

**Scope.** Keep the exact output interval and notation of [R71r-b](fixed-product.md), with \(h=+2\) or \(-2\) separately. The counting argument in §§1–3 here uses only ordinary Bombieri–Vinogradov and Mertens/PNT, not an estimate for two simultaneous primes. Only the final statement distributing the result among individual q-rows invokes R71r-b.

## 1. Two different leading scales

Write \(J=(\log D)/H\), so \(\mu\le J\le e^{\sqrt\mu}\). For \(X<n\le2X\) with \(n+h\) prime let
\[
 M(n)=\#\{n=qd:q\in\mathcal Q,\ \Omega(d)=2,\ P^-(d)>L^F\}.
\]
Here \(X=YD,\ Y<q\le Ye^H\) and oddness of q is automatic. Let \(\mathbb E_X\) mean uniform expectation on these n; the total population is \((1+O(1/\log X))X/\log X\). Define
\[
 R=e^H,\qquad R_0=e^{H/\mu},\qquad
 \mathcal A=\{p:\ p\ {\rm prime},\quad 2De^{-H}\le p\le D/R_0\},
 \qquad A(n)=1_{\{\exists p\in\mathcal A:p\mid n\}} .
\]
Then
\[
 \begin{split}
 \mathbb P_X(M\ge1)&=\frac{\log J+O(1)}J,\qquad
 \mathbb P_X(M=1)=\frac{\log J+O(1)}J,                                  \tag{1}\\
 \mathbb E_X A&=(1+O(1/\mu))/J,\qquad
 \mathbb E_X\left|M/\mu-A\right|\ll\frac1{J\sqrt\mu}.                  \tag{2}
 \end{split}
\]
In particular the number of **distinct prime outputs** is asymptotic to \(X\log J/(J\log X)\), and almost all of them occur only once. However a proportion only \((1+o(1))/\log J\) of those distinct outputs, the ones selected by A, accounts for \(1-o(1)\) of the **factorizations**. The mean count of factorizations in (2) agrees with R71r-b.

All divisor moments below involve at most four primes, or squares, with product \(\le(2D)^4=X^{o(1)}\). For each specific odd modulus b the congruence on the output is \(n+h\equiv h\bmod b\), a unit. Thus in the **summed** moments we may assign \(\mathbb P_X(b\mid n)\) the model \(1/\varphi(b)\) at total error \(O_C(L^{-C})\) for arbitrary fixed C. Indeed each lcm is represented at most a bounded number of times by the indicated prime words and their overlaps. Use ordinary maximal Bombieri–Vinogradov on primes in the translated interval and normalize by the actual population (the \(1/\varphi(b)\) term uses the trivial-modulus count). Weights polynomial in \(\mu\) are harmless. For distinct prime letters the model multiplies with \(w_p=1/(p-1)\). Endpoints in all harmonic prime estimates may be included or omitted at their individual costs.

## 2. Distinct hits from two large letters

The possible products \(d=rp,\ r\le p\) are squeezed between the inner and outer ranges
\[
 [2De^{-H},D]\quad\text{and}\quad(De^{-H},2D].
\]
Every inner product divisor works for each n in the interval. Write \(\mathcal B_\pm\) for the two ranges of **pairs** with \(R<r<p\) (both prime). For either range
\[
                      \sum_{\mathcal B_\pm}w_r w_p
                  =\frac{\log J+O(1)}J.                              \tag{3}
\]
For \(R<r\le D^{1/4}\) put \(v=\log r/\log D\); Mertens gives p-mass \(1/(J(1-v))+O(J^{-2}+1/\log D)\). Here \(\sum w_r=\log J+O(1)\), \(\sum v w_r=O(1)\). For larger r up to \(\sqrt{2D}\) the r-mass is \(O(1)\) and the p-mass \(O(1/J)\), even dropping \(p>r\). This proves (3).

To estimate collisions in the outer range, the disjoint pairs cost \(O((\log J/J)^2)=O(1/J)\). Write \(B(l)\) for the total weight of primes sharing an outer pair with a given prime l, in either order. The pairs sharing one letter have total model cost at most
\(\sum_l w_l B(l)^2\). For \(l\le\sqrt{2D}\) use \(B(l)\ll1/J\) and total l-mass \(O(\log J)\). For larger l put \(x=\log(2D/l)\ge H\). Partner log sizes are between \(\max(H,x-H-\log 2)\) and x, so Mertens gives \(B(l)\ll H/x\). For \(2^jH\le x<2^{j+1}H\), restricted to \(l>\sqrt{2D}\), the l-mass is \(O(2^jH/\log D)\). Summing \(O(2^{-j}/J)\) gives \(O(1/J)\) in all. The union estimate and the number with two or more pairs now follow by the first two moment inequalities and the BV observation.

A square \(r=p>R\) costs \(O(1/R)\) by the square-modulus bound. Any remaining product with \(r\le R\) forces the larger prime p into \((De^{-2H},2D]\), of mass \(O(1/J)\) even without requiring r. These contributions cannot change either leading term in (1).

## 3. The rare high multiplicities

Let \(B(n)=\sum_{p\in\mathcal A}1_{p\mid n}\), \(T(n)=\sum_{L^F<r\le R_0,\ r\ {\rm prime}}1_{r\mid n}\). The two prime sets are disjoint. All \(B(n)T(n)\) products lie in the inner range, so \(M\ge BT\) pointwise. Mertens gives
\[
 b=\sum_{p\in\mathcal A}w_p=\frac{1+O(1/\mu)}J,\qquad
 t=\sum_{L^F<r\le R_0} w_r=\mu-\log J-\log\mu+O(1/\ell).
\]
Here and throughout sums with \(w_r\) are over primes. In particular \(|t-\mu|\ll\sqrt\mu\). By the BV observation, \(\mathbb E_XB=b+O(L^{-10})\), \(\mathbb E_X(B-A)\le\mathbb E_X\binom B2\ll J^{-2}\), and
\[
       \mathbb E_X B(T-t)^2
        =b\sum_{L^F<r\le R_0}w_r(1-w_r)+O(L^{-10})\ll\mu/J.
\]
Thus \(\mathbb E_X B|T-\mu|\ll\sqrt\mu/J\).

The discarded products with smaller factor \(r>R_0\) have expected total \(O((1+\log J+\log\mu)/J)\): repeat the upper estimate of (3) with lower endpoint \(R_0\), including the negligible square cost. For \(r\le R_0\), a permissible p outside \(\mathcal A\) lies in
\[
                  (De^{-H}/R_0,2De^{-H})\ \cup\ (D/R_0,2D].
\]
Their combined prime mass is \(O(1/(\mu J)+1/\log D)=O(1/(\mu J))\). Multiplying by the r-mass \(O(\mu)\) gives another \(O(1/J)\) after BV. Hence \(\mathbb E_X(M-BT)\ll\sqrt\mu/J\). By
\[
 |M-\mu A|\le M-BT+B|T-\mu|+\mu(B-A)
\]
we obtain (2), including its absolute error.

## 4. Implication for simultaneous ordinary rows

For example let \(\delta=\mu^{-1/4}\) and call an output exceptional if \(A=0\) or \(|M/\mu-1|>\delta\). From (2), its contribution weighted by M is \(O(\mu^{3/4}/J)\) in expectation: on \(A=1\) use \(M/\mu\le1+|M/\mu-A|\) and Markov. Thus the number of exceptional factorizations is \(o(\mu X/(J\log X))\). Every one is counted in exactly one q-row for its particular d. Since
\[
 \frac1H\sum_{q\in\mathcal Q}\frac1q
       \frac{\log D\log X}{\mu D_q}\,\#\{\text{exceptional factorizations in row q}\}
        =o(1)
\]
by \(qD_q=X\) and \(H=\log D/J\), Markov together with [R71r-b (1)](fixed-product.md) shows the following. For almost every q in reciprocal mass, for both signs separately, the same asymptotic number of successful d's holds even requiring \(A(qd)=1\) and \(M(qd)=(1+O(\mu^{-1/4}))\mu\). The simple outputs dominating (1) and the factorizations dominating the typical row are therefore different samples. Neither counts a pair of primes at distance 2: the unshifted integer always has at least the displayed composite divisor.
