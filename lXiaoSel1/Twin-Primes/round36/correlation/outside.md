# R36b · A real positive contribution beyond the former .6 rejection surface

**Status.** Paper strengthening on the prime-versus-rough sample, in either orientation. The unresolved twin-prime signed inequality is not an input here. This **replaces**, not supplements, the rejected-pair term of [lift](lift.md). On the true sample,
\[
 \liminf [Y_{.2},P]>2.3570958,\quad
 \liminf [Y_{.18},P]>2.8582310,\quad
 \liminf[Y_{1/6},P]>3.2091913.
\]
In particular the unchanged .2/.1 raw comparison in [R35 same](../../round35/lead/same.md) has upper endpoint \(7.7912942\) and lower endpoint \(6.87750\) for \([C_{.2},C_{.1}]-PP\). This is not a bound on the sign of that composite-pair discrepancy.

## 1. Use an admissible anchor, not a lower sieve at ratio below two

In [R28](../../round28/correlation/rejected-pairs.md) retain the true small presieve I. Let \(u>v>w\) be the exponents of three selected prime factors \(q,p,r\), respectively. Use the domain
\[
 1/7<u<.2,\quad 2/15<v<\min(u,.15),\quad (1+u)/2<u+3v.           \tag{A}
\]
In particular the upper bound \(u+3v<.6\) of R28 is **not** imposed. The first peel through u has upper residual cutoff \(\min(u,(1-u)/4)=u\); thus p is eligible, but fails its cubic and its positive term was omitted. Compare that term with the true indicator of no eligible primes below p, multiplied by I as in R28. This can be done separately for each chosen pair of cells. The factor q need not be the least prime of the resulting term.

Write
\[
 x=.6-u-v,\quad S=u+v+w,\quad t=v+w,\quad c=.085.
\]
We have \(.25<x<.315\), \(2<x/c<4\). In the least-divisor identity (R28 (3)) on \(qp\mid n\) use the genuine lower polynomial at remaining level x **through c only**. Then subtract the true terms with \(c<w<v\), each recording that r is least. This is a minorant by the identity for true survivors, not by comparing two Rosser polynomials at different levels. The initial polynomial through c is transferable:

* The empty suffix \(qp\) uses q detached and \(2v<(1-u)/2\).
* With first suffix prime \(w<c\) the rest is an upper polynomial at residual level \(x-w\). The placements below apply since \(t<4/15\) and \(S+w<.6\). They also apply uniformly near \(w=0\). The same fixed reduced level is used across w in this first expansion.

Its limiting normalized price per \(du\,dv/(uv)\) is \(2x^{-1}\log((x-c)/c)\) by the lower profile in [R15](../../round15/lead/two-mark-gate.md). For \(c<w<v\) write \(R(w)=2/(x-w)\). The baseline for accounting is
\[
 \frac2x\log\frac{x-c}{c}-\int_c^v R(w)\frac{dw}{w}
       =\frac2x\log\frac{x-v}{v}.                                \tag{B}
\]
The right side can be **negative** if \(u+3v>.6\). It is only an algebraic difference: no assertion about a lower sieve with \(x/v<2\), nor an upper sieve with \((x-w)/w<1\), occurs here.

## 2. Three prices on the real least divisor

For \(t\le4/15\), \(S+w\le u-v+8/15<.6\). Use total level .6. For \(w\ge c\) the actual limiting upper price is \(R(w)\), since \(1<(x-w)/w<3\) off null edges. For the allocation at all w the detached case \(.2\le u+w\le4/15\) satisfies \(u+w+2v\le4/15+.3<.6\); the remaining list has square prefixes by the upper support. If \(u+w<.2\) then \(w<1/15\), while if \(u+w>4/15\) then \(S>.4\). Thus in either other case each suffix prime below r has exponent at most \(1/15\). The four-case placement of [R28 §2](../../round28/correlation/rejected-pairs.md) applies with \(D=.6\): in particular \(2t<D,\ 2u+v<.55\), and in the last case use \(S+w<D\) just proved. When \(t>4/15\) the same four cases apply to any **used** upper polynomial with \(D=1-3t/2>.55\), as \(t\le2(1-D)/3,\ S>.4,\ S+w<D\). In all cases the positive distribution slack, scaled exponents, separation and small presieve are as in R28. This checks the slots also for the enlarged (A).

Two price changes:
1. For \(w>c,\ t\le4/15\), use one of \((\xi,\zeta)=(u,v),(v,u)\). On cells with
\[
 .2<\xi+w<4/15,\quad \xi+w+2\zeta< D=\theta(\xi+w),\qquad
 \theta(y)=\min((1+y)/2,1-3y/2),
\]
put the two marks at \(\xi,w\) into slot 2. The unmarked entry \(\zeta\) passes its square and the upper suffix does too, exactly the marked-product transfer of [R16 §2](../../round16/repository/third-mark.md). Now \(D>.6\) and \(D-S<3w\), since \(u+v>2/7\) by (A) and \(4c>.625-2/7\). Therefore replace \(R(w)\) by the smaller \(2/(D-S)\). A cell receives **one** level, not two gains. Unchanged cells keep the old price.
2. For \(t>4/15\), set \(T=1-u-5v/2\). Pay
\[
 U(w)=\min\left(\frac2{T-5w/2},\,\frac{1.86}w\right).
\]
Here \(T-5w/2>.05\); if the first price wins then \(D-S=T-5w/2\ge(2/1.86)w>w\) at \(D=1-3t/2\) and the upper ratio is below 3. If instead we choose the second price, use the **true** negative term on \(qpr\mid n\) with least prime r and reverse the bound. Its ordinary density is \(\omega((1-S)/w)du\,dv\,dw/(uv w^2)\), with \((1-S)/w>3\). The Buchstab bound \(\omega\le.568\) on \([2,\infty)\) follows from the maximum of \(1+\log(s-1)-.568s\) on \([2,3]\) (use \(\log(125/71)<71/125\)), then the delay recurrence. By [R20 test A](../../round20/correlation/fourth.md) and the box extension [R32 §2](../../round32/lead/centered.md) a prime opposite this input costs \(\le3.269\) per ordinary unit. Here one true SW axis r is always present, \(4/15-.15<w<.15\); the residual rough product has bounded length. Since \(3.269\cdot .568<1.86\), this proves the second price. This part is for P and does not claim a universal lower polynomial on an arbitrary opposite input.

The resulting guaranteed price for a pair is (B) plus the first improvement integrated against \(dw/w\), minus the integral of \((U-R)_+\) on \(4/15-v<w<v\). Keeping zero if this is negative is permitted at the initial rejected pair. As in R28 the cell choices concern fixed exponent regions; first freeze them and use strict subcells and fixed small slacks, then pass to their limiting endpoints. At fixed presieve, use the actual survivor in the comparison and approximate only the arithmetic sums requiring the transfer, as in R28 §1. The positive and negative changes all occur inside (A); none reuses a cell of the order 2–4 initial accepted-pair comparisons.

## 3. Directed certificate

Run [outside.py](outside.py) with Python 3. Grid \(R=24000\), scale \(10^{15}\). Denote the cell edges by \(u_0,u_1,v_0,v_1\); \(x_-=.6-u_1-v_1,\ x_+=.6-u_0-v_0,\ T_-=1-u_1-5v_1/2\). We retain only candidate cells with \(u_0+3v_0\le .608\); this optional discard is not an assertion about the other cells. The expression (B) increases with x and decreases with v here (\((x-v)/v<2\)), so take \(x_-,v_1\), rounding a negative log downward as well.

For the first price use disjoint w intervals splitting at \((1-3u_0-v_0)/4\), taking the first route below and second above. This is a choice, not a required maximizer. For each retain
\[
 \max(c,.2-\xi_0)<w<
 \min(v_0,4/15-v_1,4/15-\xi_1,1-4\zeta_1-\xi_1,.4-.8\zeta_1-\xi_1).
\]
Below \(.25-\xi_1\) use \(D_-=(1+\xi_0+w)/2\); above \(.25-\xi_0\) take \(D_-=1-1.5(\xi_1+w)\). Skip the short gap. A lower difference is \(2/(x_+-w)-2/(x_+-w+D_--.6)\) by monotonicity. For the second price overpay the positive loss using \(T_-,x_+\) and extending the lower limit to \(A=4/15-v_1\). It vanishes past \(B=\max(A,\min(v_1,93x_+/193))\). The cost switches from the first term to the second at \(C=\max(A,\min(B,186T_-/665))\). Indeed \(T_--5w/2\le x_+-w\) on the extended interval. All integral terms use the primitive \(4\log(w/(a-bw))/a\) for \(4/(w(a-bw))\), or the elementary reciprocal difference. The logarithm ratios are checked in \([1,3]\); the 26-term directed series is as in R28. Divide the positive guaranteed prices by the upper harmonic denominator, with mesh widths cancelling.

| u cutoff | newly substituted full rejected-pair term |
|---|---:|
| 1/6 | .004616002882156 |
| .18 | .006262422744738 |
| .20 | .006888833836265 |

At .20 the cells strictly in \(u+3v>.6\) alone pay .000274677572732 (32,534 retained). The full term replaces .003458420006558 in [lift](lift.md). On the shorter cutoffs use [R34](../../round34/correlation/rough-prices.md) unchanged for the accepted cells; there had been no rejected term there.
