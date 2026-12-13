# R14 · Handoff: both adverse Rosser directions beyond length 16 cost <.060684

Paper derivation for independent review. No Lean or external write. Use exactly [R13 Rosser sign §§1–6](../../round13/sieve/rosser-sign.md), including all its input dependencies for connecting to prime pairs. The inverse bound here needs only its combinatorics and recursion, an elementary Selberg square, Mertens, and [directed integer replay](rosser_inverse.py). It does **not** bound the residual sign on the short witnesses.

## Improved true bound

For \(K=16\) the sum of the two adverse correlations with witness length \(k>K\) is \(<.060684\) in limsup. For \(K=10\) it is \(<.491\). Thus replacing B throughout R13 (2) by \(B_{\le16}\) and .686 by **.625** suffices on an unbounded sequence, since we may discard all favorable witness products involving longer tuples. This shortens the prior sufficient test at length 40 and .622. All other costs and non-additivity in the R13 note remain.

For each failed prefix d of length k, put \(P=p_k,\ u=\log_X P,\ \zeta=.2344,\ Z=X^\zeta\). The progression of odd multiples of d has length \(X/(2d)\); we sieve out one class for the shift \(\pm2\) through Z except at divisors of d and another for the cofactor below P (strictly). This is an upper bound since \(Z<X^{1/4}\). The classes are distinct when both present. The weighted Selberg square of support Z as in R13 §6 costs \(X/(2dG)+O_V(X^{.4688+o(1)})\), with
\(G=\sum_{r\le Z}\mu^2(r)\prod_{p\mid r}\nu(p)/(p-\nu(p))\),
where \(\nu\) counts forbidden odd classes. Rounding sums to a power saving since \(d<X^{.531}\).

For odd \(p<P\), write \(2/(p-2)=1/(p-1)+p/((p-1)(p-2))\). Expand with b the product choosing the second term. The inner sum over a coprime to \(2bd\) of \(\mu^2(a)/\varphi(a)\) through \(Z/b\) is at least
\(\varphi(2bd)/(2bd)\log(Z/b)\): grouping the harmonic series by radical gives the unrestricted inequality and the removed Euler product costs at most \(2bd/\varphi(2bd)\). For b>Z the right side is negative, hence one may extend over all b made of these primes. Therefore
\[
G\ge\frac{\varphi(d)}{2d}\prod_{2<p<P}\frac{p-1}{p-2}
\left(\log Z-\sum_{2<p<P}\frac{\log p}{p-1}\right)
=(1+o(1))\frac{e^\gamma u(\zeta-u)L^2}{2S}
\]
uniformly in d (all its primes exceed \(X^\alpha\), with fixed \(\alpha>0\)). The cost per d is consequently at most
\((1+o(1))He^{-\gamma}/[u(\zeta-u)d]\).

Write \(R=h(s)-\sum_{2\mid k,2\le k\le K} R_k(s)\) from R13 (4)–(5), \(s=.531/.25=2.124\). This upper-bounds the harmonic integral of the remaining failure strings with factor \(\beta/u\) in R13 §5. For \(u>u_0=.01\) this integral is at most
\[
W=\min\left(R,\frac{\beta}{u_0}
\frac{\log(25)^{K+2}}{(K+2)!}\frac1{1-\log(25)^2/((K+3)(K+4))}\right)
\]
by dropping all tests but ordering. Elsewhere use \(u\le u_0\), and always \(u\le .531/(K+2)\). The resulting two-orientation bound is
\[
\frac{2\cdot .562}{\beta}\left(\frac{R-W}{\zeta-u_0}
+\frac{W}{\zeta-.531/(K+2)}\right).
\]

## Exact numerical check

Run py -3 -B rosser_inverse.py, SHA256 5348A774E6D2B5984C821179E11102CC4708B29B552FA49FCE686AE9732D869B. All logical comparisons use integers or fractions; floats are diagnostic. R₂ decreases by its formula and T preserves nonnegative monotonicity by its nonnegative decreasing kernel in s and shrinking domain. Support ends at k+2 by induction. Use grid \(i/8000\); in each cell of the integral for \(TR_k\), use the right endpoint for \(R_k\), the left for \(\log(r+1)\), and upper log for \(\log(s-1)\), clipping the resulting lower bound at 0. All limits align exactly with this grid. Suffix sums implement these rectangle inequalities. For \(\log x\) on [1,2] sum the first 24 terms of \(2\operatorname{atanh}((x-1)/(x+1))\), downward at scale \(10^{16}\): each power error is <2 units by contraction ≤1/9, the 24 terms lose less than 120 units and the positive tail below 1 unit. Doubling reduction through 64 costs <1024 units. The lower bound \(\gamma>H_{1000}-\log(1000)-1/2000\) follows by trapezoids for \(1/t\). The run gave \(R<.003028246,\ W<.000005525\) at K=16, yielding .06068341166 after rounding upwards.

## Status and continuation

Other completed work: [A/B paper review](../../community/batch01/review-red.md), [cycle cap](../../round13/red/cycle-cap.md), [Hua–Pan smooth saturation](../../round13/red/cycle-hua-pan.md), and [00 composite-tag interface](../../round13/red/00-composite-tags.md). No assertion about resolving twins. Transfer of community review and twin work to lead as directed. Possible next method only: use upper/lower polynomials U,L for a nonnegative subtail T of B and an upper rough polynomial Uβ; pointwise \(T(A-P_{\rm prime})\le U(A-P_{\rm prime})+(U-L)(U_\beta-A)\) on opposite axes because \(P_{\rm prime}-A\le U_\beta-A\). The remaining tail-tail product and modulus budgets are **not paid**. The .55 continuous model does not settle the .686 sign gate; longer admissible prime tags can distinguish it.
