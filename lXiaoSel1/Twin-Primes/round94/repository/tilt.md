# R94r-E · Put the reciprocal measure inside the comparison

We use the sample and normalization of [A](lift.md). This is a paper correction to the certificates at positions three through six. No new distribution input and no change to the original orientation of the [repository charge](../../round93/repository/lean-triangle.md). We retain every hypothesis and every parent-level upper envelope of [R93r-D](../../round93/repository/early.md), A, [C](fifth.md), [D](sixth.md). We do not alter what happens after those positions.

## 1. A cell inequality

On any one retained box write \(x_a=(l_a+t_a)/R,\ t_a\in[0,1]\), with the increments independently uniform. Denote the last argument by \(y=x_k,\ j=l_k\); \(d\) is the affine chord in the old formula, decreasing in every increment, with endpoints \(d_+\ge d_->0\) and mean their midpoint. Write \(A\) for the old residual being compared against, with \(A_0\ge\mathbb E A>0\) from the old corner or hinge calculation (in particular, a **uniform**, not a reciprocally weighted mean). In one application the comparison may be the upper rather than the lower profile. In each case the pointwise limiting gain is nonnegative and, for *any* fixed starting slope i as in that certificate, at least
\[
  \frac2M\left(\frac{c_i}A-P(d,y)\right),\qquad
  P(d,y)=\sum_{a\ge i}(c_a-c_{a+1})\max(1/d,1/(s_a y)).
\]
As before, this follows from integrating the selected nonnegative slopes and replacing positive parts by their signed lower bounds. Here \(s_a\) is the right boundary of the a-th piece (with the previous convention for the first constant interval of the upper calculation). This is a bound on the pointwise **best** gain; it does not require every point to use the same change of polynomial.

Put \(m_a=l_a+1/2\), \(V=\prod m_a\), \(P_+=P(d_+,y_-)\), \(P_-=P(d_-,y_+)\), and
\[
  E=\sum_{a=1}^k \frac1{11l_a(l_a+1)}+\frac1{5j(j+1)} .
\]
For \(3\le k\le 6,\ l_a\ge4\), the full cell integral for the measure \(\prod dx_a/x_a\) is at least
\[
 \frac1{MV}\left(\frac{2c_i}{A_0}-(1+E)(P_++P_-)\right)_+ .\tag{1}
\]
One may take the maximum with the previous bound on the same cell, not their sum.

Indeed, the positive term uses joint Jensen: \(1/(A\prod(l_a+t_a))\) is log-convex on the positive orthant in these arguments. For the negative term use the independent probability densities proportional to \(1/(l_a+t_a)\). The normalizer after multiplication by V is
\[
 \Gamma=\prod\Gamma_a,\qquad
 \Gamma_a=m_a\log(1+1/l_a)
 =\sum_{b\ge0}\frac{(2l_a+1)^{-2b}}{2b+1}
 \le1+\frac1{12l_a(l_a+1)} .
\]
Thus \(1\le\Gamma\le1+\sum_a 1/(11l_a(l_a+1))<1.03\) by comparison with a geometric series of ratio at most \(6/(12\cdot4\cdot5)\). Each tilted increment has mean \(1/2-\rho_a\), where
\(\rho_a=m_a(1-1/\Gamma_a)\in[0,1/(12l_a)]\).
Consequently the tilted mean of d is **at least** the midpoint. In the two endpoint secants of P, the mass of \(d_+\) can be reduced to exactly \(1/2\) by sending surplus to \(d_-\) at unchanged y, since P decreases in d. The tilted mass of \(y_-\) is \(1/2+\rho_k\). By submodularity the largest value is attained by pairing \(d_+\) with \(y_-\) as much as possible. Hence
\[
 2\mathbb E_{\rm tilt}P\le P_++P_-+
 2\rho_k\big(P(d_-,y_-)-P(d_-,y_+)\big).
\]
For each maximum the difference when y increases is bounded by \(1/(j+1)\) times \(1/(s_a y_-)\), so the last parenthesis is at most \(P_+/(j+1)\), **even though its first coordinate is \(d_-\)**. Multiplication by \(\Gamma\), with \(1.03/6<1/5\), proves (1).

## 2. Keeping the certificates integral

All the older price routines are retained through the credited reciprocal and the two debited endpoints. For the third position [BendTilt94.cs](BendTilt94.cs) uses the same [upper-slope routine](../../round93/repository/slopes93.py) and the same cells as BendFine93, now \(K=2048\), with the larger option \(R=28000\). The largest numerator \(16RQK=9.17504\cdot10^{18}\) with \(Q=10^{10}\) admits even the rounding addition; \(8(R/7)7K=458752000\), and \(8 K R<4.59\cdot10^8\). The other meshes and slope resolutions come unchanged from A,C,D.

Each Mid routine uses \(C_s=10^9\); the tax is a sum of ceilings of the individual terms of \(C_s E\). On a positive old numerator net, let debit = credit − net, the sum of upward endpoint charges. The directed numerator is
\[
 \max(0,\mathrm{net}-\mathrm{tax}\,(1+\lfloor\mathrm{debit}/C_s\rfloor)).
\]
For each of the k' explicit coordinates use an odd denominator \(2l_a+1\); multiply these denominators and one more factor 2 to form den (the last factor is the same conversion from twice the cash scale as before). To form the floor after multiplying the numerator by \(2^{k'}\) and dividing by den, first divide and then shift the quotient and the remainder separately.

For the high fifth and sixth strip v,w are implicit, strictly above h, so use h twice more in the tax and leave them out of den. Formula (1) then has the same numerator for each v,w with fixed \(m=v+w\). For \(F=10^7,\ p_i=\sum_{k=1}^i\lfloor 2F/(2k-1)\rfloor\) and indices \(l\le v\le d\) the lower multiplier in units of \(1/F\) is
\[
  \left\lfloor\frac{p_{d+1}-p_l+p_{m-l+1}-p_{m-d}}{m+1}\right\rfloor .
\]
This is the sum-of-reciprocals identity for \((v+1/2)(w+1/2)\), with positive sums of downward rounded terms. Take the better of the old and new estimate for each full slice.

Only positive net cases proceed to Mid. Consequently \(0\le\mathrm{debit}\le\mathrm{credit}\), and tax is at most \(4\cdot10^7\) by the lower index cutoff. The denominator times \(2^{k'}\) is bounded by \(2^{k'+1}(5R/(4k')+1)^{k'}\) since the sum of the lower indices is \(<5R/8\). This is below \(3\cdot10^{16}\) on all meshes used here. Thus also the remaining shifts fit; the shifted quotient is never larger than the positive numerator. Multiplications by the high-strip weights and all accumulations are checked as before. No advantage from an unpriced (zero or negative net) cell is needed.

## 3. A .305 certificate for one orientation

|Position, source file stem| R | K | new numerator | old numerator | scale |
|---|---:|---:|---:|---:|---:|
|3 BendTilt94|28000|2048|63707945366990|63638015701899|\(10^{15}\)|
|4 FourTilt94|4200|512|220454421947675|219323938133339|\(10^{16}\)|
|5 LFiveTilt94|1680|512|53380563085249|52479730811977|\(10^{16}\)|
|5 HFiveTilt94|5600|512|62849160433458|62462522103893|\(10^{16}\)|
|6 LSixTilt94|1120|256|10300316504528|9965331681725|\(5\cdot10^{15}\)|
|6 HSixTilt94|2800|256|30939956659097|30397263557345|\(5\cdot10^{15}\)|

Replacing the old entries by the new ones amounts to exactly .0004872606917193 in the lower ledger after D. In particular, for \(X<n\le2X\), \(n+h_0\) prime, \(H=2\prod_{p>2}(1-(p-1)^{-2})X/\log^2 X\) and the definitions in A,
\[
 \liminf T_{.265}/H>.92397162526378,\qquad
 \liminf N_{.304946}/H>.00001180\quad(h_0=\pm2\text{ separately}),
\]
\[
 \boxed{\liminf N_{.305}/H>.00000272\quad(h_0=-2\ \text{only}).}
\]
This last statement means **p is prime and \(p+2\) is prime or semiprime with all factors above \(X^{.305}\)**. It uses only the unmodified .15 charge of R93r-A, not its optional refinement. The earlier third-position credit on the opposite two-prime side and the ordinary-mass credit from R93r-D are still cut at .3045, not extrapolated. The basic opposite-side costs in R93r-A extend through .309. The same h₀=−2 direction permits [B](rows.md)'s optional width \(1/421\) at .3045, with retained coefficient above .00001229. No estimate is obtained here for the prime-only subset.

Run **py -3 -B tilt94.py --replay** for the six small checks and all six full meshes; **--short** for the six small checks and receipt accounting. With neither flag, only hashes and rational accounting are checked. Full grids are serial by default; no Lean build is run.
