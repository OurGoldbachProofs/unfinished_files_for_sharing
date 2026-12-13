# R28 · Positive terms behind previously rejected pairs on the genuine .265 rows

**Paper deduction.** With \(P,F,G,Y,[\, ,\,],m,H\) and analytic inputs as in the [R27 common lower test](../../round27/correlation/axis-lower.md), we obtain
\[
       \liminf [A,Y],\ \liminf [Y,A]\ >.8801951\,m(A)
                    \qquad(A=P\ \text{or}\ F).                           \tag{1}
\]
In particular \(m(P)=1,\ m(F)=\log(147/53)>1\). Smooth nonnegative weights of integral one are allowed, and the inequalities also hold for the sharp dyad by minorization. This improves a genuine prime-versus-rough count, **not** a lower bound for two primes. It does not claim the same price on G alone or an arbitrarily restricted subset of F.

## 1. A genuinely unused root of the expansion

Use the lower-test construction of [R15](../../round15/lead/two-mark-gate.md), [R16](../../round16/repository/third-mark.md) and [R27](../../round27/lead/endpoints.md) at the price \(L_0=.8767367\). Letters \(u,v,w\) denote exponents to base X of descending distinct selected primes \(q,p,r\) of the Y-side integer n. Consider only the strict interior
\[
           1/7<u<1/5,\quad v<u,\qquad (1+u)/2<u+3v<.6.              \tag{2}
\]
In particular \(2/15<v<.15\), \(u+v<.35\). The first mark q was in the subtraction of the true least q from the \(1/7\)-rough survivors. In the upper estimate for its survival-below-q test, p falls below the cutoff \(\min(u,(1-u)/4)\) but **fails** the first cubic. Hence the original lower bound omits this positive term. All previous second-, third- and fourth-position credits were inside \(u+3v<B_0(u)=\max(4/7,\theta(u))=(1+u)/2\) here. We take no such credits in (2).

Let the common small presieve be the **true** indicator \(I=1_{P^-(n)>X^\eta}\) before doing comparisons; all labels used in the large lists are above it. One may apply R27's two brackets to evaluate the old expansions with I, by [CI §§2–3](../../round20/sieve/CI-folded.md) and the unsigned-list estimates there. This keeps their limiting coefficients: the normalized presieve error is \(O(\Delta_K\eta^{-O(1)})\to0\) in those successive limits. In particular no claim about the least prime of n is made after replacing I by a signed approximation. For each (2) one can use the omitted true term, times I, with weight one:
\[
                 1-\sum_{r\mid n,\ X^\eta<r<p}
                       1_{\text{no large prime below }r\text{ divides }n}.
                                                                    \tag{3}
\]
The initial 1 is on \(qp\mid n\). The negative summands on the right are on \(qpr\mid n\). The equality with survival below p is just the least-factor identity on those divisors. Omitting any whole (2) remains legal. These positive terms were omitted separately inside the original subtracted majorant, not discarded globally after an averaging inequality.

For prices put \(x=.6-u-v,\ S_3=u+v+w,\ t=v+w\). Evaluate (3) against the **formal** lower tail at residual level x through v, expanding that tail at its first selected prime r. The formal tail has ordinary mean, with local shift factors normalized, of
\[
                   g(x,v)=\frac{2}{x}\log\frac{x-v}{v} .
\]
Indeed \(2<x/v<3\) and the [R15 §3](../../round15/lead/two-mark-gate.md) first-failure equality applies to the factorized means. This is a reference **mean only**. We do not claim that every modulus in this formal list is transferable. The constant 1 in (3) is transferable with q in slot 2 and p in the other two free slots by \(2v<(1-u)/2\); the remaining terms are covered below. For each \(w<v\) the reference upper list after r has remaining level \(x-w\), through w. With \(t>4/15\) one has \(w>4/15-.15\) and \(1<(x-w)/w<3\); its price is exactly \(2/(x-w)\). With \(t\le4/15\) we keep the reference list, so no formula on that piece is needed. Harmonic factors \(du/u,dv/v,dw/w\) are kept separately. All statements about nominal levels use the fixed margins, cell limits and order of limits in §2 below.

## 2. Distribution on the retained upper lists

On \(t\le4/15\) take total level \(D=.6\). For \(t>4/15\) the proposed level is \(D=1-3t/2\), but use it **only** if \(D>S_3+w\); §3 describes the actual choice. For either case with a list we have
\[
          .55<D\le.6,\quad S_3+w<D,\quad t\le 2(1-D)/3.
\]
The last strict support test \(S_3+w<D\) holds on the first piece by \(w<v,\ u+3v<.6\). Below r take the positive Rosser list at remaining level \(D-S_3\). Its descending exponents satisfy all square prefixes, by the odd cube tests.

There is one simple detached case. On the first piece if \(.2\le u+w\le4/15\), reserve \(q r\) in slot 2 and use \(x'=.6-u-w\ge1/3\) on p and the positive tail. The first square holds since \(u+w+2v<.6\). The two inequalities are \(2x'+u+w\le1,\ 2x'+5(u+w)\le2\). Use the [R26 two placements](../../round26/lead/two-slots.md) if the axis is within the reserve of \(x'\); there \(5(.6)-3x'\le2\) and \(x'-(u+w)\ge1/15\). This handles the whole interval with the fixed distribution slack.

In all other cases each upper suffix exponent is at most \(1/15\). Indeed if \(u+w<.2\) then \(w<.2-1/7\); if \(u+w>4/15\) then \(S_3>.4\) and the first upper cubic leaves at most \((D-S_3)/3<1/15\). The entire second piece has \(u+w>v+w>4/15\).

We give the full allocation for any medium SW exponent \(\rho\) up to \(1/3\), permitting \(1/3+O(\delta)\) with the margins below. Take the first capacity \(\rho\) and the remaining capacity \(R_0=D-\rho\). We want the second slot capacity y and third \(R_0-y\) subject to
\[
      y_-=2D-1\ \le y\le y_+=2(1-D)/3 .
\]
These imply \(2\rho+y+2(R_0-y)\le1,\ 2\rho+5y+2(R_0-y)\le2\). In particular \(y_+-y_-\ge1/15\), \(R_0>y_-\), and \(2t<S_3+w<D\). Put the first three exponents into slots with the following assignments. Empty entries are zero; any sum indicates a common group.

| case | first | second | third |
|---|---:|---:|---:|
| \(\rho\ge t\) | \(v+w\) | \(u\) | 0 |
| \(\rho<t,\ \rho\ge u\) | \(u\) | \(v+w\) | 0 |
| \(\rho<\min(t,u),\ \rho\ge w\) | \(w\) | \(u\) | \(v\) |
| \(\rho<w\) | 0 | \(v+w\) | \(u\) |

The first load is at most \(\rho\); the other two sum to at most \(R_0\). For row one use \(D-1/3>.216\); for row two use \(2t<D\); for row three use \(2u+v<.55\); for row four use \(S_3+w<D\). Second load is at most \(y_+\). Third load is at most \(R_0-y_-=1-D-\rho\); this is immediate for rows one and two, and \(\rho<u<.2\) in the others.

First append the remaining list greedily into **two** bins (first and combined remainder) using its square prefixes and the total budget D. In the combined bin, if the second load is below \(y_-\), move suffix items there until reaching \(y_-\) or running out. Overshoot is at most \(1/15\); if short, use \(y_-\) as a virtual capacity. Otherwise use the attained second load as capacity y. All remaining items fit the third slot: on reaching the target this follows by the combined budget, and in the short case by the initial third-load bound. No unproved three-slot greedy rule is used.

For precision one may work at scale \(\lambda=1-100\delta\), dividing the large exponents by \(\lambda\), using \(\rho=(\rho_{\rm true}-\delta)/\lambda\) for the allocation, and multiplying back. This leaves the two tests at most \(\lambda+2\delta,2\lambda+2\delta\) and permits the extra small modulus of exponent \(\le\delta/10\) in slot 1. For each compact cell take lower levels, with the maximum exponents for the selected labels, and shrink the cell and slack so that the displayed strict inequalities persist. The non-strict cap \(t\le y_+\) on the second piece is maintained by defining D there from the scaled upper endpoint of t. For the detached case take a limiting level on each side of any equality surface; all relevant boundaries have zero volume. In particular all \(w\) arbitrarily near zero are covered when \(\eta\) shrinks: the last placement has uniform margin there or lies on a strip isolated before the cutoff. On any narrow transition strip one can take the smaller of the adjacent admissible exponents, approaching the common value. In the first piece the levels below the fixed positive transition \(4/15-v\) can be chosen independent of w, so the reference list there is literally the same list with the same reduced level; no \(dw/w\) error at zero is paid.

The other parts of [R27 §§2–3](../../round27/correlation/axis-lower.md) apply as stated: boundedly many selected positions above fixed presieve, Fourier separation of comparisons, finite product boxes, rough HB3 on the appropriate long axes, and the rectangular Weil argument when there is no medium axis. Total levels are at most .6 for this addition. The small-presieve approximation is applied only to accepted arithmetic expansions, after the pointwise choice (3). For each fixed auxiliary cutoff the terms are bounded combinations of the same divisor-list sums: q and p are the two largest selected primes and r the next one. The old and formal means use the same local normalizations. These estimates hold with either sign of shift.

## 3. The exceptional triple is paid in reverse, not by a fictitious slot

For \(t>4/15\) put
\[
     T=1-u-\tfrac52 v,\qquad
     U(w)=\min\left(\frac{2}{T-5w/2},\frac{19}{10w}\right).
\]
The first denominator is \(D-S_3>0\), since \(u+5v<.9\). If the first price wins, then \(D-S_3\ge20w/19>w\), so §2 applies and the upper-sieve ratio is at most the reference ratio, below 3. The ordinary price really is \(2/(D-S_3)\), not an extrapolation through zero. Choose the comparison on fixed cells of the label region.

When the second price wins keep the true negative summand of (3). In combination with I, r is now the **least** prime of n, which is the reason for the true presieve convention. The single mass of this labelled input is
\[
       \omega((1-S_3)/w)\ \frac{du\,dv\,dw}{u v w^2}.
\]
Use the fixed-prime-box argument of [R27 dual failure §2](../../round27/repository/dual-failure.md). Here \(w>4/15-.15\), and \((1-S_3)/w>3\) since \(u+3v<.6\) and \(w\le v<.15\). Thus \(\omega\le.57\) by that note. Apply the ordinary positive .6 upper test through .2 on the opposite endpoint, which dominates either P or F. The true axis r has exponent between .116 and .15, is SW, and is covered by [CI §3](../../round20/sieve/CI-folded.md) for this unaltered positive list. This costs at most \((10/3)\cdot.57=1.9\) times \(du\,dv\,dw/(u v w^2)\). It is at most this charge **times \(m(A)\)** since \(m(A)\ge1\). This last step is why (1) does not follow for G. Repetitions in this actual rough mass have power-saving cost. Distinct choices of q and p are paid with their true multiplicities.

The resulting additional lower price per \(m(A)\), on any accepted (2), is
\[
 \frac{du\,dv}{u v}\left[
   \frac2x\log\frac{x-v}{v}-
    \int_{4/15-v}^{v}
        \left(U(w)-\frac2{x-w}\right)_+\frac{dw}{w}
                         \right].                                      \tag{4}
\]
Indeed only the actual negative terms differing from the formal reference on that compact w-range need to be charged. The formal reference is used by adding and subtracting the **ordinary limiting coefficients**, not by applying a discrepancy estimate to the unpayable terms. Ignore a negative bracket in (4) by not adopting that pair. This proves a lower bound, not an equality of shifted densities.

## 4. Integer replay

Run [rejected_gain.py](rejected_gain.py) with Python 3 and assertions. On a grid of denominator 24000 write \(u\in[u_0,u_1]\), \(v\in[v_0,v_1]\). Retain only boxes strictly inside (2). Use \(x_-=.6-u_1-v_1,\ x_+=.6-u_0-v_0,\ T_-=1-u_1-5v_1/2\). The initial price is increasing in x for these ratios and decreasing in v, so evaluate at \(x_-,v_1\). For the loss use the larger integrand with \(T_-,x_+\), clipped at zero. Set
\[
 a_0=4/15-v_1,\qquad
 b_0=\max(a_0,\min(v_1,19x_+/39)),\qquad
 c_0=\max(a_0,\min(b_0,38T_-/135)).
\]
For \(w\ge a_0\), \(T_--5w/2\le x_+-w\); the competition with \(1.9/w\) cuts at \(19x_+/39\), and the two upper prices cross at \(38T_-/135\). Consequently the loss is at most
\[
 \frac{2}{T_-}\log\frac{c_0(T_--5a_0/2)}{a_0(T_--5c_0/2)}
 +\frac{19}{10}\left(\frac1{c_0}-\frac1{b_0}\right)
 -\frac{2}{x_+}\log\frac{b_0(x_+-a_0)}{a_0(x_+-b_0)} .
\]
Round up the first two and down the last. All logarithms have argument in \([1,3]\); the 26 positive odd terms through degree 51 use scale \(10^{15}\), power contraction at most \(1/4\), and an outward allowance of 128 units, enough for the divisions and geometric tail. Use right endpoints in the harmonic u,v denominator. Of 134,980 interior boxes 120,351 pay, with total extra price at least \(3458420006558/10^{15}\). Added to .8767367 this proves (1).
