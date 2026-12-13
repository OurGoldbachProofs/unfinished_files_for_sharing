# R46 · Any fixed logarithmic width on the replacement-prime scale

**Scope.** We use [one-pool](../../round45/lead/one-pool.md), with the improvement in
[reciprocal §4](../repository/reciprocal.md). Here the narrowing is measured in
the scale **of the partner prime**, not always that of the product. We do not
deduce an arbitrary fixed inverse-logarithmic width in the total scale.

## 1. The statement

For any fixed \(B>0,\ 0<c<1/12\), and all sufficiently large fixed n (depending
on B,c), set
\[
 \alpha=\frac1{100n(1+B)},\qquad J=(\log Z)^\alpha,\qquad
 I=(Z,Z(1+1/J)).
\]
For every sufficiently large Z the assertion of [one-pool §1](../../round45/lead/one-pool.md)
holds with exponent c in place of .0147, and additionally for **every pair**
of partners \(y,y'\) from either sign at the fixed base a,
\[
     \frac{|y-y'|}{\min(y,y')}\le
        \frac{1}{(\log\max(y,y'))^B}.
\]
In fact each prime axis in the grid ranges in a single interval of that
relative length measured in its own scale. One may use
[growing-grid](../lead/growing-grid.md) as well, with the new \(\alpha,J\).
The length-three progression input there is separate from the analytic argument.
In the alternative where the partners come from the large pool, their
relative separation is \(O_{B,c,n}((\log Z)^{-B})\). In the other alternative
only \(O_{B,c,n}((\log Z)^{-\alpha B})\) follows by this method.

## 2. Loss budget

Use the choices of \(\delta=\gamma,d,\rho,\sigma\) and the tolerances and fixed W
of [reciprocal §4](../repository/reciprocal.md), with \(\gamma/(1+\gamma)>c\).
Use [Hughes v1 Theorems 12 and 36, second estimates](https://arxiv.org/html/2612.15815v1#S10)
with \(c_{\rm band}=2,\ \vartheta=1/3,\ \kappa=1/20,\ A=2B+60\).
Only **then** choose n large enough for the deletion argument, and hence
\(\alpha\); \(L=\log X\) and all scale centers are as in one-pool §2 with
the new parameters. At each center T use the width
\[
           \Delta_T=\frac{L^{-\alpha}}{20(n+2)(1+\log T)^B}.
\]
Thus the original dilation and buffer bounds continue to hold, all sides
still have log-length \(>.9J\) eventually, and the stated ratio bound follows
from \(T< y,y'\le(1+\Delta_T)T\). Small-axis widths are
\(\asymp_{B,n}L^{-\alpha(1+B)}\); power-axis widths are
\(\asymp_{B,n,c}L^{-\alpha-B}\), with constants also allowed to depend on
the fixed intermediate \(\gamma\). By fixed-modulus prime counting, the
number of tuples divided by \(X^{1+\delta}\prod_iY_i\) is at least a constant
times
\[
 L^{-\,2-2B-2\alpha-n\alpha(2+B)} \gg L^{-\,3-2B}.
\]
Here both power axes, including the auxiliary r, pay the new width, but
the n small axes have only a **bounded total** logarithmic cost. This is
why the choice of K in Hughes is not circular. The start \(L^\alpha\) is
above \(C_\flat\log\log Z\) for every fixed \(C_\flat\) and below
\((\log Z)^\kappa\). All small cells remain in their prescribed bands.

The prime powers and endpoint terms in one-pool §2 are still negligible.
In the ordinary prime BV bounds on q increase the error exponent at both
endpoints by any fixed power needed to absorb \(\Delta_X^{-1}\); take
the two Bonferroni orders around \(100(B+2)\log L\).
The omitted factorial tail is then smaller than \(L^{-2B-30}\), even
allowing a fixed power of \(\log L\) from the model. The corresponding
moduli remain \(\exp(O_{B,n}((\log L)^2))\), also allowing dependence on
the fixed Hughes model exponent. In the two-form bound the sieve
interval length still has log asymptotic to L. For the other second
moment, BV in the smaller partner cell absorbs \(\Delta_{Y_i}^{-1}\)
because that loss is \(O_{B,n}((\log Y_i)^{B+1})\).
Equivalently one may use Brun–Titchmarsh on the short interval up to
\(Y_i^{1/4}\), since \(\log(\Delta_{Y_i}Y_i/Y_i^{1/4})\asymp\log Y_i\).
The large-divisor tail in the distinct-pair estimate is unchanged.

## 3. Uniform selector bound at the new widths

In [strict-micro](../../round45/lead/strict-micro.md) at level \(d\) as in
reciprocal, put \(\mathscr L=\log(NM)\sim L\), \(N=Y_i,\ M=X\).
For any fixed nonnegative integer \(b>2B+10\), replace the error exponents
8, 30, 40, 50 by \(8+b,30+b,40+b,50+b\), respectively. This first sets
the required dispersion precision, then its conductor exponent, then the
Bonferroni constant. The discarded Euler factors, factorial extensions
and the artificial harmonic weights admit this change, since
\(w=\exp(\mathscr L^{\alpha/10})\) dominates every fixed power of
\(\mathscr L\) and \(w^{O_b(\log\mathscr L)}<N^{.1}\).
The two cell counts have product
\(\gg_{B,n,W}NM L^{-3-2B}\). Therefore the additive error vanishes after
normalization by this product and multiplication by \(\mathscr L\).
Gram estimates up to \(WT^2\) (now T is the conductor threshold) still
have arbitrary logarithmic accuracy: on even the small axis both the
modulus range and the width loss are fixed powers of \(\log N\), so take
Siegel–Walfisz at both endpoints with a sufficiently high fixed power.
This is the sole change to the relative-width hypothesis in strict-micro §3.
The selector coefficient stays \(2/d\).

The four-rectangle contradiction, pigeonholing and grid arguments are
now unchanged. The fixed powers of logarithms in the integer densities
may depend on B. The smallest successful partner cell still supplies
more than \(\exp(J/3)\) primes after normalization. There is no step
here taking \(\Delta_{Y_i}=L^{-B}\) for every i.
