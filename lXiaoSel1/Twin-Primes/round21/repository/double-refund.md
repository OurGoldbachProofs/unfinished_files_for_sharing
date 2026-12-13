# R21d · Reclaiming the true non-minimal marks in the reverse test

**Paper deduction.** We retain an actual nonnegative contribution dropped in [sliding §1](../lead/sliding.md). The first test below uses its exact labels, not the half-price error in isolation. There is also a **separate**, nonadditive result for [unit price](../correlation/unit-price.md). Throughout \(L=\log X,\ H=\mathfrak S X/L^2\); take either shift \(n=m\pm2\), \(X<m\le2X\), and normalize counts by H. Write \(T_c=1_{P^->X^c}\), \(I=P+F\) where P is primality and F is the actual semiprime indicator with both factors \(>X^{.265}\). Angle brackets use the mean of orientations as in [joint](../lead/joint.md). All estimates hold separately for each sign before averaging.

## 1. Which population is available?

**Sliding.** Write
\[
 J=T_{.154}(1-k/2)_+,\qquad k=\#\{p\mid m:X^{.154}<p\le X^{.260},\ p\text{ prime}\}.
\]
Let B denote **exactly** the moving cutoff error of [sliding §1](../lead/sliding.md), with \(a=1/7,\ h=1/4,\ \rho(y)=5\max(.6-y,(1-y)/2)/16\). The signed upper W and its fixed half-price correction E there satisfy \(W+E\ge J\ge I\). We obtain
\[
                      \liminf\langle J-I,B\rangle>.02370458.            \tag{1}
\]
Hence the second inequality of sliding (1) admits a subtraction of this amount in the asymptotic upper. For example using the same rounded total 6.060770 there and the original [paired price](paired-price.md) debit .00027510,
\[
 \limsup\{Q+\tfrac12([P,P]+\langle F,F\rangle)\}
       \le (6.060770-.02370458-.00027510)/2<3.018396 .
\]
The first and second debits are distinct: here the endpoint with B must have a prime factor \(\le X^{.25}\), unlike either member of the old paired-price test. The direction of deduction follows from
\[
 \langle I,B\rangle\le\langle W+E,B\rangle-\langle J-I,B\rangle.
\]
If one has only kept \(\langle Y,B\rangle\), restore I **before** this comparison; otherwise the Y-minus-I part of the debit would overlap.

**Fixed alternative.** Let \(B'=T_{.132}(k'-1)_+\) with marks in \((.132,.245]\). The [R20 test A](../../round20/correlation/fourth.md) used in [unit price §2](../correlation/unit-price.md) is a nonnegative majorant of \(T_{.2}\), since its corrections all have a selected exponent below .2. We obtain
\[
                   \liminf\langle T_{.2}-I,B'\rangle>.03579015.        \tag{2}
\]
This is deductible only from the fixed alternative charging all of \(T_{.2}\) on the reverse. The bounds (1) and (2) do not share the same input or underlying test and are not added.

## 2. Two labels, without the cost of choosing a pair

All the following selected quantities are prime exponents, and comparisons always refer to their actual primes. Up to negligible repeated factors, the exact weight B on n counts pairs
\[
 x=\log_X P^-(n),\qquad y=\log_X p,\quad p\mid n,\quad
         1/7<y\le1/4,\qquad \rho(y)<x<y.                              \tag{3}
\]
Indeed for \(P^-(n)>X^{1/7}\), either there is no mark or the least mark cancels the one subtraction from \(T_a\); every other eligible mark contributes once. If the least prime lies below this threshold the same description holds without a subtraction. For \(B'\) replace the label conditions by \(.132<x<y\le.245\). Thus there is **one distinguished least prime** and all the other eligible primes, not an arbitrary pair of which one has to pay an unknown multiplicity. The repeated-factor exception costs \(O(X^{1-.117})=o(H)\) on the selected rough supports, with bounded multiplicities.

On m designate its **least** prime r of exponent u. To lower-bound the first weight in (1), take products of two to four true primes restricted as follows:
* \(.154<u\le.260\): require all companions \(>X^{.260}\), weight \(1/2\).
* \(.260<u\le1/3\): require all companions above r; price 1. Use two-factor products only if \(u\le.265\).
In the first line the product has exactly one mark, and in neither line can it be in I. For (2) take \(.2<u\le1/3\) with all companions above r, price 1 and the same two-factor restriction. These are subsets, so possible spill at the endpoints is immaterial.

Write \(s=1-u\) and \(z=\max(u,.260)\) in (1), \(z=u\) in (2). In units \(X/L\) the mass per \(du/u\), excluding the stated price, is bounded below by
\[
 m(u)=\frac{1_{u\le.265}}s+\frac{(\log((s-z)/z))_+}{s}
       +\frac{(s-3z)_+^2}{12(s/3)^3}.                               \tag{4}
\]
The first two terms are from the prime number theorem and the reciprocal-prime integral over an unordered pair of companions. For a triple of companions the triangle has area \((s-3z)_+^2/2\), the ordering divisor is \(3!\), and the product of their three exponents is at most \((s/3)^3\). Here and below fixed interval endpoints are handled by a fixed outer mesh first, then refined after taking the large-X limit. Equal prime axes are negligible as in [R6 §2](../../round06/sieve/r6-parity-axis.md).

## 3. Five level placements

On a true-product box of m, use r as the SW axis in [Pascadi v2, Prop. 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4), with the other product as the bounded complementary input. We require the two marked divisors of n and no prime below the one of exponent x, so the remaining negative Rosser tail is cut off **at x**, not at y. For each box choose the highest feasible total exponent d from the following table. Write \(R(v)=\min(1-v,(2+3v)/5)\), \(\theta(v)=\min((1+v)/2,1-3v/2)\). The entries in the last column are the available capacities after placing the two marked primes, before slack and the auxiliary presieve.

| d | additional restrictions | placement | free slots and capacities |
|---|---|---|---|
| \(R(u+x)\) | \(y<u,\ d>u+x\) | y in 1, x in 3 | 1,2: \(u-y,d-u-x\) |
| \(R(u+y)\) | \(x<u,\ d>u+y\) | x in 1, y in 3 | 1,2: \(u-x,d-u-y\) |
| \(R(u)\) | \(x+y<u\) | both in 1 | 1,2: \(u-x-y,d-u\) |
| \(\theta(x+y)\) | \(d>u+x+y\) | both in 2 | 1,3: \(u,d-u-x-y\) |
| \(\theta(y)\) | \(d>u+y\) | y in 2, then x by greedy | 1,3: \(u,d-u-y\) **before** x |

Use only cells with \(d>3x+y\). In the first three lines, denoting by b the mark in slot 3 or zero, the two crucial exponents are \(d+(u+b)\le1,\ 5d-3(u+b)\le2\). In the last two lines, with t the slot-2 total, the exponents are \(2(d-t)+t\le1,\ 2(d-t)+5t\le2\). Slack is supplied by reducing the total level and each capacity as in [R17 §§1–2](../../round17/repository/product-refund.md). In the last line the first remaining singleton x has its square fitting since \(d-y>3x\). All lower tails have their first square fitting because \(d-x-y>2x\), and subsequent squares follow from their even cubic tests or the preceding even cubic. Descending two-way greedy placement therefore suffices; no third active tail slot is required.

Use a common fine subdivision of all the exponent boxes, first taking strictly admissible compact subcells and reserving arbitrarily small fixed positive slack there. Add the small modulus in slot one. For the lower estimate combine its upper times the large negative tail with the small lower minus small upper as in [R5 §3](../../round05/repository/prime-support-transfer.md), all multiplied by the two positive divisibility labels. Their principal densities are \(1/(\ell-1)\) on each large marked prime \(\ell\), giving \(dx/x,dy/y\). The two marked primes are the largest and second largest primes in the **selected modulus**, because all tail primes are smaller than the actual least one on n. They need not be the largest primes of n. Thus no large coefficient multiplicity is lost. Freeze assignments on each occupied dyadic tuple and separate the ordering and level cuts by [R2 §4](../../round02/repository/pascadi-upper.md); this uses no estimate on arbitrary moduli to depth d. The principal coprimality loss is \(O(X^{1-.154}L^{O(1)})\) by the bound for a shared prime divisor of m and the selected modulus. Use the fixed small cutoff first, then send it to zero at fixed slack, and finally remove the slack on the compact cells. The joint presieve gap vanishes as in R5. This reasoning also handles fixed nonnegative smooth cutoffs of integral one by partial summation.

Writing \(\Delta=d-x-y\), the certified cells have \(2<\Delta/x<4\). Thus the allowed lower, per \(m(u)\) times the indicated price and \(du/u\,dx/x\,dy/y\), is
\[
                    \frac2\Delta\log\frac{\Delta-x}{x}.                \tag{5}
\]
The sign is positive on the selected cells. All cells not retained can be discarded by positivity of the genuine count.

## 4. Reproduction

[double_refund.py](double_refund.py), Python 3 and NumPy, uses grid denominator 6000. It takes strict interior cells, lower envelopes of R and theta, and upper endpoints in all slot tests. Formula (5) increases with the residual level for \(2<\Delta/x<4\) and decreases in x, so the code takes \(\Delta\) down and x up. For its log the positive atanh terms use \(z_0=(\Delta-2x)/\Delta\), powers rounded down at scale \(10^{12}\) and terms through degree 9. Harmonic denominators are rounded up by endpoint choice. In (4) use the smaller s in positive differences, larger s in denominators, larger z and a 15-term positive series for the log. Fixed dimensional endpoints, simplex cuts and the boundary of the least-prime condition have zero limiting density. The code uses strict exponent cell gaps in the marked labels; no gain is counted twice.

In the sliding calculation, successive subtotals for \((.154,.200],(.200,.260],(.260,.265],(.265,1/3]\) exceed .00957857, .01168894, .00096970 and .00146736 respectively. The unrounded sum is \(>.02370458\). In the fixed calculation the unrounded sum is \(>.03579015\). The useful gain is a tighter upper bound for the joint count, not an upper bound below 1 on the sign ratio.
