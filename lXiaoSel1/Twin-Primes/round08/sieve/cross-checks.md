# Independent deterministic checks for R7–R8

These checks address the sections requested for review. No formal verification or claim to have independently proved the external short-interval theorem.

## R7 curved transform, §4

On a dyadic product \(MN\asymp X,\ N\le M,\ N\gg X^{1/6}\), write \(N=X^\nu,\ 1/6-o(1)\le\nu\le1/2+o(1)\). In [the curved window](../../round07/lead/curved-window.md) Cauchy first removes the M coefficient. Apply the vector differencing inequality to the N sequence taking values in the M-dimensional Hilbert space: the off-diagonal **inner products** are summed over m before taking their absolute value. For fixed \(n,n+r\), the overlapping product cut is an interval in m. The differenced phase second derivative has constant sign and absolute size \(\asymp|\tau| r/(NM^2)\) by differentiating \(n^2/(mn+C)^2\) in n. With shifts to \(X^{1/6}\) the three normalized squared costs have exponent at most
\[
 -1/6,\qquad -5/12+\nu/2\le-1/6+o(1),\qquad
 (\nu-5/6-1/6)/2\le-1/4+o(1).
\]
The sign of the frequency does not matter. Vaughan's last convolution has both axes above \(X^{1/6}\); the middle terms have divisor axis \(\le X^{1/3}\), so their total cost by ordinary second derivatives is at most \(X^{5/6+o(1)}\). The short-period correction costs \(X^{1/2+o(1)}\) before normalization, since its period is at most \(L^2\). The positive-interval Fourier cut on \(P^-(h)-q\) includes ties and leaves scalar coefficients on the two coordinates. The resulting contribution from an arbitrary frequency set of length \(X^{1/6-\eta}\) is \(O(L X^{-\eta+o(1)})\), not a payment of the dense complement.

## R8 averaged window, §§2–3

For [the fourth moment](../lead/averaged-window.md) the double integral has no stationary point away from exact product equality: \(R(e^h-1)\) recovers \(P-R\), its derivative recovers the linear coefficient, and then the constant term is recovered. Thus \(\Delta\ll |h|+|h'|\), and \(|z|\ge1/2\) on the cutoff gives the uniform normalized gradient bound.

At separation \(t=|i-j|\ge1\) there are at most \(2X\) choices of the ordered pair i,j. The conditions imply
\[
 |(k-i)(k-j)|\le |ij-kl|+|k|\,|i+j-k-l|\le3X^2r.
\]
Consequently k lies within \(6X^2r/t\) of i or j. Summing and then including l costs \(O((X^2+X^3rL)(1+Xr))\); \(t=0\) costs only \(O(X^2(1+Xr))\). The resulting fourth moment is \(O(D^4 L(1/U+U/X^2))\), including the exact collisions. With the outer normalization L, Holder exponents \(4,4,2\) and the weighted deletion measure \(UL^{-12}\) give \(O(L^{-7/2}(1+U/X))\) on one dyad. The high-amplitude deletion has measure \(O(UL^{-13})\) by the per-center second moment. The low-amplitude deletion costs \(O(L^{-5}L^{3/2}L)\) per dyad and \(O(L^{-3/2})\) total. The requirement to freeze the coefficient table before averaging the center is necessary. None of these inequalities supplies the missing signed integral.

## R8 composite marker

In [the repository calculation](../repository/composite-marker.md), each \(1_{p\mid m}\) is a distinct-prime occurrence; \(p^2\) contributes one, not two. Three marked factors are excluded by \(3a=1.02>1\); on the high rough part two marked factors are excluded since \(2b=.935<1\) and a third factor is impossible. The negative part must have two distinct large divisors. On the low part an **upper** bound on marked hits is required to lower-bound the signed discrepancy, so the costs for lower and upper are \(F-1\) and \(1-f\) respectively. The BV modulus pd determines the large p uniquely, as the unmarked prime cutoff is only .01. Model rounding with independent level .5 totals \(O(X^{.9675})\). At sieve parameter 7 the exponent of p is .43; the correction beyond that parameter uses \(g(8)\le 2e^{\gamma_E}/7!\). The integral identities follow from the delay equations after sending the upper limit to infinity with the factorial bound. At argument 4.25 the upper function has the exact one-integral formula; on the lower one only the inequality \(F(t)\ge 2e^{\gamma_E}/t\) is needed. A replay of [marker-check.py](../repository/marker-check.py) gave the two respective error ceilings .067662514 and .067300441, lower numbers .541767486 and 1.062517486, and upper 1.197490441. The conditional tests do not themselves follow from the arithmetic calculation.
