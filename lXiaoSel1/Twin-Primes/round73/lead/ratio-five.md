# R73 · The ratio-five part of the original rough lower estimate

For a fixed \(h_0\in\{-2,2\}\), keep the true counts and scale \(T_a,N_\beta,H\) of [R71c](../../round71/correlation/fifth.md). We obtain
\[
 \liminf T_{.265}/H>.9000295,\qquad
 \liminf N_{.303}/H>.00391,\qquad
 \liminf N_{.30325}/H>.000073 .
\]
Here n is rough and \(n+h_0\) is prime; the additional N condition is \(\Omega(n)\le2\). This is a paper calculation on the original shift. It uses the same underlying estimates as R71c and [R72](../../round72/lead/fourth-slots.md), without a Hughes extension. It does not prove the prime-pair lower bound.

## 1. Change only the price of two branches

Use the notation of [R16 third](../../round16/repository/third-mark.md) and [R72c](../../round72/correlation/two-corners.md), with descending selected exponents \(u>v>w>h\). The symbol h here is the fourth exponent, not the shift. Set
\[
 \theta(t)=\min((1+t)/2,1-3t/2),\quad b_0=\max(4/7,\theta(u)).
\]
Only use \(u<.265,\ u+3v<b_0\). The actual pre-third level lies between \(b_0\) and \(B_2=\max(b_0,\theta(u+v))\). Keep the same third offers as in R16: \(\theta(u+w)\) and \(\theta(v+w)\) when \(2u+v+w<\theta(v+w)\), replacing only at a strict improvement over \(B_2\). Let \(B_3\) be the maximum of \(B_2\) and these offers. At the fourth position offer the same \(C_4\) as in R72c, requiring \(C_4>B_3\) and \(C_4>S+2h\), \(S=u+v+w+h\).

These pointwise decisions refer to limiting levels: use compact strict subcells, the same positive reductions for the two residual bins in R16 and then refine. Moving to larger certified regions of these decisions does not impair the old gains. Indeed the fourth comparison used an upper envelope \(B_3\) including even unused third offers; its baseline may be smaller than that envelope, never larger. The same applies to \(B_4=\max(B_3,C_4)\) and the fifth comparison, including its supplementary insertions. Replacing the third-price calculation does **not** add a second third-position gain. The two fourth-price calculations are on disjoint **ratios** within one and the same replacement. No analytic placement beyond those in R16 or R71c is used. The rejected-pair contribution of R36b is outside the entire prescribed region.

For the third price use [R72 (1)](../../round72/lead/fourth-slots.md) for the positive upper before sign reversal, \(K=128\), with levels \(B_2,D\) (best third offer), sum \(u+v+w\) and last exponent w. Here the sign is negative, so the decrease in the upper price increases the lower bound.

## 2. The remaining fourth slope

Let \(F,f\) be the standard dimension-one linear-sieve functions and \(G(x,h)=e^{-\gamma}f(x/h)/h\). [R72c](../../round72/correlation/two-corners.md) already charges the gain on the fourth replacement up through ratio 4. On \(4\le s=x/h\le5\), the delay equations give
\[
 \partial_xG(x,h)=2c(s)/x^2,\qquad
 c(s)=\frac{s}{s-1}(1+I(s-2))-\log(s-1)-
                 \int_4^s\frac{I(t-2)}{t-1}\,dt ,
 \qquad I(y)=\int_2^y\frac{\log(v-1)}{v}\,dv .
\]
Indeed \((sf(s))'=F(s-1)\), and the formula for \(F\) is the same as for R72's positive slope. Also \(c'(s)=e^{-\gamma}s F'(s-1)/2\le0\). The function I is convex on [2,3], since \(v/(v-1)>\log(v-1)\) there. Its chord from 2 to \(s-2\) gives
\[
 \int_4^s I(t-2)/(t-1)\,dt\le(s-4)I(s-2)/6 .
\]
The resulting coefficient of \(I(s-2)\) is positive, so we may use the explicit two-term lower integral from R72 §1.

Let \(s_i=4+i/64\), \(1\le i\le64\). From the resulting lower bounds at \(s_i\) take nonnegative thousandths floors \(c_i\), running minima, and \(c_{65}=0\). A lower increment per harmonic volume is
\[
 \frac2{1000}\sum_{i=1}^{64}(c_i-c_{i+1})
  \left(\frac1{\max(B_3-S,4h)}
    -\frac1{\min(C_4-S,s_i h)}\right)_+ .
\]
Only strict boxes with \(C_4>B_3,\ C_4>S+4h\) are required. This uses no portion charged at ratios below four. To bound a box first replace \(B_3,C_4\) by its upper B and lower D. For \(B-S\ge4h\) take the sum at \(S_-,h_-\); for \(B-S<4h\) take the second formula with starting denominator \(4h_+\) and upper S in \(D-S\). If both branches can occur take the minimum of the two complete lower sums. This is the same two-corner inequality as R72c: for the first the reciprocal difference increases in S,h; in the other the difference is the minimum of \(1/(4h)-1/(D-S)\) and \((1/4-1/s_i)/h\), both decreasing in S,h in the weak sense.

## 3. Reproduction and final payment

Third.cs takes lower indices on mesh \(1/22400\), with a one-cell gap between chosen marks. Below, level units are \(1/(2R)\) if the mesh is \(1/R\). Testing eligibility on the higher left face against the lower new level is sufficient. The optional low cuts on u,v,w discard gains only. In particular \(v<1/7\) by \(v<u,\ u+3v<b_0\) on this range. Old totals use upper bounds. The prefix code is R72's reciprocal sum, last mark w. The common numerator \(4KR10^{11}<1.15\cdot10^{18}\), and the first allowed w is .025, so the absolute price sums before division are below \(10^{16}\); the final addition is checked.

Extra4.cs adapts R72c's integer calculation with mesh \(1/2800\) to the additional 64 steps at ratios above 4. The h loop may skip cells with \(B-2(u+v+w)\ge12h\) in index notation or if even the maximal level \(5R/4\) cannot pass \(2(S+4+4(h+1))\). The first case gives zero at the lower corner, the second is outside the chosen test. The upper S differs from the lower in level units by 8. Prefixes round the subtracted reciprocals up, the first reciprocal down. The numerator \(4KR10^{12}<7.17\cdot10^{17}\); \(h\ge.02\) makes \(10^{17}\) a safe bound on intermediate weighted reciprocals. Both codes divide by the product of upper indices, absorbing the respective cell volumes and rounding down.

Run **py -3 -B price.py --replay** with Python 3, NumPy and PowerShell 7, assertions enabled. price.py checks the rational slope tables, the two integer totals and the final prices; without the flag it uses the stored totals. For the upstream fourth ratio [2,4] run **py -3 -B round72/correlation/fourth_check.py --replay** from the project root. R72 gives separate commands for the fifth term and the upper prices.

| part of \(T_{.265}/H\) | lower amount |
|---|---:|
| through second, R27 | .80342095039190 |
| third replacement here | .06294077306485 |
| fourth [2,4], R72c | .018552215675486 |
| fourth [4,5] here | .001405067302318 |
| fifth, R71c | .0068216712972351 |
| rejected pairs, R36b | .006888833836265 |
| **sum** | **.9000295115680541** |

To obtain \(N_{.30325}\), debit at most .321932377354 for the initial strip, .197246840101 for three prime factors and .380776555227 for the two-factor band, exactly as in R72. This improves only the joint rough-hit count. An independent upper bound beating the available lower for the surviving two-factor part is still missing.
