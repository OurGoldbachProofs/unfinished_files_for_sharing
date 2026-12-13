# R72c — a two-corner fourth increment for the initial rough lower bound

This concerns the **lower estimate for the number of true .265-rough hits**, not the fourth term in [the opposite-axis charge](../lead/fourth-slots.md). Retain the signs, order of limits and fixed-shift distribution inputs used in [R16 fourth](../../round16/repository/fourth-mark.md), with [R71c](../../round71/correlation/fifth.md) still in force.

## 1. Region and replacement

Keep **exactly** the directed changes allowed by (2)–(3) of the R16 fourth note. Thus the decreasing exponents are \(u>v>w>h\), \(u<.265,\ u+3v<b_0=\max(4/7,\theta(u))\); set \(S=u+v+w+h\). For a proposed mark sum \(t\), \(\theta(t)=\min((1+t)/2,1-1.5t)\). Let B denote the R16 upper envelope (2), called \(B_3\) in R71c. Denote the offered upper endpoint by \(D=C_4\), the maximum of those \(\theta(t)\) for which \(t+g<\theta(t)\), with
\[
 (t,g)=(u+h,\max(2v,v+2w)),\ (v+w+h,2u),\
 (u+w+h,2v),\ (u+v+h,2w).
\]
Take this replacement only if \(D>B,\ D>S+2h\); it includes a possible new fourth position. Therefore the earlier second/third increments retain their full values, and all fourth choices stay below R71c's \(B_4\). The fifth-order certificate can refine these cells or add its own unpaid insertion without loss. We **replace** the old R28 fourth contribution .01700316244588, not add another fourth term to it.

## 2. An explicit lower primitive on ratios 2 to 4

Set \(s_i=2+i/64\), for \(1\le i\le128\); let \(c_i/1000\) be the downward-rounded value of \(s_i/(s_i-1)-\log(s_i-1)\), using an upper log, and \(c_{129}=0\). For residuals \(0<b<d\) write
\[
 P_h(b,d)=\frac{2}{1000}\sum_{i=1}^{128}(c_i-c_{i+1})
       \left(\frac1b-\frac1{\min(d,s_i h)}\right)_+ .
\]
By R16 fourth §2 the lower gain per harmonic volume is at least
\(P_h(\max(B-S,2h),D-S)\). In this statement B,D can be replaced by any valid upper and lower box bounds, respectively. Take such fixed B,D with \(D>B,\ D>S_++2h_+\); subscripts denote corners.

* On \(B-S\ge2h\), use \(P_{h_-}(B-S_-,D-S_-)\). Indeed the two endpoints in a reciprocal difference move by the same shift when S changes, or one endpoint is cut at \(s_i h\). Each difference increases weakly with S and h here.
* On \(B-S<2h\), use \(P_{h_+}(2h_+,D-S_+)\). Each summand with \(b=2h\) is nonincreasing in S and in h: it is the positive part of the minimum of \(1/(2h)-1/d\) and \((1/2-1/s_i)/h\).

If both cases are possible take the smaller of the **two complete sums**. This improves the enclosure without changing the support. It prices only the portion of the derivative at ratios at most 4, even when d/h is larger. Any future additional price on ratios above 4 must be on a certified fourth replacement, not merely on a fifth-level subcell.

## 3. Integer certificate

Floor4.cs uses equal mesh \(1/R\) with lower indices u,v,w,h. Strict ordering between consecutive open cells needs only one unit of index separation: as usual we can first shrink to interiors of the finitely many selected boxes, discarding boundaries after the large-X limit. No factor equals another in the conditioned prime list. Units for levels are \(1/(2R)\); L and H enclose \(\theta\) from below and above. B is tested with the low face for possible eligibility of its constrained term, D with the high face. In the notation of the code the upper S differs from the lower by 8 level units. The h cutoffs only discard gains: \(5h\le B-(u+v+w)\) yields zero at the first lower-comparison corner, and \(D\le 5/8\).

In Cost, lo counts thresholds not greater than b/h, hi those strictly below d/h, both capped at 128. The prefix stores the upward-rounded reciprocals for the corresponding cuts, weighted by slope differences. The first reciprocal is rounded down; subtractions are rounded up before weighting, and the result if positive is divided by the four upper indices rounding down. This division incorporates the widths and the harmonic denominators. The scale is \(Q=10^{12}\) before the thousandths multiplier. At \(R\le8400\) the numerator \(4RKQ,\ K=64\), is below \(2.16\cdot10^{18}\); h is at least \(1/40\) in the precomputation, so weighted reciprocals are bounded by \(2000(40Q+1)\), and the final sum uses checked addition. The log upper enclosure is the first 20 atanh terms for \(t=(s_i-2)/s_i\), plus \(2t^{41}/(41(1-t^2))\).

Run **py -3 -B fourth_check.py --replay** in this folder, with Python, NumPy and PowerShell 7. For the earlier price tables see the R72 lead replay. Without the switch only the diagnostic first mesh is recompiled and the stored fine price is used in the arithmetic.

|R|eligible cells|fourth contribution|
|---:|---:|---:|
|1400|10,616,892|.015418942355730|
|4200|970,391,676|.018552215675486|

The second line raises the .265 lower price by .001549053229606 to .8946794095587761 including R71c. Keeping R72's upper prices (in particular .197246840101 for the three-prime charge), the lower price at \(\beta=.30290\) exceeds .0000958 for either shift separately. As in R72 the surviving type is prime **or** a product of two primes, not necessarily prime.
