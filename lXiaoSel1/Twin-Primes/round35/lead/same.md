# R35 · Improvement at unchanged cutoffs on the actual composite pair

Here \(C=C_{.2},\ T=C_{.1},\ P,\ H,\ h,\ V\) and the single ordinary masses are **exactly** those of [R34 §§1–2](../../round34/lead/short.md). In particular this is not the differently centered test of [caps.md](caps.md). Under the same analytic inputs as R34's strengthened price comparison,
\[
 6.87750-o(1)\ \le [C,T]-[P,P]\ \le 7.81664+o(1),                \tag{S}
\]
and
\[
 \liminf\big([P,P]-([C,T]-m(C)m(T))\big)>.52312.
\]
Thus \(\limsup [C,T]\ge 7.817\) would suffice, or a limsup of the centered quantity at least \(-.5231\). **Neither is proved.** R34's simpler proof put this difference between 6.62903 and 7.998254; the remaining bracket width is below .93914. This is a width in proved comparisons, not a measured deficit of the prime-pair count.

## 1. Arithmetic estimates used on the same pair

The identity \([C,T]-[P,P]=[C,Y_{.1}]-[Y_{.2},P]\) has no negligible error. On the second bracket take the lower 2.33175 of [R34 §2](../../round34/correlation/rough-prices.md) and the upper \(Q=10/3-.06501144\) from [R20 test A](../../round20/correlation/folded-semiprime.md) and its [fourth term](../../round20/correlation/fourth.md), now on the prime input. This is the genuine \(Y_{.2}\) survival upper test, not a prime-only transfer: see [R34 §2](../../round34/correlation/rough-prices.md), retaining all first labels through .2 instead of restricting to .18. The distribution transfer onto P is the one-prime case in that section.

For \([C,Y_{.1}]\) apply the ordinary upper and lower Rosser supports through cutoff .1 at limiting level .6. As in [R27 §§2–3](../../round27/correlation/axis-lower.md), the genuine input is either a prime product with a smallest prime of exponent at most \(1/3+\delta\), or a two-prime product with both exponents between \(1/3+\delta\) and \(2/3\). The former has an admissible medium axis; the latter is expanded twice by HB3. If there is no medium axis, both prime factors give one long axis each and the short product has exponent at most \(24\delta+o(1)\). The rectangle error at level .6 is then \(X^{.9+24\delta+o(1)}\). In either medium-axis case use the following placements.

On the upper support apply the usual initial upper Rosser allocation at .6, as in R20 without further improvements. On the lower support the extra fact needed here is [the negative cutoff lemma](../../community/batch04/negative-cutoff.md), not a general assertion about lower sieves at .6. For small fixed \(\delta>0\), put \(\lambda=1-100\delta,\ D=.6\lambda\), and take a medium axis \(u\in[2\delta,1/3+\delta]\). The ordered exponent list rescaled by \(1/\lambda\) passes all even tests at .6, with largest entry \(\le .1/\lambda<2/15\). The lemma works for **every** \(r\in[0,1/3]\). Use \(r=(u-\delta)/\lambda\) if \(u-\delta\le\lambda/3\), and \(r=1/3\) otherwise. In the lemma's units one has first load at most r and
\[
 2r+y+2z\le1,\qquad 2r+5y+2z\le2.
\]
After multiplying the loads by \(\lambda\), the first load is at most \(u-\delta\); replacing \(\lambda r\) by u in the last two tests costs at most
\(2(\delta+(1-\lambda)/3)\), strictly below \(1-\lambda\). Thus there is room for a presieve modulus of exponent \(<\delta/10\), dyadic enlargements and the distribution slack (take the latter smaller than the remaining margins). Freeze the placement on one witnessing tuple and separate only the original order and prefix constraints as in R27. All presieve and recombination limits are those of the cited transfer. Large labels coincident with an input prime have negligible main-term cost, since these inputs have a fixed positive lower exponent. Thus both signs really transfer.

## 2. Replay

The ratio is 6, exactly as in [caps.md §3](caps.md) but with level .6 rather than .5. Put
\[
 V'=(1+c_{1/6}-\rho(5))/.6,\qquad U=(1+c_{1/6}+\rho(5))/.6.
\]
The prices in (S) are bounded outward from \(m(C)V'-Q\) and \(m(C)U-2.33175\), respectively. Run **py -3 -B same.py**; it uses the same directed harmonic integrals and alternating upper bound on \(\rho(5)\) as caps.py. The lower bound obtained is 6.87750113…, upper 7.81663818…, and the centered allowance exceeds .52312091. No measurement of the sign of \([C,T]-m(C)m(T)\) was used.
