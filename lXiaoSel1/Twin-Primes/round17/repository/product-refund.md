# R17 · An actual product exclusion in the .265 upper estimate

Paper proof for review. Keep the [R16 combined upper](../../round16/lead/folded-upper.md), and **only** change the E term of [R15](../../round15/lead/three-mark-cap.md). Unlike extending its initial Rosser expansion, we account for actual composites at the other end \(n=m+2\) of selected m-products. We obtain
\[
 \limsup D_{.265}/H \le \limsup C_{2,.265}/H
 \le \limsup T_{.265}/H <3.21264 .                         \tag{1}
\]
There is **no** assertion of an upper bound below 1 on \(D/T\), nor of nonzero twin count. In particular (1) is above the \(2\log(147/53)\) saturation comparison.

## 1. Costs on a fixed genuine input

As before \(H=\mathfrak S X/L^2,\ L=\log X,\ X<m\le 2X\). For m with \(P^-(m)>X^\alpha,\ \alpha=.154\), let k be the number of its distinct prime factors with exponents in \((\alpha,b],\ b=.26\). In
\(E=H^{-1}\sum_{m+2\ \mathrm{prime}}(k-2)_+\)
on this population, repeated factors have negligible cost. Select any unordered triple of labels out of k, charging it \(6/(k(k-1))\). Fix the sorted actual prime-product box for m, including all factors outside the selected triple. There are four to six factors. Denote the mass of this box by Z. The old upper coefficient on the number of n prime is \(10/3\), in units \(Z\mathfrak S/L\), summing errors over the boxes as in [R2 §§2–5](../../round02/repository/pascadi-upper.md).

An **axis** of exponent u can be any nonempty proper subproduct of these factors. On disjoint small boxes, its coefficient is 1-bounded by unique factorization; deleting repeated or same-cell factors is legitimate by [R6 §2](../../round06/sieve/r6-parity-axis.md). It is supported on rough numbers and is Siegel–Walfisz for [Pascadi v2, Def. 4.3 and Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4). Indeed, for a small modulus, fix all factors but one in the axis. On the reduced classes, omit fixed products not coprime to the modulus or to the auxiliary d. For each retained product apply prime SW on the remaining interval, including a dyadic restriction on the product if necessary. Removing primes dividing d costs \(O(\tau(d))\) per fixed product, negligible in the required bound since that prime has scale at least \(X^\alpha\). The number of fixed products is at most a constant times the full axis scale divided by the remaining prime scale. For larger-than-polylog moduli use the trivial progression count and reciprocal-totient bound as in R2. All scale comparisons here are on full dyadic lengths, not short-cell lengths. The complement is also 1-bounded. Use axis choices at the level of boxes, not variable weights on the SW input.

Write
\[
 R(t)=\min(1-t,(2+3t)/5),\qquad
 c=\max(.6,\ \max_u R(u)).
\]
One available coefficient for the prime upper bound is \(2/c\): use [R6 §2](../../round06/sieve/r6-parity-axis.md) when \(c>.6\) and the old least-axis bound otherwise. We give another coefficient which can be better even when no axis reaches \(1/3\).

## 2. The p-dependent route, and the genuinely counted nonprimes

In the ordinary upper test on **n** use the old presieve and a large-prime cutoff \(X^{.210}\) with limiting total level .6. This is still an upper bound on primality. Beyond the initial cubic threshold \(v=.2\), the upper polynomial simply omits the negative terms. Its coefficient is still \(10/3\), since \(1<.6/.210<3\). Fix a prime p of exponent \(v\in[.12,.21]\), one of the possible first selected factors of n above the presieve. Its term is negative and uses a lower test for absence of primes below p on the large-prime part. Put
\[
 d_0(v)=\max(.6,3v),\qquad d(v)=\max(c,\ \max_u R(u+v)).
\]
When \(d(v)>d_0(v)\), use the lower polynomial at remaining level \(d(v)-v\), with p excluded from its support. This includes reinstating some omitted terms when \(v>.2\). It is a valid replacement because the exact large-prime survival indicator equals 1 minus the sum over p dividing n of the survival indicator below p. Preserve the nonnegative small-prime upper factor; there is no multiplication of two negative lower bounds. On cells with strict improvements we may take all levels just inside their ranges. Unchanged terms are paid as in R2 using the least m factor. Restricting old terms to specified boxes of the first prime is an admissible additional interval condition.

For the new terms we use the three modulus slots in Prop. 4.4. In exponent notation, with SW exponent u, the tests up to slack are
\[
 x\le u,\qquad 2u+y+2z\le 1,\qquad 2u+5y+2z\le2 .
\]
The lower tail has all square-prefix tests since \(2v<d-v\); after the first position either the current or the preceding even cubic test implies the corresponding square test. Thus it can be greedily partitioned between two capacities summing to \(d-v\). Here and below d denotes the **chosen total level exponent**, not a divisor.
* For \(d=R(u)>.6\), put p in slot 1 and use remaining capacities \(u-v,\ d-u\) for slots 1 and 2, with slot 3 empty. Here \(u>1/3>v\).
* For \(d=R(u+v)>.6\), put p in **slot 3** and use capacities \(u,\ d-u-v\) for slots 1 and 2. The last two left sides are then \(d+(u+v)\) and \(5d-3(u+v)\), as required. Both capacities are positive since \(1/3<u+v<.4\).

In both routes first work on small fixed cells with strict gain and test margins. In the first route reserve \(\delta\) in the first capacity and \(49\delta\) in the second, using the upper p exponent for the residual and upper axis endpoints for the growing constraints (lower for decreasing ones); reduce d accordingly. In the second route do the same with the first capacity just below the lower edge of u and with the second just below the infimum of the permissible second capacity. Take the small modulus, of exponent at most \(\delta/10\), in slot 1. As in [R2 §4](../../round02/repository/pascadi-upper.md), freeze a witness in each dyadic box, use the finite Fourier expansions of strict comparisons among the ordered prime factors of n, and sum the remainders at fixed small-prime cutoff exponent \(\eta\) and fixed slack. In particular the order between p and the residual tuple is enforced, not silently dropped. These shifts are all the same residue \(-2\) for the m-product. The coprimality error after recombination is negligible since all m factors exceed \(X^\alpha\). As in R16, take the limit with \(X\) first, then send \(\eta\) to zero, remove slack, and refine fixed cells. Collisions on m or exponent boundaries can use the unchanged upper for their vanishing mass.

For \(2\le z/v\le 4\) write \(G(z,v)=2\log(z/v-1)/z\), with the ordinary increasing lower-sieve function \(e^{-\gamma} f(z/v)/v\) beyond 4. By the first-failure equalities in [R13 §5](../../round13/sieve/rosser-sign.md) and [R16 §3](../../round16/lead/folded-upper.md) the reduction in the coefficient for this second plan is at least
\[
 \int_{.12}^{.21}
  \big[G(d(v)-v,v)-G(d_0(v)-v,v)\big]_+\,\frac{dv}v,             \tag{2}
\]
with the integrand set to zero if \(d\le d_0\). At omitted terms the old value is precisely \(G(2v,v)=0\); at previously retained terms it is the exact limiting main term, not a difference of two lower bounds.

The gain on \(v>.2\) has a direct interpretation even outside the polynomial. On such a cell, p is an actual least prime divisor of n, since one can multiply the large lower test by the small upper and **add \(L_0-U_0\)** to minorize survival up to p as in [R5](../../round05/sieve/r5-detached-mark.md). The extra correction has zero limiting coefficient, by the small sieve tail there, and also fits each of the indicated modulus placements with no large tuple. Then \(n=p h,\ P^-(h)\ge p\), \(h>1\). Each n is charged at most once by its least prime for a fixed m and choice of labels. Such n really do pass \(P^-(n)>X^{.2}\) and are not prime. This observation concerns the \(v>.2\) part only, not the other savings in (2). In particular it is **not** another quantity to subtract from (2).

## 3. Directed integration

Run [product_refund.py](product_refund.py) with NumPy and Python 3, assertions enabled. All certificate arithmetic is integral or rational; floating-point values are diagnostic. Its \(R=2000\) is a mesh denominator distinct from the function R above. For chosen label exponents \(x,y,z\), restrict the static maximization to \(x+y,x+z,y+z,s=1-x-y-z\), and the tilted one to \(x,y,z\) (also s if small). The latter s may refer to all remaining factors together. A maximizing axis need not be disjoint from the selected labels: they are coordinates of m and **not** primes of the n modulus.

The script records a lower gain separately on each v-group of width .005 by:
1. Taking v-cells of length \(1/6000\), bounding \(d_0\) above and d below, and taking the same conservative slope as in [R16 §4](../../round16/lead/folded-upper.md) at \(s_i=i/10,\ i=21,\ldots,40\), now rounded down to \(10^{-4}\).
2. Using the lower endpoint V of each v-cell in
\[
 2\sum_i(c_i-c_{i+1})
  \left(\frac1{d_0-V}-\frac1{\min(d-V,s_i V)}\right)_+ .
\]
At fixed levels the positive part is nondecreasing in V. The harmonic denominator uses the upper endpoint. A single tilted axis can be chosen on each group; taking the best lower sum separately on each group is valid. For the block s, which ranges over three consecutive mesh cells, the minimum of the three **integrated** gains is valid because the actual block size is fixed by the input, independently of v. The static axis uses the lower envelope of the score at the adverse endpoints. Compare the integrated-Darboux plan with the direct gain \(10/3-2/c\), taking the better lower bound rather than adding them.
3. For \(s\in[l,h]\) take the [R15 densities](../../round15/lead/three-mark-cap.md) downward: for one leftover factor use \(1/h\) if \(l>b\), else \(1/(2h)\). For two, the lower integral from a fixed lower endpoint e to an upper endpoint \(r(l)\) is \(\log(r(l)(h-e)/(e(h-r(l))))/h\) if \(r(l)>e\), zero otherwise. This just uses \(y(h-y)\) as the increased denominator under the integral. For three use the lower charge .2 and \(u_1u_2u_3\le (h/3)^3\), area at least \((l-3\alpha)_+^2/12\) in the ordered domain. These are lower bounds on mass **saved** against \(10/3\), even though the original absolute R15 mass had upward bounds. Divide by 6 for the unordered chosen triple and account for equal cell indices by their actual permutation multiplicities. All gain and mass divisions round down. The product-cell totals are accumulated as Python integers.

The directed saving in E is at least \(62808299464803/10^{16}\); hence the saving in the final cap is \(>.00314041497\). Of this, \(>.00072328\) in the cap is certified by the tilted plan over the direct static axis, not by changing the absolute R15 mass. The **separate** all-dynamic calculation gives a weighted lower contribution \(>.00042385\) in E units from genuine rough n composites on \(v>.2\). This last calculation is not added to the better cap. Subtracting half the certified E saving from the unrounded R16 expression gives \(3.21263829727\) rounded up, proving (1). It remains possible on this evidence alone for all .265 hits to be two-factor inputs.
