# R23 · A true semiprime axis for the first signed term

**Supplement only to the raised parameters of [R22 combined](../../round22/lead/combined.md).** Keep its \(I=P+F\), where F consists of true two-prime products with both prime factors greater than \(X^{.265}\). We show a further reduction in **(2)** of that note:
\[
 \limsup\langle I,K\rangle\le(1+c_2)g-.0043161059582045 .
\]
Here g is the whole coefficient there **including** its previous four-position changes. Nothing changes in B or in the reverse test on that input. The present argument does not use an apparent gain obtained by paying the old 2–4 positions twice.

## 1. Choice of signed test

For the semiprime restrict to smaller exponent \(u\in(1/3,.4]\) and use that true prime factor as SW axis. The old bound is used everywhere else. The input mass in the variable u is \(du/(u(1-u))\), by ordinary semiprime counting, with no ordering factor since \(u<.5\). For the signed test made on the shifted integer, let v be the first selected prime exponent. Its price is one. Write
\[
 \theta(v)=\min((1+v)/2,1-3v/2),\quad d_0(v)=\max(.6,\theta(v)),\quad
 c(v)=\min(v,4(d_0(v)-v)/13),\qquad R(u)=\min(1-u,.4+.6u).
\]
The residual comparison is survival up to \(c(v)\) with negative sign. For \(v<12/85\) this means strictly below the first prime; for larger v it means the cutoff in the moving mark. We only change \(v\in[.125,.260]\).

As in [R22 adaptive-cluster](../../round22/correlation/adaptive-cluster.md), choose one of two options on each input cell and first exponent block of length .005. Either keep the **whole** old test including positions 2–4, or start again at the initial test with first-prime total level
\[
                          d=\max(d_0(v),R(u))
\]
and **no** further changes. The changed branch puts v in slot one and uses capacities \(u-v,d-u\) for the residual negative Rosser tuple. These are positive; \(d+u\le1,\ 5d-3u\le2\), where d is \(R(u)>d_0(v)\). Also \(2c(v)<d-v\) throughout, giving the first square test and, by the even cubic conditions, all later ones. Use two-bin greedy allocation, the small label in slot one and the fixed positive slack, occupied-tuple witnesses and Fourier recombination of R22. The original, unchanged strategy always remains available independently; it may use the original HB3 transfer on the semiprime, since it is an estimate of a separate piece on the same genuine prime cells. There is no need to replace a genuine prime on any modified piece. All strict margins can be taken on compact refinements before removing slack; an uncharged boundary strip costs nothing in the limiting extra gain.

## 2. Integer replay

Run first_buckets.py and [first_axis.py](first_axis.py) with Python 3 and NumPy, assertions enabled. The former checks the 52 old block totals by rerunning [raised_folds.py](../../round22/lead/raised_folds.py) with first indices retained. Their numerators sum to \(57890522359128+15171510479274\) at scale \(2\cdot10^{15}\).

For the other plan compute the positive difference in
\(G(d-v,c)=2\log((d-v-c)/c)/(d-v)\) over \(G(d_0-v,c)\).
This uses the R22 limiting coefficient equality before any changes. On a pair of grid cells \(u\in[j/V,(j+1)/V],v\in[i/V,(i+1)/V]\), \(V=12000\), take R down and \(d_0\) up; if the levels cross the certified gain is zero. Bound c below by
\[
 C_i=\min(i/V,\tfrac4{13}t((i+1)/V)),\qquad t(v)=d_0(v)-v.
\]
For each intermediate constant level p, \(s=(p-v)/c(v)\) belongs to \((2,4]\). In bounding the derivative
\[
 \frac{2}{(p-v)^2}\left(\frac{s}{s-1}-\log(s-1)\right)
\]
below, use v at the left and \(c=C_i\), since the brackets are positive and decreasing in s. The code checks that even these enlarged arguments do not exceed 4. This handles the decreasing side of the moving cutoff without assuming that c itself increases. Divide by the right endpoint for the harmonic price.

The tables use \(z=130V(p-i/V)\) and \(x=z-260VC_i\). The atanh ratio \(x/z\le1/2\) is nonnegative. Use 22 terms at scale \(10^9\) with downward rounding of powers via **two** successive multiplications and divisions. The deficit per stored power is at most 2 units, by the recursion \(e_{j+1}\le e_j/4+3/2\). Adding 256 to the total covers these losses, all term divisions and the tail. The checked maxima on z and the scale prevent signed-64 overflow. Sum each new lower score over the 60 v-cells of one block, compare with the old lower score, and take **only the positive excess**. This is a choice between two published lower certificates, not a comparison against a conjectured exact old gain. The input weight uses \(V/((j+1)(V-j-1))\), a lower bound by monotonicity of \(u(1-u)\) on this range. The last multiplication and summation use Python integers. The new numerator is 8632211916409 in units of \(1/(2\cdot10^{15})\).

Using only the looser .072 overlap, .00027510 paired debit and joint bound 5.989093 from R22, this would already give
\(\limsup\langle I,Y\rangle<5.984777\) and
\(\limsup(\bar D-.26346\bar T)/H<2.203913\).
These numbers are not estimates on the conditional parity ratio and do not imply the existence of twins.
