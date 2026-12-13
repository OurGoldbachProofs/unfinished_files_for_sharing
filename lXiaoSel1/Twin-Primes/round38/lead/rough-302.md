# R38 · A rough Chen bound at .302 on the original shift

**Status.** Analytic paper deduction from the stated local estimates, not a formal verification or priority claim. No multiplier or auxiliary integer is needed in the conclusion. The surviving alternatives remain indistinguishable: a prime or a product of two primes.

## 1. True sample

For \(h=+2\) and for \(h=-2\) separately, let \(N_b\) count
\[
 X<n\le2X,\quad n+h\text{ prime},\quad
 P^-(n)>X^b,\quad \Omega(n)\le2 .
\]
Let \(H=2\prod_{p>2}(1-(p-1)^{-2})X/\log^2 X\). Then the following strict lower bounds hold for \(\liminf_{X\to\infty}N_b/H\):

| b | lower bound |
|---:|---:|
| .280 | .348 |
| .290 | .188 |
| .300 | .031 |
| .301 | .0157 |
| .302 | .000297 |

The same bounds hold under any fixed nonnegative smooth weight \(V(n/X)\) of integral one supported in \((1,2)\). We prove them in that form; use lower approximations of the sharp indicator, then let the lost integral tend to zero. The columns cannot be added. In particular, if twins have zero normalized mass on some sequence then the corresponding **exact** two-prime layer must on that sequence satisfy all five lower bounds.

## 2. Upgrade the starting rough sample, without double use

Use \(T_a=[Y_a,P]\) as in [R28](../../round28/lead/triple.md), so at this point all rough n are included, with \(Y_a=1_{P^-(n)>X^a}\). Keep the estimates for two, three and four positions of R28's final calculation, and **replace**, not add to, the last rejected-pair payment by the [new certificate](../../round36/correlation/outside.md):
\[
 \liminf T_{.265}\ \ge\
 .80342095039190+.05899573835789+.01700316244588+.006888833836265
 =.886308685031935.                                                \tag{1}
\]
The last payment exhausts only selected subcells of
\(1/7<u<.2,\ 2/15<v<\min(u,.15),\ u+3v>(1+u)/2\).
Here the old positive pair was omitted, since it failed the old cubic test; also \(u+v>2/7\), so it is not an improved two-position cell of R15. The third- and fourth-position changes were made inside retained pairs. The new rejected cells have both labels below .2, so their very same gain applies in the original .265 sieve: it is the same first peel, same residual level and same ensuing prefix test for these u. This is why the finer 2800/30 fourth mesh of R28 and the new rejected term are compatible. The settlement at \(c=.085\) in R36b is essential; no use of the positive lower-sieve formula below ratio 2 is involved.

## 3. Switch at .279 from a divisor test to an exact product test

Set \(a=.279\). First subtract the exact least-factor slice \(.265<v\le a\), in the same way as [R28 §4](../../round28/lead/triple.md), using upper price \(2/t(v)\) against \(dv/v\) with \(t(v)=1-5v/2\). In the enlarged range \(t\ge.3025>v\), \(v+t\le.6025\), \(2t+5v=5(v+t)-3t=2\), and \(t/2<v\). Thus the slot swap of [R26 §2](../../round26/lead/two-slots.md) applies on all compact subcells with fixed reserve: for a medium prime-input HB axis u put v in slot 2 when \(u<t-50\delta\), and otherwise in slot 1, with \(u-\delta-v\ge.0235-51\delta\). Sieve the cofactor only through exponent just below \(t/2\), an upper test, and pass to the limit. The no-medium case is unchanged at total level below \(5/8\). Hence
\[
 T_a\ge T_{.265}-2\log\frac{a(1-2.5\cdot.265)}{.265(1-2.5a)}-o(1).
\]
The subtracted number is less than .321932378.

At this point \(4a>1\). To reach \(N_b\) from \(T_a\), remove **only** two disjoint kinds of integers:

1. every true three-prime product with least exponent above a;
2. every true two-prime product with smaller exponent in \((a,b]\).

The first price is not repeated on the final cutoff interval. Both classes have a true prime SW axis: for the first take the least occupied prime dyad, with prime exponent between a and \(1/3+o(1)\); for the second take the unique smaller prime with exponent \(\le.302\). The other factors enter the bounded complementary input. Use ordering by occupied dyads, dividing out the factorials of multiplicities in each dyad; repeated factors have cost \(O(X^{1-a})=o(H)\). At fixed boundary constraints the prime at the least dyad has only interval clips. On the prime output use [R20 Test A](../../round20/correlation/folded-semiprime.md) including its [fourth replacement](../../round20/correlation/fourth.md). This is the original transfer with genuine medium axis, as in [R28 §2](../../round28/lead/triple.md). It is not an upper sieve on the product modulus of both input primes. All output labels are at most \(X^{.2}\) so coincidences with the true input primes do not occur. Each price per unit of ordinary mass is at most
\[
 10/3-.055563963194215-.009447478752333 < K=3.268322 .
\]
By the ordinary prime number theorem the two respective masses are
\[
 m_3(a)=\int_1^{1/a-2}\frac{\log t}{1+t}\,dt,\qquad
 m_2(a,b)=\log\frac{b(1-a)}{a(1-b)}.
\]
No R28 extra savings on the three-prime cells are needed. At \(b=.302\) the two charges are \(<.199218796\) and \(<.364860010\). The net is \(>.00029750\). Continuing the first divisor test through b would not give this argument.

## 4. Reproduction

Run [rough_302.py](rough_302.py) with Python 3 and assertions enabled. The four inputs in (1) have respective upstream scripts [second](../../round27/lead/second.py), [third](../../round27/lead/third.py), fourth replay with --replay, and [outside](../../round36/correlation/outside.py). The final calculation uses rational arithmetic. It bounds logs above by 36 positive atanh terms with a geometric tail. On putting \(z=1-1/t\) in the first integral, the integrand is \(-\log(1-z)/((1-z)(2-z))\). Its series coefficients \(b_j=(b_{j-1}+\sum_{i=1}^j1/i)/2\) are nonnegative and \(\le j\), so after integration the remaining terms from index 80 cost at most \(z^{81}/(1-z)\).

The part not bounded in the direction needed for twins is \([1_{P^-(n)>X^b,\ \Omega(n)=2},P]\) on exactly this sample. Nothing in the above proves it smaller than the corresponding lower bound.
