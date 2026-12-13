# R45 · Joint frequency classes and a larger power in the common multiplier

**Paper addendum.** This uses [R44 powered](../../round44/repository/powered.md) with the changed nonzero-frequency argument below, and [R44 power-grid](../../round44/lead/power-grid.md) with new scales. No input giving a general prime theorem beyond the cited estimates is assumed. The two partner-prime scales may still differ. In particular this does not prove a pair of primes separated by 2.

## 1. Improved arbitrary-selector estimate

Use \(N=X^{.430}, M=X^{.570},1\le e\le X^{.027}\) odd and \(L=\log X\). With the large and small conductors projected as in R44, the same conclusion as R44 (1) and (7) holds with coefficient \(2000/539\) in place of \(200/51\). In particular the normalization in (7) is still **L**, not \(\log(eX)\).

For the distribution bound corresponding to R44 (2) take
\[
 j\le X^{.4294},\qquad v\le X^{.1097}.
\]
Retain every notation in R44 §§2–3 except that \(\rho\) will label residue classes of a **ratio**. Thus \(v=d r,\ d\le X^{o(1)},\ s=jd,\ j\sim J,\ d\sim D,\ r\sim R,\ S_0=JD\). Here \(S_0/N\le X^{-.0006+o(1)}\), \(R\ll X^{.1097}\), \(S_0R/M\ll X^{-.0309}\). All zero-frequency margins survive; (3) of R44 still has \(eu-a<X^{1.03}\) eventually for \(u\asymp X\). The discarded first phase in (4) of R44 gives \(O(L^6/(eX))\) per h, with \(H\ll X^{.0788+o(1)}\).

In (4) of R44 the last phase multiplied by h depends on \(h,r_1\) through
\[
                           \rho=h\overline{r_1}\pmod e
\]
only, since \(s,c\) are held outside. **Do not first take absolute values over h.** Use the complete range \(1\le |h|\le H\) there and separate signs. For either sign use partial summation in \(r_1/R,\ |h|/H\) together. The smooth transform
\(\widehat\Phi(hM/(sr_1r_2))\)
and its mixed derivatives of order at most one in each of these scaled variables are bounded by \(O(1+L^{12})\): indeed \(HM/(s R r_2)\ll L^6\). Two applications of the fundamental theorem of calculus, using the upper corner and the two edges, therefore reduce to uniform cutoffs on \(r_1,|h|\), independent of outer data, at polylogarithmic cost. In particular no Möbius or Fourier loss at modulus e is needed for h.

Let \(\mathcal U\) be the normalized sum analogous to \(\mathcal U_h\) of R44, now including all these frequencies. The same Cauchy argument as in R44 (5) bounds its squared modulus by
\[
 X^{o(1)}\frac{eN^2R}{D}
 \sum_{\substack{c\asymp NR\\(c,e)=1}}\sum_{0<|f|\le F}
 \sum_{\substack{b\sim N\\(b,c)=1}}\sum_{\rho\bmod e}
 \left|\sum_{\substack{r\sim R,\ (r,ec)=1\\
        1\le |h|\le H,\ h\equiv \rho r\ (e)}}
    \lambda_{r,h}\exp\!\left(\frac{2\pi i a h f\,\overline{e b r}}{c}\right)
 \right|^2,\qquad F\ll N/S_0.                                      \tag{1}
\]
Weights here are bounded, supported on the fixed cutoffs, independent of b,c,f, and include the restriction to one sign. The residue \(\rho\) need not be a unit. The outside counting and recovery \(b=n_2,\ c=n_1r_2,\ f=(n_1-n_2)/s\) are unchanged.

On expanding, write \((h,r),(h',t)\) for the inner choices. Each pair occurs for at most one \(\rho\). When \(ht=h'r\) there are \(O(HR X^{o(1)})\) such choices: choose h,t first, then factor their nonzero product. This part of the sum following the prefactor in (1) costs
\(O(X^{o(1)} N^2 F H R^2)\).
Otherwise one necessarily has \(ht\equiv h'r\pmod e\). Fixing h,r,t leaves \(O(H/e+1)\) possible \(h'\), as \((r,e)=1\). Thus the off-diagonal count is \(O((H^2/e+H)R^2)\). For each such pair use the same ordinary Kloosterman completion in b and divisor summation over c as in R44, now with
\(z=a f(ht-h'r)\ne0\).
The off-diagonal costs \(O(X^{o(1)} F (H^2/e+H)R^2 (NR)^{3/2})\) before the prefactor. This proves
\[
 \frac{|\mathcal U|^2}{N^4 R^4}
   \ll X^{o(1)}\left(\frac{e H F}R+(H^2+eH)F\sqrt{R/N}\right).         \tag{2}
\]
The factor \(D^{-1}\) has been harmlessly dropped. With \(H\ll X^{o(1)}S_0 R^2/M\), the three terms, up to subpowers, are bounded by
\[
 \frac{e N R}{M},\qquad
 \frac{S_0 N^{1/2} R^{9/2}}{M^2},\qquad
 \frac{e N^{1/2} R^{5/2}}{M}.
\]
These are monotone at the indicated upper scales. Their worst exponents are respectively
\[
 .027+.430+.1097-.570=-.0033,\qquad
 .4294+.215+4.5(.1097)-1.14=-.00195,\qquad
 .027+.215+2.5(.1097)-.570=-.05375.
\]
This gives a fixed power saving after summing d. Finish as in R44 §4, now using the sieve level \(X^{.539}\), split at \(X^{.4293}\) and \(X^{.1097}\). The small Bonferroni product is \(X^{o(1)}<X^{.0001}\) eventually, as required for the .4294 allocation. All conductor and primitivity conventions are as there.

## 2. Enlarging the power in the common multiplier

The conclusion of R44 power-grid §1 holds with the following replacements:
\[
      \#\{a\}>X^{.026},\qquad X^{.026}<a<X^{.597},
               \qquad X^{.430}<ap<X^{1.027}.                         \tag{3}
\]
Keep \(\Omega(a)=n+1\), squarefreeness, \(P^-(a)>\exp(L^{1/(100n)})\), both large partner sets, and all the progression conclusions and their respective external inputs. In particular the two possible primes p in (3) need not have comparable sizes or be separated by any specified integer.

Specifically use the two power exponents \(.430,.570\), and the auxiliary prime in \((X^{.026},1.1X^{.026}]\). The same half-level and Hughes proofs in [extra-prime](../../round44/correlation/extra-prime.md) and [common-steps](../../round44/correlation/common-steps.md) apply: their only uses of the former three exponents were separation and positive power lengths of all three intervals, \(\log(eUV)\) in the true means, and the bound on e for the boosted step. In the new ranges, the large powers are mutually separated, \(\sum_{\ell\mid e}1/(\ell-2)=o(1)\), \(e\le X^{.026+o(1)}<X^{.027}\), and the true normalized means are respectively
\(z/(z+.026)\) and \(1/1.026\). There is still one auxiliary prime and only a fixed number n of micro labels with the same \(\alpha=1/(100n)\); the Hughes tuple losses and moment estimates are unchanged.

Keep the tolerances and R of power-grid §2, except test for success proportion \(>1/10000\). Put \(\beta_z=z/(z+.026)-10^{-5}\). The reciprocal-convexity bound there now gives
\[
 \sqrt{(1-\beta_{.430})(1-\beta_{.570})}<.04989,
 \qquad
 \frac{2000}{539}\left(\frac{1+.04989}{4}+\frac1{10^9-2}\right)
                      +4\cdot10^{-7}<.97393.
\]
Both statements follow by rational arithmetic and squaring. As \(2000/539<4\), failure to obtain the asserted proportion would imply
\[
                 \mathbb ET\le.97393+4(.00010+.00001)
                          =.97437 <1/1.026 ,
\]
contradicting the average. The fixed-pattern extraction gives \(>X^{.026}\) distinct a because the auxiliary prime pool now has that power and the other n factors supply more than all fixed logarithmic losses. The largest possible base exponent is \(.026+.570+o(1)\), the largest possible product exponent \(1+.026+o(1)\); the smallest product includes at least one of the two power axes. This proves the changes in (3); the progression argument uses just the original common lower length and density, which remain valid.
