# R94r-D · Sixth-position hinge over a full cell

Paper refinement of [R75c](../../round75/correlation/high6.md), in the setting of [A](lift.md) and [C](fifth.md). Keep the upstream analytic inputs, margin order and cell refinements. No new distribution theorem. No claim of priority, Lean recheck or prime-prime positivity.

## 1. The one term being changed

Use the selected ordered exponents \(u>v>w>h>z>y>0\) of R75c. Require \(u+3v<b_0,\ S_4+2h<\max(b_0,C_4)\), as in C, with \(S_j\) the sum through j; put \(S=S_6\). Keep C's entire envelope \(B_5\): the maximum of \(B_4\) and all five legal offers (not only the one priced). The four sixth offers \(D=\theta(t)\), legal when \(t+g<D\), are
\[
\begin{array}{c|l}
 t&g\\\hline
 u+y&\max(2v,v+2w,v+w+2h,v+w+h+2z)\\
 v+w+y&\max(2u,u+2h,u+h+2z)\\
 u+h+y&\max(2v,v+2w,v+w+2z)\\
 u+z+y&\max(2v,v+2w,v+w+2h).
\end{array}
\]
They are exactly R75c §1. With \(B\ge B_5\) use the lower profile at residual \(D-S\) above \(A=\max(B-S,2y)\), with zero gain where \(D-S\le A\). R75c's existence argument for the fifth parent still applies to C since we keep the same \(d_4\) and fifth constraints. As in A, use only a legal change when it strictly improves the limiting comparison. The early extra fourth increment remains disjoint: when \(u+v+h<1/4\) all listed t are at most \(u+v+h\) and \(B_4\ge\theta(u+v+h)\). The R75 rolling seventh and subsequent gains do not change.

Use A (1) with \(K=256,\ M=10^5\), lower slopes through \(2+4K/K=6\), last argument y. Choose one available sixth offer by maximizing \(\theta(t_-)+\theta(t_+)\) among those with \(t_++g_+<\min\{\theta(t_-),\theta(t_+)\}\), and form \(d_+,d_-\) as in A, subtracting S at the corresponding corners. Drop the box when \(d_-<y_-\), the two endpoints average no more than \(A_0\), or \(A_0\ge6\bar y\). The following two constructions of \(A_0\ge\mathbb E A\) use the same uniform expectation on the product box.

## 2. Low strip, 64 corners

For \(u<1/5\) use \(B=B_5\). Require the old second and fourth acceptance on the whole box exactly as in C, using the fourth lower test **not** \(B_3\). Form an upper surrogate on this box as in C: retain every possibly eligible conditional term among the first five positions (omit only if \(t_-+g_-\ge U_t\)); use a constant \(5/8\) on any argument straddling \(1/4\). Otherwise use its one affine branch. Call this surrogate \(B^+\). Because \(\max(B^+-S,2y)\) is a maximum of affine functions, an upper bound is its average on all 64 corners, by successive secants. This prices the kink at \(2y\) even when both cases occur.

In [SixLow94.cs](SixLow94.cs) use integer lower indices \(u,\dots,y\), uppercase for one larger. A basic level has unit \(1/(2R)\). For each of the 32 endpoint choices of the first five arguments let
\[
    c(\iota)=2R B^+(\iota)-2\sum_{j\le5}\iota_j,\qquad \iota_j\in\{0,1\}.
\]
Here the surrogate is evaluated at the appropriate actual exponents. These integers are d5 in the code; ep is their sum. Set \(t_0=2(u+v+w+h+z+3y)\) in integer indices. In units \(1/(64R)\), use
\[
 A_0=64(2y+1)+
 \left\lceil\tfrac12\sum_\iota\{(c(\iota)-t_0)_++(c(\iota)-t_0-6)_+\}\right\rceil.
\]
This evaluates exactly the corner rule up to the last rounding. The two shortcuts follow by comparing the thresholds with the minimum or maximum of d5 (at the z corners, increasing z never increases c). All other extra cutoffs merely discard potential gains. Multiply by the inverse product of upper indices as in A.

## 3. High strip, an exact four-dimensional hinge

For \(1/5\le u<1/4,\ u+z>1/4\), use \(B=\max((1+u)/2,1-1.5(u+z))\) and \(D=\theta(u+y)\) only. This B majorizes \(B_5\) for the same reason as the high-strip observation in C: either the proposal contains u and a further mark at least z, or it must pay \(2u\) in its square tests and is \(\le.6\); the unrestricted multi-mark terms include u.

Use the high-strip v,w interval of C with \(m=v+w\), replacing \(q_5\) by \(q_6=\lfloor(d-1)/2\rfloor-U-Y\) for \(d=2R\min\{\theta((u+y)/R),\theta((u+y+2)/R)\}\). Replace \(m+2h+4\le q_5\) by
\(m+2+H_1+\max(H_1,2Z)\le q_6\), \(H_1=h+1\). These are exactly the last two remaining square tests. The fourth reachability check \(m\le m_4\) and corresponding \(q_4\) use h as in C. The same v,w multiplier from C is valid.

Only u,z need endpoint secants here. For their four corners write \(t_{ij}=2RB((u+i)/R,(z+j)/R)-2(i+j)\). After these secants, the other four independent coordinate increments are uniform in [0,1]. In units \(1/(64R)\), [SixHigh94.cs](SixHigh94.cs) uses
\[
 A_0=64(2y+1)+\sum_{i,j=0,1}\lceil 8E(t_{ij}-t_0)\rceil,\qquad
 E(x)=\int_{[0,1]^4}(x-2a-2b-2c-6d)_+\,da\,db\,dc\,dd .
\]
For \(x\le0\) it vanishes; for \(x\ge12\) it equals \(x-6\). In between, successive integrations give \(5760 E(x)=\sum_{j=0}^6 e_j(x-2j)_+^5\) with \((e_j)=(1,-3,3,-2,3,-3,1)\), the coefficients of \((1-X)^3(1-X^3)\). The result depends only on m and the other four indices, so sum over v as before.

## 4. Receipts

Use \(Q=5\cdot10^{10}\), numerator \(128RQ\) for twice Q times each reciprocal. As in A, round credit down and debits up; the final index denominator has an extra factor of two. Both costs are at scale \(MQ=5\cdot10^{15}\), rounded down. For \(R\le4200,\ 128RQK<6.89\cdot10^{18}\); all level and cut products fit 32 bits. At the listed meshes the real lower y is at least \(1/105\), \(A_0\ge2\bar y\), \(d_-\ge y_-\); credit and each debit are at most \(2\cdot10^5(210Q+2)\). The high harmonic multiplier and all total additions use checked arithmetic.

|low R|boxes priced|low integer|high R|slices priced|high integer|
|---:|---:|---:|---:|---:|---:|
|420|3765849|3045171304737|840|12254706|22184916275625|
|840|371170196|8187434270603|1680|428477661|28124554775491|
|1120|2277349094|9965331681725|2800|5697742101|30397263557345|

The bottom line replaces R75c, a net gain
\[
 (9965331681725+30397263557345)/(5\cdot10^{15})
 -15409688529763/(15\cdot10^{15})-10171986714873/(2\cdot10^{15})>.00195921312172 .
\]
Thus with [A](lift.md)'s exact samples after C,
\[
 \liminf T_{.265}/H>.92348436457206,\qquad
 \liminf N_{.304914}/H>.00001253\quad(h_0=\pm2\text{ separately}),
\]
\[
 \liminf N_{.304968}/H>.00000340\quad(h_0=-2\text{ only}).
\]
Only the latter orientation uses the .15 upper input. It also permits width **1/450** in [B](rows.md) at .3045 with a retained lower coefficient exceeding .00001595. The middle line alone permits .304861 both ways and .304915 in the latter direction. Each N statement permits two factors; no prime-prime conclusion.

Run **py -3 -B sixth94.py --replay** for the six receipts, **--short** for the diagnostic first line, no flag for the stored receipts. This recovers the earlier ledger through C but does not rerun old grids.
