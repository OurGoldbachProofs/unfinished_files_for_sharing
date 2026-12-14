# R93b · Mixed additive and multiplicative masks of arbitrary order

Companion to [R93a (1),(2)](character-cover.md), [R92f](../../round92/literature/rational.md) and [R92b §2](../../round92/lead/iteration.md). This is a direct application of the same path estimates; no priority claim.

## 1. Variation test

Take \(G=\mathbb F_p^\times,\ p\) odd, \(P,Q,S_1,\ldots,S_s\) nonzero polynomials over \(\mathbb F_p\) (P may also be 0). Fix characters \(\chi_j\) of G, including the trivial one, **all** extended by 0 at 0. Let \(1\le D_x,D_y<p\) bound each individual degree in the respective variable, and \(F=P/Q\). The matrix, with a literal zero at each zero of Q, is
\[
 M_{xy}=p^{-1/2}1_{Q(x,y)\ne0} e_p(F(x,y))\prod_{j=1}^s\chi_j(S_j(x,y)).
\]
Common factors need not be cancelled. Laurent monomials in the S's may be cleared by independent monomial factors since their characters are row and column unit modulations. A denominator in a character is represented by a second polynomial with the inverse character. The conditions below refer to rational identities or polynomial factors **over the algebraic closure**, not just pointwise on G.

Suppose either
1. \(F\ne f(x)+g(y)\); or
2. For a fixed generator \(\chi\), write \(\chi_j=\chi^{a_j}\). Some irreducible polynomial R depending on both x and y has
\[
                       \sum_j a_j\,\operatorname{ord}_R S_j\ne0\bmod m,
                   \qquad m=p-1.                                      \tag{1}
\]
Then the two generic variation tests of R92b hold. Indeed wherever the generic fibres are nonzero, identical geometric rank-one constituents imply separately equality of their additive and Kummer parts: the former have order dividing p and the latter order dividing m. In case 1 use [R92f §1](../../round92/literature/rational.md). In case 2 the Kummer character on the x-line is ramified wherever the valuation of \(\prod S_j^{a_j}\) is nonzero modulo m, by the prime-to-p power cover construction. For clarity: at a geometric local root, the unit part has an m-th root by Hensel, and a local uniformizer to exponent b gives the tame inertia character raised to b. See [Fu §0, Kummer cover](https://arxiv.org/pdf/math/0607164v2#page=3). Since \(0<\deg_x R<p\), R has distinct x-roots for all but finitely many y (its x-derivative is nonzero and coprime to it). These roots are nonzero and disjoint from the other distinct irreducible factors of the S's outside a finite exceptional y-set, by the leading coefficients and resultants. Thus each such root is ramified by (1). If a fixed generic character recurred for infinitely many y, its fixed finite ramification set would contain roots of \(R(x,y)\) for infinitely many y. Some constant x would then be a root identically, impossible for a mixed irreducible polynomial. Transpose for the other direction. The criterion with \(s=1\) is that the multiplicity is not a multiple of the order of \(\chi_1\); it is *not* a separate test for each factor when several can cancel.

## 2. Explicit bound

The counting operator satisfies
\[
   \boxed{\ \|M\|\ \le\
   \begin{cases}
     4\cdot6^s\sqrt{D_xD_y},& Q=1,\\
     72\cdot6^s\sqrt{D_xD_y},&\text{general}.
   \end{cases} }\tag{2}
\]
On each alternating path with \(N=2k\) edges, the signed rank-one kernel on its simultaneous open locus has compact cohomology only through N by the variation test and R92e §3; hence a diagonal entry of \((MM^*)^k\) is bounded by the total Betti of that original sheaf. The conjugate edges take the inverse character and retain their zero masks.

For each of the s factors and every edge e add a torus variable \(r_{ej}\) of Kummer weight \(\chi_j^{\pm1}\), and an affine variable \(l_{ej}\) with added phase
\[
                       l_{ej}(r_{ej}-S_j(x_e,y_e)).
\]
Pushing the affine variables out enforces the equalities, and eliminating the r's then gives exactly the simultaneous nonvanishing locus. This preserves total Betti as in R92f §3. If \(Q\ne1\), encode the additive denominator independently by the two further variables per edge of that section. Separate all affine variables into zero and nonzero strata for **Betti only**.

Use [R93a (2)](character-cover.md) with no additional vertices and only positive coordinate axes. For \(Q=1\) the original x,y intercepts are \(4D_x,4D_y\) respectively, otherwise they are \(6D_x,6D_y\) as in R92f. Use 2 on each r and each active l. Then \(lr\) uses \(1/2+1/2\), \(lS_j\) at most \(1/2+1/4+1/4\). Each factor costs \(2(1+2)=6\) per edge after summing strata. An additive denominator costs 12 per edge exactly as in R92f. The single overall m and linear dimension prefactor of R93a disappear after taking the N-th root and sending N to infinity at fixed p,dataset and s. This proves (2).

In particular the pure Kummer kernel \(p^{-1/2}\chi_1(S_1)\) satisfying (1) costs at most \(24\sqrt{D_xD_y}\) independently of the character order. Without variation, \(S_1(x,y)=x y\) gives norm \(m/\sqrt p\); two inverse characters of the same mixed S can likewise remove all oscillation off its zero set.

## 3. Concrete dense matching test

Take \(A=B=1\) in [R92b §4](../../round92/lead/iteration.md) and
\[
  w_s=\frac1m\sum_{z\ne0}\chi^s(z)\,\eta(z-1),\qquad \eta\ne1.
\]
All labels are nonzero by the Jacobi identity: the first character or the product character is trivial for \(s=0\) or \(\chi^s=\eta^{-1}\), respectively, giving unnormalized modulus 1, while every other label has unnormalized modulus \(\sqrt p\). This also follows by evaluating the squared modulus using \(z/z'\) and the linear fractional map \((z-1)/(z'-1)\). Thus \(|w|\le1\). In the transformed matching coordinates \(z=x/y\) the phase is \(c\rho xy\), and \(\eta(z-1)=\eta(x-y)\overline{\eta(y)}\). Hence (2) gives the structured trilinear cost 24, and the corresponding D-operator costs \(24\sqrt p/m\). More generally polynomial factors in z of bounded degrees give a product of such characters of arbitrary order after clearing powers of y. The additive term alone gives variation, even for trivial factors masking roots.

The structured count remains \(o(\mathfrak S_2 X/\log^2 X)\) in the same rows and under the same measurable amplitude and coefficient-cost conditions as R92b §4. Scaling by \(m/\sqrt p\) to make the typical label modulus one would erase the power saving. The criterion does not establish the remaining all-label scalar or a positive twin-prime lower bound.
