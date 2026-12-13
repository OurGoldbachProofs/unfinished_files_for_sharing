# R71c · A fifth-position increase of the original rough floor

**Local analytic deduction, original fixed difference.** With \(H=\mathfrak S_2 X/\log^2X,\ h_0=2\) or \(-2\) fixed separately, let \(T_a\) count \(X<n\le 2X\) with \(n+h_0\) prime and \(P^-(n)>X^a\). Let \(N_a\) count those with \(\Omega(n)\le2\). Using [R38](../../round38/lead/rough-302.md) and [R71](../lead/three-slots.md) gives
\[
 \liminf T_{.265}/H>.89313035,\qquad
 \liminf N_{.302}/H>.01079,\qquad
 \liminf N_{.30269}/H>.00015 .                                      \tag{1}
\]
The same bounds follow with a smooth nonnegative weight of integral one on the open dyad; one can first prove these and then approximate the indicator from below. The last bound is still for a **prime or a product of two primes**, not twins. No claim of novelty, no formal verification, no proof-level modifications to Hughes enter this deduction.

## 1. Force a usable fourth prefix without reversing a pointwise inequality

All variables \(u>v>w>h>z\) are exponents to base X of selected distinct prime factors of n, not of the prime input. Reuse the estimates for the first four positions and rejected pairs of R38 §§2–3, with the same limiting order. In particular keep the true small presieve when pricing the signed polynomials by the two brackets of [R28 §1](../../round28/correlation/rejected-pairs.md). Work **only where the original second position was accepted**:
\[
 \theta(t)=\min((1+t)/2,1-3t/2),\qquad
 b_0=\max(4/7,\theta(u)),\qquad u<.265,\quad u+3v<b_0.
\]
The [.006888833836265 term](../../round36/correlation/outside.md) is wholly outside this region. The old level paid at the third position is between \(b_0\) and
\[
 B_3=\max(b_0,\theta(u+v),\theta(u+w),
                  \ \theta(v+w)\ [2u+v+w<\theta(v+w)])               \tag{2}
\]
by [R16 third-mark](../../round16/repository/third-mark.md). In square brackets a failed test omits a candidate. Put \(S=u+v+w+h\). The fourth-position term is positive times a lower polynomial, or is omitted. Define \(C_4\) to be the max of zero and the following candidates from [R16 fourth-mark §1](../../round16/repository/fourth-mark.md):
\[
 \begin{array}{c|c}
 t &\text{include }\theta(t)\text{ if } t+g<\theta(t)\\\hline
 u+h & g=\max(2v,v+2w)\\
 v+w+h & g=2u\\
 u+w+h & g=2v\\
 u+v+h & g=2w .
 \end{array}
\]
On cells where \(\max(b_0,C_4)>S+2h\) we may assume that a fourth term is used at a level \(d_4\) satisfying
\[
            S+2h<d_4\le B_4:=\max(B_3,C_4).                         \tag{3}
\]
Indeed, if it was included we keep the old level. If it was not, the third level is at most \(S+2h\), so \(C_4>S+2h\) is available and its marked-product test is admissible. Insert the lower polynomial there; its limiting normalized mean is nonnegative. This supplementary insertion is made before charging any fifth gain. We need not assert monotonicity of the polynomials, change the third level, or keep the fourth term on every formerly omitted cell. A positive bound for (3) when \(C_4\) is used after omission does not require \(C_4>B_3\), only \(C_4>d_3\) at the **actual** third level. All comparisons are made on strict compact subcells with positive margins and by refinements of the old finite certificates, as in R16. In particular we lose no increment already certified there.

## 2. Negative term at the fifth mark

Expand that fourth lower polynomial by its first prime. On the ordered prefix the tail starts with \(1-\sum_z A^+_{d_4-S-z}\), at large primes below the fourth; each upper polynomial is through the fifth prime exponent z, strictly below that prime. This ordinary sign switch is exact on the polynomial by the even cubic test. The corresponding identity with true survival indicators holds by selecting the least eligible prime. As a result any one of the upper polynomials may be replaced by a different valid upper bound for that indicator, still giving a lower bound at the fourth position. The upper ratio is above one since \(d_4>S+2h\) and \(h>z\).

Choose the largest \(D=\theta(t)\) strictly above \(B_4\) among the following candidates, leaving the term unchanged if none exists.
\[
 \begin{array}{c|c}
 t & \text{require } t+g<D\\\hline
 u+z & g=\max(2v,v+2w,v+w+2h)\\
 v+w+z & g=\max(2u,u+2h)\\
 u+h+z & g=\max(2v,v+2w)\\
 v+h+z & g=\max(2u,u+2w)\\
 w+h+z & g=\max(2u,u+2v).
 \end{array}
\]
Replace the upper polynomial by the one at remaining level \(D-S-z\), still through z. The checks above are exactly the square prefixes of the unmarked entries. Every later prime in the ordinary upper list satisfies the corresponding square-prefix condition by the current or preceding odd cubic test. Since \(D>4/7\), necessarily \(1/7<t<2/7\). Put the marked primes together; all other entries can be placed greedily in two prescribed capacities adding to \(D-t\) before reduction. This is precisely the transfer of R16 third-mark §2, including the swap when the HB medium axis exceeds the residual level. That proof needs no contiguity of the marked subset: dyadic grouping and separated order, product and prefix conditions apply to any prescribed positions, with the number of large factors bounded at fixed presieve. The large-list discrepancies and small-presieve approximation are taken as in the earlier proofs; finite margins first absorb the dyadic and distribution losses. Restricting the old expansion to a specified fifth cell only adds a first-tail interval condition, so the old distribution bound also applies. In particular no distribution of arbitrary modulus coefficients is used.

## 3. Directed fifth gain and replay

As in R16 third-mark §§2–3, the normalized upper coefficient at remaining level a is \(U(a,z)=e^{-\gamma}F(a/z)/z\), an equality of limiting means. It is nonincreasing. On \(1\le a/z\le3\) its negative derivative is \(2/a^2\); on \(3\le y=a/z\le4\) it is bounded below by
\[
               \frac{2}{a^2}\left(1-\frac{y}{y-1}\log(y-2)\right)
\]
by omitting the positive integral in that formula. The brace is decreasing there. Put \(K=32\), \(y_i=3+i/K\) for \(0\le i\le K\), and let \(c_i/1000\) be the rightward lower rounding of this brace at \(y_i\), with \(c_0=1000,\ c_{K+1}=0\). For \(b=B_4-S-z,\ d=D-S-z\), (3) gives the incremental floor per unit \(du\,dv\,dw\,dh\,dz/(uvwhz)\):
\[
 U(d_4-S-z,z)-U(d,z)
 \ge 2\sum_{i=0}^K \frac{c_i-c_{i+1}}{1000}
                \left(\frac1b-\frac1{\min(d,y_i z)}\right)_+ .       \tag{4}
\]
In the first argument of U on the left the notation \(d_4-S-z\) is the **old** residual. No fourth or third falling profile is counted again. There is no ordering factorial for these descending selected positions.

Fifth.cs has mesh \(1/R\) and uses integer endpoints; in code the variables on a lower face denote indices, not divided exponents. Distinct cells are separated by one mesh gap. Work inside \(u\in(.08,.24),\ v>.06,\ w>.04,\ .03<h<.10,\ z>.02\), dropping the remaining positive gains. In the diagnostic coarse run only, replace these index cutoffs by their floors at the mesh scale. For a sum with indices \(t,T\) at its corners, L and H in the code are lower and upper bounds for \(\theta\) in units \(1/(2R)\), H using the cap \(5/8\). Test inclusion of candidates for **upper** envelopes at the lower left-side indices against upper right sides. Reverse these choices for lower envelopes. Thus b4 is the lower bound of \(\max(b_0,C_4)\), B4 the upper bound of (3); D is a lower bound witnessed by one of the five specified sets. In (4) take upper B4, lower D and lower S,z. These are safe because \(1/(B_4-S-z)-1/(D-S-z)\) increases with \(S+z\) on this region, and \(1/(B_4-S-z)-1/(y_i z)\) increases separately in S and z. Omitting indices where the evaluated b is already \(\ge4z\) merely discards zero in this lower evaluation.

Use reciprocal scale \(Q=10^{13}\). In the prefix array of (4), lo is the first i with \(y_i z>b\), and hi the first with \(y_i z\ge d\) (or \(K+1\)); the middle strip subtracts the pretabulated reciprocals and the final strip subtracts the common new reciprocal. The first reciprocal is rounded down and every subtraction up. Divide by the five upper indices, rounding down; the mesh widths cancel. At either reported mesh \(R\le1400\) the largest common numerator \(4RKQ<1.8\cdot10^{18}\); as z is at least .02 on the fine mesh and \(b>z\) (on the coarse mesh \(2Rb\ge 23\) suffices), each sum of weighted reciprocal values is at most \(1000(100Q+1)\) before the final division. Prefix sums and differences fit signed 64-bit integers; the last addition is checked.

Run **py -3 -B fifth_check.py --replay** here with Python, NumPy and PowerShell 7. The script verifies the slope table by rational log enclosures and imports joint.py for the upstream prices. Without the flag it runs the coarse mesh and checks the final arithmetic with the stored fine result.

| R | eligible fifth cells | extra floor, replacing no earlier price |
|---:|---:|---:|
| 560 | 1,573,011 | .0030208566112788 |
| 1400 | 304,920,421 | .0068216712972351 |

Only the second row is added to \(.886308685031935\), giving \(.8931303563291701\). The integer prices for R71's initial strip and triple charge are unchanged. The two-prime subtraction to .30269 is below .373150962731035, leaving \(>.00015093078\). All removals after \(T_{.265}\) are bounds on disjoint classes of true integers, independent of which minorant priced that total. In particular the fifth term, an arithmetic entry of a lower polynomial, need not avoid the factors of a later true class.
