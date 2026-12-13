# R35 · A single selected prime, no pair charge or unmarked term

**Scope.** True arithmetic reduction on the original shift; not an estimate of its required signed discrepancy. Take \(h\in\{-2,+2\}\) fixed and use \(H,V,[\cdot,\cdot],P,PP= [P,P],m,Y_r,C_r,c_r\) of [R34](../../round34/lead/short.md). Put \(b=1/12\) on the opposite side throughout.

## 1. Fixed bands

Take \(1/6\le a=r_1<\cdots<r_k\le1/3,\ a\le1/4\), and \(.4<d\le.5\) with \(d+2r_k\ge1\). Let \(r_{k+1}=d\). With \(x_p=\log_X p\), set
\[
 B_d(n)=\sum_{i=1}^kY_{r_i}(n)\sum_{\substack{p\mid n\\r_i<x_p\le r_{i+1}}}1,
 \qquad D_d=[B_d,C_b]-m(B_d)c_b.
\]
Each summand uses exactly one selected prime. The cut on **all factors of the multiple** is fixed per band. There is no least-prime label selection, no product of two selected primes, no label above \(X^d\), and no unmarked term. Equivalently, before subtracting the scalar mean the raw sum is
\[
 H^{-1}\sum_i\sum_{X^{r_i}<p\le X^{r_{i+1}}}
 \ \sum_{t}V(pt/X)Y_{r_i}(t)C_b(pt+h).
\]
The outer p runs over primes only. The roughness of t and the genuine compositeness restriction on the shifted side are indispensable. A progression estimate without them does not resolve this test.

The following entries are rigorous strict lower bounds for \(\liminf (PP-D_d)\), not estimates of \(D_d\). The parameters are examples, not proved optima.

| fixed band starts | full cap .5 | lower cap d : allowance |
|---|---:|---|
| .18, .285 | .35226 | .47 : .07976; .4613 : .00046 |
| .20, .295 | .27797 | .47 : .00548 |
| 1/6, .22, .303 | .56123 | .45 : .10609; .4385 : .00044 |
| 1/6, .20, .245, .311 | .64234 | .43 : .00308 |

E.g. for the first row at .47, \(\limsup D_d\ge-.0797\) would suffice for infinitely many twins. No such assertion is made. In the table changing d changes both the test and its centering.

## 2. Paying the omitted semiprimes

For \(1/3<d\le1/2\) write \(S_d=C_d\). Its support consists only of two-part products for sufficiently large X, with
\[
 s_d=m(S_d)=\int_d^{1/2}\frac{dx}{x(1-x)}=\log((1-d)/d).
\]
The possible strip with both prime exponents above \(1/2\) has vanishing mass. More generally, repeated primes contribute \(o(1)\) in all brackets by a power saving; limiting faces of exponent cells can be removed by thin boxes and an upper sieve on the opposite side, as in [R34 §2](../../round34/lead/short.md).

A composite in \(C_a\) with least exponent \(\le d\) is counted by the band containing that exponent at least once. Other bands are inactive; within this one it may be counted several times. Hence \(C_a\le B_d+S_d\) pointwise. Also
\[
                   m(B_d)=m(B_{1/2})-s_d.
\]
Indeed a deleted tag \(x>d\) in the last band has remaining mass \(1-x<2r_k\), so the quotient is a single prime off null faces. The exponent of this tag is the smaller exponent, and the deleted tags run once over these semiprimes. Only the scalar equality is needed.

Three actual price bounds are used:
1. \(\liminf[Y_a,P]\ge L(a)\) from [R34 (1),(2)](../../round34/correlation/rough-prices.md).
2. \(\limsup[B_d,Y_b]\le U m(B_d)\) with \(U-c_b<\delta=1.000914\) from [R35 caps §§2–3](../lead/caps.md). This is the ordinary half-level upper sieve at ratio 6. Each band is a bounded nonnegative finite sum of fixed prime-factor boxes with all exponents above \(1/6\); multiplicities are retained.
3. \(\limsup[S_d,P]\le\kappa s_d,\ \kappa=3.269\), by [R20 test A](../../round20/correlation/folded-semiprime.md) and [its fourth term](../../round20/correlation/fourth.md), since \(10/3-.06501144<3.269\). Only an interval of balanced semiprimes is used. In particular the balanced two-axis HB3 transfer of [R27 §3](../../round27/correlation/axis-lower.md) applies; one does not use a prime near the square root as a medium axis. Test A bounds the true survival \(Y_{.2}\ge P\); the smooth positive dyadic weight and the restriction on the smaller prime are imposed on the input.

Now \(PP=[Y_a,P]-[C_a,P]\), and \([B_d,P]=[B_d,Y_b]-D_d-m(B_d)c_b\). The preceding inequalities give
\[
 \liminf(PP-D_d)\ge L(a)-\delta\,m(B_{1/2})-(\kappa-\delta)s_d. \tag{1}
\]
There is no assumed decorrelation of the extra labels. The omitted semiprimes are paid at the true upper rate; the subtraction of \(\delta\) in their cost comes solely from the change in the scalar mass of the tags.

## 3. Integer replay

Let \(T(u)=u\omega(u)\), with \(\omega\) Buchstab's function. Then
\[
 m(B_{1/2})=\sum_i\int_{r_i}^{r_{i+1}}\frac{T((1-x)/r_i)}{x(1-x)}\,dx,
 \qquad r_{k+1}=1/2.
\]
This follows by distinguishing the selected prime in the ordinary harmonic simplex of [R34 §5](../../round34/correlation/rough-prices.md), leaving a rough factorization of total \(1-x\). The factor \(1/j!\) becomes \(1/(j-1)!\); no additional ordering or factor of two remains. Summing its scaled renewal recurrences gives \(T=1\) on \([1,2]\) and \(T'(u)=T(u-1)/(u-1)\) thereafter.

Run [single_tags.py](single_tags.py) with Python 3. The mesh is \(1/N,\ N=600000\), scale \(Q=10^{14}\). Store upper bounds for \(QT(i/N)\), starting at Q and adding \(\lceil T_{\rm grid}[i+1-N]/(i-N)\rceil\) for the step from i to \(i+1\) past \(2N\). This uses the right numerator and left denominator since T increases. For an x cell \([i/N,(i+1)/N]\) in the band beginning at \(r=R/N\), the index \(\lceil N(N-i)/R\rceil\) gives an upper numerator. Multiply by \(N/(i(N-i-1))\) and round upward to price that cell, including its width. All indices used lie between N and \(5N\). The log bounds in L and \(s_d\) use the directed positive atanh series of R34. All final comparisons are rational; floating prints are diagnostic only.
