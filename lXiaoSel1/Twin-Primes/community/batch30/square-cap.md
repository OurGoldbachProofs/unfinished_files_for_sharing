# A square-prefix transfer at total level 3/5

**Local addendum to [the least-prime price](least-band.md).** It supplies a better joint cap on smaller bands, not an extra discount on the one already charged in (1). The finite lemma does not require a cube test or an alternating parity, in contrast to [batch04 NS](../batch04/negative-cutoff.md). No publication or formal verification.

## 1. A finite criterion and a limitation

Write \(S_i=\sum_{j\le i}v_j\). Consider a descending finite list of positive reals with
\[
 S_i+v_i\le 3/5\quad\text{at every position},\qquad v_1+v_2\le 4/15                 \tag{1}
\]
(pad missing terms by zero). For every \(0\le u\le1/3\), one can assign each entry to one of three bins of capacities
\[
             u,\quad Y,\quad 3/5-u-Y \qquad (1/5\le Y\le4/15).
\]
In particular the loads \(L,M,R\) obey
\[
       L\le u,\qquad 2u+M+2R\le1,\qquad 2u+5M+2R\le2.                       \tag{2}
\]
Lists presented in any order with \(S_i+v_i\le3/5\) may first be sorted: exchanging adjacent \(a<b\) preserves both tests by the original test at b.

If \(v_1+v_2\ge1/5\), set Y to that sum and route the rest arbitrarily into the other two bins, always using one with space. They cannot both fail, by the square test in (1). Otherwise every entry from the second onwards is below \(1/10\). First just use bins of sizes u and \(3/5-u\) (call the latter B), again with greedy completion. Make these decisions at the start, stopping at the end of the list:

* \(u\le1/10\): no prescribed decisions;
* \(1/10<u\le1/5\): put the first entry in the u-bin if it fits; otherwise put it in B and the second in the u-bin;
* \(1/5<u\le3/10\): give the first two to the u-bin;
* \(3/10<u\le1/3\): give the first three to the u-bin.

Call entries \(>1/15\) large. If any three large entries of B sum to at most \(4/15\), use those for Y; their sum is above \(1/5\), so we are done. Otherwise B has at most \(5,4,3,2\) large entries respectively in the four cases. Indeed if this fails, take \(6-j\) large entries of B and the j prescribed entries from the u-bin, for \(j=0,1,2,3\) respectively. The j entries occur among the first three listed, and the three smallest of the six belong to B (resolve ties by index). Each of the two triples after sorting these six therefore has sum \(>4/15\). The square test at the last of the six is contradicted since \(2(4/15)+1/15=3/5\).

Place the largest two large entries of B, or all if fewer, in a group of sum \(<1/5\). The remaining large entries of B total at most \(2/5-u\): there are at most \(3,2,1,0\) of them respectively, each below \(1/10\). Add small entries of B to the group until reaching \(1/5\). If it crosses, use its sum as Y (the excess is at most \(1/15\)); if exhausted below, use \(Y=1/5\). In either case the rest of B fits in the third bin. This proves (2).

The constant \(4/15\) in (1) cannot be increased uniformly even if one only asks for (2). Take a slightly larger pair \(2b\), \(2/15<b<.15\), start with three copies of b and append N equal entries \((.6-3b)/(N+2)\). Choose \(.4-2b<u<b\). The tests hold for large N. If there were routings along an unbounded sequence, take limiting loads; their sum is .6. Then \(M\ge .2+2(u-L)\), \(M\le4/15\), \(R\le.4-u\). Neither of the last two bins can contain two b's; the first can contain none. This also gives failure for a marked first entry with an upper Rosser suffix: at the first suffix test \(4b<.6\), and a suffix cube test later than the two b's follows from the two-entry reserve in the appendage. Arbitrarily small strict perturbations are possible. This is a packing obstruction, not an obstruction to the actual distribution theorem.

## 2. Insert a real prime and retain the stronger joint cap

Use P, H, \(d\xi=dx/(x(1-x))\), \(\mu_2,\mu_3\) from [least-band §§1–2](least-band.md), now on compact subintervals of \(0<x<.2\). Mark the genuine least prime of exponent x and use an upper sieve to exponent z on the remaining quotient. For
\[
    x\le2/15,\quad 0<z\le2/15,\qquad d=.6-x,
\]
or more generally \(0<z\le 2/15,\ x+z\le4/15\), this test is available at residual level tending to d. Use the statement for \(2\le s=d/z\le4\) here, which implies \(s\ge3\) if \(x\le.2\). With \(Y_2\) denoting the second prime exponent in an ordered triple, it gives
\[
 \boxed{\ \mu_2+\pi_*(1_{Y_2\ge z}\mu_3)
     \ \le\ C(d,x,z)d\xi,\quad
 C(d,x,z)=\frac{2(1-x)}d
    \left(1+\int_2^{s-1}\frac{\log(v-1)}v\,dv\right).\ }               \tag{3}
\]
The displayed integral applies for \(3\le s\le4\); for \(2\le s<3\) use zero instead. The upper sieve only needs to include these rows, not to require that the marked factor be the least prime of every other row it counts. In particular z **may exceed x**. At \(z<x\) the left hand side includes all triples with least exponent x. Fixed z or continuous z depending on x is allowed by interval refinement. Endpoints are read in the limiting sense.

Here are the transfer details. The selected descending upper list \(w_i\) passes each residual square test at its reduced level by its odd cubic tests (use descent at the even indices). Prepend the mark x. Its own square is admissible and so are all subsequent squares at total level .6. Sorting preserves them. The largest pair has sum at most \(\max(2z,x+z)\). This uses the **upper** suffix; the whole list need not have the odd or the even global cube tests. If the mark occurs again in the quotient polynomial, omit it from the eligible primes there. For squarefree hits this omission does not remove a needed condition; it also avoids any repeated modulus. The reciprocal-sum change is negligible uniformly on compact positive x, since the additional restriction on any selected entry costs \(O(L^C X^{-\inf x})\), \(L=\log X\).

For clarity, in the small-margin implementation take a medium rough HB3 axis \(2\sigma\le u\le1/3+\sigma\) on the genuine opposite prime and \(\alpha=1-100\sigma\). Use total level \(.6\alpha\), with the residual level reduced also by the width of the mark cell. Impose \(\max(2z,x+z)<(4/15)\alpha\) on the working cells by approaching the cutoff from below when needed. Both inequalities can be approached for fixed \(x<.2\). Divide the exponents by \(\alpha\), use (1) with axis \(u'=u-\sigma\), then multiply all capacities back by \(\alpha\). The first bin has spare room at least \(\sigma\); the other tests of (2) cost at most \(1-(1-\alpha)(1-2u')+2\sigma\) and \(2-(1-\alpha)(2-2u')+2\sigma\) respectively. These margins cover the fixed small presieve of exponent \(\le\sigma/10\) and dyadic endpoint losses.

Apply exactly the upper transfer of [R84a §2](../../round84/lead/threshold.md), [R27 §3](../../round27/correlation/axis-lower.md) and [CI §3](../../round20/sieve/CI-folded.md), with (1) in place of the former two-bin placement. A routing is chosen on each dyadic tuple, not on a row; the only remaining comparisons are the order, equality exclusions and upper prefix tests from the original sum. The no-medium case uses total level \(.6<5/8\); the small-prime indicator is treated with the original unsigned error control. The odd local cost of the mark is \(1/(p-1)\), and the residual sieve coefficient is \(2(1+\int_2^{s-1}\log(v-1)\,dv/v)/d\) in this s range by the linear sieve equations. Multiplying by \(dx/x\) gives (3). Fixed positive cutoffs, presieve accuracy, margins and cells are removed successively in the cited order. Here the previously proved product-box majorizations extend on every compact positive subband by the same genuine SW axis and give null boundaries as in least-band §2. No change to the upper box constant K or to the shift is required.

## 3. Size and scope of the improvement

For instance take \(1/8\le x\le .132,\ z=x\). Compare (3) with the two-bin \(d_0=4/7-x\) certificate at the **same cutoff**. Both s values and the interval between them lie in \([3,4]\). For \(s\in[3,4]\),
\[
 s\,\frac{\log(s-2)}{s-1}\le \frac43\log2<.925,
\]
since the derivative has numerator \(s(s-1)/(s-2)-\log(s-2)>0\). Differentiating C in d gives a saving at least
\[
 \frac{2(1-.132)(.075)}{(.475)^2}\frac1{35}>.016
\]
per \(d\xi\). The saving is relative to the two-bin upper certificate, **not** a lower bound for any actual difference of integer hits.

Both caps lie strictly between \(K=3.243310\) and \(K(1+\log((1-2x)/x))\), e.g. by \(0\le\int_2^{s-1}\log(v-1)\,dv/v\le(s-3)^2/4\). Thus the optimal two-layer budget with each single joint cap in turn has the same form as [least-band (4)](least-band.md), now \(r(x)=C/K-1\). Every removed portion has \(D_3\ge8(1/8)^2=1/8\), by (2) there or [LD13 §3](../../round90/long-divisors/prices.md). Compared to that one-cap benchmark this saves **more than .0001** in the total upper price on this lower band, since
\[
  .016\,(1/8)\frac{.132-.125}{.132(1-.132)}>.0001 .
\]
One can instead intersect the full family of (3) with the old bounds, using a new optimization; **do not add** this single-cap comparison to any full-family saving. This addendum neither removes the band of [least-band (1)](least-band.md) twice nor supplies the still open bound on W in its §4.
