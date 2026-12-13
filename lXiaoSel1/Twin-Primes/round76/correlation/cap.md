# R76c. A fifth-position cap on the genuine product input

**Paper bound, not a formal verification.** Work separately with either fixed shift \(h_0=2,-2\), \(X<n\le 2X\), \(L=\log X\), \(H=\mathfrak S_2 X/L^2\), \(\mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\) over primes. No averaging over the shift, dilation, or input primes other than the ones actually counted is used.

## 1. Scope and distribution

Take n to be a product of two or three true primes above \(X^{.265}\), possibly in fixed boxes in the ordered prime exponents. If the ordinary input count is \((m+o(1))X/L\), the limsup of the count with \(n+h_0\) prime, divided by H, is at most
\[
 A m,\qquad A=\frac{10}3-\frac{14699938849160+52407103242165+16631354715032+6285022905990}{10^{15}}
     <3.243310 .                                                \tag{1}
\]
The same upper bound holds for \(P^-(n+h_0)>X^{.2}\). In particular for \(a\in[.265,1/3)\), the corresponding boxes with least exponent \(>a\) give individual upper bounds
\[
 A\log((1-a)/a)\quad(\Omega=2),\qquad
 A\int_1^{1/a-2}\frac{\log w}{1+w}\,dw\quad(\Omega=3).
\]
These are ordinary PNT masses as in [R27 §4](../../round27/correlation/axis-lower.md). The second bound does not require a separate choice of two axes, or double counting a triangle. Powers and spill beyond a limiting endpoint are negligible by the same argument as [R20 §1](../../round20/correlation/folded-semiprime.md): omit squares by direct counting and apply the uniform upper bound on a fixed neighborhood before shrinking it.

Use the level .6 test A through cutoff .2, including the nonnegative small-prime upper factor from [R5](../../round05/repository/prime-support-transfer.md), and the original distribution inputs of [R20 §§2–3](../../round20/correlation/folded-semiprime.md). With two or three original prime factors, use a genuine least-prime SW axis when its dyadic exponent is at most \(1/3+\delta\); the complement has bounded multiplicity. In the remaining two-prime case use **both** HB3 expansions as in [R27 §3](../../round27/correlation/axis-lower.md), not the assertion that a balanced prime itself is medium. Each original exponent lies between \(1/3+\delta-o(1)\) and \(2/3-\delta+o(1)\). A dyadic axis in \([2\delta,1/3+\delta]\) is a rough SW axis by R5 §2.3; use the usual two-stage boundary cutting and clipping of complementary multiplicities. If none occurs, each original factor must have exactly one long free axis, and the short product is at most \(X^{24\delta+o(1)}\). With the two rough Bonferroni brackets of [R19 §§2–4](../../round19/lead/balanced-axis.md), the total Weil rectangle error through \(X^{5/8}\) is at most \(X^{15/16+26\delta+o(1)}\), sufficient for small fixed \(\delta\). The extra \(2\delta\) allows the short assignments in that argument. The ordered list coefficients are bounded after recombination at fixed cutoffs, so the absolute kernel and the principal reciprocal sum used in those arguments still cost \(O(\tau(n+h_0))\) and \(O(L)\), respectively. All opposite prime moduli have individual exponent \(\le.2\); on the true input their local weights are \(1/(p-1)\) at odd primes.

## 2. A single upper expansion, not the sum of unrelated improvements

Write \(p>q>r>s>v\) for the **selected distinct prime exponents of the shifted integer**; they need not be consecutive prime factors. Write \(x_j\) for the j-th and \(S_j=\sum_{i\le j}x_i\). Start at \(B_1=.6\), with \(p<.2\). The first negative term is present; the second term is positive. For each \(j=2,3,4,5\), consider all subsets of the first j positions containing j and at least one other position. If the subset sum is t, offer
\[
       D=\theta(t)=\min((1+t)/2,1-3t/2).
\]
For the omitted exponents \(a_1>\cdots>a_l\) require
\[
        t+\sum_{k<i}a_k+2a_i<D\qquad(1\le i\le l).                \tag{2}
\]
Let \(B_j\) be the maximum of \(B_{j-1}\) and all offers meeting (2), including offers not actually used. Take only strict gains above \(B_{j-1}\), and at odd j additionally require \(S_j+2x_j<D\). For both j=4,5 restrict to \(p+q+3r<.6\).

To justify this rule, expand the exact survival indicator by removing the least selected divisor and iterating, as in [R20 fourth](../../round20/correlation/fourth.md). Each changed negative term is a lower tail subtracted at its parent, and each changed positive one is an upper tail added. At odd j the prior negative term may have been absent by the cubic test: its zero lower bound is then replaced outright. At j=4 the third term is assured present, and the residual after s exceeds s. This also ensures that the positive fourth term may always be opened for the fifth test. The initial and subsequent changes give alternative majorants by the exact survivor recursion, **not** pointwise comparisons between two levels of a Rosser polynomial. Every downstream comparison uses an envelope including all earlier changes. Upper/lower tail means are the exact limits from the ordered first-failure expansions in [R16](../../round16/lead/folded-upper.md) and R20, before dropping unused gains.

For each strict improvement, \(.2<t<4/15\), \(x=D-t>1/3\), \(2x+t\le1\), \(2x+5t\le2\). Put the t group in slot 2 of [Pascadi v2, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4). For a medium exponent \(\rho\) the other slot capacities are \(\rho-\delta,\ x-\rho-49\delta\); allow the small factor of exponent \(\le\delta/10\) in slot 1. Take slack before selecting \(\delta\) as in R20 §3. The omitted primes pass the descending square tests by (2); the lower suffix starts with a square test by \(S_j+2x_j<D\) and continues by even cubic tests or the preceding even cubic. Upper suffixes have the analogous odd cubic tests. Thus all residual primes fit by the two-bin greedy argument. Fix each placement on its dyadic tuple before separating the order tests as in [R2 §4](../../round02/repository/pascadi-upper.md). Take X to infinity at fixed choices, then the presieve accuracy to infinity, then remove slacks and compact boundary losses by the order of R20; finite mesh comparisons can all be refined together.

## 3. Directed integration and replay

Retain only the two-position price from [R72 §1](../../round72/lead/fourth-slots.md), with no extra input-dependent decisions. Replace the former higher positions in full. For each remaining cell let \(B\) enclose the parent level from above, D a usable child level from below. With \(K=128\), use the decreasing integer profiles with terminal zero
* for j=4, [R72 §1](../../round72/lead/fourth-slots.md), \(s_i=3+i/K,\ 0\le i\le 2K,\ M=1000\);
* for j=3,5, [R74 §1](../../round74/lead/two-prices.md), \(s_i=2+i/K,\ 1\le i\le 3K,\ M=10^4\).

For a lower gain take
\[
  \frac{2}{M}\sum_i(c_i-c_{i+1})
    \left(\frac1b-\frac1{\min(d,s_i x_j)}\right)_+,\qquad d=D-S_j.
\]
For the positive term \(b=B-S_j\), take the lower corner of \(S_j,x_j\). For the negative terms \(b=\max(B-S_j,2x_j)\); when the first branch holds use the lower corner, on the second branch the upper corner, taking the smaller **whole sum** if both branches are possible. This is exactly the two-corner monotonicity of R74 §1, including a formerly omitted term. Integrate against \(\prod_i dx_i/x_i\), using upper harmonic denominators.

MarkedA.cs uses mesh \(1/R\), lower integer indices, and level units \(1/(2R)\). For a sum t of n integer indices, Hi takes the minimum of \(5R/4,R+t+n,2R-3t\); Lo takes the minimum of \(R+t,2R-3(t+n)\) subject to all (2) tests at upper left endpoints. Hist retains even potentially valid historical offers at lower left endpoints; Old and B4 enumerate the 3 and 7 new parent subsets. Offer5 enumerates \(1+4+6+4\) subsets. The odd guard for total index m and last index v is \(2(m+2v+j+2)\). The low residual \(B-2m\) meets the old branch if \(\ge4v\), and the upper corner with start \(4(v+1)\) is used whenever B is below the guard. All loop restrictions that omit candidate cells simply discard improvements.

In Gain, scaling reciprocal terms by \(4RKQ\), with \(Q=10^{11}\) for odd j and \(10^{12}\) for even j, makes \(MQ=10^{15}\). The two indices count thresholds at or below the start and strictly below the end, respectively (the subtraction of 1 for the final integer endpoint matters). Positive reciprocals round down, all charges round up. Divide by the product of the upper integer indices, rounding down. The largest common numerator is below \(1.85\cdot10^{18}\); each reciprocal is at most \(124Q+1\) since the last index is at least \(\lfloor R/60\rfloor\) and the residual ratio exceeds 1. The profile total differences are at most 20000 or 1000 respectively. Two positive terms fit signed 64-bit, as do the harmonic products bounded by \(2400^3,720^4,240^5\), respectively; prefix and final additions are checked.

Run **py -3 -B round76/correlation/cap_check.py --replay** with NumPy and PowerShell 7 to regenerate all three grids, via the R74/R72 slope code. Without this option smaller regressions run instead and the final totals use the stored entries.

| j | R | positive cells | numerator in \(10^{-15}\) units |
|---|---:|---:|---:|
|3|12000|391372776|52407103242165|
|4|3600|723633618|16631354715032|
|5|1200|176141253|6285022905990|

In particular the .302 genuine pair cap is \(2.717220H\) eventually, while the .265 triple cap is \(.316254H\). An input-specific upper bound can be used **instead** wherever better, e.g. on particular .279 triple cells. Formula (1) is an absolute cap and does not determine the signed statistic \(2C-T\), where T counts the prime-or-semiprime alternatives and C is the semiprime count. Nothing here establishes a positive prime-prime lower bound.
