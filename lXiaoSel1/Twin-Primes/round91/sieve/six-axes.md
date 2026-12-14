# R91s · Six sparse faces and a simultaneous flat reduction of the full square

**Scope.** We no longer restrict which labels are tested, but ask for an \(\ell^2\)-sum rather than the sum of absolute values on the entire group. The full saving is **open**. Below we remove six types of concentration as possible obstructions, including concentration after any of three separate changes of basis. Both domains can be clipped at once without a logarithmic loss. The restricted estimate does not assert flatness of any actual prime row and does not improve the signed twin threshold.

## 1. Product slant, counting norms

For odd prime p, \(m=p-1,\ \Gamma=\mathbb Z/m,\ G=\mathbb F_p^\times\), generator \(\chi\) of the multiplicative characters and \(g(i)=p^{-1/2}\sum_{u\in G}e_p(u)\chi^i(u)\), put
\[
 \mathcal T(a,b,c)=\sum_{i,j\in\Gamma}g(i-j)a_i b_j c_{i+j}.
\]
No conjugation in this complex trilinear convention. Write \(\mathcal N\) for the supremum of its modulus over all triples of unit-ball vectors in counting \(\ell^2\). Thus
\[
 \mathcal N^2=\sup_{\|a\|_2,\|b\|_2\le1}
       \sum_s\left|\sum_{i+j=s}g(i-j)a_i b_j\right|^2
 \le 2+\sqrt p.                                                     \tag{1}
\]
The last inequality is [R89a (8)](../../round89/lead/derivative.md) with the constant test: every nonzero-shift derivative has operator norm at most one by its character diagonalization, and the product of the two increment norms sums to at most one by Cauchy. The zero increments \(2d=0\) cost at most 2.

Use the three unitary transforms
\[
 A(x)=m^{-1/2}\sum_i a_i\chi^i(x),\quad
 B(x)=m^{-1/2}\sum_j b_j\chi^{-j}(x),\quad C(x)=m^{-1/2}\sum_s c_s\chi^{-s}(x).
\]
There exist fixed \(\rho,\gamma>0\) with the following property for every large p:
\[
 \boxed{\quad |\mathcal T(a,b,c)|\ll p^{1/4-\gamma}
     \quad\text{if any one of }a,b,c,A,B,C
               \text{ has support size at most }p^{1/2+\rho}.\quad} \tag{2}
\]
For \(\theta>0\) let \(\mathcal N_\theta\) take the same supremum as \(\mathcal N\), now with **all six** infinity norms at most \(p^{-1/4-\theta}\). Then for some fixed \(\theta>0\),
\[
               0\le\mathcal N-\mathcal N_\theta
                       \ll p^{1/4-\gamma/2}.                         \tag{3}
\]
In particular a power saving over (1) is equivalent to its restriction to this single flat class. More precisely every triple of unit-ball vectors can be replaced by a triple in that class with this additive error on \(\mathcal T\). A whole family of flat classes with exponents tending to zero is not required.

## 2. The three original axes

Use the exponents \(\kappa_0,\gamma_0>0\) in [R90 §1](../../round90/lead/bare.md), decreasing \(\gamma_0<1/10\) if necessary. Fix \(0<\gamma_1<\gamma_0/2\); take \(0<\rho<\kappa_0\), to be decreased once more in §3. On the purported sparse axis first discard all coordinates of modulus \(>p^{-1/4+\gamma_1}\); there are at most \(p^{1/2-2\gamma_1}\) and their total 1-norm is at most \(p^{1/4-\gamma_1}\). This suffices because each fixed-coordinate slice is bounded in modulus by one using Cauchy and \(|g|\le1\). No remaining vector is renormalized.

For the light part of c, apply R90 with label \(i+j\): stripping the factor \(\sqrt p/m\) gives a bound \(\ll p^{1/4+\gamma_1-\gamma_0}\). For a use \(s=i+j,\ t=2j\), so \(g(i-j)=g(s-t)\), and the intended label is \(2i=2s-t\). One must not replace i by half this label without resolving its two lifts. Write \(\zeta=e_m(1)\). For any function d on \(\Gamma\), define, on even labels,
\[
 d_0(2i)=\tfrac12(d_i+d_{i+m/2}),\qquad
 d_1(2i)=\tfrac12\zeta^{-i}(d_i-d_{i+m/2}).
\]
Extend both by zero elsewhere. They are well-defined and \(d_i=d_0(2i)+\zeta^i d_1(2i)\). Both have supremum at most \(\|d\|_\infty\) and no larger support than d. Consequently the a-light contribution equals
\[
 \sum_{\ell=0,1}\sum_{s,t}g(s-t)a_\ell(2s-t)\,
           \zeta^{\ell s}c_s\sum_{2j=t}\zeta^{-\ell j}b_j ,
\]
where \(a_\ell\) denotes the two functions just defined, not a coordinate of the input. The last vector has norm at most \(\sqrt2\); label coefficients \((2,-1)\) have the three gcds at most two. R90 applies. For b use \(s=i+j,\ t=2i\), phase \(g(t-s)\) and label \(2b_{\rm index}=2s-t\); the same formula after exchanging a,b and reversing the Gauss indices uses the slant \((-1,2)\). This proves (2) on the three original axes.

## 3. The three transformed axes

Expanding g and inverting only c, then setting the Gauss variable equal to \(zt\), gives
\[
 \mathcal T=\sqrt{m/p}\sum_{z,t\in G} C(z)A(z^2 t) B(t)e_p(zt).       \tag{4}
\]
The fixed-z slice again has modulus at most one by Cauchy; fixed t or fixed \(z^2t\) costs at most \(\sqrt2\) since squaring on G has multiplicity two. Discard heavy entries of the chosen sparse vector at the same cost as in §2. The following are exactly the affine actions
\((\Pi(a',b')F)(v)=e_p(b'v)F(a'v)\) of [R87d §1 Lemma A](../../round87/lead/affine.md):

* For sparse C sum the actions \(\Pi(z^2,z)\) on A against B with coefficient \(C(z)\).
* For sparse B split t by square class, \(t=r s^2\) with r fixed nonzero in each of two classes, **one** root s chosen per t. Set \(v=sz\) in (4). The inner sum becomes
\(\sum_{v\in G} A(rv^2)e_p(rsv)C(v/s)\), i.e. \(\Pi(1/s,rs)\) acting on C. The first vector has norm at most \(\sqrt2\).
* For sparse A split \(z^2t=rs^2\) the same way, setting \(v=s/z\). Then \(t=rv^2\); the inner sum becomes
\(\sum_{v\in G} B(rv^2)e_p(rsv)C(s/v)\). Use the same action on \(v\mapsto C(1/v)\).

For each such packet let H denote the sum of the absolute light coefficients. If \(H\le p^{1/5}\) the trivial estimate suffices. Otherwise normalize by H. The resulting probability (using absolute coefficients) has every slope atom and every point transport \(x\mapsto y\) of mass at most \(2p^{-1/4+\gamma_1-1/5}\le p^{-1/4}\). Indeed \(xz^2+z=y\) has at most two nonzero roots, and \(x/s+rs=y\) gives a quadratic with nonzero leading coefficient even for x or y zero. Prescribed slopes have at most two parameters as well. R87d thus gives a bound \(O(Hp^{-\gamma_2})\) for a fixed \(\gamma_2>0\) and the complex coefficients. Since \(H\le p^{1/4+\rho/2}\), choose \(\rho<\gamma_2\) and take e.g.
\(\gamma=\min(\gamma_1,\gamma_2/2,1/20)\). This proves (2) including phases freely varying on the sparse axis.

## 4. Simultaneous clipping, not two successive hard cuts

Take \(0<\theta<\min(\rho/2,\gamma/4)\), \(q=p^{-1/4-\theta}\). We use a general elementary fact for a unitary matrix U with entries of modulus \(m^{-1/2}\). Given \(\|a\|_2\le1\), project it in the real Euclidean metric onto the convex set
\[
                \|y\|_\infty\le q,\qquad \|Uy\|_\infty\le q .
\]
The closest vector y has norm at most one since zero belongs to this set. There are complex vectors d,e such that
\[
  a=y+d+U^*e,\qquad
  \operatorname{Re}\langle y,d\rangle=q\|d\|_1,\qquad
  \operatorname{Re}\langle Uy,e\rangle=q\|e\|_1,
\]
supported, respectively, on the active coordinates of y, Uy. Indeed the constraint functions \(|y_i|^2-q^2, |(Uy)_i|^2-q^2\) have strictly feasible zero. The normal is in the cone of active gradients: otherwise finite-dimensional separation yields a direction pairing positively with \(a-y\) and nonpositively with all these gradients; subtract a sufficiently small multiple of y to make all the latter strict and then take a small step, contradicting optimality. The cone is closed since it is finitely generated. Thus d,e are nonnegative multiples of the active coordinates in their own bases.

Each support has at most \(q^{-2}\) coordinates, and \(q(\|d\|_1+\|e\|_1)=\operatorname{Re}\langle y,a-y\rangle\le1/4\). This alone is not an \(\ell^2\) bound: d and \(U^*e\) may interfere. But
\[
 \|d\|_2\le\|a-y\|_2+\sqrt{|\operatorname{supp}d|}\,\|U^*e\|_\infty
       \le 1+\frac{1}{4\sqrt m\,q^2}\ll p^{2\theta}
\]
by restricting first to the support. The identical estimate holds for e in the other basis. Hence both residuals, one sparse in each basis, cost \(O(p^{1/4-\gamma+2\theta})\) against the other unit vectors by (2). Replace a,b,c successively; all intermediate retained vectors have norm at most one. This proves (3).

**A necessary test for further progress.** Take a primitive root \(\xi\), \(\chi(\xi)=e_m(1)\), and in (4) choose
\(A(\xi^r)=m^{-1/2}e_m(k r^2)\), \(B(\xi^s)=m^{-1/2}e_m(k s^2)\), \(C(\xi^u)=m^{-1/2}e_m(-2ku^2)\).
Then \((2u+s)^2+s^2-2u^2=2(u+s)^2\), so
\[
                 \mathcal T=p^{-1/2}\sum_{v\bmod m}e_m(2kv^2)e_p(\xi^v).
\]
For k a unit, the three original vectors have supremum \(\le 2/\sqrt m\), by the elementary quadratic Gauss bound \(|m^{-1}\sum_v e_m(dv^2+tv)|^2\le\gcd(2d,m)/m\). All six flatness tests thus hold for large p. A global power saving would in particular beat exponent \(3/4\) for these mixed sums, not merely impose sparsity on one transformed axis. No such sub-bound is claimed here.
