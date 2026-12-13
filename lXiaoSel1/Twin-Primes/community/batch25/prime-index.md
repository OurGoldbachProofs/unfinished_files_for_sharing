# A prime-indexed family: the shift-2 covariance survives absolute deviations

**Internal paper theorem.** Use C(q), D(X), B(q), \(I=(X,2X],L=\log X,\mathfrak S,\tau_2\) in [switch](switch.md). No hypothesis on twins. The proof uses only a long-interval U² input already checked at [batch21 §1](../batch21/quantitative-shifts.md), the prime number theorem, Siegel–Walfisz and elementary estimates. A later explicit normalization uses a classical upper-bound sieve for twins.

## 1. Statement and the shift average

Let \(z=\log L,\ W=\prod_{\ell\le z}\ell\), and choose any fixed \(0<\eta<A\). Take
\[
 L^\eta\le K\le L^A,\quad Q=X/K,\quad R=Q/W,\quad q=Wr,\quad r\text{ prime in }(R,2R].
\]
Then
\[
 \mathbb E_r \left|C(q)/X-D(X)/X+\mathfrak S\right|
      \ll_{\eta,A}\frac1{\log z}.                                     \tag{1}
\]
Here \(\mathbb E_r\) is the uniform prime average, including the absolute value. All constants may be ineffective. Unlike the preceding signed identity, this retains a prime factor condition on the long modulus. In particular it is valid with any outer sign test on r. The increasing primorial, not just forcing q even, is useful.

Write \(F(n)=1_{n\in I,\ n\ {\rm prime}}\log n,\ D_h=\sum_n F(n)F(n+h)\). For every fixed M,
\[
 \sum_{0<|h|\le 2X}
 |D_h-(X-|h|)_+\mathfrak S(h)|\ll_M X^2 L^{-M},                         \tag{2}
\]
where \(\mathfrak S(h)=\mathfrak S\prod_{\ell|h,\ell>2}(\ell-1)/(\ell-2)\) for even h and zero otherwise. For clarity, apply [Teräväinen v2, Thm 1.1, pp.1–2](https://arxiv.org/pdf/2610.03707v2#page=2) with the long interval of length X and the ineffective removal of a possible real character as in batch21. With \(w=L^J\) for sufficiently large fixed J, put \(F_0=1_I W_w\), \(W_w(n)=\prod_{\ell\le w}\ell 1_{\ell\nmid n}/(\ell-1)\). Then
\(\|\widehat F-\widehat F_0\|_\infty\ll_M X L^{-M-3}\) on the circle. Indeed the normalized U² estimate controls a single exponential sum by extending by zero to a cyclic group of length >4X and comparable to X. For arbitrary frequency one may instead take the integer interval U² norm after multiplying by the exponential, which leaves every cube product unchanged, and bound its zero coefficient. Prime powers cost \(O(\sqrt X L^2)\). By Parseval the norm of the difference of autocorrelation tables in counting L² is at most this sup bound times \(\|F\|_2+\|F_0\|_2\ll\sqrt X L\), enough after Cauchy.

For the \(F_0\) table use the product of marginals on the actual overlap, via the elementary sieve truncation [batch23 §3](../batch23/matching-model.md) with at most two roots per prime. Equivalently take a single Bonferroni truncation at consecutive orders near \(C_M\log L\): the omitted factorial width is \(O(L^{-M-5})\) since \(\sum_{\ell\le w}2/\ell=O(\log\log L)\), and all moduli and total CRT rounding cost are \(X^{o(1)}\). For nonzero h the tail of local factors differs from 1 by \(O(L/w)\) (the primes dividing h are exceptional); the main product is \(O(L)\). Increase J as needed. This proves (2); it does not estimate the one term \(D_2\).

For each \(0<|t|\le K+2\), the map \(r\mapsto 2+tWr\) is injective. Shifts outside the overlap contribute zero. Since \(W=L^{1+o(1)}\) and \(\#r\asymp X/(KW L)\), (2) allows replacement of the entire off-diagonal in C by its local prediction, with \(O_M(X L^{-M})\) mean absolute error, after raising the initial accuracy. Replace \((X-|2+tq|)_+\) by \((X-|tq|)_+\): even the trivial singular-series bound costs only \(O(KL)\) per row.

## 2. Averaging the local series on a progression, at constant accuracy

Write \(Y=X/q\in[K/2,K)\) and \(c(d)=\mu^2(d)\prod_{\ell|d}1/(\ell-2)\) for d odd. Then
\[
 \mathbb E_r\left|\sum_{t\ne0}(1-|t|/Y)_+\mathfrak S(2+tq)
                       -YB(q)+\mathfrak S\right|\ll_{\eta,A}1/\log z.   \tag{3}
\]
For d=1 the triangle sum omitting t=0 is \(Y-1+O(1/Y)\). Every divisor \(d>1\) in the Euler expansion is coprime to q (2 is excluded), and \(t\equiv -2/q\bmod d\) never contains zero. Its triangle sum is \(Y/d+O(d/Y)\) by the piecewise linear trapezoidal rule (only three corner cells can contribute an error), also for \(Y<d\). The sum of all model terms is exactly \(YB(q)\), since
\[
 \mathfrak S\sum_{(d,q)=1,\ d\ {\rm odd}}c(d)/d
 =\mathfrak S\prod_{\ell\nmid q,\ \ell>2}(1+1/(\ell(\ell-2)))=B(q)
\]
for even q.

For \(1<d\le K\) with \((d,W)=1\), \(dc(d)\ll_A1\) because there are at most \(A\log L/\log z\) factors exceeding z and every factor in the product for dc(d) is \(1+O(1/z)\). Such d number \(O_{\eta,A}(K/\log z)\), by sieving even just primes to \(\min(1/2,\eta/4)z\): their product is \(<K^{1/2}\) for large X and their coprime fraction is \(O(1/\log z)\). Hence the summed error up to K is allowed. More generally for fixed \(J>2A+10\) the same bounds hold through \(L^{2J}\), with the counting bound in every dyadic range above K and constants depending on J. Thus
\[
 K\sum_{K<d\le L^{2J},\ (d,W)=1}c(d)/\phi(d)\ll 1/\log z.
\]
Beyond \(L^{2J}\) the model tail \(K\sum c(d)/d\) is negligible by convergence of \(\sum c(d)/\sqrt d\).

For \(K<d\le L^{2J}\) and a fixed t with \(0<|t|<K\), the congruence for r has at most one reduced class modulo d (and none if \((Wt,d)>1\)), costing \(O(1/\phi(d))\) by Siegel–Walfisz, uniformly. This pays the corresponding actual tail by the preceding bound, disregarding the triangular cutoff. Finally let \(n=|2+tq|\). Its entire divisor weight \(\sum_{d|n,\ d\ {\rm odd}}c(d)\ll L\) for \(n\ll X\), by Mertens. If d has a factor \(>L^J\), the contribution of all such divisors is \(\ll L^2/L^J\), by summing over this factor first. Otherwise if \(d>L^{2J}\), multiplication up to the first crossing of \(L^J\) exhibits \(d_0|d\) in \((L^J,L^{2J}]\). Pay \(O(L)c(d_0)\) for its possible extensions, and use the same class bound, giving \(O_J(L^{1-J})\) on average per t. Summing over t proves (3).

## 3. Centering and the angular scale

The cross-term counts \(T_\pm(q)\) of switch §2 satisfy \(T_\pm(q)=X\tau_2(q)+O_M(X L^{-M})\) **individually** here. Apply Siegel–Walfisz at W; the extra excluded class modulo r costs at most \(O((X/r+1)L)\), and the shift of the model is \(O(X/r)\). Thus all centering terms equal \(-X^2B(q)/q+O_M(XL^{-M})\). Since the contribution \(t=0\) to the raw product is exactly D(X), (2) and (3) prove (1).

Restrict now to \(K\le L^{1-\eta}\). For \(\pm\) put
\[
 V_{\pm}(q)=\sum_{a:(a(a\pm2),q)=1}E_q(a)^2,\quad
 \rho(q)= C(q)/\sqrt{V_+(q)V_-(q)}.
\]
Both V have ratio to \(\tau_2(W)XL\) tending to 1 in mean absolute error and bounded below by \(1-o(1)\) in this ratio uniformly in q. In fact the uncentered equal-prime diagonal gives the main term by the preceding estimate; centering costs \(O(KX)\). The remaining nonnegative contribution is bounded by \(\sum_{0<|t|\le K+2} D_{tq}\). Its average is \(O_A(KX\log z)\) by (2) and
\(\mathfrak S(tq)\ll_A\log z\), since t contributes \(O_A(\log L/\log z)\) primes above z, r contributes at most one, and primes at most z give \(O(\log z)\). This proves the assertion since
\(\tau_2(W)=B(W)\phi(W)/W\sim\mathfrak S e^{-\gamma}/\log z\).

It follows from (1) and the ordinary two-prime upper sieve \(D(X)\ll X\) that
\[
 \mathbb E_r \left|
  \frac{e^{-\gamma}L}{\log z}\rho(q)-
  \left(\frac{D(X)}{\mathfrak S X}-1\right)\right|=o(1).                \tag{4}
\]
Indeed the inverse normalized denominator is bounded, converges to 1 in mean, and the approximating constant in (1) divided by X is bounded. The elementary prime-pair upper sieve needed here can for instance use [batch22 uniform-row §3](../batch22/uniform-row.md)'s Selberg argument with forms n and n+2 and unit steps: dimension two, cutoff \(X^{1/20}\), determinant 2, main bound \(O(X/L^2)\) and negligible rounding. The restriction 3|q makes the pairs of units a,a+2 disjoint, but the two variances are separate. Equation (4) is a limit for a normalized inner product about the model means, not the sample covariance with separately estimated means.

**Hence small unscaled correlations are not evidence for twins.** The inner products already tend to zero on average, with or without twin pairs. A sign or a sufficiently tight bound at scale \(\log_3 X/\log X\) is needed here, where \(\log_3 X=\log\log\log X\).
