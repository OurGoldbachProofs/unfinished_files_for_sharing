# R93a · One character cover for a whole path, and linear cost in all Gauss indices together

Paper argument for review. Fixed \(p\) odd, \(G=\mathbb F_p^\times,\ m=p-1\). Operator norms use counting measure. This develops the qualitative iteration in [R92b–c](../../round92/lead/transverse.md), with the path volumes of [R92e–f](../../round92/literature/rational.md), not an independent proof of top-degree vanishing there. The Betti argument below has **one** factor m, not \(m^{\#\text{variables}}\); it vanishes on taking large roots. There is no priority claim. Arithmetic sample code: character_check.py.

## 1. Arbitrary Kummer twists and deficient dimension

For b torus coordinates, write \(X^v\) for a Laurent monomial with exponent vector v. Let W be any Laurent polynomial, and \(\mathcal K\) the tensor product of independent coordinate Kummer characters of orders dividing m (repetitions and trivial characters allowed). Over the algebraic closure put
\(\beta=\sum_j\dim H_c^j(\mathbf G_m^b, \mathcal L_{\psi(W)}\otimes\mathcal K)\).
Use the standard Kummer construction: the character sheaf is an eigensummand of the m-th power cover; pullback by a monomial map acts by the same substitution on its character-exponent vector. Equivalently, writing all characters as powers of a fixed generator \(\chi\), \(\mathcal K=\mathcal L_\chi(X^a)\). See [Fu, §0](https://arxiv.org/pdf/math/0607164v2#page=1) for the torus convention.

Let R be a convex body containing 0, all support vectors of W, and \(2S\) for S a full-dimensional lattice polytope containing 0. Put r equal to the real dimension of the span of the support. For some coordinate set I of size r, writing \(R_I\) for coordinate projection, we have
\[
               \beta\le 2^{b-r}m(1+r/2)\,r!\operatorname{vol}_r(R_I). \tag{1}
\]
The convention is volume 1 when r is zero.

Indeed first suppose \(r=b\). Let T be the matrix whose rows are an integer basis of the lattice
\[
 \{u\in\mathbb Z^b:u\cdot a=0\bmod m\}.
\]
Then \(Ta\in m\mathbb Z^b,\ 1\le|\det T|=m/(m,a_1,\dots,a_b)\le m\).
The torus isogeny with pullback \(X^v\mapsto X^{Tv}\) kills **all** twists at once. Pulling back cannot decrease total Betti: the constant sheaf splits off the finite direct image by geometric kernel averaging and projection formula, as in [R92f §2](../../round92/literature/rational.md). The Newton polytope at infinity of the transformed phase is \(T\Delta\) for \(\Delta=\operatorname{conv}(\{0\}\cup\operatorname{supp}W)\). Apply [Wan–Zhang, Theorem 1.3.6 and Notation 1.3.5](https://arxiv.org/pdf/2501.12623#page=7) with **the transformed lattice polytope TS**, not an axis box around it. Both \(T\Delta\) and \(2TS\) lie in TR. By monotonicity of normalized mixed volumes ([R92e §4](../../round92/literature/explicit.md)) this yields
\[
      \beta\le (1+b/2)b!\operatorname{vol}_b(TR)
        \le m(1+b/2)b!\operatorname{vol}_b(R).
\]

For deficient r split off \(b-r\) inactive variables by a unimodular basis for the saturated support lattice as in R92f §2. Kummer sheaves stay products under this change. A nontrivial character on any free variable gives zero cohomology: geometric translations act trivially on the compact cohomology of the covering one-torus (extend to the projective line fixing 0 and infinity), so the nontrivial eigensummands vanish. Otherwise the free variables cost \(2^{b-r}\). Choose r original coordinates I whose projection is injective on the support span. Setting the other original coordinates to 1 pulls the active part back by a finite isogeny, possibly inseparable, and leaves a product Kummer twist. Its total Betti dominates that of the active part by the same geometric-point argument; no division by the order of an inseparable kernel is needed. The projected \(S_I\) is still full-dimensional and integral. Use the full-rank proof on these r coordinates. This proves (1).

## 2. Few high-degree monomials per block

Suppose R is the convex hull of the following:
* 0 and signed coordinate points of lengths \(B_i\ge2\), with either one sign or both at each axis; put \(b_i=B_i\) or \(2B_i\), respectively;
* additional vectors \(v_e\) whose nonzero coordinate supports are pairwise disjoint. They can have either sign, including signs not used for the axis points.

Then (1) gives
\[
   \boxed{\quad \beta\le m(1+b/2)
       \prod_{i=1}^b b_i
       \prod_e\left(1+\sum_i |v_{e,i}|/b_i\right).\quad}             \tag{2}
\]
Indeed choose S the convex hull of 0 and the selected **unit** coordinate points. In \(R_I\) the normalized volume is bounded by the sum of absolute determinants of r nonzero generating vectors: cone to 0 over triangulated facets (zero-volume cones may be dropped). For each choice of additional vectors contributing to a nonzero determinant, choose all remaining columns from distinct coordinate axes. The omitted axes must match the additional vectors one-to-one, since their supports are disjoint. The determinant in absolute value is the product of the retained coordinate lengths and one absolute entry per omitted axis. Summing the sign choices on the retained axes yields the \(b_i\) there. Summing omitted axes and subsets of additional vectors gives the two products in (2), restricted to I. Finally each missing factor \(b_i\ge2\) covers one factor 2 from (1). The same argument covers r zero and empty lists.

## 3. Gauss-product kernel

Let \(u,v\) be nonzero integers and \(\rho\in G\). Let P be Laurent, its individual exponents bounded in absolute value by \(H<p\), and take \(H\ge\max(1,|u|,|v|)\). Some surviving mixed term \(x^a y^b\) must satisfy \(ab(ub-va)\ne0\). Fix \(d\ge1\), arbitrary multiplicative characters \(\chi_\nu\), \(b_\nu\in G\), and integers \(0<|k_\nu|<p\), not necessarily units modulo m. Define
\[
 M_{xy}=e_p(P(x,y))p^{-d/2}
 \sum_{\substack{t_1,\ldots,t_d\in G\\
           \prod_{\nu=1}^d t_\nu^{k_\nu}=\rho x^u y^v}}
       \prod_{\nu=1}^d e_p(b_\nu t_\nu)\chi_\nu(t_\nu).
\]
Then
\[
       \boxed{\quad \|M\|\le 8H\,2^d
                        \left(4+\sum_{\nu=1}^d|k_\nu|\right).\quad}  \tag{3}
\]
The factor involving the k's is a **sum**, not a product. Parameters may coincide. In particular the implicit degree constants of [R92c §§1–3](../../round92/lead/transverse.md) on this family can be replaced by this bound.

Take the \(N=2j\) edge path for \(((MM^*)^j)_{xx}\), fixing its identical endpoints and retaining \(N-1\) inner path variables. On each edge e introduce d separate torus variables \(t_{e\nu}\) and impose the displayed product equation with the **original** x and y roles, in both directions. Use the appropriate sign on P and on all additive coefficients \(b_\nu\), and invert the characters on the adjoint edges. Let V be the resulting constrained variety, \(\mathcal E\) the rank-one sheaf for this product of additive and multiplicative phases on V.

The compact cohomology of \(\mathcal E\) vanishes in degrees \(>dN\). In detail, the d successive shifted power-map transforms of [R92c §3](../../round92/lead/transverse.md), starting from the point at 1, are at the **complex** level the product-map compact pushforward with shift \([d]\) and twist \((d/2)\): this follows at each step by compact base change and the projection formula, because \(z_{\nu}=t_\nu^{k_\nu}z_{\nu-1}\) specifies each intermediate variable. Its pullback to \(\rho x^u y^v\), tensored with the phase for P, gives the path kernel with a shift and twist. Alternating with the transposed conjugate complex preserves the class of R92c §2 by the transverse monomial assumption; variation over the algebraic closure uses only \(k_\nu\ne0\bmod p\) for the finite étale power maps, not any uniform bound on their degree. The stalk at x after N such unshifted complex transfers is \(R\Gamma_c(V,\mathcal E)[dN] (dN/2)\); ordinary positive cohomology is zero. Equivalently one may multiply each resulting trace kernel by the harmless sign \((-1)^d\). Thus by Deligne and the compact trace formula the normalization \(p^{-dN/2}\) makes the diagonal entry at most \(\beta(\mathcal E)\) in modulus, as in [R92e §3](../../round92/literature/explicit.md). No estimates for Betti growth in the individual transfers are used.

To estimate that total Betti number, enforce the N constraints by one affine-line variable \(l_e\) each, adding
\[
 \sum_e l_e\left(\prod_\nu t_{e\nu}^{k_\nu}-\rho x_e^u y_e^v\right)
\]
to the signed phase. Compact pushforward in l gives the original sheaf on V with a shift \([-2N]\) and twist \((-N)\), by [R92f §3](../../round92/literature/rational.md). In particular total Betti does not change. Separate the \(l_e\)'s into zero and nonzero by subadditivity, without estimating trace sums of individual strata.

On a stratum with s nonzero \(l_e\)'s use (2) with \(b=N-1+dN+s\):
* use both signs, length \(4H\) on each path variable;
* use just the positive axis, length 2 on each \(t_{e\nu}\) and nonzero \(l_e\);
* the only additional vertices needed are those of \(l_e\prod_\nu t_{e\nu}^{k_\nu}\). Their supports are disjoint; each costs \(1+(1+\sum_\nu|k_\nu|)/2\). Indeed every other monomial belongs to the coordinate hull: the term \(l_e\rho x_e^u y_e^v\) uses at most \(1/2+1/4+1/4=1\), and endpoints or cancellations only help.

The active l-coordinate also costs 2. Summing over the subsets of active edges gives
\[
 \beta(\mathcal E)\le m(1+(d+2)N/2)
 (8H)^{N-1} 2^{dN}
       \left(4+\sum_\nu|k_\nu|\right)^N .
\]
There is **no** gain claimed from cancellation among the subsets. Sum over the m initial x, take \(N\)-th roots in the trace estimate, and let even \(N\to\infty\) for each fixed field and fixed input data. Both m factors and the linear factor in N disappear. This proves (3).

## 4. Exact use on the physical matching inputs

In [R92c §4](../../round92/lead/transverse.md) prescribe one physical leg \(m^{-1/2}\chi^s(\lambda)\prod_\nu g_{b_\nu}(k_\nu s+r_\nu)\). Take \(A,B,C=A+B\ne0,\ H=\max(1,|A|,|B|,|C|)<p\). The three coordinate changes of that section have precisely the exponents and transversality of (3); inversion of the argument just negates u,v. Its stated common-coset norm accounting leaves
\[
 |\mathcal T|\le 8H\,2^d(4+\sum |k_\nu|).
\]
For a prescribed physical **input** leg, the sum of the r largest absolute matching contributions is thus at most \(8H\,2^d(4+\sum|k_\nu|)\sqrt{pr}/m\). For instance \(H\le p^{.03}\), \(2^d\le p^{.04}\), \(\sum|k_\nu|\le p^{.13}\) and \(r\le p^{.50}\) give a power saving \(O(p^{-.05})\) on that component. This is a sufficient structural condition, not an assertion about decomposing the full integer input.

A matching **weight** rather than an input leg instead gives the price \((p/m)^{1/2}\,8H\,2^d(4+\sum |k_\nu|)\) per unit coefficient. In particular this estimate does **not** give a power saving for a single unscaled Gauss product in the matching slot. The fixed-gap remainder is not bounded here. None of the estimates is an assertion about true primality of either integer factor.
