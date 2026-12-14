# R92c · A fourth-power operator estimate for two monomials and polynomial families

**Scope.** Paper argument, no priority claim. It uses estimates of Fu/Deligne/Katz/Wan–Zhang. This is independent of [the elementary triangle proof](../lead/triangle.md): it bounds a single singular value more sharply, but does not itself give the sharp sixth trace. The matrices use counting norms. Let \(G=\mathbb F_p^\times\), \(\psi=e_p\), \(a,b\in G\). For nonzero signed integers \(u,v,r,s\) of absolute value at most H, \((u,v)\ne(r,s)\), \(p>4H^2\), put
\[
 M_{xy}=p^{-1/2}\psi(ax^u y^v+bx^r y^s),\qquad x,y\in G.
\]
Then uniformly
\[
                   \boxed{\quad\|M\|_{\rm op}\ll H p^{1/8}.\quad}        \tag{1}
\]
No condition on the determinant \(rv-us\) is needed. The exclusion of identical pairs matters (take \(a+b=0\)). If \(v=s\), this is just the matrix of the Fourier transform with the two indices pulled back by maps of multiplicity at most \(2H,H\); hence \(\|M\|\le\sqrt2 H\). Likewise if \(u=r\). We can now exclude both equalities.

## 1. Opposite signs on one axis: three-variable toric sum

Transpose, invert the x-coordinate and/or interchange terms as needed to have \(u>0,\ r<0\). Let \(B=MM^*\). The exact entry of \(B^2\) is \(p^{-2}\) times the complete sum on \((z,y,t)\in G^3\) of \(\psi(F)\), where
\[
 F=a[(x^u-z^u)y^v-(w^u-z^u)t^v]+b[(x^r-z^r)y^s-(w^r-z^r)t^s].    \tag{2}
\]
We use [Fu, *Twisted Exponential Sums*, v2, pp.4–5 definition and Corollary 0.2](https://arxiv.org/pdf/math/0607164v2#page=4) with trivial multiplicative characters: for a Laurent polynomial whose support together with the origin spans dimension n, if every face not containing 0 has no common zero of its partial derivatives on the **geometric torus**, the sum over \(G^n\) is bounded in modulus by \(n!\operatorname{vol}(\Delta_\infty)p^{n/2}\). The origin need not be interior. In (2), the terms \(y^v,t^v,z^uy^v\) give dimension three and the volume is \(O(H^3)\).

Exclude the \(O(H^2)\) values w per x for which \(w^j=x^j\) for any \(j\in\{u,r,ur,rv,us\}\). For an arbitrary face as above, take a maximizing linear functional with weights U,V,W on z,y,t and maximum \(h>0\). A leg y or t is called present if some term involving it has weight h. Check logarithmic derivatives on the torus:

* \(U=0\). A present y-leg contains exactly one complete pair \((x^u-z^u)y^v\) or \((x^r-z^r)y^s\), up to scalar: both cannot have positive equal weight. Its y-derivative forces \(z^u=x^u\) or \(z^r=x^r\). A sole present leg has nonzero z-derivative. With both present the two requirements give one of \(w^j=x^j,\ j=u,r,ur\).
* \(U>0\). The only possible y-terms are \(-a z^u y^v\) and \(b x^r y^s\); a single term cannot have zero y-derivative. Thus every present leg contains both. Again one present leg has nonzero z-derivative. With two, the z-derivative first implies \(y^v=t^v\); the other two imply \(x^r y^s=w^r t^s\). Raising to v gives \(x^{rv}=w^{rv}\).
* \(U<0\). Interchange the pairs. The analogous equations are \(y^s=t^s,\ x^u y^v=w^u t^v\), forcing \(x^{us}=w^{us}\).

All differentiated powers are nonzero modulo p. This proves nondegeneracy, thus \(|B^2(x,w)|\ll H^3p^{-1/2}\) outside the exclusions. For each x,
\[
 \sum_z |B(x,z)|^2\ll H^2.
\]
Indeed the one-variable version of Fu gives \(O(Hp^{-1/2})\) for \(B(x,z)\) unless \(z^u=x^u,\ z^r=x^r\) (at most H exceptions, bounded by 1). The end faces are single nonconstant powers whenever the phase is nonconstant; \(v\ne s\). Thus exceptional \(B^2(x,w)\) are \(O(H^2)\) by Cauchy. The row sum is \(O(H^4+H^3\sqrt p)\); Hermitian Schur bounds \(\|M\|^4\) and proves (1) in this case.

## 2. Same signs: a more general polynomial result

Let
\[
 P_z(y)=\sum_{j=0}^d \frac{N_j(z)}{D(z)}y^j,\qquad
 \deg D,\deg N_j,d\le R<p,\qquad A=N_d/D\text{ nonconstant},\quad d\ge1.
\]
Over rows \(D(x)\ne0\) and columns \(y\in\mathbb F_p\) set \(M_{xy}=p^{-1/2}\psi(P_x(y))\). We claim
\[
                       \|M\|\ll R p^{1/8}.                            \tag{3}
\]
Any submatrix inherits this. For the remaining two-monomial case invert y if necessary and let \(d=\max(v,s)\) for the now positive exponents. Clear Laurent denominators in x with \(D(x)=x^H,\ R=2H\). Thus (3) suffices. Note that constant-in-x higher coefficients of a more general polynomial family could instead be removed by a unitary diagonal factor.

For \(d=1\) use Fourier with fibre multiplicity at most R. For \(d>1\) discard first the \(O(R)\) rows with \(A'(x)=0\), at cost \(O(\sqrt R)\) by Hilbert–Schmidt. The derivative is not identically zero since the rational function is nonconstant of degree less than p. Use B for the Gram matrix of the remaining rows. If \(A(w)=A(x)\) (at most R choices), then \(|B^2(x,w)|\ll R^2\) by Cauchy: each B-row has at most R entries bounded trivially, the others \(\le(d-1)/\sqrt p\) by the usual polynomial Weil bound. For \(A(w)\ne A(x)\), omit from the middle z-sum the \(O(R)\) points where \(A(z)\in\{A(x),A(w)\}\). At least one factor there has Weil cancellation, so the charge is \(O(R^2/\sqrt p)\). Write U for the open z-line where \(D(z)\ne0,\ A'(z)\ne0,\ A(z)\notin\{A(x),A(w)\}\). The required unnormalized remaining sum is
\[
 \sum_{z\in U(\mathbb F_p),\ y,t\in\mathbb F_p}
       \psi(P_x(y)-P_z(y)+P_z(t)-P_w(t)).                             \tag{4}
\]

### Local monodromy at the omitted diagonal

All sheaf statements use \(\overline{\mathbb Q}_\ell\), \(\ell\ne p\), with a fixed realization in \(\mathbb C\). For the z-projection let
\[
 \mathcal F_x=R^1\pi_!\mathcal L_{\psi(P_x(y)-P_z(y))},\qquad
 \mathcal G_w=R^1\pi_!\mathcal L_{\psi(P_z(t)-P_w(t))}.
\]
Both are lisse on U of rank \(d-1\); their other higher and lower direct images with proper supports vanish. This is [Katz, addchar53, pp.18–19, theorem citing Weil I §8.4 and first corollary](https://web.math.princeton.edu/~nmk/mmp/addchar53.pdf#page=18) with one affine variable, \(d\) prime to p and leading coefficient invertible. Pull back from the coefficient space and omit the harmless constant Tate normalization. In particular \(\mathcal G_w\) extends lisse over \(z=x\).

In the geometric local trait at \(z=x\), take \(\epsilon^d=A(x)-A(z)\). This is a tame cover of exact ramification index d because \(A'(x)\ne0\). Set \(Y=\epsilon y\). The phase of \(\mathcal F_x\) becomes
\[
 Y^d+\sum_{j<d}\epsilon^{-j}\left(N_j(x)/D(x)-N_j(z)/D(z)\right)Y^j .
\]
Every lower coefficient extends and vanishes at \(\epsilon=0\), being \(O(\epsilon^{d-j})\). The same lissity result therefore gives a lisse extension after the cover, with limiting fibre
\(H_c^1(\mathbb A^1_{\overline{\mathbb F}_p},\mathcal L_{\psi(Y^d)})\).
The deck group acts by \(Y\mapsto\zeta Y\) (or its inverse, depending on convention), since it fixes y before the change. Its invariants vanish: under the finite quotient \(Y\mapsto Y^d\) the invariant part of the direct image of the constant sheaf is constant, including the branch point 0 (one orbit in every geometric fibre). By projection formula and exact averaging, the invariant part is \(H_c^1(\mathbb A^1,\mathcal L_{\psi(Y)})=0\), the degree-one case of the same theorem. Thus geometric inertia at x, acting through this finite group on \(\mathcal F_x\) and trivially on \(\mathcal G_w\), has no coinvariants on their tensor product. In particular neither does the full geometric fundamental group. No claim of geometric irreducibility of either sheaf is needed.

### Global sum and uniform constants

By relative Künneth the contribution in (4) is from the tensor product on U shifted by two. On this connected nonproper smooth curve, \(H_c^0\) of the lisse tensor vanishes; \(H_c^2\) is the Tate-twisted geometric coinvariants and vanishes as just proved. Thus on \(U\times\mathbb A^2\) only \(H_c^3\) of the original Artin–Schreier sheaf remains. By the trace formula and Deligne's weight upper bound each eigenvalue there is at most \(p^{3/2}\) in absolute value (see also [Fu, proof of Cor. 0.2, p.6](https://arxiv.org/pdf/math/0607164v2#page=6) for this step).

To control its dimension uniformly, write
\[
 E(z)=D(z)(N_d'D-N_dD')(z)(A(x)D-N_d)(z)(A(w)D-N_d)(z).
\]
Our variety is isomorphic to the closed variety in \(\mathbb A^4_{z,y,t,T}\) defined by \(T E(z)=1\). Here \(E\) is nonzero with degree at most \(5R\); replace \(D^{-1}\) by \(T(E/D)\) to make the phase polynomial of degree at most \(7R+1\). [Wan–Zhang, Theorem 1.3.10(i), p.8](https://arxiv.org/pdf/2501.12623#page=8), ambient dimension 4 and one equation, gives total compact Betti number \(O(R^4)\). Hence (4) is \(O(R^4p^{3/2})\). After the \(p^{-2}\) normalization, the absolute row sum of \(B^2\) is \(O(R^3+R^4\sqrt p)\). Hermitian Schur and restoration of the discarded rows prove (3).

## 3. Actual tests and limitations

With the exact transforms and coset multiplicities of [triangle §4](../lead/triangle.md), the three transformed single-leg modes yield \((u,v,r,s)=(B,1,Cd,d),(-A,1,-Cd,d),(B,A,d,-d)\). Thus that trilinear bound is \(O(Hp^{1/8})\), H the largest absolute exponent. The cost on the r largest matching magnitudes with one prescribed leg of atomic norm J becomes \(O(JH\sqrt r\,p^{-3/8})\); for bounded H and \(J\le p^{\epsilon/4}\) one may take \(r\le p^{3/4-\epsilon}\). Prescribing the signed matching leg instead permits \(J\le p^{3/8-\epsilon}\) for bounded H. For example \(A=2,B=3,d=-1\) on that leg yields powers \((3,2,-1,1)\); multiplying the normalized inverse-transform mode by \(p^{3/8-\epsilon}\) still gives entries of modulus \(O(p^{-1/8-\epsilon})\) by Gauss. This is dense **with the stated amplitudes**, not the unit all-ones mask. Under [R90 §2](../../round90/lead/bare.md) as in triangle §4 these signed tests cost \(o(X)\) on the two logarithmic inputs, i.e. \(o(\mathfrak S_2X/\log^2 X)\) in counts, not a solution of the complementary scalar inequality.

The argument does not show \(\|M\|=O(1)\). Nor is repeated toric nondegeneracy automatic: for the kernel \(xy+x^r y^s,\ r>s>1\), the six-edge path in \((MM^*)^3\) has an exposed two-edge middle face. Put weight \((1-s)/(r-s)<0\) on both internal x's and \((r-1)/(r-s)>1\) on their common y, zero on the other variables. The terms from those two edges tie at weight 1, all others are lower. The face has a torus critical point with both internal x's equal to z and \(y+r z^{r-1}y^s=0\). The face criterion alone therefore cannot be iterated blindly.
