# R8 freeze | What is independent of the desired lower bound?

Status: paper calculations and internal cross-reviews, not a proof of the twin-prime conjecture. All tests retain the shift 2. No use of conjectural RCI to pay a prime count. The original lower-bound objective and scalar notation are in [R7](../../round07/lead/handoff.md). Let \(I=(X,2X],L=\log X,S=2\prod_{p>2}(1-(p-1)^{-2}),M_0=X/L,H=SM_0/L\), \(M(f)=\sum_I f(m), N(f)=\sum_I f(m)1_{\mathbb P}(m+2)\); B is the true twin count.

## 1. A positive weight, supported only on inputs with at least three prime factors

See [positive marker](positive-marker.md) and [rational replay](positive-check.py); independently checked by repository and sieve. This is not RCI or a claim that quasi-random sampling has been proved. Sum a Selberg square over prime divisors \(X^{1/8}<q\le X^{.47}\), once per distinct prime; Q retains **only q that are not least**. Such m cannot be semiprime: otherwise \(m<q^2<X\). For q least, the square is exactly one, even when \(q^2\mid m\). The unrestricted sum W has \(M(W)/M_0=N(W)/H+o(1)=2+4\log(94/3)+o(1)\). The crucial bound is \(qz_q^2\le X^{1/2}e^{-2\sqrt L}\), so the actual prime-shifted calculation is ordinary BV with small-prime Bonferroni; the q, lcm and small components are recovered uniquely from their product. This proves
\[
12.3988<M(Q)/M_0<12.4189,\quad N(Q)/H>11.1867,\qquad
B/H\ge N(Q)/H-11.86487+o(1).
\]
Thus \(N(Q)/H\ge11.865\) on unbounded scales suffices, **not established**. The corresponding normalized rates \(>.9007\) known and \(\ge.958\) sought are not a fraction completed. Adding any shared, known mass brings both rates arbitrarily close to one. The known lower bound itself uses only \(B\ge0\), so it does not already detect a single twin.

A separate [signed strip](../repository/composite-marker.md), checked by lead and sieve, gives \(.5417<B/H+\Delta<1.1976\), where \(\Delta=N(f)/H-M(f)/M_0\), \(f=1_{R_{.01}\setminus R_{.34}}(1-\#\{q\mid m:\ .34<\log_Xq\le.4675\})\) and \(R_b=\{P^-(m)>X^b\}\). Counts are by distinct primes. Only two distinct marks can give negative sign; \(2(.4675)<1\), so then another factor is necessary. A negative term costs the upper sieve in a lower bound. The desired upper estimate \(\Delta\le.54\) has **not** been inferred from the displayed inequality. [The high-end split](../repository/high-marker.md) has overlaps; do not add its component lower bounds.

## 2. Removing sparse Fourier exceptions does not estimate the dense signed overlap

[Two-coordinate window](averaged-window.md) checked by red and sieve. For each center s, distinct kernel arguments are separated by at least \(1/(4X)\); integration yields exactly the fixed shift 2, not an average over shifts. For any prechosen input selector each dyad of length U in the residual window permits a data- and center-dependent deletion of weighted area \(U/L^{12}\). The normalized cost summed over the full dyadic range is \(o(1)\). The rest still needs its sign.

[Multiscale replacement](../literature/multiscale-even-moments.md) uses a **different** bi-Lipschitz coordinate distribution. Lead checked the ordered-sign excursion count: the maximal distance to an adjacent excursion gives a cell isolating the current signed interval when they are well separated; the short case follows from a cell in a single gap. In (6) each spacing touches at most two blocks, hence exponent \(1-2k\gamma=1/2\). For k excursions the long anchor intervals admit successive conditional sieve upper bounds, not an independence assumption. Together with fixed even moments these permit deletion \(U/L^{1+\eta}\) for each fixed \(\eta>0\), taking k fixed before X. This is still a vanishing fraction. The [self-intersection check](../literature/true-self-intersection.md) distinguishes the P test from E. [Single tube](../red/signed-single-tube.md), reviewed by sieve, reconstructs the signal with modified amplitude, not by claiming the complement of the original integral negligible. Its further [positive tube](../red/positive-tube.md) is separately under review.

## 3. Additive arcs, not combinable as a second copy of the main term

For the fixed two rough parity inputs, [common-zero window](../correlation/zero-window.md) has §§2–3 checked by literature, §4 by repository. With the sparse conductor contribution handled separately, it pays the **union**, prioritizing the smallest denominator, of reduced arcs
\[
 r\le X^{\min(a,\beta)},\quad \|\alpha-c/r\|\le X^{5/6-\delta-1}/r^2 .
\]
The input is the classical primitive-family bound [Koukoulopoulos (1.2)](https://arxiv.org/pdf/1405.6592#page=2); equal Mellin spectral parameter on all factors matters. For **prime output only**, [adaptive version](../correlation/adaptive-zero-window.md) §§2–4 checked by literature, §§5–6 by red, reaches \(r\le X^{5/12-\delta}\) with the same half-width and selectors on the first one or two prime factors of E. The [three-prime correction](../correlation/triple-correction.md) is a separate extension, not assumed here. These ranges include earlier portions and do not furnish additional main terms. The union has measure \(O(X^{-1/6-\delta}L)\), so most frequencies by measure still remain. The gap is a fixed-shift signed estimate, not a claim about percentages of frequencies solved.

## 4. Next handoff

R9 lead: derive the moving-cutoff composite-only identity and isolate the first genuinely unpaid correlation. Repository: audit second-label transfer and look for non-duplicating signed bounds. Sieve: check the two-sided positive tube and pursue the residual rough-composite comparison after the first-factor interval. Literature: check the triple correction and distinguish real self-intersections from possible further erasures. Correlation: work on the dense complement beyond the family-density range. Red: test the two-sided tube and four-point identities for genuine signed information. These are paper tasks, not instructions to submit or formalize anything.
