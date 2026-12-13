# R36 · Quantitative bounds on the individual prime rows of the two-band test

**Paper deduction.** We keep the actual first two-band statistic of [R35](../../round35/correlation/single-tags.md), including the opposite composite condition and the true integer shift by \(h=\pm2\). There are new absolute row estimates as well as conditions still open. No prime-pair lower bound is claimed. V is fixed, smooth, nonnegative, compactly supported inside (1,2), of integral one; the notation \(H,P,PP,Y,C,[\,],m\) is that of [R34](../../round34/lead/short.md).

## 1. Statement: use the same selected prime on the two sides of a discrepancy

Set \(b=1/12,\ a=.18,\ r=.285\). For each prime \(p\) with \(v=\log_X p\) in \((a,.5]\), write \(s=a\) if \(v\le r\), and \(s=r\) otherwise. Put
\[
 A_p(n)=1_{p\mid n}Y_s(n),\quad M_p=\frac{\log X}{X}\sum_n V(n/X) A_p(n),
\qquad R_p=[A_p,P],\quad Z_p=[A_p,C_b].
\]
Thus the prime p is a divisor of the **composite input n**, not the output prime. The normalizations of \(M_p\) and \(Z_p\) are different. Define
\[
 K(v)=\frac2{\min(.6,1-v,(1+v)/2)},\qquad
 t(v)=\min((1-v)/2,1-5v/2).
\]
The following sums of positive parts tend to zero:
\[
 \begin{split}
 &\sum_p (R_p-K(v)M_p)_+
 +\sum_p(6.7367169M_p-Z_p-R_p)_+
 +\sum_p(Z_p+R_p-6.738316M_p)_+=o(1),\\
 &\sum_{a<v<.256}\left(\frac{2\log(t(v)/a-1)}{p\,t(v)}-R_p\right)_+=o(1).       \tag{1}
 \end{split}
\]
The estimates are not pointwise uniform over all p. For example, outside primes of total reciprocal weight \(o(1)\), simultaneously
\[
 Z_p\ge 2.7367 M_p\quad(v\le.5),\qquad
 Z_p\ge 2.9631 M_p\quad(v\le.47),\qquad
 Z_p\ge 3.3468 M_p,\quad R_p\ge .4268/p\quad(v\le.25).
\]
In the still smaller band \(v\le.19\) even the sum defining \(R_p\) with \(P^-(n/p)>X^{.19}\) is at least \(.60/p\) off such an exception. This is a genuine least-prime occurrence, not an arbitrary factor. Both kinds of rows therefore exist for the same p on this band, without saying that n itself was prime.

## 2. Uniformity against arbitrary subsets

One may multiply each tested inequality in (1), before taking a positive part, by any \(0\le\alpha_p\le1\). It suffices to bound the resulting signed sum from above by \(o(1)\) uniformly: take the indicator of the violating rows, separately in each case. Such coefficients need not have the Siegel–Walfisz (SW) property.

For the two bounds on \(Z_p+R_p\), apply [R31 §2](../../round31/repository/signed-second.md) and the ordinary sieve of [R35 §3](../../round35/lead/caps.md). Decompose \(n=pq\), q a product of a fixed bounded number of primes above \(X^s\). At least one true prime of q is available as the unweighted SW axis, of power size; the weighted p is in the other axis. Neither the low-conductor bound with that SW prime nor the multiplicative large sieve needs any cancellation of \(\alpha_p\). One may count ordered q-factors and divide by their factorial: repeats have zero normalized cost by summing \(O(X/\ell^2)\) over primes \(\ell>X^a\). Fixed exponent constraints and the dyadic smooth factor separate just as there. The main term before normalization uses the **actual** \(\sum\alpha_p M_p\), not a presumed prime-number asymptotic for the moving selection. At limiting level 1/2 the prices V',U in R35 are respectively \(>6.7367169,\ <6.738316\).

For \(R_p\) apply the upper sieve with cutoff .2. The following extends the arbitrary-axis proof [R19](../../round19/repository/adaptive-full.md) down from .20 to .18 and from prime q to the fixed rough products here. On a small fixed cell \(\ell<v\le w\) use
\[
 \sigma=\min(.6,1-w,(1+\ell)/2),\quad
 D=X^{\sigma-50\delta},\quad D_0=X^{\delta/10}.
\]
Here \(\delta>0\) is sufficiently small; D is the large modulus level, and \(D_0\) pays the small presieve. Recombine the input before principal-term evaluation. If an input prime is at most \(X^{.2}\), the coincident-label correction in this main term still vanishes: for fixed presieve exponent \(\eta<a\) the large reciprocal sums are bounded in X, the lengths are bounded, and any coincidence costs \(O(X^{-a})\) times a constant depending on the fixed parameters. All input primes exceed the small cutoff.

* For composite q, take an individual prime of q as medium axis when its exponent belongs to \([2\delta,1/3+\delta]\). If q is prime insert HB3 on q only, with the same rough cutoff and normalization as [R19 §2](../../round19/repository/balanced-switch.md). A medium variable gives the very same SW placement by [R5 §2](../../round05/repository/prime-support-transfer.md). In both cases p and its arbitrary coefficient remain in the complementary variable. Level \(\le.6\) only weakens the size demands on the upper support.
* If no such axis occurs, q has at most two long factors, and at least one since q has size at least a constant times \(X^{1/2}\). For genuine composite q all its primes are above \(X^s\), so this case has exactly two. For two longs take the shorter SW coordinate of dyadic exponent u, a genuine prime or rough unit/log. Then \(1/3+\delta<u\le(1-\ell)/2+O(1/\log X)\le .41+o(1)\). Use the two bins \(u-2\delta,\ \sigma-u-48\delta\) from R19; both are positive. The inequalities are \(\sigma+u-48\delta\le1-48\delta+o(1)\) and \(5\sigma-3u-240\delta\le2-243\delta\). The odd cubic support implies all square-prefix tests needed for the greedy split; dyadic recording, appending the presieve and Fourier separation are unchanged.
* With one long free variable the remaining at most five HB variables have product \(O(X^{10\delta})\). For each p, fixed short variables, modulus and roughness-divisor, compare the single reduced class with the mean over all units after divisibility substitution as in R19. The full cost is \(O(X^{w+10\delta+o(1)}DD_0)=o(H)\), including the positive bracketing error in the discrepancy. The small-divisor Bonferroni bracket and proper powers are treated there before recombination.

At the linear upper sieve ratio \((\sigma-50\delta)/.2\in(2,3)\) the resulting limiting price is \(2/\sigma\). Remove the accuracy, level and cell losses in that order with X first. The total mass is bounded and K continuous. This proves the first upper bound of (1).

## 3. An opposite prime-input payment on actual p rows

Reverse the test: the prime is \(n+h\), and \(p\mid n\) is a prescribed mark. On a compact subinterval of \(a<v<.256\) the remaining level \(t(v)>2a\); use the lower sieve through \(X^a\) on the quotient at remaining level \(t(v)-50\delta\), frozen from below on small cells. Impose coprimality of the other labels with p; coincidences in the principal term cost \(O(X^{-a})\) by the same reciprocal argument. The true mark is above a.

For clarity this uses the distribution proof of [R26 §2](../../round26/lead/two-slots.md) with **one** marked prime in slot 2. On the prime input a medium HB axis u has \(2\delta\le u\le1/3+\delta<t(v)-50\delta\). Slots 1 and 3 have tail capacities \(u-\delta,t(v)-u-49\delta\); the mark is arbitrary one-bounded on its prime interval. The two tests are bounded by \(2t(v)+v-98\delta\le1-98\delta\) and \(2t(v)+5v-98\delta\le2-98\delta\). Lower support satisfies the first square by \(2a<t(v)-50\delta\), and later squares by the even cubic tests. No ordering between p and the remaining labels is required. In the no-medium case use the prime-input transfer of R5 and R26 at total exponent \(v+t(v)\le5/8\). Boundedness and separability, not SW cancellation on the marked p, apply to this modulus coefficient.

The limiting main price from ratio \(t(v)/a\in(2,3)\) is \(2\log(t(v)/a-1)/t(v)\), times \(1/(p-1)\), replaceable by \(1/p\) in the sum. Let the compact intervals expand to the stated band; the omitted positive main prices tend to zero in total by Mertens. This proves the second line of (1). On \(v\le .19\) the same argument works at cutoff .19 **excluding p**; the mismatch at \(p^2\mid n\) costs \(o(1)\) even summed over p. Thus one obtains the same expression with a in the logarithm replaced by .19. The price increases with t in this range, by differentiating. The bounds at the right endpoints .25 and .19 exceed .4268 and .60, respectively.

## 4. Cash value for a selected set and a remaining gap

Uniformly on either band the ordinary prime-counting theorem for the rough quotient gives
\[
 pM_p=\frac{\omega((1-v)/s)}s+o(1).
\]
This also follows by singling out p in the fixed finite simplex integrals as in [R35 single tags §3](../../round35/correlation/single-tags.md): the residual scale \(X/p\ge\sqrt X\), all remaining exponents exceed .18, and upper and lower fixed meshes squeeze uniformly, the integrals being continuous at each change of the residual number of parts. In particular \(pM_p\ge1-o(1)\) by the prime quotient alone; this and the strict cuts in (1) justify the stated exceptional-set convention. Also \(pM_p\le.57/s+o(1)\). Indeed \((1-v)/s\ge 1/.57\); the Buchstab bound follows up to 2 from \(1/t\), on [2,3] from \(1+\log(t-1)\le.57t\) (check its unique worst point), and thereafter by the delay equation.

For \(d=.47,.50\), put \(D_d=\sum_{v\le d}(Z_p-c_bM_p)\), equal up to \(o(1)\) to the R35 discrepancy. The following **actual** two-sided bounds follow:
\[
 \begin{array}{c|c}
 d & \text{limiting bounds for } D_d-PP\\\hline
 .47 & [-2.22411,-.07976]\\
 .50 & [-2.10408,-.35226].
 \end{array}                                                     \tag{2}
\]
The upper bounds are R35. For the other direction \(B_{1/2}\ge C_a\), and \(B_{1/2}-C_a\) is a bounded nonnegative fixed list weight. Pay it at 3.269 by the R32 centered box comparison used in R35. Pay \([Y_a,P]\) at 3.362724 by [R34 (2)](../../round34/correlation/rough-prices.md). Since \(R_p\ge0\), this gives
\[
 D_d-PP\ge .999089(m(B_{1/2})-s_d)-3.362724
       -3.269(m(B_{1/2})-c_a)-o(1),\quad s_d=\log((1-d)/d),
\]
by \(V'-c_b>.999089\) and the mass identity in R35.

For a more local sufficient condition define
\[
 \mathcal B(d,H_0)=\{p:\ a<v\le d,\ Z_p<H_0 M_p\}.
\]
By (1) all rows together cost at most
\[
  -D_d\le (c_b-H_0)m(B_d)
          +7.571\sum_{p\in\mathcal B(d,H_0)}\frac1p+o(1)
 \quad (H_0<c_b).                                             \tag{3}
\]
Indeed on bad rows \(c_b M_p-Z_p\) is bounded in aggregate by \((K(v)-.999089)M_p\) with \(o(1)\) total error. The maximum of \((K(v)-.999089)\cdot.57/s\) is below 7.571 (check the two band endpoints). Thus no exceptional primes are discarded at unpriced cost. On good rows use the definition; charging the good-row rate to the whole mass is conservative.

By [rows.py](rows.py), either one of the following **open** hypotheses along an unbounded sequence implies a positive lower bound there:
* \(d=.47,\ H_0=5.737,\ \sum_{\mathcal B}1/p\le.01\) would give \(PP>.0025\) eventually on that sequence;
* \(d=.50,\ H_0=5.70,\ \sum_{\mathcal B}1/p\le1/30\) would give \(PP>.0059\).

Equivalently, if \(PP=o(1)\), both bad sets must exceed these fixed reciprocal masses eventually. These are not estimates of how many such deficient rows actually occur. The inputs 2.497421, 2.119175 and 5.737627 in the replay are outward roundings of the R35 single-tag mass, R34 ordinary mass and R35 opposite composite mass, respectively.
