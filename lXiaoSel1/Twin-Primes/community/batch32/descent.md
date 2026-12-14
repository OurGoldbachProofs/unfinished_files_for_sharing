# Returning a quotient cutoff to the true least prime

A local paper bound on the **upper side**, not another lower bound for a sufficient statistic. All inherited arithmetic inputs retain their paper status. No publication or formal verification.

## 1. True rows, both signs separately

Fix \(h=2\) or \(h=-2\), \(X<n\le 2X\), and put
\[
 H=2\prod_{\ell>2,\ \ell\ \mathrm{prime}}\left(1-\frac1{(\ell-1)^2}\right)X/\log^2 X,\qquad
 [f]=H^{-1}\sum_n f(n)1_{\mathbb P}(n+h).
\]
For \(c=1/V,\ V=50,60,75\), take \(I=(c,1/7]\). Write \(V_j(I)\) for the bracket of
\(F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\)
on squarefree n with exactly j prime factors and \(\log_X P^-(n)\in I\).
The quantity to bound is \(U=V_2(I)+V_3(I)\), the **whole left part** of [batch 31's remaining \(R_c\)](../batch31/README.zh.md). For j=2,3 the respective weights are
\[
 D_2(x)=4x(1-x),\qquad D_3(x,y,z)=8xy-2(1-2z)_+^2
\]
at ordered exponents to base n. Use \(x=\log_Xp\) for the true least prime p. For triples \(n=pqr,\ p<q<r\), put \(u=\log_{qr}q,\ t=\log((1-u)/u)\); in limiting expressions \(y=(1-x)u,\ z=(1-x)(1-u)\). The compact box estimates below justify the \(o(1)\) changes from base n to X and replacing the support by \(0\le t\le T=\log((1-2x)/x)\). Thus
\[
 \rho_x(t)=D_3/D_2=2u-\frac{(2x+2(1-x)u-1)_+^2}{2x(1-x)}.
\]

Use the following two old inputs **on their precise supports**:

* The pair and triple measures *without F* in limiting ordinary coordinates \(d\xi=dx/(x(1-x))\) and \(d\xi\,dt\) have densities at most \(K=3.243310\), by [R94d §2](../../round94/literature/least-low.md) and its compact-product inputs. Here no p is selected by an arbitrary weight. Fixed null boundaries cost nothing by covering them with thin ordinary boxes and using the same caps.
* Optionally on \(x\le x_0\) use [R96-L2 §3 (3)](../../round96/literature/integer-tv.md), with \(x_0=1/21\) for Maynard I, \(1/19\) or \(1/15\) for the respective Li v2 preprint inputs I or II. Its positive price \(C_F=4.563423663\) on \(F(n/p)_+\) gives an upper price for the **same** pair atom with coefficient 1 and triple density with coefficient \(f(t)=4u(1-u)\), since the other terms on the quotient are nonnegative after clipping. This is not a pointwise majorant by the *signed* \(F(n/p)\). Taking \(x_0=0\) omits this input.

For a true p in I let
\[
 \sigma_p=\frac1{(p-1)(1-x)},\qquad M_p=[1_{n=pq,\ q\ \mathrm{prime}}],\qquad m_p=M_p/\sigma_p.
\]
Since x is small, p is automatically least in these pairs. We have \(\sum_{p:x\in E}\sigma_p\to\int_E d\xi\) on fixed subintervals E. For finite counts let \(A_p(t)\) be \(M_p\) plus the bracket of the indicated triples with parameter at most t. Use only \(t\le T\), ignoring vanishing boundary terms. An upper price B per p in what follows means
\(\sum_p(A_p-B(x)\sigma_p)_+=o(1)\), not a relative estimate for each p.

## 2. The returned strip

Put
\[
 d=.6-x,\quad C=d/(1-x),\quad \ell=\max(.2-x,d/4),\quad s_0=d/\ell,\quad
 k_s=\frac2C\left(1+\int_3^s\frac{\log(w-2)}{w-1}\,dw\right).
\]
Let \(N_p(b)\) be the bracket of \(p\mid n,\ P^-(n/p)>X^b\). We have, with summable positive errors, for \(s_0\le s\le 21/5\)
\[
                    N_p(d/s)\le k_s\sigma_p .                         \tag{1}
\]
In particular we allow all hits where p is **not least**. For \(x\le2/15\), apply [R95-L1 §§1–2](../../round95/literature/strong-quotient.md): \(2x+\ell\le .4\) since \(x\le 1/7\). For \(2/15<x\le1/7\), the largest pair condition \(x+\ell\le4/15,\ 2\ell\le4/15\) is enough by [square-cap §2](../batch30/square-cap.md); we retain .6 through 1/7 even where R95-L1 took the BFI alternative. The additional range \(4<s\le21/5\) only reduces the allowed largest factor, with the same odd cubic support and the same linear upper formula up to 5 by [R95c §2](../../round95/lead/primewise.md). The arbitrary coefficient \(0\le b_p\le1\) stays on the single off-list mark. The dyadic transfer is that of R95-L1, or [R96-L2 §3 (4)](../../round96/literature/integer-tv.md) without any Li estimate: here p exceeds a fixed power of X so repetitions can simply be omitted, at power saving under divisor bounds. In the local density after the mark, replacement of \(p-1\) by p would change the total by \(o(1)\). Use narrow x cells, reduce the sifting endpoints and levels before letting the cell width and the inherited presieve losses tend to zero. Arbitrary selection after the fixed comparisons proves the positive-error statement. Piecewise continuous s in this range is allowed by the same refinement and monotonicity.

The new step is to **pay the strip left when the cutoff is raised**, not just take the infimum of the old prices. Put
\[
 \theta(b)=\min((1+b)/2,1-3b/2),\quad
 D(x,v)=\theta(x+v)-x-v,\qquad
 v_*=\min((1-x)/5,(2-5x)/9),
\]
\[
 L(x,v)=\frac{2(1-x)}{D(x,v)}
                      \log\left(\frac{D(x,v)}v-1\right),\qquad
 k_*=k_{s_0}-\int_\ell^{v_*}L(x,v)\frac{dv}v.                           \tag{2}
\]
On the open strip \(\ell<v<v_*\), one has \(.2<x+v<2/7,\ 2v<D(x,v)<4v\), and \(D(x,v)>x+v\). Indeed \(\theta(b)-b\) decreases on \((.2,2/7)\) from .4 to \(2/7\). We have \(\ell<v_*\) on I. For \(\ell\le b\le v_*\) obtain the lower estimate, with summable deficits,
\[
 N_p(\ell)-N_p(b)\ \ge\
              \sigma_p\int_\ell^b L(x,v)\frac{dv}v .                    \tag{3}
\]
To prove it, select the unique least prime q of \(n/p\) of exponent \(v=\log_X q\) in the strip. Apart from repeated factors of power-saving mass, the remaining integer \(n/(pq)\) must be rough through \(X^v\). Lower-sieve this integer on the original input \(n+h\) prime, keeping the group pq intact. The residual lower list at level tending to D has the square-prefix property: its first test uses \(2v<D\), later tests follow from descent and the even cubic tests. For any medium HB3 exponent w use exactly [R27 §3](../../round27/correlation/axis-lower.md)'s two placements with detached exponent \(b'=x+v\) and residual D:
* for \(w\le D\), put pq in slot 2 and split the residual list in slots 1,3 of limiting capacities \(w,D-w\), since \(2D+b'\le1,\ 2D+5b'\le2\);
* for \(w>D\), necessarily \(b'>1/4\), hence \(D>b'\). Put pq in slot 1 and split the residual in slots 1,2 with capacities \(w-b',D+b'-w\), leaving slot 3 empty. Indeed \(D+b'+w<.97\) and \(5(D+b')-3w\le 2D+5b'\le2\) in the limit.

Shrink on compact strict boxes as there: split already at \(w=D-50\delta\), reserve \(\delta\) in slot 1 and \(49\delta\) in the other free capacity; the \(150\delta\) possible error in the second test in the last case is absorbed by \(245\delta\). The no-medium range uses total \(\theta(b')\le5/8\), not a level-\(5/8\) result for an arbitrary modulus weight. Use [CI §3](../../round20/sieve/CI-folded.md), the same fixed-presieve correction, separation of list comparisons, repeated-factor removal and recombination as in R27. The coefficient \(b_p\) is on the group pq, of bounded multiplicity, never on the SW axis. The lower mean is \(2\log(D/v-1)/D\) per unit \(1/((p-1)(q-1))\); summing over the real q by Mertens gives (3), including the factor \(1-x\) in \(\sigma_p\) units. First use compact interior cells, then exhaust the strip using only nonnegative true counts and bounded integrand. Fixed continuous endpoints in x are obtained by inner approximation.

When \(v<x\) the row being removed belongs to \(N_p(\ell)\) but is **not** a charged p-row. If q is itself in I it may still be counted at full price on its own row. This is subtraction inside each separate p-majorant, not subtraction of missing weight from a sum indexed by the least prime. No primality is assumed of \(n/(pq)\).

For \(y=(1-x)/(1+e^t)\ge\ell\), combine (1) and (3) at \(b=\min(y,v_*)\). Apart from boundary losses \(A_p(t)\le N_p(b)\), since the smaller cofactor prime has exponent at least y. This gives the price
\[
              k_*+\int_{\min(y,v_*)}^{v_*}L(x,v)\frac{dv}v.              \tag{4}
\]
In particular for \(0\le t\le \log4\) use just \(k_*\). To see the gain over an ordinary return at residual \(d-v\), \(k_{d/v}\) has negative logarithmic derivative in v of magnitude
\(2(1-x)\log((d-v)/v-1)/(d-v)\)
for \(3<d/v\le s_0\). Replacing \(d-v\) by D raises this density whenever \(.2<x+v<4/15\); moreover the D-price can continue above \(d/3\). If the opposite inequality occurs we use (4) as it stands, not a pointwise claim of improvement.

## 3. Charge only the excess over the quadratic price

Use \(\lambda=0\) or one of \(.54,.55,.56\) where the row price \(C_F\) in §1 is available. The choice can vary on any fixed finite partition in x. Everything remains valid with a piecewise price \(C_F(x)\) on **just the quotients whose factors exceed p**, since that contains all needed rows and the coefficient-side subtraction is made only on the indicated pairs and triples. Put
\[
 g_x(t)=(\rho_x(t)-\lambda f(t))_+,\qquad
 r=k_*/K-1,\quad s_1=21/5,\qquad t_s=\log(s/C-1).
\]
The script below verifies \(3.36<k_*<3.832\) on the whole range, giving \(0<r<1/4\). The function g is nonincreasing. With \(z_0=\tanh(t/2)=1-2u\), before the bend \(t=\log(1/(1-2x))\) it is
\[
 1-\lambda-\frac{x}{2(1-x)}
       -\left(\frac{1-x}{2x}-\lambda\right) z_0^2 .
\]
After the bend it is \((2u-4\lambda u(1-u))_+\), increasing with u where positive. Define
\[
\begin{split}
 P_\lambda(x)={}&\lambda C_F(x)+
 K\left(1-\lambda+\int_0^r g_x(t)\,dt\right)\\
 &+\int_{\max(x,\ell)}^{v_*}
       g_x\left(\log\frac{1-x-v}v\right)L(x,v)\,\frac{dv}v\\
 &+\int_{s_0}^{\min(s_1,d/x)}
       g_x(t_s)\frac2C\frac{\log(s-2)}{s-1}\,ds
       +K\int_{t_{s_1}}^{T}g_x(t)\,dt .                               \tag{5}
\end{split}
\]
Use zero for inverted limits. For absolute clarity the \(C_F\) term is absent if \(\lambda=0\). The first nonconstant integral starts at the pair atom and the second starts at \(\max(x,\ell)\), **not always** at \(\ell\). For a fixed t below T, \(x\le y\), so once \(v<x\) no part of its credit has to be given back. This is why we may remove it even from the last plateau.

There is a simultaneous nonnegative refund using **only the pairs**:
\[
 \begin{split}
 E_X={}&\left(\sum_{p:x\in I}2x^2\sigma_p(K-m_p)\right)_+,\\
 Q_X={}&\frac{9}{400}\sum_{p:x\in I}D_2(x)\sigma_p(2.24-m_p)_+^2,\\
 &\boxed{\quad\limsup_{X\to\infty}(U+E_X+Q_X)\ \le\
                       4\int_I P_\lambda(x)\,dx.\quad}               \tag{6}
 \end{split}
\]
Neither refund is presumed positive. The direction of clipping differs from [R96c](../../round96/lead/occupancy.md), where an **overfull** semiprime row constrains the triple-only cost. We must control the sum of both, not the triples alone.

Proof. Subtract the single \(\lambda C_F\) bill by §1. At each p the resulting normalized pair coefficient is \(1-\lambda\), the triple coefficient at most g. Split the former as \(g(0)+x/(2(1-x))\). On the second term use the unmarked cap K or, equivalently, include \(E_X\) on the left and always pay K. Indeed the *total* signed difference in its definition is bounded below by \(-o(1)\), since \(D_2 x/(2(1-x))=2x^2\); no per-p K bound is assumed.

For the g part consider the cumulative atom-plus-triples. Up to r use \(K(1+t)\) in limiting measures, then \(k_*\) until \(y=v_*\), then (4) until \(y=\ell\). Next use (1) at \(s=d/y\) until \(s_1\); afterwards the unmarked triple slope K suffices. Stop at T. This continuous join has atom K. It is an upper envelope: this follows by disintegrating the unmarked limiting measures of §1 and using (1), (4) with fixed t on each x band. It suffices to take rational t and bands first, then use continuity on each piece. For any such measure, the integral of g is \(g(T)A(T)+\int_0^T(-g')A\,dt\) with A its cumulative; hence we may integrate against the envelope. Its pieces give exactly (5), using \(D_2\,d\xi=4dx\). This is not an assertion that differentiating a sieve inequality gives a density inequality. The quadratic input, when chosen, is applied only once and then the cumulative method to the remaining coefficients, not two full discounts on the same rows.

For the extra term \(Q_X\), for each fixed \(t\in[1/4,1]\) the **marked** true triple cap is
\[
                   \sum_p(A_p(t)-M_p-4t\sigma_p)_+=o(1).              \tag{7}
\]
Here \(t<T\), \(y> x\). Place an arbitrary coefficient on p. The SW axis is the *other* true prime q. For \(y\le 1/3\), [R96-L2 §3](../../round96/literature/integer-tv.md)'s genuine product argument works with the same K: the unmarked q is in a compact positive band, pr has bounded multiplicity and the factors of the mark are not required to exceed the opposed upper cutoff. For \(1/3<y\le (1-c)/2<1/2\), a direct unmodified upper sieve at level tending to \(1/2\), cutoff tending to \(1/6\) gives 4. More precisely take capacities \(y-\delta,\ 1/2-y-49\delta,0\) for slots 1,2,3. The square tests on the reduced upper list and the two inequalities \(1/2+y<1,\ 5/2-3y<2\) give the assignment with the presieve reserve as in [R95c §2](../../round95/lead/primewise.md). The admissible positive width before \(1/2\) is fixed. In either case the common-prime corrections from occupied inputs are \(O(X^{-c+o(1)})\) up to logarithms as in [R84c §1](../../round84/lead/joint.md); q and r supply the PNT interval mass \(t/(p(1-x))\), with the usual compact-cell and dyadic endpoint losses. Thus one may select the positive errors in (7) with arbitrary \(b_p\). This use of the product cap does not invoke Maynard I or Li.

By (4) we also have upper price \(k_*\) there, since \(1<\log4\). Take the smaller cap before summing: \(A_p(t)+\sigma_p(k_*-m_p-4t)_+\) has upper price \(k_*\) on this entire interval. The savings survive the passage to limiting measures: for each fixed t the positive errors sum to \(o(1)\); they are bounded in total by the compact total caps and \(\sum_p\sigma_p=O(1)\), so integrate against bounded \(D_2(-g_x')\) by dominated convergence. The uncorrected cumulative term converges by the compact box bounds and removal of null faces. On this interval g is positive and \(-g'\ge .18\). Indeed \(.12<z_0<.47\); use \((3-.56)z_0(1-z_0^2)\) as lower derivative magnitude before the bend, \((1-z_0^2)(1-1.12z_0)/2\) after. The bounds on \(z_0\) follow, for example, from \(e^{1/4}>1+1/4+1/32,\ e<11/4\). As \(k_*>3.24\),
\[
 .18\int_{1/4}^1(3.24-m_p-4t)_+\,dt
       =.0225(2.24-m_p)_+^2 .
\]
This proves (6). The same strip is not used a second time: the minimum in this step acts on the *already returned* cap.

## 4. Directed numbers and what stays open

Run **py -3 -B community/batch32/descent_check.py**, optionally **--l4** for the separate input below. Use NumPy and keep all assertions. Here are upper bounds (rounded up with extra slack) for (6). Each cell is old / new; old bounds are on U alone and are reported **only as comparisons of certificates**. The old expressions are [R95-L1 (4)](../../round95/literature/strong-quotient.md) or its replacement on the eligible bottom via [R96-L2 (2)](../../round96/literature/integer-tv.md). No observed prime values have been used.

| V | no quadratic input | L2 Maynard I | L2 Li I | L2 Li II |
|--:|--:|--:|--:|--:|
|75|2.126320 / 2.103983|2.082894 / 2.060960|2.079265 / 2.057392|2.072982 / 2.051328|
|60|2.066686 / 2.044469|2.028846 / 2.006984|2.025217 / 2.003416|2.018934 / 1.997351|
|50|2.007290 / 1.985205|1.974750 / 1.952976|1.971121 / 1.949408|1.964838 / 1.943343|

The optional [R96-L4 row prices](../../round96/literature/right_min.py), script snapshot 4C779399, replace \(C_F\) by the upper price on \(P^-(n/p)>p\) per .001 cell, through .074 (Maynard I, Li I) or .084 (Li II). **Conditional on this additional input**, also using it in the comparison column, one obtains:

| V | L4 Maynard I | L4 Li I | L4 Li II |
|--:|--:|--:|--:|
|75|2.041788 / 2.020411|2.038990 / 2.017592|2.026261 / 2.004919|
|60|1.989483 / 1.968166|1.986724 / 1.965387|1.974042 / 1.952762|
|50|1.937322 / 1.916082|1.934634 / 1.913374|1.922074 / 1.900871|

An **actual unweighted lower count** is also available from (3), not a signed charge. For V=75 the lower limit of the sum over p of \(N_p(\ell)-N_p(v_*)\) exceeds .76234093 in H units. The **included** reverse part \(v<x\) exceeds .06193346 in the same units. These count incidences. In the reverse part \(x>.12\), \(v>4/35\), and the least prime q of the cofactor is the least prime of n. Each n is counted there at most seven times, since \(8(.12)+4/35>1\). Also \(x+v<2/7\), so at least three prime factors occur with multiplicity. Thus for either sign the number of **distinct** such n divided by H has lower limit \(>.00884763\); none is a prime. At the illustrative finite \(X=2^{20}\), the exact sieve in the script gives respectively 1547 and 1541 reverse incidences at p=7 for −2 and +2, testing support only.

Arithmetic details of [descent_check.py](descent_check.py):

* Use \(N=42000\) intervals per unit in x and v and \(M=20000\) in s. For x-cell i, v-cell j, \(N\ell=\max(N/5-i,(3N/5-i)/4)\) at the left endpoint, and \(2ND=\min(N-i-j,2N-5i-5j)\). Both decrease in x; \(v_*\) decreases too. Keep only whole v-cells throughout an x-cell for a lower integral. For an upper, use every possible intersection. The lower L uses the right endpoints of x and v, the upper L the left endpoints, since \(2\log(D/v-1)/D\) increases with D on \(2v<D<4v\) and decreases with v; extend the integrand by zero below \(D=2v\). In outer cells for which \(v<\ell\) the same formula is still monotone since \(j/N>.1,\ D\le.4+2/N<4j/N\). For the reverse integral additionally impose \(j+1\le i\). Lower incidence weights use \(N/((i+1)(N-i-1))\).
* For log use \(2\operatorname{atanh}(a/b)\), \(b=2ND,\ a=(b-4j)_+\) at the chosen endpoint. The argument is at most \(1/2\). Floor first and subsequent odd powers at \(10^9\) with the exact squared ratio, then each doubled term through power 23. Add 100 units for an upper: power loss per step below \(4/3\), at most twelve term floors and tail below 4 units. Round cell integrals outward at \(10^{12}\), using \(1/(j+1)\) or \(1/j\) for the integral of \(dv/v\). For the weighted return use **only \(j\ge i\)** and the upper price times the upper \(2u-4\lambda u(1-u)\) at \(u=(j+1)/(N-i-1)\), rounding up \(2u\) and down \(4u(1-u)\). This formula is positive and increasing in u on these cells since \(.12\le u<.201\) and \(\lambda\le.56\). Integer-array products are bounded by \(10^9 N^2,\ 4N(1.1\cdot10^9+100)10^3,\ 2\cdot10^{18}\) respectively; fewer than 4000 cell prices each below \(2\cdot10^9\) are summed per i. The other arithmetic uses Python integers and rationals.
* For s integration use the directed logarithms of [R94d](../../round94/literature/least_low.py) (split at 2). For G take right log, left denominator for upper, conversely lower. The moving term has integrand \(4\log(s-2)(1-2\lambda+2\lambda C/s)/(s(s-1))\), positive since \(C/s> .12\) and after the bend. Expand the interval at both ends, retain its signed constant factor using the *lower* integrand without that factor when \(1-2\lambda<0\), and upper bound C at the left x endpoint. For \(r\) take upper \(k_{s_0}\) at the right endpoint (\(s_0\) nondecreasing) minus lower strip, conversely for lower. The central integral uses the upper of \(\int_0^r\rho_x\) in R94d at the left x, minus \(2\lambda\tanh(r/2)\) with the exponential rounded down, both at the **same rounded-up r**, since g is positive to \(1/4\). The final unmarked integral is the increment of \(-2\log(1-u)-4\lambda u\) from \(\max(x/(1-x),1-1/(2\lambda))\) to \(C/s_1\) when ordered; omit the second lower candidate for \(\lambda=0\). Use left x for both limits. For each x-cell minimize the entire price over the available choices, never the separate integrals.
* In the comparison calculation use R95-L1 through .138, then its BFI continuation, integrating each term on the x-cell with the same outward conventions. The smaller L2 or optional L4 cutoff takes priority throughout its admissible cells (a straddling cell may use the no-quadratic price). The latter comparison is \(.55C_F+.9/C+.028357322\) per unit \(4dx\). The script includes extra V values; upper prices round the x-start down, lower incidences round it up.

For orientation, the [LD35 front and back](../../round96/long-divisors/cube.md) and [R96d](../../round96/lead/complementary.md) leave the *same* \(B+R_{1/75}\) lower envelope. Here only \(U\subset R_{1/75}\) has been upper-bounded: the residual still includes **all** \(V_2((1/7,1])-J_2(\psi)\). A low-band upper certificate is not cash against a different full sample, and the (6) refunds must not also be subtracted from the lower envelope. No positive lower bound for twins follows.
