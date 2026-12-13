# R21 · The true multiple-mark mass and reversing the cost of the correction

**Paper supplement.** With the notation of [R20 core](../../round20/lead/core.md), use either sign of the shift. Let \(a=.154,\ b=.260\), T be the indicator of \(P^->X^a\), k the number of distinct factors of exponent in \((a,b]\), and \(E=T(k-2)_+/2\). Write \(e=\lim(L/X)\sum_{X<m\le 2X}E(m)\). We prove
\[
 .03517188172<e<.035174825,\qquad
 \limsup[P+F_2+U+F_3,E]<.11410901.                                      \tag{1}
\]
The first estimate concerns single ordinary mass; the second is a sieve upper, **not** an independence estimate. They hold with a fixed nonnegative smooth weight of integral one as well.

## 1. Exact Buchstab recurrence

Write \(f_{k,l}(z)\) for the density at sum z of k marked exponents in \((a,b]\) and l unmarked ones in \((b,1]\), integrated with reciprocal-exponent measure, divided by \(k!l!\). The two base densities are \(1_{(a,b]}(z)/z\) and \(1_{(b,1]}(z)/z\); negative indices denote zero. For \(k+l\ge 2,\ 0<z\le1\),
\[
 zf_{k,l}(z)=\int_a^b f_{k-1,l}(z-v)\,dv+\int_b^1 f_{k,l-1}(z-v)\,dv .
\]
This follows by multiplying the density by the sum of its coordinates, canceling one reciprocal factor in turn. The coefficients k and l are already canceled by the factorials. At sum 1 the PNT on one factor and Mertens on the others give
\[
 e=\sum_{k\ge3,\ 4\le k+l\le6}\tfrac{k-2}2 f_{k,l}(1).
\]
Indeed three marks cannot exhaust the integer, seven factors are too many, and repeated factors cost \(O(X^{1-a})\). The same simplex argument as [R15](../../round15/lead/three-mark-cap.md) applies with no upper sieve or additional weight. Endpoint slices have zero simplex mass.

Run [e_mass.py](e_mass.py) with Python 3 and NumPy, assertions enabled. On cells \((i/N,(i+1)/N)\) store upper and lower integers in units \(1/Q\), \(N=500000,\ Q=10^{10}\). For integration over \((A/N,B/N]\), a cell at i only needs the previous cells with indices \([i-B,i+1-A)\) for the upper sum; those in \([i+1-B,i-A)\) suffice for the lower sum. Clip negative indices at zero, use respectively i and i+1 for the denominator after canceling mesh widths, and at z=1 use exactly \([N-B,N-A)\). The code suppresses empty supports; all discontinuity points in the base densities are mesh endpoints. The checked \(90Q\) bound per value ensures that subsequent cumulative sums, two contributions and rounding never reach \(200NQ<2^{63}\). The six nonempty output cells are \((4,0),(3,1),(5,0),(4,1),(3,2),(6,0)\); the total rational enclosure gives (1).

## 2. The reverse shift and the genuine upper cost

Transpose the bracket, with negligible endpoint translation. In [R17 product-refund](../../round17/repository/product-refund.md) the true product input has weight \(2E\), and the opposite tested integer was prime. **Both** of its alternatives still bound \(P+F_2+U+F_3\): in the static upper strategy take the tested prime cutoff \(X^{.210}\), giving the same \(2/c\) since \(1<c/.210<3\) for \(.6\le c\le .625\). In the dynamic strategy all the tested prime exponents are already at most .210. The upper polynomial including all replacements is one on any tested integer with least prime exponent above .265, and nonnegative otherwise. Equivalently the numerator is bounded by the .210 rough population. The only true distribution input is the fixed product box from E. Replacing residue 2 by −2 or vice versa leaves all of the estimates unchanged.

In particular the \(R(u+v)>.6\) terms still use p of exponent v in slot 3, the genuine SW subproduct of exponent u on the input side, and residual capacities \(u,d-u-v\); the inequalities \(d+u+v\le1,\ 5d-3(u+v)\le2\) are unchanged. No marking of an output factor is needed on the prime support or on the support of \(F_2+U\). Therefore the lower bound on the **saving** in that note and its script applies after halving:
\[
 \limsup[P+F_2+U+F_3,E]\le \tfrac{10}3 e-\frac{62808299464803}{2\cdot10^{16}}
 <.11410901.
\]
The whole charge holds in either orientation and for their average, covering all four disjoint .265-rough cases together. One must not additionally subtract the dynamic-only physical composite saving from that estimate.

## 3. Application to the inner gate

Let W be the [CI](../../round20/sieve/CI-folded.md) signed polynomial with the [fourth](../../round20/correlation/fourth.md) replacement; its mean is at most \(G=3.09276\) in the iterated limits. On T it equals \(1-k/2\), and off T it is nonnegative. Thus \(W+E\ge P+C\) where \(C=1_{P^->X^b}-P\). Applying the single transfer of CI to the genuine \(F_2\) input and dropping \([F_2,C]\ge0\) gives
\[
 \limsup[F_2,P]\le G c+.11410901<2.523303,\qquad
 \limsup Y_{\rm core}<2.671425 .
\]
Here \(c=\log(147/53)-\log(14/11)\), \(Y_{\rm core}\) is exactly the single-orientation statistic of R20, and we used \(c<.778978617,\ c_3<.097509523\) in the expanded expression \(s((G-1)c+.11410901)+t(1+c_3)\). Neither the balanced block nor any old absolute cap was subtracted from a bound on the whole. This does not give an adequate upper bound for the signed conjectural gate.
