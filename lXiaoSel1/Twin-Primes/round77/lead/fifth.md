# R77 | The one-fifth cut: a one-phase test with the fourth layer retained

**Status.** A paper bound on the genuine fixed-gap sample, using the analytic inputs in R15, R20 and R74–76. No use of a claimed general Chowla theorem or a change to Hughes. No lower bound for actual twins alone has been proved.

Use [R76 notation](../../round76/lead/signed.md) with \(Y=1_{P^->X^{1/5}}\), \(f_z=Yz^\Omega\), and split Y into \(P,F,G,D\) on \(\Omega=1,2,3,4\). Write \(H=\mathfrak S_2 X/\log^2 X\), \(\mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\). Denote by \([A,C]\) the average over both orientations of \(A(n)C(n+2)\) summed on \(X<n\le2X\), divided by H. This is bilinear, not sesquilinear. Omitting \(\Omega=5\) costs \(o(H)\) before normalization: all five factors lie between \(X^{1/5}\) and \(3X^{1/5}\), hence there are \(O(X/\log^5 X)\) possibilities. Higher orders are impossible. End shifts by 2 cost \(O(1)\).

## 1. Lower and upper ledgers

For either fixed gap sign separately, and hence for the symmetric brackets, put \(T=[P,Y],\ U=[G,Y],\ V=[D,Y]\). We get
\[
 \liminf T>2.3697276,\qquad \limsup U<1.317082,\qquad
 \limsup V<.049195 .                                                   \tag{1}
\]
Start with the first branch of [R6 §2](../../round06/lead/rough-parity-gate.md), not the formula for the branch *above* 1/4. Specifically [R15 §1](../../round15/lead/two-mark-gate.md) starts at \(1/7\) and pays
\[
     \int_{1/7}^{1/5}\frac4{v(1-v)}\,dv=4\log(3/2)
\]
on top of the initial lower sieve \(\frac72\log3\). The argument remains between 2 and 3 on this slice; neither \(u>1/5\) nor \(r(u)=1-5u/2\) is used. All the following changes to the ordered first-failure calculation are **inside** the \(u<1/5\) part, where u is the largest selected exponent (the genuine least-prime label in the subtracted branch). Nothing from the separate R36b rejection estimate is used.

| position | source and mesh | directed increment |
|---|---|---:|
|2|[R74 §2](../../round74/lead/two-prices.md), unchanged|.062838563147526|
|3|[R73](../../round73/lead/ratio-five.md), 22400, clipped|.062769948281070|
|4, ratios 2–4|[R72c](../../round72/correlation/two-corners.md), 4200, clipped|.014855845409363|
|4, ratios 4–5|[R73](../../round73/lead/ratio-five.md), 2800, clipped|.000921099929154|
|5|[R74c](../../round74/correlation/high5.md), 1680, low part only|\(12096880298734/(3\cdot10^{15})\)|
|6|[R75c](../../round75/correlation/high6.md), 1120, low part only|\(15409688529763/(15\cdot10^{15})\)|

Clipping only changes the largest-index loop to \(u<R/5\) on an integer mesh R divisible by 5. Thus every retained branch has the same parents, level envelopes, distribution margins and directed tail prices; vertices at a cutoff have measure zero. As before, one can refine all decisions together in the limiting argument. These are changes to a single minorant, not gains from subtracting one-sided estimates. fifth.py sums the table and the initial value by exact fractions. Run **py -3 -B round77/lead/fifth.py --replay** at the project root to recompile the three clipped grids in memory. Other entries have the cited upstream replays.

Use [R76c](../../round76/correlation/cap.md) with its **unchanged** opposed upper sieve to \(X^{1/5}\) and price
\[
 W=10/3-(.014699938849160+.052407103242165+.016631354715032+.006285022905990).
\]
For a three- or four-prime input above \(X^{1/5}\) the true smallest prime still supplies the medium SW axis, in \([1/5,1/k+o(1)]\) for k actual prime factors. The other \(k-1\) primes give bounded convolution multiplicity (at most \((k-1)!\)). All sieve-prime factors are smaller than each true axis, by first taking the opposed endpoint below \(1/5\) and approaching it from below for an upper bound. Order and box restrictions may be removed by the same finite Fourier comparisons with fixed margin and bounded multiplicities as in the cited proof. Squares cost \(O(X^{4/5})\) integers. No endpoint exponent is claimed as a level of distribution.

The ordinary three-prime mass in units \(X/\log X\) is \(\int_1^3\log v\,dv/(1+v)\), as in [R27](../../round27/lead/gate.py); use its series through term 120 at \(x=2/3\) and the elementary geometric remainder. For four primes, summing the last prime by PNT and all permutations gives
\[
 m_4=\frac1{24}\int_{\substack{x_j>1/5\\\sum x_j=1}}
        \frac{dx_1\,dx_2\,dx_3}{x_1x_2x_3x_4}
     =\frac5{144}\,\mathbb E\frac1{\prod(1+w_j)}
\]
for w uniform on the three-dimensional sum-one simplex, \(x_j=(1+w_j)/5\). If \(e_2=\sum_{i<j}w_iw_j\), then \(0\le e_2\le3/8,\ \mathbb E e_2=6/20\) by integration, and
\[
     \frac1{\prod(1+w_j)}\le\frac1{2+e_2}\le\frac12-\frac4{19}e_2.
\]
Multiplying the two masses by W proves (1). In particular in **each orientation** the original cut with \(\Omega\le2\) has normalized lower limit
\[
       \liminf N_{.2}/H>2.3697276-1.317082-.049195=1.0034506 .
\]
The equality of order marks here counts semiprimes with multiplicity in \(\Omega\), not repeated representations.

## 2. What a single same-weight estimate must do

Let \(B=[P,P]\), \(I=-\Im[f_i,f_i]\) (no conjugation), and \(A=\Im[f_{-1},f_i]\). On the displayed four layers \(f_i=D-F+i(P-G)\) and \(f_{-1}=F+D-P-G\). Thus
\[
 \begin{aligned}
  I &= 2\{T-U-B+[G,G]-2[P,D]+2[G,D]\}+o(1),\\
  A &= T-U-2B+2[G,G]+o(1).
 \end{aligned}
\]
Here \(I\) is the normalized count of total \(\Omega\) congruent to 3 minus the count congruent to 1 modulo 4, with both rough gates imposed. Since \([P,D]\le V\), (1) yields
\[
   \liminf(I+2B)>1.9085112,\qquad
   \liminf(A+2B)>1.0526456 .
\]
Consequently \(\liminf I\le1.908\) would give \(\limsup B>.000255\); alternatively \(\liminf A\le1.0526\) would suffice. The script checks the identities on all ten symmetric basis entries. Neither inequality on the signed term alone follows from its value plus the unknown B. See the [replacement tests](replacement.zh.md) for the limitations of three nearby inputs.
