# R6 freeze: a forced parity bias, updated pair gates, and the third-integer normalization

**Research status:** no unconditional solution. All statements below are paper derivations for continued review. No formalization, external publication, or priority claim. Positive constants conditional on a still-open test are not lower bounds already obtained for twins.

## 1. A new one-sided route

Take \(X+2<p\le2X+2\) prime with \(P^-(p-2)>X^a\). Let \(T_a\) be the count, \(D_a\) the sum of the signs \((-1)^{\Omega(p-2)}\), and B the actual twin count. Use \(H=S X/(\log X)^2\) in the conventions of [the signed gate](rough-parity-gate.md).

The paper calculation, checked by both the repository and sieve seats, gives
\[
  D_{.250}+2B\ge(.0910831+o(1))H,\quad
  D_{.258}+2B\ge(.1046014+o(1))H,\quad
  D_{.265}+2B\ge(.0952319+o(1))H .
\]
The equality behind these statements is \(D_a+2B=T_a-2C_{3,a}\). At .250 the possible four-prime endpoint is even and cancels exactly. At .258 and .265 there is no such endpoint. Start at the BFI lower sieve \(a_0=1/7\), then subtract the actual least-prime labels up to a with the marked upper transfer. The coefficient changes from \(4/(1-u)\) to \(2/(1-5u/2)\) above \(u=1/4\); failure to switch would overstate the saving. The independent triple-product upper estimate uses the opposite progression sign.

One sufficient test is \(D_{.258}\le .10H\). An especially simple alternative is
\[
 \boxed{D_{.265}\le T_{.265}/8}
 \quad\Longleftrightarrow\quad
 \text{at least }7/16\text{ of this rough population have odd }\Omega(p-2).
\]
If the latter held along unbounded scales, \(B/H\) would have lower margin greater than .001 there: \(7(.745295440534)/16-.325031742021>.001035\). The [rational replay](ratio-check.py) passed independently. Neither sign estimate is proved. Unrestricted averages of \(\lambda(p-2)\) say too little here: the exclusion is by a **fixed positive power**, and the relevant precision is the twin scale. There is no assumed mean zero.

## 2. The same estimate improves the *sufficient* threshold in the original pair problem

Stop the preceding least-prime subtraction earlier, at .175. This is an intervening cutoff of the very same proof, not a claim that \(D_{.175}+2B\) obeys the three-shell formula:
\[
 \liminf T_{.175}/H\ge\tfrac72\log3-4\log(14/11)>2.88049478.
\]
For example lower-bound \(\log3\) and upper-bound \(\log(14/11)\) by the 25-term atanh bounds of the replay. The [independent .175 mass bounds](../../round02/lead/two-shell-independent.json) and the [actual product upper sieve](../../round02/repository/pascadi-upper.md), with least factor at most \((2X)^{1/4}\) in both the fourth and fifth layers, give
\[
 \liminf (B+N(E_2\cup E_3))/H\ge 2.88049478-\tfrac{10}3(.0531863377+.0002715401)>2.70230.
\]
For \(M/M_0<2.155\), both the raw and capped [R5 statistics](../../round05/lead/adaptive-debit.md) thus have **3.38** as a new common sufficient upper target, previously 3.25. Indeed
\[
 2.70230-\sqrt{3.38\cdot2.155}>.0034,\qquad
 2.70230-3.38/2.4-.6(2.155)>.00096.
\]
The latter applies to the capped leave-one-out statistic only, and neither target is attained here.

## 3. What the two true pair bounds currently pay

The R5 pre-refund ceilings were 11.63494 (true ordered raw) and 8.04951 (true leave-one-out clipped at \(2.4S\)), both in \(S^2M_0\) units. Two changes can be used together:

- [Whole-prefix fold](../correlation/whole-prefix-fold.md) **replaces** the R5 three-factor refund. The two-label upper tree can switch suffix majorants because each remains an upper bound on exact survival on the suffix; this does not assume pointwise monotonicity in the sieve level. In the main-term model the whole tree, not a difference of majorants, is conditioned on no primes in the common preliminary range. The constant-factor log-cutoff adjustment leaves the estimates at Motohashi (3.1.5), (3.3.7)–(3.3.9) with the same asymptotic order. I checked the two group-capacity inequalities and the new first-failure test on surviving suffixes. Replaying [check_pair_fold.py](../correlation/check_pair_fold.py) gives 39,442 two-factor cells plus 624,928 still-admissible triples, total pooled saving \(d=.017040237880311631\). The pooled rough cap is now below 3.434833. No second copy of the original refund is allowed.
- [Stacked marks](../repository/stacked.md) pay for nonleast divisor labels of real rough hits, integrating only nonnegative increments of their survival prices. I checked that \(t(u)/2>u\) for \(u<.20\) and \(t(u)/2\le .20\) above it, and that \(-\partial_\alpha b_\alpha(u)=2/[\alpha(t(u)-\alpha)]\) on the active interval. This accounts for the self-price cancellation. A low least-prime row has at most one other label in the two true shells and at most two on the fourth shell, because \(.2+3(.25)<1\); the fifth-shell surcharge is covered separately. Checking the price inequality at \(0,\ell,f\) suffices by piecewise concavity. The [replay](../repository/stacked.py) gives additional savings .08230153056404 raw and .01910131524393 capped, **after** the R5 compulsory allocation. The [sieve seat's distinct comparison](../sieve/r6-cap-loss.md) against \(2.4\) times the actual first moment is informative but overlaps and is not deducted again.

Thus the combined upper ceilings for the two **different** quantities are
\[
 11.63494-(10/3)d-.08230153056404<11.49584,\quad
 8.04951-2.4d-.01910131524393<7.98952.
\]
Both remain far above 3.38. Finer proposed charge schedules are not booked in these figures. These estimates are not prime-pair asymptotics.

## 4. Non-sieve route, next audit

The [third-integer normalization](../literature/third-integer-normalization.md) on \(qh-1\), while the true tested integer is \(qh+2\), passes an independent check at the elementary level. In each selected group the root \(bs=1\) differs from the excluded \(s=0,\ bs=-2\) for group primes above 3. Under a **positive Selberg majorant**, fixed joint factorial moments converge to independent Poisson moments via CRT. The error after summing a fixed number of labels is \(X^{.04+o(1)}\) against interval length at least \(X^{.20}\). With K fixed first, the mean of N separate groups of K bands has normalized mean-square error \(A_K/N+o(1)\). This does not assert a Poisson law under the actual prime population.

The [OpenAI preprint's marked transfer](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/build/sections/08-type-ii.tex#L99-L122) is a separate dependency for R7. It can only erase a weight invariant under **all powers** of its marked primes. Direct primality of \(qh+2\) is not such a weight. The candidate payment of a conditional mean and the cost of restoring the marks require separate review. No such cancellation was used in §§1–3. The red team's combined sign and clipped tests remain auxiliary pending their separate comparison.
