# Audit 55a — the three signed tests after the paired-box improvement

**Verdict.** The paper deductions in [paired-boxes](paired-boxes.md) pass, taking the stated baseline and box enclosures from the separate numerical review. I verified all five hashes in audit-55. This review checks the analytic use of the coefficients, the geometry and the final arithmetic implications. It does not certify the program totals or reprove the external theorems. No Lean run was made.

## 1. Actual sums and inputs

Use \(N\) sufficiently large and even, \(x=N/2,\ L=\log x,\ \Pi=x/(2L)\) and the interval \(x/2<n\le x\) throughout. As in [ford-window, §§1–3](../scout/ford-window.md), \(a_n=1_{N-n\ {\rm prime}}\log(N-n)/S(N)\), \(b_n=P^\sharp(N-n)/S(N)\) with the small-prime cutoff \(\exp(L^{1/10})\), and \(w_n=a_n-b_n\). For each of the three floors \(\nu\) take \(0<\varepsilon<10^{-5}\) fixed and sufficiently small, \(z=x^{\nu-2\varepsilon}\), \(D=x^{1/2-\varepsilon}\), \(Y=x^{1/2-2\varepsilon}\). The divisor test is
\[
 \lambda(d)=\mu(d)1_{d_+\le Y}J(d_+),\qquad
 H(n)=\sum_{d\mid n,\ d\le D}\lambda(d),\qquad
 \mathcal M=\sum_{P^-(n)<z} w_nH(n),
\]
where \(d_+\) is the full part supported on primes at least \(z\). Set \(J=1\) except at \(\Omega(d_+)=3\). At three factors the respective rules are

| \(\nu\) | Value on three factors |
|---|---|
| .14975 | \(1\) |
| .14970 | \(2\) |
| .14965 | \(2+g\), using the \(128^2\) test of [local-triple-price, §§2–3](local-triple-price.md) recalculated at .14965 |

In the last rule \(g=3\) on the selected cells and zero elsewhere. Its inputs are the three prime logs divided by \(L\). The base value on triples outside the limiting domain is two. No older floor or \(256^2\) selection is reused.

All coefficients have modulus at most five. The absolute Type I bound (4) and model prime asymptotic (6) in ford-window give \(\sum_n w_n H(n)=o_\varepsilon(\Pi)\) and \(\sum_p b_p\sim\Pi\). For \(p=P^-(n)<z\), inserting a factor \(p\) into a divisor coprime to it leaves \(d_+\) unchanged and reverses \(\lambda\). Higher powers contribute zero. The exact inner sum on that support is thus
\[
 H(n)=\sum_{\substack{d\mid n,\ p\nmid d\\D/p<d\le D}}\lambda(d).
\]
In particular \(d>x^{1/2-\nu+\varepsilon}\) and \(D<pd<x^{1/2+\nu-3\varepsilon}\). For a prime \(n\) in the interval \(H(n)=1\). Separating the three supports yields
\[
 \sum_p a_p+\mathcal M
 =\Pi-\sum_{\substack{n\ {\rm composite}\\P^-(n)\ge z}} w_nH(n)
    +o_\varepsilon(\Pi).
\]
The sign of \(\mathcal M\) and the full comparison contribution are essential. The inequality used on each remaining term is \(-w_n H(n)\ge b_n H(n)-a_n H(n)_+\).

For the fixed-region inputs I use [mu-window, §2](../scout/mu-window.md), [k5-window, §§1–3](../scout/k5-window.md) and [its audit](audit-k5-window.md), and [the paired-prime review](audit-paired-prime-cap.md). The \(3.443\) cap uses K5 Proposition 5.3 and the well-factorable lower sieve. The improved cap uses Proposition 7.1 and Iwaniec's prescribed split. Both are estimates on the genuine reflected prime side. The upstream paper reviews are [§7](audit-k5-section7.md) and [the transfer to Proposition 5.3](audit-k5-section8.md). These deductions retain their preprint inputs and use no GRH.

## 2. Signs and disjointness

All three floors give \(\nu-2\varepsilon>.148>1/7\). Rough integers have at most six prime factors, and \(H\) is bounded there by \(5\cdot 2^6\). A repeated factor costs \(o_\varepsilon(\Pi)\) after summing over the possible large square divisors. The model asymptotic and the general fourfold upper estimate extend to \(t_i\ge.148\) because the auxiliary grid only needs primes \(>x^{.14}\). They bound the combined weight of fixed strips of width \(10\varepsilon\) about \(t_i=\nu\) or any proper nonempty subset sum \(1/2\) by \(O(\varepsilon\Pi)+o_\varepsilon(\Pi)\). Here \(t_i=\log p_i/\log n\). A fixed grid in the triple variables has affine boundaries on each sector with specified largest prime, by multiplying the tests in \(u=(m-\nu)/(t-3\nu)\) by \(t-3\nu>0\). Treat the face of equality separately. The change of log convention moves these boundaries by \(O(1/L)\). An arbitrarily thin fixed enlargement then shrinking it suffices.

Consequently “exactly six” is an identity for the limiting coefficient off these strips. At a finite \(x\) the test \(d\le Y\) can remove a pair just below half, so the strip convention must be retained. On the remaining squarefree domain no divisor with four factors qualifies and the following enumeration applies.

* At two factors \(H=0\). At three, \(H=-2\) if all are below half and zero otherwise.
* At four factors with one above half the three remaining factors form the unique eligible triple and \(H=1-J\le0\). If all four are below half, three pairs qualify and \(H=0\).
* At five factors every singleton qualifies. Let \(R\) count pairs above half. Exactly \(10-R\) pairs and \(R\) complementary triples qualify, giving \(H=6-R-\sum_{\rm eligible}J\).
* At six, all pairs and exactly ten complementary triples qualify, giving \(H=10-\sum_{\rm eligible}J\le0\).

Write \(k=3.443\), \(I_5=\int dV_5,\ J_{\rm pair}=2\int R\,dV_5,\ V_r=V_5(R=r),\ T_3=V_3+4V_4,\ T_4=V_4\) with \(V_r\) here indexing **pair counts** in a five-factor row. The large pairs intersect and cannot form a triangle since this would leave less than \(1/4\) for two other coordinates. Thus \(R\le4\) and the star formulas still apply. With the remaining notation from k5-window, the two initial functionals are
\[
 \begin{aligned}
 C_1&=B_3+(k-1)(-6I_5+J_{\rm pair})-2kT_4,\\
 C_2&=B_3+(k-1)(-6I_5+3J_{\rm pair}/2)-3kT_3+6kT_4-W_4-W_6 .
 \end{aligned}
\]
Indeed \((6-2R)_+-(6-2R)=2\,1_{R=4}\), and \((6-3R)_+-(6-3R)=3\,1_{R=3}+6\,1_{R=4}\). The doubled rule pays one unit on affected four-factor rows and ten on six-factor rows in the model. This checks all baseline signs.

For the local rule the marked-triple increment is \(\int_E g(kA-B)\,d\mu_3\) as in [the earlier audit](audit-local-triple-paper.md). Every mark decreases the model coefficient, with density multiplier \(1/(6i!)\) at \(3+i\) total factors. Only \(R=1\) can gain from decreasing the positive part, as the old positive part is then three and \(g\le3\). At \(R\ge2\) that part already vanishes. On the current grid \(s\le1-3(.14965)=.55105\), and even two additional mesh lengths give \(s<4\nu\). On the positive range \(s/(s-\nu)\ge4/3>\log 3\ge\log((s-\nu)/\nu)\), so \(F_2\) is increasing. The recursion bounds the integral for \(F_3\) by \((s-3\nu)F_2(s-\nu)\), giving its monotonicity too. This validates using the next mesh node for each function at the new floor.

On \(R=0\), all three rules give \(H_+=6\) with no marked triple. Only this common positive-part charge is reduced. On every other region leave the old charge unchanged. The increase in the calculated lower bound is therefore
\[
 G_\nu=6\int_{\{R=0\}}(k-K(t))\,dV_5(t)\ge0 .
\]
There is no claim of an increase in the actual prime mass. In particular the \(R=1\) term in the local functional remains unchanged, so the two gains are additive.

## 3. Box certificate and implications

The first index inequality in §3 of the draft puts the minimum fifth coordinate above or at the upper edge of the fourth bin. The second makes the three smallest coordinates sum to more than half throughout. Hence the entire cell lies in the no-large-pair region. The pair bounds follow from the two bin endpoints or from subtracting the other three bins from one. For a fixed qualifying interval the minimum denominator is the lesser of the decreasing branch at its right endpoint and the increasing branch at its left endpoint. Taking a ceiling on the price lowers the gain. The maximum of the ten guaranteed gains is valid simultaneously as a single lower estimate. Adding them would overcount.

Symmetry cancels \(1/120\) after sorting, the projection variable \(t_5\) adds no Jacobian, and equal bins divide the projected volume by the product of their multiplicity factorials. The AM–GM bound \(1/\prod t_i\ge3125\) is in the required direction. Thus the conversion of the separately checked integer \(Z\) to \(6\cdot3125(e/M)^4Z/(24\cdot10^6)\) is correct. The boxes, their permutation extensions and their number are fixed before taking \(x\to\infty\).

Adding the displayed lower endpoints gives

| \(\nu\) | Combined lower endpoint | Rounded \(C\) | \(C\) minus the stated miss threshold |
|---|---:|---:|---:|
| .14975 | .000066364097507 | .00006636 | .00000636 |
| .14970 | .000171448024899 | .00017144 | .00001144 |
| .14965 | .000037509715408 | .00003750 | .00000250 |

Take \(\varepsilon\) sufficiently small and fixed that the first normalized loss is below \(10^{-6}\), then \(N\) sufficiently large so that the second is below \(10^{-6}\). All three miss thresholds follow strictly, since a genuine miss has \(\sum_p a_p=0\). The proposed \(\mathcal M\le.000150\Pi\) for the **.14970 doubled rule**, for every sufficiently large candidate miss at such a fixed \(\varepsilon\), contradicts its lower bound \(>.000160\Pi\).

The stronger sufficient Type II test in [mu-window, (3) and §5](../scout/mu-window.md) transfers with the chosen \(\nu\) in each row. For \(1<n_-<x^\varepsilon\), cancellation over divisors of the small part is exact since \(Yx^\varepsilon=D\). Otherwise split off the first ordered small-prime prefix \(m\) reaching \(x^\varepsilon\). Then \(m<x^{\nu-\varepsilon}\), and every large prime stays on the other side. At a shared prime assign a squarefree divisor's only copy to \(m\). The three comparisons cost \(O(L^3)\), with weights bounded by \(\tau(m)\) and \(5\tau(r)\), so \(o_\varepsilon(x/L^4)\) in that test suffices. The tests and the three actual signed sums are still open.
