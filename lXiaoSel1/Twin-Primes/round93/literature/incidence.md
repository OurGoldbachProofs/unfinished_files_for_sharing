# R93c · Sharp affine polynomial blocks and incidences

**Candidate paper proof, not a priority claim.** The specific comparison is with
[Arala & Chow, published version, Thms 1.3, 1.4 and Lemma 2.3](https://www.cambridge.org/core/journals/proceedings-of-the-royal-society-of-edinburgh-section-a-mathematics/article/incidence-geometry-and-polynomial-expansion-over-finite-fields/AD408460265EF124299CCEB213CD380D)
([preprint](https://arxiv.org/pdf/2408.02518v1#page=2), where the spectral lemma has a different number).
Their graph for a symmetric, non-diagonal polynomial has absolute second eigenvalue
\(O_d(q^{5/6})\). Below “mixed” explicitly means that, after collecting like terms,
some coefficient of \(X^iY^j\) with \(ij>0\) is nonzero.
For such graphs we obtain \((d-1)\sqrt q\); symmetry is unnecessary for singular values.
The degree dependence is sharp in general. This is a finite-field output from the
same path argument as [R92b](../../round92/lead/iteration.md), not a signed estimate
for the remaining integer twin correlation.

## 1. Full affine block (no zero-row loss)

Let \(q\) be any power of p. Take an arbitrary nontrivial additive character
\(\psi(u)=e_p(\operatorname{Tr}_{q/p}(cu))\), \(c\ne0\).
Let \(P\in\mathbb F_q[X,Y]\) be mixed, of total **mixed** degree \(d<p\), the
maximum of \(i+j\) over mixed terms. Pure terms and constants can be removed by
diagonal unitary matrices, so they need no degree restriction. On counting
\(\ell^2(\mathbb F_q)\), put \(M_{xy}=q^{-1/2}\psi(P(x,y))\). Then
\[
                      \|M\|\le d-1.                              \tag{1}
\]
If \(d=2\) this is the Fourier matrix up to permutation and phase.
Without a mixed term the norm is \(\sqrt q\), and formal nonseparability alone
at large degrees fails, e.g. \((X^q-X)Y\).

Here are details of the only vanishing used; they also set up the next note.
Work geometrically on \(U=\mathbb A^1\) with \(\overline{\mathbb Q}_\ell\)
coefficients, \(\ell\ne p\), and a chosen embedding into the complex numbers.
For an ordinary constructible kernel K on \(U^2\) assume each fixed geometric
irreducible generic constituent in x occurs in \(K(\cdot,y)\) for at most finitely
many geometric y. For complexes A with ordinary \(\mathcal H^{>0}=0\)
and \(\mathcal H^0\) finitely supported, the same conditions hold for
\(R\pi_{2!}(\pi_1^*A\otimes K)[1]\).
Indeed compact-support base change and the stalk spectral sequence before
shifting give terms \(H_c^a(U,\mathcal H^b(A)\otimes K_y)\).
One has \(a\le2,\ b\le0\); for \(b=0\) only \(a=0\) can occur. Thus no total
degree above 1 occurs, and only \((a,b)=(2,-1)\) can contribute at degree 1.
Deleting finitely many points does not change top cohomology. Its description
as geometric coinvariants up to twist ([Weil I, 2.10(ii)](https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf#page=11))
requires a constituent shared with the dual of the generic \(\mathcal H^{-1}(A)\).
There are finitely many of those, proving the assertion after shifting.

Use \(K=\mathcal L_{e_p(cP)}\) and the transposed negative phase alternately.
We do not expand the field trace to a high-degree polynomial. Equality of two
geometric x-fibres forces the phase difference to be \(Q^p-Q\) over the
geometric rational function field by the faithful Artin–Schreier character.
Every pole of such an expression has order divisible by p. The difference here,
if nonconstant in x, has a pole of order at most \(d-1\) at infinity. Hence all
positive x-power coefficients must agree. At least one varies nontrivially with y,
so only finitely many y occur. This works in both orientations.

Starting with a point at \(x_0\) and fixing \(x_k=x_0\), the stalk after \(2k\)
steps is by compact-support Fubini
\[
 R\Gamma_c(\mathbb A^{2k-1},\mathcal L_{e_p(cQ_k)})[2k],\qquad
 Q_k=\sum_{j=1}^k(P(x_{j-1},y_j)-P(x_j,y_j)).
\]
In particular \(H_c^i=0\) for \(i>2k\), regardless of degeneracies in this
polynomial. By [Wan–Zhang, arXiv:2501.12623v1, Cor. 5.3.3 and proof, p. 29](https://arxiv.org/pdf/2501.12623v1#page=29),
since \(p\nmid d\) and the degree is **at most** d, the total Betti number is
at most \(\sum_{j=0}^{2k-1}(d-1)^j\). Sufficient generality there refers to the
comparison polynomials, not \(Q_k\). By the trace formula and
[Weil II, 3.3.1, 3.3.4](https://archive.numdam.org/articles/10.1007/BF02684780/),
the absolute contribution of every eigenvalue is at most \(q^k\), cancelled
by the \(q^{-k}\) normalization. Consequently
\[
 \|M\|^{2k}\le\operatorname{tr}((MM^*)^k)
 \le q\sum_{j=0}^{2k-1}(d-1)^j .
\]
Take roots and send k to infinity **with q fixed**, proving (1).
No unspecified dependence on k and no geometric smoothness at infinity enter.

## 2. Weighted graph and sharpness

More generally take \(F=(F_1,\ldots,F_e)\) with mixed coefficient vectors of
the component polynomials linearly independent over \(\mathbb F_q\),
all of mixed degree at most \(d<p\). Thus every nonzero linear combination
is mixed. Put \(b,y\in\mathbb F_q^e,\ a,x\in\mathbb F_q\), and define
\(T_{(a,b),(x,y)}=1_{b+y+F(a,x)=0}\). Every row and column sums to q.
The normalized Fourier summand in y of index t maps to the summand of index
\(-t\) in b by \(v(x)\mapsto\sum_x\psi(-t\cdot F(a,x))v(x)\).
At zero only the all-ones rank-one matrix occurs. At nonzero t (1) gives
\[
 \|T-q^{-e}\mathbf1\mathbf1^*\|\le(d-1)\sqrt q.                   \tag{2}
\]
Thus for any two weighted lists the absolute error from the constant main
term is bounded by this constant times the product of their centered
counting \(\ell^2\) norms. No distinctness assumption on parameterized curves
is required; for a set of distinct curves choose one representative each.
For example the full vector \(F=(a^ix^j)_{i,j\ge1,\ i+j\le d}\)
has \(e=d(d-1)/2\) at no increase in the norm. Linear dependence of mixed
vectors would give a nonzero rank-one block of norm q.

For sharpness take \(q=p^2,\ 2\le d<p,\ d\mid p+1,\ F=(a+x)^d\).
Choose nonzero c of trace zero. The d-th powers in \(\mathbb F_q^\times\)
contain \(\mathbb F_p^\times\) and consist of \((p+1)/d\) punctured
\(\mathbb F_p\)-lines. Exactly one, the base line, has trivial character
\(e_p(\operatorname{Tr}(c\,\cdot))\). Their sums are \(p-1\) there and \(-1\)
elsewhere. Hence
\[
 \sum_{u\in\mathbb F_q}\psi(u^d)
 =1+d\big[(p-1)-((p+1)/d-1)\big]=(d-1)p .
\]
The corresponding nonzero block on constants attains (2). This is a sharp
**operator** example, not a claim about an optimal indicator-set constant.
At d=2 on \((a+x)^2\) the degree condition enforces odd p.

## 3. A scalar consequence and a concrete instance

Suppose \(P(x,y,z)=F(x,G(y,z))+H(y,z)+J(x)\), F mixed of mixed degree d as
above, and G,H algebraically independent of degrees g,h. For nonempty
\(X,Y,Z\subseteq\mathbb F_q\) one has, without individual size restrictions,
\[
 q-|P(X,Y,Z)|\ll_{g,h}(d-1)^2\,\frac{q^3}{|X||Y||Z|}.           \tag{3}
\]
The comparison in the cited Thm 1.4 is \(q^{11/3}/(|X||Y||Z|)\) for
symmetric F and individual sizes \(\gg \sqrt q\).
A *different*, overlapping family already has the balanced \(q^3\)
scale; see [Zhi, Remark 1.8](https://arxiv.org/pdf/2610.03819v1#page=4).

For clarity, eliminate z from \(G-U,H-V\). Their resultant R in z is nonzero
as a polynomial in \(U,V,y\): over \(\overline{\mathbb F_q}(y,U,V)\)
a common root would express two independent parameters by one variable.
If one has z-degree zero, the usual nonzero constant-power resultant applies;
both cannot be independent of z. The resultant has degree at most \(2gh\)
by the Sylvester determinant. Similarly eliminate y. Pick a nonzero coefficient
in y and z respectively, and multiply these as polynomials in U,V, obtaining C.
Off \(C=0\), the two coordinates of any preimage are each among at most \(2gh\)
roots. The exceptional polynomial \(C(G,H)\) is nonzero, so we discard at
most \(4gh\max(g,h)q\) input pairs by the elementary two-variable root bound.
If this estimate exceeds half of \(|Y||Z|\), (3) follows from the trivial q.
Otherwise retain \(N\ge |Y||Z|/2\) input pairs, with multiplicity vector V
on \((G,H)\) satisfying \(\|V\|_2^2\le 4g^2h^2 N\).
For the missing output set B, the \(|X||B|\) distinct rows
\((x,J(x)-b), b\in B\), have zero incidence with V. Equation (2) gives
\(|X||B|N/q\le(d-1)\sqrt{q|X||B|\,4g^2h^2N}\), proving (3).

For \(x^2y+xy^2+z^2\), \(p>3\), no discard is needed: fibres of \((y,z^2)\)
have size at most two. Thus at most \(8q^3/(|X||Y||Z|)\) values are missing.
At sizes \(\ge q^{2/3+\epsilon}\) this is at most \(8q^{1-3\epsilon}\).
Here the leading coefficient in x depends on y, and conversely, while z has
no linear term. The bound is not attributed to a variable permutation into
the previously noted linear-coefficient special form.

**Scope.** Equations (1) and (2) use every frequency and arbitrary vectors;
(3) is a consequence. The route does not turn a general integer von Mangoldt
or prime-indicator block into a low-degree phase. In particular it does not
supply a new constant in the twin-prime lower bound. No external posting or
formalization. See incidence_check.py for reproducible finite identities.
