# R34 · One or two prime divisors on the actual composite pair

Paper deductions from the stated sieve inputs. **No discrepancy threshold below has been proved.** This replaces the statistic; it does not bound the R33 remainder.

## 1. Purely arithmetic bracket

Let \(V\ge0\) be smooth of integral 1 supported in \((1,2)\), \(h=2\) or \(-2\),
\(L=\log X,\ H=2\prod_{p>2}(1-(p-1)^{-2})X/L^2\).
Write \([A,B]=H^{-1}\sum_m V(m/X)A(m)B(m+h)\) and \(m(A)=\lim_X (L/X)\sum_m V(m/X)A(m)\) when it exists. Use \(P\) for the prime indicator, \(PP=[P,P]\), \(Y_a=1_{P^->X^a}, C_a=Y_a-P,\ c_a=m(C_a)\). Then
\[
 PP=[C_a,C_b]-[C_a,Y_b]+[Y_a,P]
   .
\]
In the opposite direction \([C_a,C_b]-PP=[C_a,Y_b]-[Y_a,P]\). Thus if \(L_a,U_a\) bracket the prime-input price of \(Y_a\), and \(L_b,U_b\) the per-unit \(C_a\)-input price of \(Y_b\), then
\[
 c_a L_b-U_a-o(1)\ \le [C_a,C_b]-PP
 \ \le c_a U_b-L_a+o(1).                                      \tag{1}
\]
All inputs are on the original shift. Neither \(C_a\) nor \(C_b\) contains a prime; the lower side of (1) is substantive even if PP is zero.

## 2. Baseline sieve inputs

For fixed \(a=.2,.22,.188\), use \(D_a=4/7,4/7,1/2\), respectively, and \(b=.1\) or \(.125\), \(D_b=1/2\). Levels mean limiting values from below. Apply the dimension-one linear sieve with local density \(1/(p-1)\) at odd p, zero at 2. The bracket removes the singular series, so the prices at cutoff t and level D are \(e^{-\gamma} f(D/t)/t,\ e^{-\gamma} F(D/t)/t\). The ordinary transfer for prime products at D below 1/2 is [R31, signed-second §2](../../round31/repository/signed-second.md); ordinary BV suffices on the prime input at this level. Small primes dividing a product cannot cause an extra main factor: remove overlaps by the product-box argument there, at fixed positive cutoff. In particular boundary pieces of fixed exponent boxes are negligible by positive upper sieve and the ordinary integral, taking the box width to zero last. For the prime-input level below 4/7 use [R13 §§2–3,5](../../round13/sieve/rosser-sign.md) and [R15 §1](../../round15/lead/two-mark-gate.md): use the real small presieve, then fixed prime boxes in the appropriate upper or lower Rosser support; the square-prefix test needed for two-factor allocation holds for a first untested prime by \(2a<D_a\), and later by the previous cubic test. Take the small presieve cutoff to zero with slack as there. No maximum over residues at the level 4/7 is used. The lower and upper constants respectively are
\[
 L_a=(2/D_a)\log(D_a/a-1),\qquad U_a=2/D_a,
\]
since \(2<D_a/a<3\). On the composite input, \(s=1/(2b)\in[4,5]\) gives
\[
 U_b=4\left(1+\int_1^{s-2}\frac{\log v}{1+v}\,dv\right),\qquad
 L_b=4(1+c_{2b})-U_b.
\]
Indeed \(F(s)+f(s)=2e^\gamma\omega(s)\) for \(s\ge 2\) by the delay equations, and \(1+c_t=\omega(1/t)/t\). Here the ordinary mass in the last formula for \(L_b\) is at **twice** the cutoff exponent.

## 3. Labels and residual arithmetic

Take the first price of [two-label §§1–2](../repository/two-label.md) at the actual cutoff \(a\ge1/6\):
\[
 B_a=Y_a\left(N-\sum_{x<y}\big(1_{x+y<1/2}
        +2\cdot1_{a<1-x-y<x}\big)\right),
\]
where N counts the distinct prime divisors of the first integer with exponents in \((a,1/2]\), and the sum uses unordered pairs from them. Then \(B_a=C_a-6E_{5,a}\) up to null boundary pieces, where \(E_{k,a}=Y_a1_{\Omega=k}\). Indeed a giant greater than the square root can only accompany one or two other parts; with no giant a three-part list pays only on the largest pair, a four-part list pays the three short pairs, and a five-part list pays all ten pairs. The six-part boundary and repeats cost \(o(1)\) in this bracket as in that proof. All double labels have total exponent below \(1/2\) or strictly between \(2/3\) and \(1-a\). Define
\[
 \mathcal T_{a,b}=[B_a,C_b]-m(B_a)c_b .
\]
By (1) and nonnegativity of \([E_{5,a},C_b]\) one has
\[
 PP\ge \mathcal T_{a,b}+L_a-c_a(U_b-c_b)-6m(E_{5,a})c_b-o(1).    \tag{2}
\]
For \(a\ge.2\) the last debit vanishes. These are one- and two-prime products d with \(P^+(d)\le\sqrt X\), but the **whole multiple** must pass \(Y_a\), and the opposite side is the true \(C_b\). This is not an unweighted distribution in a progression; bounding these centered sums remains open.

## 4. Directed figures

[asymmetric.py](asymmetric.py) gives the following strictly outward bounds, with endpoints interpreted as liminf/limsup for (1) and liminf of \(PP-\mathcal T\) for (2).

| a | b | lower in (1) | upper in (1) | additive allowance in (2) |
|---|---|---:|---:|---:|
| .2 | .1 | 6.62903 | 7.998254 | .34150 |
| .22 | .1 | 5.19943 | 7.090896 | .07179 |
| .188 | .1 | 7.13339 | 9.146578 | .01974 |
| .2 | .125 | 4.44180 | 6.126830 | .18354 |

In particular a limsup of at least 8 for the first raw pair bracket suffices; the first column's existing floor is below the required threshold by about 1.36922. This is a gap in proved bounds, not an estimate of a real shortfall. Alternatively \(\limsup\mathcal T_{.2,.1}\ge-.3414\) suffices. The .188 row invokes only ordinary level 1/2 inputs.

For a **different** symmetric check take \(a=b=1/6\), the prime-input lower \(L=(7/2)\log(17/7)\) at 4/7, and the composite-input upper at .6 by the upper Rosser support transfer [R20](../../round20/sieve/CI-folded.md) §3, [R26](../../round26/lead/two-slots.md) and [R34](../correlation/rough-prices.md) §2. The latter is \(U=(10/3)(1+\int_1^{1.6}\log(v)/(1+v)\,dv)<3.545977\). Alternatively peel the least prime above \(1/7\) as in R15 to get \(L_1=(7/2)\log 3-4\log(6/5)>3.115856\). [short.py](short.py) gives upper thresholds 5.294079 and 5.283784 for the symmetric composite bracket or centered two-label allowances .30439 and .31469. For sharper ordinary constants, the no-two-large version and stronger two-sided price choices see the two R34 companion notes. None of these allowances can be added together.

For reproduction the ordinary densities \(g_k(t)\) at total exponent t satisfy \(g_1(t)=1_{t\ge a}/t\) and \(t g_k(t)=\int_0^{t-a}g_{k-1}(v)\,dv\), with the integrand zero below its support. This follows by summing the k exponents on the harmonic simplex (the factorial is already divided out). Use a \(1/300000\) mesh and scale \(10^{14}\) for the asymmetric table. Each lower cell uses the cumulative integral to the left endpoint and the right denominator; upper uses the reverse. At total 1 the integral stops exactly at \(1-a\). Logs of ratios at most 3 use 24 odd powers of the atanh series, truncated tail below one scale unit, total upper rounding 128 units. The integrand for U increases on [1,3], so right cells and rounded-up logs suffice.
