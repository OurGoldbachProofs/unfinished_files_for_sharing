# R27 · Every stopping surplus supplies a usable prime-product axis

**Paper deduction.** We apply the [R26 two-placement result](../../round26/lead/two-slots.md) with its unchanged common signed sieve. This note extracts an additional positive lower contribution from its previously discarded square. In the normalized **actual** gap-two count, for a sharp dyad or the smooth weight of R26,
$$
 \liminf [Y_h,Y_h]>
 \begin{cases}
  .005666 & h=.360,\\
  .000423 & h=.36020,\\
  .000161 & h=.36021 .
 \end{cases}
$$
These are pairs of primes **or** semiprimes with both least factors above $X^h$. The proof does not imply that either endpoint must be prime.

Use the notation of [R26 adaptive-surplus](../../round26/repository/adaptive-surplus.md), including the row $a=.144,\ b=.272$, the symmetric brackets, and $G=3.020274,\ e_*=.06404624,\ q_*=.019955259905,\ 2\Delta_C=.014683576398634$. Write
$$
 R=C+D,\qquad C=J-Y_h,\qquad D=W-K,\qquad K=T(1-k/2).
$$
All three functions R,C,D are nonnegative. We prove a lower estimate for $[D,D]$ **with a debit in the unused single-mass slack**. We never assume a positive lower estimate on $[D,D]$ independent of that slack.

## 1. A small axis on every row of D

Use the literal W of R26 with the prescribed prime-ordered lists of [R16 §1](../../round16/lead/folded-upper.md), [R20 fourth](../../round20/correlation/fourth.md) and the exact small presieve of [CI §2](../../round20/sieve/CI-folded.md). We use lower level reductions arbitrarily small, in particular with all total branch levels above .590. The smallest limiting level is $1-1.5b=.592$; ordinary unmarked levels start at .6 and every adopted prefix improvement has limiting level above .6. The first label q (labels below denote exponents, not primes) has price $\beta(q)=1$ through a and $1/2$ above a through b. All first labels in the stated ranges above the small presieve are included.

At each negative term, the exact test of no smaller eligible factor is 1 minus a sum of corresponding positive survival tests after the next selected prime. A positive test is likewise 1 minus the negative tests below it. The upper expansion retains every positive child and is allowed to **omit negative children** by the odd cubic tests. The lower expansion has the matching even cubic rule. Therefore the positive error of a branch is the sum of the errors of its retained children, plus the exact nonnegative survivals of its omitted children. This identity holds with replacements at interior nodes; only the first coefficient $\beta(q)$ multiplies down the tree. Actual small-presieve failure gives $D=0$ and is never a charged configuration.

Consequently any $D(n)>0$ contains a descending list $q,p_2,\dots,p_j=r$ of distinct selected prime divisors, with $j\ge3$ odd, $p_i\le a$ for $i\ge2$, terminating in an omitted negative term. In particular
$$
               q+\sum_{i=2}^j p_i+2r\ \ge\ .590 .                         \tag{1}
$$
Indeed for an unmodified tail the failure is the ordinary cubic at the last selected prime after adding back the fixed prefix. A substitution after two or four labels uses a positive tail with the same shifted odd tests. An inserted negative term after three labels uses a lower tail and the subsequent first failure still occurs at an odd index of the original list. Not making an improvement leaves the previous tail intact, not an extra deletion. This also shows why the statement concerns W itself, not a free nonnegative majorant.

As $2r\le\sum_{i=2}^j p_i$ and $q\le .272$, the sum after q is at least .159. If one of these exponents is at least .09, take it; otherwise accumulate until reaching .09. The resulting **proper subproduct** has exponent in $[.09,.18)$. This argument is uniform in the auxiliary small cutoff. Repeats can be discarded at fixed cutoff before using the box transfer. An exponent exactly on an internal boundary is harmless by taking closures or by the usual boundary estimate.

For a cell of width $1/1000$ inside $[.09,.18]$, apply the alternative first-prime comparison of R26 §2 using this product as axis. Its SW property follows by fixing all but one prime as in [R17 §1](../../round17/repository/product-refund.md): at fixed small cutoff $\eta$ a varying factor has size $\ge X^\eta$ and the ordered prime-product boxes are fixed before choosing the assignment. Neither a mobile SW weight nor independence of the endpoints is used. The uniform minimum credit in the script is $2877298460938/(2\cdot10^{15})$ over the ninety cells. Retain only
$$
                                c_0=.0014 .                              \tag{2}
$$

## 2. Extra credit on genuine third-position failures

Use the genuine input boxes with primes of exponents
$$
 .05\le r<p<\min(q,a),\quad .1\le q\le b,\quad r=\log_X P^-(n).
$$
There is **no ordering restriction** on the remaining factors except that they exceed r. Let $\theta(t)=\min((1+t)/2,1-3t/2)$ and $d_0(q)=.6$ below .2, $\theta(q)$ above .2. Retain only triples satisfying
$$
 q+p+3r > \max\big\{
 d_0(q),\ \theta(q+p),\ \theta(q+p+r),\
 \theta(q+r)\ \text{if }q+r+2p<\theta(q+r),\
 \theta(p+r)\ \text{if }p+r+2q<\theta(p+r)\big\}.                         \tag{3}
$$
The limiting .2 interface can be approached from the interior. These are **all** ways the common W can retain the third negative term, by [R16 §1](../../round16/lead/folded-upper.md); the fourth change only acts after the third term already exists. We use only the strict grid boxes certified below. Since r is the true smallest prime, its survival below r equals one. Thus every such triple pays $\beta(q)$ towards D. Different $(q,p)$ may be charged even if the omitted prime r is the same: they come from different branches in the positive error expansion of §1. In particular the pointwise sum of all these prices is at most D; they are **not** independent occurrences.

For each such triple price, the available SW axes now include
$$
             q,\ p,\ r,\ p+q,\ p+r,\ q+r,\ q+p+r .
$$
There is room for a nontrivial remaining product since $1-q-p-r\ge.440$. On each input box and each first-price block take the best of the seven R26 options or the previous certified strategy. Let the resulting **total** extra credit per unit price be $s(q,p,r)$. Use only $(s-c_0)_+$ **in addition** to (2). Equivalently the chosen triple copy is tested at credit $\max(s,c_0)$ and all other portions at $c_0$.

The ordinary mass of the charged triples is
$$
 \beta(q)\frac{dq\,dp\,dr}{q p r^2}\,
          \omega\!\left(\frac{1-q-p-r}{r}\right).
$$
This is the PNT product formula of [R22 §1](../../round22/correlation/adaptive-cluster.md), here with two specified companions of the least prime. There is no factorial beyond sorting the specified labels because the remaining r-rough product is counted without order. The argument of Buchstab's function $\omega$ is at least $.440/.144>3$. We use
$$
                        .558\le \omega(t)\le .57\qquad(t\ge3).            \tag{4}
$$
For completeness $\omega(t)=(1+\log(t-1))/t$ on $[2,3]$, bounded above by .57 by maximizing $1+\log v-.57(1+v)$ at $v=1/.57$. Use $\omega\ge.50,.54,.56$ respectively on $[2,2.25],[2.25,2.5],[2.5,3]$ by endpoint comparisons and the unique interior maximum. Since $3\omega(3)=1+\log 2>1.693$ and $(t\omega(t))'=\omega(t-1)$, the lower ratio on $[3,4]$ is at least .558, checking the endpoints of the resulting piecewise affine lower bound divided by t. Both bounds then persist by integration on successive unit intervals.

## 3. The adaptive comparison and the common slack

Let $g=m_X(W),\, d=m_X(D),\, c=m_X(C),\, e=m_X(E),\,m=m_X(Y_h)$, suppressing parameter dependence. The preceding estimates give
$$
                   \langle K,D\rangle\le (G-c_0)d-\Delta_3+\mathrm{err},
 \qquad           \Delta_3=6797234109222/(2\cdot10^{15}).                 \tag{5}
$$
To be precise, first **fix** the auxiliary choices defining D. At this fixed cutoff D, its triple portions and all their remainders are nonnegative bounded functions of ordered genuine prime products with only finitely many prime and prefix comparisons. The D boxes can be refined with the chosen subproduct exponents, and true nonnegative weights split into their different price copies before any transfer. On a triple portion the prime r and on every other portion the §1 product supply a medium axis for the unaltered strategy. The alternative choices use only the axes and the two slots of R26 §2. For the comparison of K against these inputs use a **separate** family of upper tests with its own auxiliary limits, taken independently while D remains fixed. This is valid because the left side of (5) does not depend on the comparison parameters. The savings in (2)–(3) are uniform after these inner limits; the fixed-cutoff constants need not be uniform while X tends to infinity. Finally take the original CI limits for D. This argument does not insert an adaptive weight into $[W,W]$.

By the common transfer $\langle W,D\rangle=gd+\mathrm{err}$, since $D=W-K$ and K is also a bounded genuine rough input. Hence
$$
 [D,D]\ \ge\ c_0d+\Delta_3-(G-g)d+\mathrm{err}.
$$
This is used once, not twice. The old $[R,R]$ estimate keeps the two cross terms with C; they cost $2(G-g)c$ and pay $2\Delta_C$. The remainder of the quadratic slack in R26 (after subtracting both costs) is exactly
$$
 (G-g)(G+g-2m+2e-2c-d)=(G-g)(G-m_X(K)).
$$
Use $G+\varepsilon$ first if needed. We also have, directly from the same one-variable rough mass,
$$
 \lim m_X(K)=\frac{\omega(1/a)}a
       -\frac12\int_a^b\omega((1-u)/a)\frac{du}{a u}
  \le \frac{.57-.279\log(17/9)}{.144}<G-.29 .
$$
It follows that $c_0d+(G-g)(G-m_X(K))\ge .29c_0+\mathrm{err}$, since $d=g-m_X(K)$ and $G-m_X(K)>c_0$. Therefore the new **total** increment above [R26 (2)](../../round26/repository/adaptive-surplus.md) is at least
$$
                  \Delta_3+.29 c_0=.003804617054611 .
$$
The single overlap $q_*$ and R26 two-sided credit are unchanged. Sharp dyads again follow by smooth minorization.

## 4. Directed calculation

Run dual_failure.py with Python 3, NumPy and assertions. It imports the R26 profile, including the old bucket prices, the true detached terminal levels and the previously proved directed error bounds. The new part is as follows:

1. Take U=2000 for the triple cells. For each possible exponent interval of width $1/U,2/U,3/U$ use the full R26 first-price comparison on the 6000 grid. On each first-price block choose the best **integrated** improvement among the seven candidate axes; a change of axis between blocks is permitted. The uniform fallback uses U=1000. Widths account for all simultaneous coordinate variations.
2. The test of (3) uses left endpoints on the left, the maximum of the two old branches as applicable to the cell, and upper envelopes of $\theta$ on the right. A conditional term may be omitted only when even its smallest required prefix is at least the upper envelope. The price break at a and level break at .2 are grid endpoints. The sole equality ambiguities are measure-zero boundaries; one may always shrink to compact interior cells first.
3. With lower indices $q,p,r$ now integers, lower bound the mass in (4)'s application by
$$
 \frac{558\,U\,(2-1_{q\ge aU})}{2000(q+1)(p+1)(r+1)^2}.
$$
The denominator is below $2000\cdot545\cdot289^3<2^{63}$. Prices are summed over at most thirty blocks, each below $10^{15}$ in scaled units. Final products and sums are Python integers, always rounded down.
4. There are 1,297,650 retained cells. Their lower mass is .148330857419396; the additional price **after** the floor (2) is the numerator 6797234109222 in (5). The final log comparisons use the first twenty positive odd terms at $1-2h$ or the indicated rational point. No decision is based on the diagnostic floating-point output.
