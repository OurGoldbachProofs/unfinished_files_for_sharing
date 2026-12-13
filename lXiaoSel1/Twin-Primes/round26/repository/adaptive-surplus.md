# R26 · A two-sided credit from actual surplus, with adaptive input axes

Paper result on the actual shifted integers. It retains the [R25 signed-pairs](../../round25/lead/signed-pairs.md) normalization and inputs; for the second row it also requires the wider half-price test and overlap with **exactly** the first-moment and overlap bounds specified below. There is no assumed uniform estimate on two arbitrary signed sieves.

## 1. What is charged

Let $a=.144$, take $b$ from the table, $Y=1_{P^->X^h}$, $T=1_{P^->X^a}$, $k=\#\{p\mid n:X^a<p\le X^b\}$ (distinct primes), $K=T(1-k/2)$, $E=T(k/2-1)_+$, $J=K+E$. Use the common, non-adaptive W of the corresponding half-price test, majorizing K and equal to K on T. Use the normalized smooth brackets of [R24](../../round24/lead/rough-pairs.md); $\langle A,B\rangle=([A,B]+[B,A])/2$. Here $G,e_*,q_*$ are prior upper bounds on the ordinary normalized mass of W, the ordinary mass of E and the actual $[E,E]$, respectively. The column $2\Delta$ is proved below.

| b | minimum h | G | $e_*$ | $q_*$ | $2\Delta$ |
|---|---:|---:|---:|---:|---:|
| .266 | .359 | 3.036753 | .057778 | .016472681805 | .012430245930376 |
| .272 | .360 | 3.020274 | .06404624 | .019955259905 | .014683576398634 |

For the first row use R25. For the second use [the wider coefficient](../lead/detached.py) on the original 3000 and 1400 meshes; the two-label input is [the ordered overlap](../../community/batch05/prefix-debit.md) with the new b and the detached $t(v)$ below, not the old value of $q_*$. In particular the higher range $v>4/15$ may **not** be assigned total level .6 by default. We use the common transfer against genuine input boxes and itself from those constructions.

Put
$$
 R=W+E-Y,\quad C=J-Y,\quad 0\le C\le R,\quad D=R-C=W-K .
$$
The new estimate is
$$
 \limsup(\langle K,C\rangle-Gm_X(C))\le-\Delta.                       \tag{1}
$$
Note that C is genuine; it is **not** the auxiliary R. It is a bounded function of ordered prime products on T. The fixed W against C satisfies the common transfer of [CI §3](../../round20/sieve/CI-folded.md), including either orientation and the same auxiliary limits; its input side only requires actual prime-product boxes. Consequently, writing $g=m_X(W),\,c=m_X(C),\,m=m_X(Y),\,e=m_X(E)$,
$$
 [R,R]=[D,D]+2\langle W-K,C\rangle+[C,C]
 \ \ge\ 2\Delta-2(G-g)c+\mathrm{err}.
$$
In this inequality an arbitrary vanishing tolerance in (1) is understood. There is no need for a separate estimate of $[D,D]$ or $[C,C]$; they are nonnegative. The loss is fully paid even without knowing a lower bound for g beyond $g\ge m-e+c$. Indeed, using $G+\varepsilon$ in place of G first if necessary, we have
$$
 2g(m-e)-g^2-2(G-g)c
 =2G(m-e)-G^2+(G-g)(G+g-2m+2e-2c)
 \ \ge\ 2G(m-e)-G^2.
$$
Thus the last three positive terms in [R25 §4](../../round25/lead/signed-pairs.md) give a genuine double credit, and for either row and its indicated $h\le .49$,
$$
 \liminf[Y,Y]\ \ge\ G\{2+2\log((1-h)/h)-2e_*-G\}-q_*+2\Delta .       \tag{2}
$$
It follows in particular that the first row gives $>.000121$ at $h=.35966$. The second gives $>.001861$ at $h=.36$ and $>.000026$ at $h=.36007$. The lower estimates carry over to sharp dyads by smooth minorization. Both endpoints are prime or semiprime; no parity separation between these possibilities is claimed.

## 2. An input-specific upper for K, never for the fixed W

For clarity we detail the variant of [adaptive-cluster §§1–3](../../round22/correlation/adaptive-cluster.md) used to prove (1). On each genuine C input box consider one of its true prime axes of exponent $\sigma$. For each first output prime with exponent v, the downward survival charge is one through a and one half above a through b. The initial total level and remaining cutoff are
$$
 d_0(v)=
 \begin{cases}
  .6&v\le.2,\\
  \min((1+v)/2,1-3v/2)&v>.2 ,
 \end{cases}
 \qquad c_v=\min(v,a),\quad t(v)=d_0(v)-v .
$$
This choice gives the same initial polynomial as R25 for the first row. Its extension to the second row has $t(.272)=.320$, not .328. Only the part $v\ge1/8$ will be changed.

Partition first exponents into blocks $[j/200,(j+1)/200]$ cut at b. In each block retain the old strategy **including** all guaranteed gains $A_j$, or use an alternative omitting **all** old gains there. The alternatives use the initial negative tails with a higher first total level d, when available, chosen on each cell of width $1/6000$. Write $P(s)=\min(1-s,.4+.6s)$. Besides the unchanged $d_0$, we may use either of
$$
                    P(\sigma),\qquad P(\sigma+v)
$$
only when the chosen candidate exceeds .6 and exceeds the initial level. This is a test of the *true negative survival*, not an assertion that raising a level pointwise orders two sieve polynomials.

For $P(\sigma)>.6$ the axis lies strictly between $1/3$ and $.4$, so v fits in slot one. The free slots are one and two of capacities $\sigma-v,d-\sigma$. For $P(\sigma+v)>.6$ use slot three for v and free capacities $\sigma,d-\sigma-v$ in slots one and two. Both settings give the two tests $d+s\le1,\ 5d-3s\le2$ with s the corresponding argument of P, exactly as in [R17 §2](../../round17/repository/product-refund.md) for [Pascadi v2 Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4). The lower tail has residual level $d-v> .328$ on improved cells and first square $2c_v\le.288$, hence all square-prefix tests by the even cube tests. Split greedily and reserve the small modulus in slot one. Each route takes fixed strict slack, working in interior cells as in CI §3. The old unaltered choices apply everywhere else. The ordering cuts, external coprimality and equality of the initial limiting first-failure price are those of R22 and CI. The cells select genuine prime axes before any SW argument; no measurable selection depending jointly on two integers is used. At fixed choices first take X to infinity, then remove the small-presieve cost and level slack, then limits of interior-cell refinements. All boundaries can be omitted in the integral or approached from the interior with the old choice elsewhere.

For first v between $1/8$ and b we have $2<(d-v)/c_v\le4$ for all levels compared. The initial negative-tail price and its alternative are given by
$$
 G_1(d-v,c_v)=\frac{2}{d-v}\log\frac{d-v-c_v}{c_v}.
$$
For each first block j and input box the new gain $N_j$ is the integral of the increase in this function times the first price and $dv/v$. Use certified lower values for $N_j$ and $A_j$; the **only** extra change is $(N_j-A_j)_+$ on top of the old certified lower sum. The old coefficients in G used the initial upper minus exactly that certified sum, not an unknown exact optimum. Thus on each charged C box we may subtract the sum of these extra gains from G in an ordinary upper for K. No actual adaptive polynomial is inserted into $[W,W]$.

## 3. Real input boxes

Only the following disjoint subsets of C are used. Repeated factors are negligible by the power bound on true rough inputs. The weights below are the ordinary PNT densities, hence sufficient after the preceding upper transfer. All endpoints of exponent regions may be treated as null sets.

* Two primes, smaller exponent $x\in(a,h_0)$, where $h_0$ is the minimum h of the row. Their C weight is $\beta(x)=1/2$ for $x\le b$, 1 above b. Integrate $\beta(x)\,dx/(x(1-x))$. Use the smaller prime axis.
* Three ordered primes, $a<x<y<z=1-x-y$, $y>b$. Their C weight is again $\beta(x)$. Integrate $\beta(x)\,dx\,dy/(xyz)$ on retained interior cells. All three prime axes are available, and the choice can change between first-prime cells. The region is ordered once, not charged for each possible axis.
* Four primes, least exponent $x\in(a,1-3b)$, all others above b. Here $x<b$ for both rows, weight $1/2$. Use only the least axis. The mass per $dx/x$ is bounded below by
$$
         \frac{27(1-x-3b)^2}{24(1-x)^3}
$$
by the remaining triangle area, the unordered factor $1/3!$, and AM–GM on the other three exponents.

On input boxes not used take the unaltered old upper. With $h\ge h_0$, every selected input still has the stated weight in C.

## 4. Reproduction and rounding

Python 3 with NumPy, assertions enabled. Run verify_blocks.py, true_surplus.py and surplus_272.py. The first script replays [the bucket split](../../round25/repository/old_buckets.py) of the 3000 and 1400 grids. The two old totals in $2\cdot10^{15}$ units are 47904093522172 and 10057581539805; the final blocks above .225 have zero old gains. The same 54 buckets padded by zeros are used for the wider branch: no further prefix gains above .266 were counted in G.

The score array on $V=6000$ has the [R22 §3](../../round22/correlation/adaptive-cluster.md) directed construction. More explicitly $G_1$ has derivative in total level p
$$
 \frac{2}{(p-v)^2}\{s/(s-1)-\log(s-1)\},\qquad s=(p-v)/c_v .
$$
The braces are positive decreasing through 4. For a constant lower candidate and upper initial level the gain is therefore bounded **below** at the left v endpoint, and the harmonic factor uses the right. Take the lesser of the two affine lower bounds for each P candidate. The .25 corner lies on a grid point, so the upper envelope of the initial level is at most .625. In the wider branch the sentinel level .590 only returns zero gain when no new level exceeds .6. For $z=d-v$ the logarithm has positive odd expansion at $(z-2c_v)/z\in[0,1/2]$. Scale $10^9$, using 22 terms rounded down; $128$ units added before converting to the upper price cover power propagation ($<4/3$ units per power), all term divisions and the geometric tail. At most 30 cells per block are added before conversion from units of $1/(2\cdot10^{12})$ to the old bucket units. Every array sum and product fits signed 64-bit by the displayed script bounds; the last cell multiplications and rational comparisons are Python integer operations.

Use denominator V for x in the first and last cases. In the three-prime case use denominator 1000 and only include cells with $y_{\rm lo}\ge x_{\rm hi}, z_{\rm lo}=1-x_{\rm hi}-y_{\rm hi}\ge y_{\rm hi}$. The upper z for the reciprocal denominator is $1-x_{\rm lo}-y_{\rm lo}$. Thus each true term uses a lower volume, and the third axis ranges over two cells in this scale. At finite X the third exponent has an $O(1/L)$ correction, handled by the slack before the interior limit. The first and last volumes likewise use the largest denominators and smallest triangle. The directed results are:

| b | cells, by factor count | two | three | four | sum in $2\cdot10^{15}$ units |
|---|---|---:|---:|---:|---:|
| .266 | 1290 / 19315 / 348 | 5121883177306 | 7293230418022 | 15132335048 | 12430245930376 |
| .272 | 1296 / 18568 / 240 | 6031245693930 | 8647353358155 | 4977346549 | 14683576398634 |

This proves (1). The values for different b are alternative certificates, never cumulative. We do not charge any part of the resulting surplus twice.
