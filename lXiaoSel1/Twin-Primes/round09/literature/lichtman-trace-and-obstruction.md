# R9 / Reading Lichtman, Proposition 1: two trace formulas and an integer obstruction

**Source and scope.** [Jared Duker Lichtman, *A short proof of the twin prime and Goldbach conjectures over* Fq[T], Hexagon 2612.01398v1, pp. 1–4](https://hexagonmath.org/pdf/2612.01398v1#page=2), six-page PDF, SHA256 9faf52e091bb8466ee8511dd2c351182e9b67be47cbe7fe8ac93a6c7465c4b6f. This is a mathematical reading of the two trace steps of Proposition 1, not a certification of the full article, a reconstruction of its cited étale theorems, or a proof over the integers. The companion [integer short-cap note](integer-short-cap.md) gives an actual replacement for a smaller range.

## 1. Statement, including the parameters that matter

Write \(q=p^r\), p odd, \(\sqrt q>600ep\), and \(J=\lfloor101n/200\rfloor\). For squarefree monic g of degree \(1\le m\le J\), \(D=n-m\), and a unit a modulo g, the claimed bound is
\[
 S_a(1)=q^n/\varphi(g)+O_q(q^{(1-\delta)D}),\qquad
 \delta=\tfrac12\log_q(\sqrt q/(600ep))>0 .
\]
The weights are polynomial von Mangoldt weights, i.e. degree of the underlying irreducible on a power. The bound is uniform in g and the unit a. In (2), p. 1, only **squarefree** g are required because of the Möbius factor, and \((g,h)=1\) gives the unit class. Summing the error pointwise over \(q^j\) moduli of degree j costs \(O_q(n^2q^{n-\delta(n-J)})\), since a length \(q^{n-j}\) rather than \(q^n\) is saved against.

## 2. Audit of the two formulas for the same sequence

Fix g, a and b over the **base field**. For each integer \(s\ge1\), let \(S_a(s)\) use the same coefficient slice after scalar extension to \(\mathbb F_{q^s}\), with degrees and irreducibility now evaluated there. Let \(A_s=S_a(s)-S_b(s)\).

**Root cover, pp. 2–3, through (4).** In the ordered-root cover of the D-dimensional affine slice, twist the Frobenius fixed-point formula by a commuting n-cycle. A fixed tuple is one point and its successive conjugates. If its orbit has length d dividing n, the polynomial is the corresponding irreducible to exponent \(n/d\), and exactly d initial points give that tuple weight. This also treats repeated roots; no separability condition on the varied F has been imposed. Hence the alternating trace gives exactly \(S_a(s)\).

The high-degree cancellation is not just a general appeal to a square-root theorem. Here is the role of the geometric steps.

* On the line between the two unit classes, only finitely many nonunit parameters are deleted, since both endpoints are units. The roots of g are distinct. At infinity the boundary equations force a coordinate at infinity and one coordinate at each of those roots. Their index sets are disjoint. Dividing a selected vanishing coordinate in each root block by its local unit has invertible Jacobian there: cross derivatives of the unit pick up the vanishing coordinate. It gives the indicated local product model, preserving the boundary stratum and the open complement. Via étale and smooth base change, the boundary restriction of the derived direct image is pulled back on each such stratum. Properness of the compactified boundary and the localization filtration then give the geometrically constant successive pieces in the compact boundary contribution K.
* Over an affine étale base chart the family is affine of dimension at most \(D+1\), since it is finite over the coefficient slice times the base. Thus Artin vanishing applies to the ordinary direct image above \(D+1\); the top possible sheaf in degree \(D+1\) is punctual by generic base change and the generic fiber dimension D. Its map to a lisse boundary sheaf is zero. In the localization exact sequence this last check matters at \(i=D+2\). It follows that the compactly supported direct images for \(i>D+1\) have the claimed boundary description.
* The invariant filtration for geometric monodromy is functorial for the cycle and Frobenius (one can use successive invariant subspaces, since the pieces are geometrically constant). At the two rational points the resulting traces coincide on each quotient. Thus large-degree terms cancel in the **difference**, for every s. Deligne's weight bound on the remaining compactly supported cohomology and finite order of the commuting cycle give
  \[
     |A_s|\le C_{n,g,a,b}\,q^{s(D+1)/2}.                         \tag{A}
  \]
  This first constant may be very large; it is independent of s and is not retained in the estimate at s=1.

**Unit group, p. 3.** The second construction deliberately avoids bounding the dimension of the ordered-root cover. For each F, the unit group of the quotient by F has geometric fiber a torus on its distinct roots times affine space for repeated-root multiplicities. Its degree-j ordinary cohomology is the exterior power of the degree-one torus classes. Compactly supported duality in fiber dimension n followed by the twist \(n-j\) removes the Tate factor and gives the exterior power of the permutation representation on distinct roots (self-dual). The determinant identity for the Frobenius permutation decomposed into its cycles is
\[
 \sum_j(-z)^j\operatorname{Tr}(\mathrm{Fr}^s\mid (E_j)_F)
       =\prod_{P\mid F}(1-z^{\deg P}).
\]
The product runs over **distinct** irreducibles over the extension. Its negative derivative at 1 is zero unless there is exactly one irreducible, in which case it equals its degree. Applying the trace formula after differentiation therefore gives the very same \(S_a(s)\), with coefficient \((-1)^{u+j+1}j\) in compact base degree u. No extra factor s belongs in that derivative.

**Multiplicity check.** Raising units to an integer power \(l>1\) coprime to p is étale; the compact-support trace is dual to pullback on the complementary ordinary degree. Pullback multiplies the torus degree-one classes by l, so on row v the indicated operator acts by \(l^{2n-v}\). For the compact Leray differential of index \(\nu\ge2\), the target row \(v-\nu+1\) has a different scalar; the differential vanishes. This gives the total dimension identity before taking the derivative. The Bézout inverse equation with factors of degrees below n gives \(2n\) quadratic coefficient equations in \(D+3n\) variables; the inverse is regular on the open unit locus, which is smooth of dimension \(D+n\). With the manuscript's Lemma 2 as input this gives
\[
 b_c(G_a)\le 2^{2n}{D+3n+1\choose2n+1}\le 2^{D+5n+1}.
\]
Thus the second representation, grouping equal complex eigenvalues first, is
\[
 A_s=\sum_{\alpha\in\mathcal F}c_\alpha\alpha^s,\qquad
 |\mathcal F|<\infty,\qquad \sum|c_\alpha|\le n\,2^{D+5n+2}.      \tag{B}
\]
The Tate twists are already in this representation. We found no switch of the progression, power or weighting between (A) and (B). This audit accepts the cohomological base-change, weight, duality and dimension inputs as stated; it is not a fresh verification of all of Lemma 2.

## 3. The reusable algebra, and why one estimate alone does not suffice

Given (A) with radius R and (B) with total variation M, the series \(\sum_{s\ge1}A_s z^s\) is holomorphic in \(|z|<1/R\). Its continuation is the finite sum \(\sum c_\alpha\alpha z/(1-\alpha z)\). Each nonzero surviving \(\alpha\) contributes a distinct genuine pole at \(1/\alpha\), so \(|\alpha|\le R\). Therefore \(|A_1|\le MR\). Repeated eigenvalues must be grouped before making the pole assertion. The argument uses **all** extension degrees, a single fixed spectrum, and a finite pole set. It does not justify a pole count after replacing the finite spectrum by arbitrary accumulating frequencies.

Here \(R=q^{(D+1)/2}\). The average over b equals \((q^n-E_g(n))/\varphi(g)\), where only powers of irreducibles dividing g are removed and \(0\le E_g(n)\le m\). Since \(D\ge .49n\), \(2^{1+500/49}<600ep<\sqrt q\), and \(q^{1/2-\delta}=\sqrt{600ep\sqrt q}>600ep\), the cost \(n2^{D+5n+2}q^{(D+1)/2}\) is \(O_q(q^{(1-\delta)D})\), with exponential room for n. Averaging proves the displayed Proposition 1 bound, conditional only on its preceding geometric inputs.

## 4. A rigorous obstruction to the most direct integer lift

At the first displayed trace formula of Proposition 1, scalar extension keeps degree n, modulus degree m, and the **same** operator while making the free population \((q^n/q^m)^s\). At p. 3 (4) it is this free dimension which bounds the growth. Integer replacement of \(X\) by \(X^s\) at fixed d gives population \(X^s/d\), **not** \((X/d)^s\). Taking modulus \(d^s\) instead repairs the population but changes the characters and does not supply a common finite spectrum. More strongly, the following specific attempt at a fixed-d growth bound is false, without GRH.

**Obstruction lemma.** Fix an odd prime d and a nondegenerate compact interval of real bases X contained in
\[
              d^{1/.505}<X<d^{1/.502}.
\]
There is a nonnegative, nonzero smooth weight w supported in \((1,2)\) such that it is impossible for **all** X in this interval and **all** pairs of units a,b modulo d to have
\[
 \left|\sum_{n\ge1}\Lambda(n)w(n/X^s)
   (1_{n\equiv a\ (d)}-1_{n\equiv b\ (d)})\right|
       \le C_{X,d,a,b,w}\,(X/d)^s\qquad (s=1,2,\ldots).            \tag{C}
\]
The allowed constant is arbitrary but independent of s. Even this bound is weaker than a direct analogue of the free-dimension exponent at these moduli. The statement concerns an interval of **real** bases and simultaneous extension bounds, not isolated bases or the single scale s=1.

**Proof.** Use a real primitive nonprincipal character \(\chi\bmod d\), for instance the Legendre symbol. Its L-function has a nontrivial zero \(\rho\) with \(\Re\rho\ge1/2\), by the zero count and functional equation; see [Bennett–Martin–O'Bryant–Rechnitzer, *Counting zeros of Dirichlet L-functions*, abstract and (2.1)](https://arxiv.org/pdf/2005.02989#page=4). Choose w supported tightly around an interior point so that \(\widetilde w(\rho)=\int_0^\infty w(t)t^{\rho-1}dt\ne0\), possible since the phase then ranges in an open semicircle. This w is fixed throughout the base interval. By summing differences against \(\chi(a)\) with b fixed, (C) would imply
\[
   |H(X^s)|\le C_X(X/d)^s,\qquad
   H(Y)=\sum_n\Lambda(n)\chi(n)w(n/Y).
\]
For each positive integer j the set of bases satisfying these inequalities with \(C_X=j\) for every s is closed, by continuity and local finiteness of the sums. Their countable union would cover the compact interval. Baire's theorem supplies a nontrivial subinterval \([A,B]\) on which a single j works. The intervals \([A^s,B^s]\) eventually overlap consecutively since \((B/A)^s\to\infty\); they cover all sufficiently large Y. Thus \(|H(Y)|\le jY^{1-\log d/\log B}\ll Y^{.498}\). But
\[
 \int_0^\infty H(Y)Y^{-z}\frac{dY}Y
        =-\frac{L'}{L}(z,\chi)\widetilde w(z)
        \quad(\Re z>1)
\]
by absolute convergence and \(t=n/Y\). The left side would be holomorphic for \(\Re z>.498\), and the right has a pole at \(\rho\). This is impossible. The proof also works for sharp initial segments by a suitable smoothed consequence if all smooth dilations are available; no sharp unsmoothed version is needed here.

**What to try instead.** The integer split needs a single-scale Möbius-weighted **aggregate** of progression errors, not an individual all-extension radius for every class. [The BFI-based replacement](integer-short-cap.md) removes all moduli through \(\sqrt X\exp(o(\sqrt{\log X}))\) in that application. To reach \(X^{.505}\) via this decomposition one may try a new signed estimate for the remaining \(\mu(d)\log(\sqrt X/d)\) combination at residue 2. Such a cross-conductor statement is not excluded by the obstruction lemma. Nor would that statement itself solve the long-divisor Möbius correlations in Proposition 2.
