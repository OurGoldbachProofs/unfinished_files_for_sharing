# R80 upper-side refinement · Same unweighted composite pair

**Scope.** This retains the full [R80](unweighted.md) sample \(C=Y_a-P,\ a=.161\), its sharp endpoints, \(+2\), normalization and minorant L. Unlike the [least-factor band](band.md), no new arithmetic restriction is made on either variable. It improves the prices in the reduction, not the outstanding discrepancy estimate. The inputs are those in R80 §2 together with the upper construction in [R76c](../../round76/correlation/cap.md).

## 1. Upper polynomial with a changed top limit

Replace U throughout the R80 table by the following \(U_*\). Use the same exact \(I=1_{P^->X^\eta}\) at the bottom, the ordinary upper Rosser test at limiting level .6 and cutoff \(X^a\), then the **single nested** 2–5 position replacement of R76c §§2–3 on the cells below. In R76c write \(p>q>r>s>v\) for the selected descending *exponents* of primes. Keep a cell only when its entire first coordinate is at most a.

This is a new upper polynomial, not the result of subtracting a positive quantity from the old pointwise majorant. Prefix expansions are by exact least-divisor identities. The initial negative term is admitted because \(3p<.6\) with room to spare. After the largest selected prime is fixed, the remaining primes are below it, so the old and new prices inside a retained cell depend on that prime and the subsequent selections, **not** the outer cutoff .2 or a. Hence the R76c even upper and odd lower substitutions are valid also at a, keeping \(U_*\ge Y_a\). In particular the old envelope for each improvement includes every earlier possible level on that prefix, even if no improvement on it is retained. The restriction \(p+q+3r<.6\) at positions four and five is retained.

For clarity, in \([Y_a,U_*],[L,U_*],[P,U_*]\) expand the right side as moduli; in \([U_*,P]\) expand the left side. The true inputs remain respectively \(Y_a,L,P,P\), with L signed and resolved by its true prime-factor lists as in R80. Unlike using the displayed final cap on a genuine two-prime row, here it is the **modulus construction** of R76c that is used. Any strict gain has detached exponent \(.2<t<4/15\), remainder \(x=\min((1-t)/2,1-5t/2)>1/3\). The other modulus primes have the square-prefix property by (2) and the suffix tests there. At a medium input axis of exponent \(\rho\in[2\sigma,1/3+\sigma]\), the outer slot capacities are \(\rho-\sigma,x-\rho-49\sigma\), with room for the small factor in the first slot. The two tests \(2x+t\le1,\ 2x+5t\le2\) have the usual margin after reduction. This is used on the compact strict cells before removing margins. The no-medium case uses the R80 HB3 argument through \(5/8\). Recombined coefficients follow a single descending prefix decision, so the same unsigned harmonic bound \(O(1/\eta)\) and exact-I error \(O(\Delta_K\eta^{-4})\) apply. Thus for each of these ordered brackets the multiplier is the actual \(u_*=m_X(U_*)\) to the stated precision. None of the other entries needs to change. In particular the comparison with a signed L in R80 (1) is performed only **after** the common multiplier has been identified.

## 2. Directed computation

Run clip.py with **--replay** for all four upper grids. The lower mesh is unchanged and is separately replayable by unweighted.py. This uses the old programs without modifying them on disk. The only clipping operation is to replace the strict upper loop endpoint for the first index p by \(\lfloor161R/1000\rfloor\). An included index satisfies \(p+1\le aR\); omitting a last incomplete cell only discards a gain. All support checks, envelope and reciprocal roundings stay as in R76c. The second-position program internally multiplies its final sum by 10 before output, as before.

| position | R | source | numerator at scale \(10^{15}\) |
|---:|---:|---|---:|
| 2 | 18000 | R72 firstprice | 13544373178000 |
| 3 | 12000 | R76c Third | 15713615201948 |
| 4 | 3600 | R76c Fourth | 1787492723122 |
| 5 | 1200 | R76c Fifth | 1995456845567 |

Let \(\Delta_+=.033040937948637\) be their sum in actual units. By the upper profile and replacement gains on the **ordinary** multiplier,
\[
  u_*\le \frac{10}3\left(1+\int_1^{.6/a-2}\frac{\log t}{1+t}\,dt\right)
           -\Delta_+ + \mathrm{err}.
\]
Here the first term is the original *uncorrected* profile at a, not the .2 price \(10/3\). The error vanishes in the auxiliary limits of R80.

## 3. Implications

For the same \(e\) and original v of R80, put \(v_*=v-\Delta_+\). Using the unrounded rational bounds gives
\[
 w_*=1-2e-ev_*>.753053,\qquad k_*=1+2v_*+e^2<1.226197 .
\]
Thus \(c^2-k_*\le\liminf([C,C]-B)\le\limsup([C,C]-B)\le c^2-w_*\). In particular
\[
 \boxed{\liminf [C,C]/c^2>.8018,\qquad
 \limsup [C,C]/c^2\ge .8783\quad\Longrightarrow\quad\limsup B>.000105.}
\]
The old .879 condition now gives \(\limsup B>.00443\). If \(B=o(1)\), the upper ratio is strictly below .878283. The interval from the genuine lower bound to the sufficient condition is **not closed**. No lower bound on B is claimed without that missing input.
