# R93r-C · A two-corner charge on the third position, averaged before pricing the true smallest prime

Paper estimate for **p prime and p+2** on the same sample as [R93r-A](lean-triangle.md). Assumes (1) there **as stated**, not the tighter mesh argument in §5. Other inputs as [R93r-B](switch.md). We change one numerical integration of a lower-tail improvement and the switch point. No new distribution statement is used, no Lean run, no twin lower bound or priority claim.

## 1. Lower-sieve slope through ratio 6

Write \(G(x,v)=e^{-\gamma} f(x/v)/v\), f the dimension-one lower linear-sieve profile, zero at ratios \(\le2\). Here G denotes this function only, not the triple events. The derivative for \(s=x/v>2\) is \(2c(s)/x^2\). Use [R73 §2](../../round73/lead/ratio-five.md), now extending through **6** since the upper profile \(F(s-1)\) uses the same explicit first integral through \(s-1=5\):
\[
 c(s)=\frac{s}{s-1}-\log(s-1)
  +1_{s\ge4}\left(\frac{s}{s-1} I(s-2)
             -\int_4^s\frac{I(t-2)}{t-1}\,dt\right),
\qquad I(b)=\int_2^b\frac{\log(v-1)}v\,dv.
\]
Indeed \((sf(s))'=F(s-1)\). This is the derivative bracket, not the profile itself. It is nonincreasing by \(c'(s)=e^{-\gamma}sF'(s-1)/2\le0\) on the corresponding branches. Retain no price beyond 6, using monotonicity of f.

Use \(s_i=2+i/K,\ K=512,\ 1\le i\le 4K\). The nonnegative integers \(c_i\) are running minima of lower bounds for \(M c(s_i)\) rounded down, \(M=10^5\), with \(c_{4K+1}=0\). [cusp93.py](cusp93.py), lower6(), computes log bounds by 24 positive atanh terms and the geometric remainder starting at power 49. For I and its outer integral, use composite trapezoids of width \(1/K\), directing each value to units \(10^{-15}\). For \(f_0(v)=\log(v-1)/v,\ 2\le v\le4\), we have \(|f_0|\le1,|f'_0|\le1, |f''_0|\le2\) by differentiation. The function \(I(t-2)/(t-1)\) on \([4,6]\) therefore has second derivative bounded in modulus by \(1/3+2/9+4/27<1\). At the j-th step add/subtract \(2j/(12K^3)\) to enclose I; integrate its upper endpoints for the outer integral, adding \(j/(12K^3)\). Only a lower bound is needed for c. The entries at 4,5,6 are 23472,3284,310. For \(d>A\ge2v\) the resulting gain is at least
\[
 G(d,v)-G(A,v)\ \ge\ \frac2M\sum_{i=1}^{4K}(c_i-c_{i+1})
           \left(\frac1A-\max\left(\frac1d,\frac1{s_i v}\right)\right)_+ .
 \tag{1}
\]
If no offer beats A the gain is zero, and the expression on the right is still a valid lower bound for \(0<d\le A\).

## 2. A cellwise expectation inequality

Use the genuine input prime exponent u, and three ordered mark exponents \(p>q>r\) of the opposite endpoint. In this section p is a **mark exponent**, not the prime output. Take \(S=p+q+r\),
\[
 B=\max(.6,\theta(p+q)),\quad
 A=\max(B-S,2r),\qquad
 \theta(t)=\min((1+t)/2,1-1.5t).
\]
The A in (1) can be taken to be this upper parent residual exactly as in [R74 §3](../../round74/lead/two-prices.md). The third position has negative sign; the old negative term is absent when its lower sieve is zero. Any improvement above A can be taken on precisely the region on which it is positive. We only use offers of [R71 §2](../../round71/lead/three-slots.md) through the [R93r-B §2](switch.md) extension. In particular the existing fourth-position upper enclosure contains every choice here.

On a product cell in \(p,q,r,u\) take the **uniform** law independently in the four real intervals. Subscripts - and + on exponents denote lower and upper endpoints; a bar denotes midpoint. All p,q,r widths equal \(1/R,\ R=6000\). The u cells are \([l/1000,(l+1)/1000]\), \(278\le l\le304\), cutting the last one at .3045. First construct \(A_0\ge\mathbb E A\).
* Let \(B^+=\max(.6,\min((1+p_++q_+)/2,1-1.5(p_-+q_-)))\); \(B^-\) is .6 or the smaller endpoint value of \(\theta\), whichever is larger.
* If \(B^--S_+\ge2r_+\), use \(A_0=\theta(\bar p+\bar q)-\bar S\) when both endpoint values of \(\theta\) are at least .6, and \(B^+-\bar S\) otherwise. The first case uses concavity. If \(B^+-S_-\le2r_-\), use \(A_0=2\bar r\).
* Otherwise use
\[
 A_0=\tfrac12\{\max(B^+-S_+,2r_+)+\max(B^+-S_-,2r_-)\}.
\]
Indeed replace B by \(B^+\) and majorize the convex function \(\max(B^+-S,2r)\) by the chord in S and then the chord in r. The two endpoint populations both have marginals \((1/2,1/2)\). The larger average pairs smaller S with smaller r: the maximum of two numbers is submodular in those two numbers. This proves the stated bound even though S contains r. The same observation will control the new price.

For a permissible offer D we construct an affine lower residual \(\widetilde d\le D-S\), with enclosing extremes \(d_-\le\widetilde d\le d_+\) and mean exactly \((d_-+d_+)/2\). Here a formula for D need be admissible as a new level **only where \(D-S>A\)**. Use:
1. Slot 2: take \(t=S,p+r,q+r\), \(D=\theta(t)\). Use the endpoint chord of \(\theta\) in t and subtract S. Its t-slope is at most one, so \(d_+=\theta(t_-)-S_-,\ d_-=\theta(t_+)-S_+\).
2. Slot 3: take \(t=p,q,r\), \(D=C(u+t)\) with \(C(x)=\min(1-x,.4+.6x)\). Use the endpoint chord of C in \(u+t\). From the **larger** endpoint value subtract \(S_-\) to get \(d_+\); from the smaller subtract \(S_+\) for \(d_-\). Both bounds and the midpoint equality hold without an independence assumption on \(u+t,S\).
3. Slot 1: take t any two marks or all three with \(t_+\le u_-\), \(D=.625-u+t\). We use \(d_+=.625-u_-+t_--S_-\), \(d_-=.625-u_++t_+-S_+\), since only the omitted labels are charged in \(S-t\). Among available groups take the largest lower sum (the triple first if admissible). Endpoints of equality are null in the limiting integrals.

Choose the offer maximizing \(d_-+d_+\) among those just tested. Using only one of the offers is legitimate, regardless of optimality. Discard the cell if \(d_-\le0\). Where the selected offer is not a strict improvement use the unchanged parent. For slot 2 an improving offer implies \(.2<t<4/15\), for slot 3 it implies \(1/3<u+t<.4\); the residual tests and actual placement follow exactly as before. Work first on compact strict comparisons, taking X to infinity before removing margins. No assumption about monotonicity of the underlying pointwise Rosser polynomials is used.

The function \((d,r)\mapsto\max(1/d,1/(s_i r))\) is separately convex and submodular: for \(a\le b,\ c\le e\), \(\max(a,c)+\max(b,e)\le\max(a,e)+\max(b,c)\), and both reciprocals reverse order. Its expectation at \((\widetilde d,r)\) is at most the average on opposite corners \((d_+,r_-),(d_-,r_+)\), by the two chords as above (a constant coordinate needs no interpolation). Also \(\mathbb E(1/A)\ge1/A_0\). Using \((x)_+\ge x\), retain just indices
\(i>i_0=\max(0,\lfloor K A_0/\bar r\rfloor-2K)\). The **mean** of the actual improvement on the cell is therefore at least the positive part of
\[
 \frac1M\left\{\frac{2c_{i_0+1}}{A_0}
           -P(d_+,r_-)-P(d_-,r_+)\right\},\quad
 P(d,r)=\sum_{i>i_0}(c_i-c_{i+1})\max(1/d,1/(s_i r)).
\tag{2}
\]
Drop any cell with \(A_0\ge6\bar r\) or \(A_0\ge .625-\bar S\); such dropping never needs a claim that the actual gain is zero. The p,q,r harmonic measure is restored by multiplying by the three cell widths divided by the three **upper** endpoints, valid since the actual gain is nonnegative. Keep the u-average uniform for now.

## 3. Directed arithmetic and the density on u

[Cusp93.cs](Cusp93.cs) uses zero-based c, so cost[i] is \(c_{i+1}\). Use integer lower indices \(R/40\le r<R/8,\ r<q<p<R/5\), now writing p,q,r for the indices; all omitted cells have nonnegative improvement. Equality of indices is simply not used. In units \(1/(20R)\), end1,end2 hold \(d_+,d_-\), A holds \(A_0\), all exact since R is a multiple of 2000 and the half-sums are even before division. The test end1+end2≤2A discards further cells. A single-offer comparison on a cell with zero contribution needs no assertion of optimality.

For integer \(D'=20R d\) and an integer r endpoint (r or r+1), split P in (2) after index
\[
 j=\operatorname{clip}_{[i_0,4K]}
       \big(\lfloor(KD'-1)/(20r)\rfloor-2K\big).
\]
The first part is a prefix difference of weighted ceilings of \(40RQK/((2K+i)20r)\), the rest just \(c_{j+1}\lceil40RQ/D'\rceil\), with \(Q=10^{10}\). This implements twice Q times an upper bound on P. Use a floor in the positive credit, take the positive part, divide down by \(2(p+1)(q+1)(r+1)\). The final unit is \(1/(QM)=10^{-15}\). In this run \(KD'<4\cdot10^7,\ 40RQK<1.23\cdot10^{18}\). Prefix entries are at most \(2M\lceil40RQ/(40r)\rceil\); in Pay the used ends satisfy end1−end2≤200 (the three mark widths contribute 60, a slot 2 chord at most 90 extra, a slot 3 chord at most \(20(6+1)=140\) extra, a slot 1 offer at most 120 extra), and end1+end2>2A, so each is at least 5800; the terminal products fit signed long. Credit is bounded by \(4M\lfloor40RQ/(40r)\rfloor\). Cumulative monetary sums are checked for overflow. The certificates list 2,145,843,923 cells with positive delta before the last division.

Let \(f_*(u)\) be the third-position improvement integral using the best of the eligible choices (always including the unaltered choice). This is a limiting sieve price via fixed common refinements, not a pointwise inequality in the original integer variable n. The R74 third-position entry \(a_l\), extended to 278 in R93r-B, is a **uniform** lower bound for \(f_*(u)\) on the u cell J. The new entry \(b_l\) is a lower bound for its **uniform average** on J, not a pointwise bound. Thus the further credit over the already charged price is at least
\[
 \int_J w(u)(f_*(u)-a_l)\,du
 \ \ge\ |J|\inf_J w\,(b_l-a_l)_+ .
\tag{3}
\]
No old and new third-position gains are added on top of each other. Only the pointwise better option is used, with the same fourth-position lower credit irrespective of which wins (R72 §2). The separate R86b term is unchanged.

For true two-prime inputs take \(w_2=1/(u(1-u))\) on cells 278 through 304, stopping at .3045 even when beta is larger. For true triples take \(w_3=w_2\log((1-2u)/u)\) on 278 through 284 only: the interval [.285,2/7] receives no **extra** credit. These are the decreasing ordinary densities in [R93r-A](lean-triangle.md), so the right endpoints suffice. Bound the log below by \(\sum_{n=1}^{24}z^n/n\) at \(z=(1-3u)/(1-u)\). The resulting two increments exceed .00034656283065 and .00002268642130, respectively; the combined rational sum exceeds .00036924925196.

## 4. Ledger and direction

Let \(N_\beta\) count \(X<n\le2X\), \(p=n-2\) prime, \(P^-(n)>X^\beta,\ \Omega(n)\le2\), and let \(H=\mathfrak S X/\log^2 X\) with \(\mathfrak S=2\prod_{\ell>2,\ \ell\ {\rm prime}}(1-1/(\ell-1)^2)\). Start at the same [R75](../../round75/lead/rolling.md) lower input .91644309296. Take \(c=.278\) in (1) of [R93r-B](switch.md). The strip costs <.29829004281918; the two lists on \((c,.279]\) cost together <.02351769868226 at the old K of §2 there. Above .279 use the two separate old prices (2) of R93r-A to \(2/7\) and beta respectively; for the remaining triples use exactly [the source](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/ThreePrimeSwitchLoss.lean#L8-L11) as in R93r-A §§1–2. Namely \(U=\lfloor2X\rfloor,\ Y=\lfloor X\rfloor-2\), \(rs^2<rst\le U\) for distinct increasing prime factors of n, \(r^7\ge U^2\); debit 3/20, since \(U-Y=X+O(1)\). Use an arbitrarily narrow fixed right neighborhood of \(2/7\) then shrink it to cover the transition. Repeated factors are negligible. This ledger before (3) gives −.00033775411731… at .3045 and −.00036827772682… at .304502. After (3), strictly,
\[
 \boxed{\displaystyle
 \liminf_{X\to\infty}N_{.3045}/H>.00003149,\qquad
 \liminf_{X\to\infty}N_{.304502}/H>.00000097.}
\]
At .304501 the lower bound exceeds .00001623. At .304503 this particular ledger is negative. Only **p+2**, not the reversed sample, uses the source; and the surviving second endpoint need not be prime. No Lean build or formalization of this deduction is asserted.

Reproduction: py -3 -B cusp93.py --replay recompiles the project mesh in memory and compares every row, checking the C# file SHA256; ordinary mode takes the stored rows. Both use the rational R93r-B and A enclosures and recompute the directed slope constants. Neither requires experimental scripts or external repository execution.
