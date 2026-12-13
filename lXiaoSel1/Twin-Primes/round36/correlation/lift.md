# R36 · Reopen the cut at .20, including disjoint discarded pairs

This is a recombination of existing paper certificates on the original integer sample; it does **not** bound the signed prime-pair discrepancy from below. Keep the notation, direction, weights and analytic inputs of [R35 same](../../round35/lead/same.md). In either orientation we obtain
\[
 \liminf[Y_{.2},P]>2.3536654.
\]
In particular, setting \(C=C_{.2}, T=C_{.1}\) without changing either set,
\[
  6.87750-o(1)\le [C,T]-PP\le 7.7947246+o(1),\qquad
  \liminf\{PP-([C,T]-m(C)m(T))\}>.5450354.
\]
A limsup of the raw \([C,T]\) above 7.7947246 would suffice; this remains open.

## 1. Two disjoint ledgers

Use the baseline of [R34 §2](../../round34/correlation/rough-prices.md), namely \((7/2)\log 3-4\log(3/2)\). The actual first mark \(u\) in the subtracted survival tests runs all the way from \(1/7\) to .20. The lower expression through \(1/7\) is also kept. In every such expansion \(u>v\) are the exponents of the first two **selected**, not necessarily least, divisors. Put
\[
 B_0(u)=\max(4/7,\min((1+u)/2,1-3u/2)).
\]
Use the exact small-prime survivor on the common initial terms before making the following replacements, with the subsequent brackets and limits as in [R28 §1](../../round28/correlation/rejected-pairs.md).

* On \(u+3v<B_0(u)\) retain the order 2, 3, 4 comparisons of R34, but stop the cut on u at .20 rather than the optional cheaper .18. Use the same upper envelopes for earlier levels in every later comparison. In particular the third-mark grid may change without spending any fourth-mark benefit twice. The second-mark quadrature uses the transformed coordinates \(t=u+v,v\), testing the upper bound \(T-v\) for u. The limiting first exponent is less than .20 throughout, so the condition on the remaining upper cutoff in R34 holds unchanged.
* On \((1+u)/2<u+3v<.6,\ 1/7<u<.2\), the rejected-pair contribution of [R28 §§1–4](../../round28/correlation/rejected-pairs.md) is paid in full. The original .265 endpoint played no role in that contribution: these are all in the original omitted positive terms at fixed u in the subtracted peel. For the true least-prime comparisons the opposite input here is P, one of the two inputs with \(m(A)\ge1\) used by R28. This extra charge is **not** a common transferable minorant for arbitrary inputs. All order 2–4 gains in the first bullet are disjoint from it already at the second mark.

## 2. Directed replay and implications

Run lift.py with Python 3 and NumPy. The program imports [R34's unmodified clipped grids](../../round34/correlation/cut_folds.py), at \(A_0=.20\), and [R28's unmodified integer calculation](../../round28/correlation/rejected_gain.py). The second grid is unchanged, the third uses \(R=4200,\ K=96\) with the directed slopes of [R27](../../round27/lead/endpoints.md), the fourth \(R=1400,\ K=20\). The four gains are respectively
\[
 .05812550991836,\quad .05734022775472,\quad .01145869180667,
 \quad .003458420006558.
\]
These are used **instead of** the old .10847357958622; the total is .130382849486308. Rational logarithm bounds give \(L>2.3536654\). Relative to the R35 truncated price 2.33175 this adds .0219154 on the positive side of the identity, giving the bounds above via the unchanged row costs of R35 same.

For the three corresponding **different** tests of [R35 caps](../../round35/lead/caps.md), each still at \(a=.2,\ b=1/12\), the identical addition raises the lower allowances for \(PP-\mathcal T_\theta\) to .0243854, .0571854 and .1557654 at \(\theta=4/7,.58,.60\), respectively. This also raises the two-tag-band .20/.295 row of [single-tags](../../round35/correlation/single-tags.md) by at least .02190, since that row used the untruncated \(L(.2)<2.33176\), not the floor 2.33175. No allowance for an initial cutoff below .20 is inferred here.
