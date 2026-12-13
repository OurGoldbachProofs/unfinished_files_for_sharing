# R36 · Paying repeated tags on the genuine prime row

**Paper comparison only.** All hypotheses still needed are on the actual, undilated shift. We prove some positive lower bounds for the *excess multiplicity* on one-prime outputs, not for twin primes. With a finite choice of fixed bands the only still unpriced term uses one selected prime of size at most \(X^{2/5}\). The scale of that selected prime is not the level of an ordinary progression theorem.

## 1. Statement and exact bookkeeping

Use \(h=\pm2\), V, H, P, \(PP=[P,P]\), \(m,Y_a,C_a,c_a\) of [R34](../../round34/lead/short.md). Keep the two actual endpoints. Write \(x_p=\log_Xp\), \(b=1/10\), and choose fixed band starts \(a=r_1<\cdots<r_k\le1/3\), \(r_{k+1}=d\), \(d\in[.4,.5]\), \(d+2r_k\ge1\). As in [R35 single tags](../../round35/correlation/single-tags.md), form
\[
 B(n)=\sum_{i=1}^k Y_{r_i}(n)
            \sum_{\substack{p\mid n\\r_i<x_p\le r_{i+1}}}1,\qquad
 D=[B,C_b]-m(B)c_b .
\]
Primes, not prime powers, are tagged. Thus the uncentered term uses only \(p\) in the prescribed interval, \(P^-(n/p)>X^{r_i}\), and \(n+h\) an actual \(X^{.1}\)-rough composite. Our comparisons have the form
\[
                      \liminf (PP-D)>\text{allowance}.
\]
The proof uses the analytic inputs of [R35 same](../../round35/lead/same.md) with extra placements specified below. In the following table **all band starts are divided by 6000**; d is not divided. The column before credit is the lower estimate in this computation without §3; it is not an impossibility result. Entries in the last column are strict lower bounds.

| k | starts | d | before credit (approx.) | allowance |
|---:|---|---:|---:|---:|
|5|800,960,1164,1438,1855|.424|−.007678|.00015|
|6|800,933,1092,1295,1561,1888|.419|−.001027|.00604|
|9|758,866,954,1056,1176,1316,1484,1699,1924|.410|−.014459|.00515|
|12|716,826,890,959,1036,1123,1221,1332,1460,1616,1778,1944|.4055|−.031709|.00380|
|20|682,770,823,863,901,942,986,1033,1083,1137,1195,1258,1326,1400,1482,1575,1670,1768,1867,1967|.400|−.035659|.00137|

For example \(\limsup D\ge-.0013\) for the last **specific** test would suffice for infinitely many twins. This is not established; neither changing k nor changing d leaves D invariant.

Write \(S_d=C_d\) and \(R=B+S_d-C_a\). If the least exponent exceeds d the composite is in \(S_d\), which consists only of semiprimes. Otherwise only the band of the least exponent contributes to B. On that band let j be its number of distinct prime factors; the residual R equals \(j-1\). Every occurrence in R has the unique form
\[
  p q\mid n,\qquad r_i<x=x_p<y=x_q\le r_{i+1},\qquad p=P^-(n).
\]
Indeed p is determined by n and q can be any other prime in that band. Thus even three or more marks cause no overpayment. The exact identity is
\[
 PP-D=[Y_a,P]-[B,Y_b]+c_b m(B)-[S_d,P]+[R,P].                  \tag{1}
\]

## 2. The three previous prices

Put \(T(t)=t\omega(t)\) for Buchstab's function and let \(\rho\) denote Dickman's function. Set
\[
 L(a)=\frac{T(.6/a)-\rho(.6/a-1)}{.6},\quad
 u=1.00075,\quad \kappa=3.268322,\quad s_d=\log((1-d)/d).
\]
The first four terms on the right of (1) have liminf at least
\[
                          L(a)-u\,m(B)-\kappa s_d .             \tag{2}
\]
For the first we use the .6 lower price of [R35 same §1](../../round35/lead/same.md), now with the prime as input and cutoff \(a\le2/15\). Scale the cutoff and level together to \(\lambda a,.6\lambda\), \(\lambda=1-100\delta\), so the rescaled negative cutoff is still at most \(2/15\) even at the endpoint. The genuine prime uses HB3 and the same medium-axis choice \(\min(1/3,(u_{\rm HB}-\delta)/\lambda)\); one or two free long axes use [R5](../../round05/repository/prime-support-transfer.md). Any difference from the actual cutoff is a strip with a true least prime in \((\lambda a,a]\), of ordinary mass \(O_a(\delta)\). Its shifted prime cost is also \(O_a(\delta)+o(1)\) by the ordinary upper test through .2 at limiting level .6 with that least factor as the medium SW axis. Thus the strip disappears as required. The linear-sieve sum and difference formulas of [R35 caps §3](../../round35/lead/caps.md) give \(L(a)\), without continuing the small-ratio logarithm formula outside its domain.

For B apply the **upper** price on \(Y_{.1}\) of R35 same to each fixed prime-product box with its multiplicity. Every input has a fixed positive lower exponent \(a>.113\). The argument there still applies: take a true factor in \([2\delta,1/3+\delta]\) if possible, otherwise both true factors are long and the double HB3 argument applies. The coincidence of a sieve modulus prime with a true factor costs \(O_{\eta,a}(X^{-a})\) relatively after recombination at fixed presieve exponent \(\eta<a\). Exponent boundaries, powers and the possible extra factor on a limiting face cost zero by the fixed-box squeeze of [CI §3](../../round20/sieve/CI-folded.md). The upper coefficient less \(c_{.1}\) is below .000743 plus 1 by the directed replay of R35 same. For \(S_d\) apply [R20 test A](../../round20/correlation/folded-semiprime.md) with its [fourth change](../../round20/correlation/fourth.md): its smaller prime exponent is **above .4**, and \(10/3-.06501144<\kappa\). Freeze V in the same rectangles on both sides of that comparison. The ordinary mass is \(s_d\).

## 3. The extra payment and why it counts real occurrences

Restrict the above ordered pairs \(x<y\) to \(y<.16\). Put \(\theta(t)=\min((1+t)/2,1-3t/2)\). Use the greater of the following two *available* total levels:
\[
   D_1=\theta(y),\qquad D_2=\theta(x+y)\quad\text{only if }x+y<2/7.
\]
Set \(z=\max(D_1,D_2)-x-y\), omitting the second argument if unavailable. Use only \(z>2x\). Then
\[
 \liminf [R,P]\ \ge\
 \sum_i\int_{\substack{r_i<x<y<\min(r_{i+1},.16)\\ z>2x}}
       \frac2z\log\!\left(\frac{z-x}{x}\right)\frac{dx\,dy}{xy}. \tag{3}
\]
All chosen rows have \(a\ge680/6000\), so \(z/x\le(.625-2a)/a<4\). Work on compact cells with strict inequalities and one chosen level at a time. We are minorizing the survivor below p on \(n/(pq)\) against the prime \(n+h\). Keep the true small presieve and a negative large Rosser polynomial through primes strictly below p of limiting level z. In particular the main charge includes \(1/((p-1)(q-1))\), not two independent primality conditions; summing these gives the harmonic measure in (3). The price uses the valid lower function at ratio in \((2,4)\). The coincidence at \(p^2\mid n\), if sieving through p instead of strictly below it, is negligible, but we need not include p in the tail.

Here are the support checks for this use of [R26 §§1–2](../../round26/lead/two-slots.md). For a medium HB axis of exponent \(\nu\in[2\delta,1/3+\delta]\), the modulus slots \(X_1,Y,Z\) in exponent units must have \(X_1<\nu,\ 2\nu+Y+2Z<1,\ 2\nu+5Y+2Z<2\) with room for fixed losses. The negative list has the first square by \(z>2x\), and later square prefixes by the even cubics and descent. Thus it can be split across two capacities of its total level, using the standard descending rule.

* For \(D_1\) put q alone in slot 2. Remaining capacity \(w=(1-y)/2>1/3\). The remaining list starts at p and then uses the negative list. Its first square is \(2x<w\) by \(z>2x\); the subsequent square tests hold after p. Split it in slots 1 and 3. Indeed \(2w+y\le1,\ 2w+5y\le2\).
* For \(D_2\) put \(t=x+y,\ w=\theta(t)-t\). Then \(2w+t\le1,\ 2w+5t\le2\), and **\(w>t\)** by the strict cap \(t<2/7\). If \(\nu<w-50\delta\), put pq in slot 2 and split the tail in slots 1 and 3 with capacities \(\nu-\delta,w-\nu-49\delta\). Otherwise \(t>1/4\) for small slack; put pq in slot 1 and split the tail in the remaining capacity \(\nu-\delta-t\) there and \(w+t-\nu-49\delta\) in slot 2. They are positive on compact interior cells since \(w>t,\ w+t>4/7\). As in R26, \(\nu+w+t-49\delta<.97\) and \(5(w+t)-3\nu-245\delta\le2-95\delta\), by \(5(w+t)-3w=2\) in this case.

Use the same first-slot and tail reserve in the first placement, adjoining a small modulus of exponent below \(\delta/10\). Use upper endpoints for the selected group size and lower for its remaining capacity; in particular, when \(t<1/4\) an equivalent conservative implementation takes \(w=\min((1-t_{\rm high})/2,1-5t_{\rm high}/2)\) before subtracting slack. The limiting levels in (3) follow by refinement. The two labels are the largest selected primes; assign all other positions on dyadic witnesses before the comparison separations of [R2 §4](../../round02/repository/pascadi-upper.md). The recombined modulus determines the marked pair. With no medium axis use R5's one-free-axis case or the [R19 §4](../../round19/lead/balanced-axis.md) two-free-axis Weil calculation at total level at most \(5/8\). The unsigned-list errors for the true small presieve are thus covered too. Take X first, then small-presieve accuracy, slack and compact cell exhaustion, as in CI. Unused pairs have nonnegative contribution by the exact multiplicity identity. Neither an arbitrary-modulus \(5/8\) estimate nor an unweighted two-prime lower bound is used.

## 4. A bound on how far the same price rule can compress the bands

This statement is about (2) plus (3), **not all conceivable tests**. At \(d=.4\), \(680/6000\le a\le2/15\), and fixed \(\kappa\) as above, it takes at least **12 bands** to get positive allowance by this rule, even using \(u=1\) in place of 1.00075 and \(1+c_a\) for \(L(a)\). The latter is generous by the linear lower function's monotonicity, comparing with the mean of the upper and lower at ratio \(1/a\). We do not claim 20 is optimal.

Indeed \(m(B)=c_a-s_d+m(R)\) exactly. In the ordinary mass of R the integrand, with the same \(dx\,dy/(xy)\), is \(\omega((1-x-y)/x)/x\) if \(1-x-y>x\) and zero otherwise. This follows by distinguishing p,q, leaving a nonempty x-rough remainder. Each price (3) is at most this density by the same lower-function comparison at ratio \((1-x-y)/x>z/x\). Thus we may discard arbitrary pieces of the unpaid ordinary mass to lower-bound that loss. The grant for the full test, before loss, is at most
\[
             1-(\kappa-1)\log(3/2)<.0803 .
\]
Keep pairs in each common band in \([2/15,1/3]\), further splitting a band at \(1/7\) if necessary. The remainder is nonempty except at a null corner. Recall \(\omega(t)\ge.5\) for \(t\ge1\) and \(\omega(t)\ge.55\) for \(t\ge7/3\). The latter follows from concavity of \(1+\log(t-1)-.55t\) on \([7/3,3]\), the slope bound .5 on \([3,10/3]\) for \(t\omega(t)\), and induction by delay thereafter. For \(x\le.2,\ y\le1/3\) the argument is at least \(7/3\).

On \(2/15\le x<y\le1/7\), \(z\le1-5x\) because \(t=x+y\ge4/15\) and \((1-3x)/2\le1-5x\). Hence \(z/x\le2.5\), and the payment times x is at most \((4/5)\log(3/2)\). The outstanding density times x is greater than .225. For \(x\ge1/7\) there is no payment since \(x+y\ge2/7\) and \(D_1\le3x+y\). Use .55 on \([1/7,.2]\), .5 beyond that. Denote these three lower values by \(w(x)\). They are nonincreasing **within** each piece separated at \(1/7\). Thus within each of the at most \(k+1\) resulting intervals I the unpaid density, including \(1/(xy)\), is at least
\[
       \frac{w(x)}{x^2 y}\ge
           \frac{\sqrt{w(x)w(y)}}{x^{3/2}y^{3/2}}\qquad (x<y).
\]
The ordered integral is at least half a square. Sum these bounds and use Cauchy to obtain a total loss at least
\[
 \frac1{k+1}
 \left(\sqrt{.45}\,(\sqrt{15/2}-\sqrt7)
      +\sqrt{1.1}\,(\sqrt7-\sqrt5)+\sqrt5-\sqrt3\right)^2
             >\frac{.9919}{k+1}.
\]
This excludes \(k\le11\) on the specified ledger, without any assertion that the true integer discrepancy is negative.

## 5. Directed replay

Run **py -3 -B repeated_credit.py** with assertions enabled, standard Python 3. All decisions are rational or integral; the floating displays are diagnostics only.

* For T take right numerators and left denominators in \(T'(t)=T(t-1)/(t-1)\), starting at \(T=1\) on \([1,2]\), mesh \(1/120000\). Compute \(L(a)\) below using \(T(s)-\rho(s-1)=2\sum_{j\text{ even}}T_j(s)\), \(s=.6/a<6\), where \(T_1=1\) and \(T_j'=T_{j-1}(t-1)/(t-1)\) past j as in [R35 caps §3](../../round35/lead/caps.md); only \(j=2,4\) are needed. Use left numerators, right denominators, and round the evaluation point down. For \(m(B)\) use the integral of \(T((1-x)/r_i)/(x(1-x))\) over each band, now ending at d. On \([i/N,(i+1)/N]\), \(N=600000\), round the argument up at the left endpoint, and use \(i(N-i-1)/N^2\) below the denominator. These grids round outward at scale \(10^{14}\).
* In (3) select interior cells with mesh \(1/R_0,\ R_0=24000\) and integer lower indices \(i,j\) for x,y, upper indices \(I=i+1,J=j+1\). Omit adjacent or tied cells. In units \(1/(2R_0)\), bound \(D_1\) below by \(R_0+j\), \(D_2\) by \(\min(R_0+i+j,2R_0-3(I+J))\) when \(7(I+J)<2R_0\). Use the larger available lower value minus \(2(I+J)\) to obtain r. Use only \(r>4I\); the lower price increases in z up to \(z/x=4\) and decreases in x. Evaluate the log from below at \(r/(2I)-1\) by positive atanh terms through degree 13. The harmonic rectangle costs are rounded down using \(1/(IJ)\) including the two widths. For \(s_d\) take an upper atanh sum with geometric tail. The last comparisons of §4 use integer square roots.
