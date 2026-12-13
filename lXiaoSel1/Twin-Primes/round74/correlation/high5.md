# R74c · Compressing the fifth prime replacement along a sum of two exponents

Keep the paper inputs and signs of [R71c](../../round71/correlation/fifth.md). We **replace** that fifth increment, while respecting all envelopes required by [R73c](../../round73/correlation/sixth.md). The previous third and fourth gains use the same effective envelopes. Combine with the independent [R74 repricing](../lead/two-prices.md).

## 1. A common price and the low first coordinate

Use descending exponents \(u>v>w>h>z\), with \(u+3v<b_0=\max(4/7,\theta(u))\) and \(\theta(t)=\min((1+t)/2,1-1.5t)\). Let \(S_i\) be the sum through i, and retain \(B_3,C_4,B_4\) from R71c. The check \(S_4+2h<\max(b_0,C_4)\) ensures a fourth lower polynomial before any fifth replacement; it can include an unpaid insertion. In particular \(d_4-S_5>z\). Only the R71c §2 offers are used, hence the R73c fifth envelope continues to hold. Intersections of all old and new finite choices can be trimmed to strict interiors before taking limits, and the same is true for labels in touching ordered cells. In particular this is not an assumption that the polynomials depend monotonically on their level.

Write \(s_i=3+i/128,\ 0\le i\le256\). Use the nonincreasing integer slopes \(c_i\) of [R72 §1](../../round72/lead/fourth-slots.md) at this mesh and \(c_{257}=0\). Thus for any upper bound b on an old residual \(B-S_5>z\), lower bound g on the level increase \(D-B>0\) over the envelope, and lower value a of z, one may charge
\[
 Q_a(b,g)=\frac2{1000}\sum_{i=0}^{256}(c_i-c_{i+1})
   \left(\frac1b-\frac1{\min(b+g,s_i a)}\right)_+ .
\]
This is a lower bound per ordinary fivefold product harmonic volume. Indeed both \(1/b-1/(b+g)\) and \(1/b-1/(s_i a)\) decrease in b. They are nondecreasing in g and a. This statement applies to the limiting means, with D the actual proposal and B above the fourth level. It is not necessary to bound the new residual and the old residual independently.

On \(u<.2\) use Floor5.cs. As in R71c it uses lower indices divided by R, upper indices one larger, and level units \(1/(2R)\). Use the upper enclosure of \(B_4\) minus the low sum \(S_5\) for b, and the difference of the lower proposed level and the upper \(B_4\) for g. The only changes from R71c are subdivision, allowed touching cells, lower h,z cutoffs \(\lfloor R/40\rfloor,\lfloor R/80\rfloor\), and the improved price to ratio 5. In particular the conditional lower z cutoff from the residual now uses \(2(S_4+6z)>B_4\) in the **index** representation, with S and z in mesh units and B in level units. The reciprocal scale here is \(3\cdot10^{12}\).

## 2. The high strip and the common shift in u

Take \(1/5\le u<1/4\) and restrict to \(u+h>1/4\). Then
\[
 b_0=(1+u)/2,\quad B=\max(b_0,1-1.5(u+h))\ge B_4 .
\]
In fact any first-four offer omitting u must satisfy \(t+2u<\theta(t)\) to be counted in the earlier constrained envelope, whence \(t<1-4u\le.2\) and \(\theta(t)<.6\). Offers containing u and at least one other exponent have \(t\ge u+h>.25\), so they are on the decreasing branch. This also covers the unrestricted \(u+v,u+w\) terms. Use **only** the fifth proposal \(D=\theta(u+z)\). It passes when the three unmarked square tests of R71c hold and \(D>B\).

In the following formulas u,v,w,h,z are now integer lower indices. Write \(U=u+1,H=h+1,Z=z+1,m=v+w\), so \(2R B\) at the lower face is \(\max(R+u,2R-3(u+h))\). For \(Q_a\) use the following bounds, in units \(1/(2R)\):
\[
 b=\max(R+u,2R-3(u+h))-2(u+m+h+z),\quad
 g=\min\{z,\ R-4U-3Z,\ 4u+z+3h-R,\ 3(h-Z)\}.
\]
Indeed the joint residual \(B-S_5\) decreases in every variable. The four **differences** of the two lines of D and the two lines of B have minima as displayed. For example the two decreasing lines cancel the whole common u, not only its low endpoint. Demand \(g>0\).

## 3. Integer harmonic compression

Put \(A_0=R+u,\ A_h=2R-3(U+H),\ A_z=\min(R+u+z,2R-3(U+Z))\), all lower levels. Write
\[
 a_x=\lfloor(A_x-1)/2\rfloor-U-(x+1),\quad x=h,z .
\]
For the fourth mark test \(2(u+m+3h+6)<\max(A_0,A_h)\). If this already holds with \(A_0\), set \(j=a_z\); otherwise use \(j=\min(a_z,a_h)\), requiring the fourth proposal \(u+h\). For the fifth also require \(m+2h+4\le a_z\). Then the full remaining eligibility tests used in Upper5.cs reduce to a single interval
\[
 \max\{\lfloor m/2\rfloor+1,\ 2m+3-j\}\le v\le
 \min\left\{\left\lfloor\frac{A_0-2U-1}6\right\rfloor-1,\ m-h-1,\ \lfloor j/2\rfloor-1\right\}.
\]
Indeed these checks are \(v>w>h\), \(2U+6(v+1)<A_0\), and \(2(v+1)\le j,\ (v+1)+2(w+1)\le j\). They imply \(v<u\). All auxiliary loop bounds just discard gains, e.g. \(m\ge 2h+3\) and the cutoff \(b<10z\).

For fixed u,h,z,m and endpoints l,r of this interval, the fifth price above is **common to all** surviving v. Let \(F=10^7,\ P_i=\sum_{k=1}^i\lfloor F/k\rfloor\). A lower bound for the v,w weight multiplied by F is
\[
 W=\left\lfloor\frac{P_{r+1}-P_l+P_{m-l+1}-P_{m-r}}{m+2}\right\rfloor ,
\]
by partial fractions of \(1/((v+1)(m-v+1))\). Multiply W by the lower integer price after division by UHZ, then divide by F, always rounding down.

With reciprocal scale \(Q=2\cdot10^{12}\) on this strip, the C# prefix method is identical to R71c with the longer slope list. For \(R=840,5600\), all common numerators \(4R\cdot128Q\) are below \(5.74\cdot10^{18}\); throughout these certificates \(z\ge\lfloor R/80\rfloor\). Thus each prefix and any positive price is at most \(168000Q\) before the index division (the upper reciprocal is rounded down, subtractions up). Since \(W/F\le\sum_{k>h} k^{-2}\le1/h,\ h\ge21,\ UHZ\ge168\cdot22\cdot11\), the product after division fits signed 64 bits, as checked in the code. The low-u numerators and prices also fit, by \(R\le1680,\ z\ge\lfloor R/80\rfloor\). Both final additions use checked arithmetic.

## 4. Result and independent replay

Run **py -3 -B high5_check.py --replay** with Python 3, NumPy and PowerShell 7. [R74](../lead/price.py.txt) and earlier tables have their own replays. Without this switch the two diagnostic small meshes alone are recompiled.

|Strip|mesh R|eligible cells|numerator|denominator|
|---|---:|---:|---:|---:|
|low|1680|830,865,777|12,096,880,298,734|\(3\cdot10^{15}\)|
|high|5600|179,675,793,135|11,720,989,572,750|\(2\cdot10^{15}\)|

Adding these disjoint fifth prices and removing the former .0068216712972351 gives the new fifth contribution .009892788219286… and a .265-rough lower price exceeding .91181312235. With the separate R74 strip, triple and pair charges, the normalized lower limits for either fixed shift \(\pm2\) satisfy
\[
  N_{.304}/H>.0012285,\qquad
  N_{.30407}/H>.0001577,\qquad N_{.30408}/H>.00000479
\]
in the liminf sense. The last two-prime charge is below .392807405158. The retained samples allow **one or two prime factors**, all larger than the indicated power of X. The two signs are not asserted simultaneously.
