# R92c · Transverse trace kernels and products of shifted Gauss factors

**Paper proposition, subject to external inputs as in [R92b](iteration.md).** Put \(U=\mathbf G_m\), \(G=U(\mathbb F_p)\) for odd prime p, \(m=p-1\), \(\Gamma=\mathbb Z/m\), and use counting \(\ell^2\). Let \(\mathscr C\) be the class of mixed complexes of [R92b §2](iteration.md): bounded constructible, ordinary cohomology only in degrees \(j\le0\), of weights at most j there, with \(\mathcal H^0\) supported on finitely many geometric points. Let \(F,F^\dagger\in\mathscr C\) have complex-conjugate trace functions on G. Take nonzero integers \(u,v\), and a Laurent polynomial \(P(X,Y)\) of individual absolute exponents at most \(H<p\). Suppose **one** surviving monomial \(c_{rs}X^rY^s\) satisfies
\[
                   rs\ne0,\qquad us-rv\ne0.
\]
Then uniformly in \(\rho\in G\),
\[
 \left\|\left(e_p(P(x,y))\,t_F(\rho x^u y^v)\right)_{x,y\in G}\right\|
    \ll_{u,v} (1+H)^4\sqrt{c(F)c(F^\dagger)} .                 \tag{1}
\]
Here c is the same quantitative sheaf complexity as in R92b. **There is no scalar \(p^{-1/2}\) outside the matrix**: generic terms of F already have weights at most \(-1\), while punctual terms of weight zero are retained.

Putting \(P=c x^u y^v\) and \(F=\mathcal L_{e_p(-c\rho^{-1}Z)}[1] (1/2)\) gives the constant matrix \(-1/\sqrt p\), of norm \(m/\sqrt p\), at bounded degrees. A transverse hypothesis cannot simply be deleted. This note does not assert priority or an estimate for a general three-leg correlation.

## 1. A dilation obstruction to a persistent constituent

Set \(f(x,y)=\rho x^u y^v\) and \(\mathcal L_P=\mathcal L_{e_p(P)}\). We claim that in the geometric generic representations on the x-line
\[
                 \mathcal L_{P(\cdot,y)}\otimes f_y^*\mathcal H^{-1}(F)
\]
any fixed irreducible constituent occurs for only finitely many geometric y. In particular we need no rank bound relative to p and no primitivity for the integers \(u,v\) modulo m.

Write \(y=t^u\) over the algebraic closure, \(D_z(x)=zx\). The second factor is \(D_{t^v}^*\) of a **fixed** representation. If the claim fails, a single irreducible constituent L of that representation works for infinitely many t, since dilation is an automorphism. Fix one \(t_0\) among those t, write \(t=t_0 z\), and pull the comparison back by \(D_{t_0^{-v}}\). Thus for infinitely many z
\[
          D_{z^v}^*L \simeq L\otimes \mathcal L_{Q_z},\qquad
          Q_z(x)=\sum_{a,b} c_{ab} t_0^{ub-va}(1-z^{ub})x^a.
\]
Fix w from the same infinite set with \(w^{rv}\ne1\). Commutativity of the two dilations gives a self-twist by the Artin–Schreier sheaf with phase
\[
                  Q_z(x)+Q_w(z^v x)-Q_w(x)-Q_z(w^v x).
\]
Its coefficient of \(x^r\), as a Laurent polynomial in z, has coefficient
\(-c_{rs}t_0^{us-vr}(1-w^{rv})\ne0\) at \(z^{us}\), since \(us\ne0,rv\). This gives infinitely many distinct values even upon restriction to our infinite set, hence infinitely many geometrically distinct characters: a nonconstant Laurent difference in x has a pole of order in \([1,H]\) at 0 or infinity, impossible for \(R^p-R\). On the other hand every self-twist character embeds into the finite-dimensional geometric \(\operatorname{End}(L)\), a contradiction. The same argument applies after transposition, conjugating the trace by use of \(-P\) and \(F^\dagger\).

## 2. Unshifted iteration

Use \(K=\mathcal L_P\otimes f^*F\), now a complex, and \(TA=R\pi_{2!}(\pi_1^*A\otimes K)\) **without** shift or twist. To prove \(T\mathscr C\subseteq\mathscr C\), filter A and F by ordinary truncations. At y the contributing terms of degree \(a+b+j\) are subquotients, with extensions allowed, of
\[
      H_c^a\!\left(U_{\overline{\mathbb F}_p},
       \mathcal H^b(A)\otimes\mathcal L_{P(\cdot,y)}\otimes f_y^*\mathcal H^j(F)\right).
\]
They have weights at most \(a+b+j\) by the Weil II input of R92b §2. Here \(a\le2,\ b,j\le0\). If either \(b=0\) or \(j=0\) the support in x is finite (\(u\ne0\)), forcing \(a=0\). Total degree 0 then requires both to be zero. This occurs only for finitely many y, as x and \(f_y(x)\) range over finite sets and \(v\ne0\). Otherwise there is no positive total degree, and degree 0 requires \((a,b,j)=(2,-1,-1)\). By excision and geometric coinvariants as in R92b §2, this requires a constituent from §1 in the dual generic \(\mathcal H^{-1}(A)\), so again occurs at finitely many y. This proves preservation, with punctual terms included.

By [Sawin–Forey–Fresán–Kowalski, *Quantitative sheaf theory*](https://javier.fresan.perso.math.cnrs.fr/conductors.pdf), Theorem 6.8, Proposition 6.19 and Corollary 7.7 as used in R92b, \(c(TA)\ll_{u,v}(1+H)^4 c(F)c(A)\); the monomial maps f with \(\rho\) varying are a fixed family. Use the transposed conjugate next. The trace formula, stalk bound and fixed-p high-power argument of R92b §2 now apply verbatim, with no minus signs or scalar normalization. This proves (1).

## 3. A library of admissible vectors, including coincident parameters

Choose a generator \(\chi\) of the multiplicative characters and let
\[
 g_b(i)=p^{-1/2}\sum_{t\in G}e_p(bt)\chi^i(t),\qquad
 W_s=\chi^s(\lambda)\prod_{\nu=1}^{d}g_{b_\nu}(k_\nu s+r_\nu).
                                                               \tag{2}
\]
Here \(\lambda,b_\nu\in G,\ r_\nu\in\Gamma\) are arbitrary, and \(k_\nu\) are any nonzero integers with \(|k_\nu|\le K_0<p\) for a fixed \(K_0\). Complex-conjugate factors are included by negating all three parameters \(b_\nu,k_\nu,r_\nu\). The unitary transform of the vector \(m^{-1/2}W\) with sign minus equals \((-1)^d t_F(z/\lambda)\) for some \(F\in\mathscr C\) with \(c(F),c(F^\dagger)\ll C_{K_0}^d\); sign plus replaces z by \(z^{-1}\). No generic disjointness of characters is used.

Indeed start with the skyscraper at 1. At each step use R92b's **shifted** transform with kernel
\[
       K_\nu(x,y)= (P_{k_\nu!}(\mathcal L_{e_p(b_\nu t)}
                   \otimes\mathcal L_{\chi^{r_\nu}(t)}))(y/x),
       \qquad P_k(t)=t^k .
\]
This is an ordinary weight-zero sheaf since \(P_k\) is finite étale. Its complexity is bounded in terms of \(K_0\) only: use the same QST pullbacks and pushforwards, Corollary 7.7, and Proposition 7.5 for the Kummer factor (the trivial character is constant). To verify variation in x, pull back \(x=w^{k_\nu}\), put \(y=z^{k_\nu}\). The resulting direct sum over \(k_\nu\)-th roots of unity \(\xi\) has phases \(b_\nu\xi z/w\), with a fixed geometric Kummer twist in w. Each possible geometric character occurs for only finitely many z by the pole test; a fixed constituent downstairs would give a fixed constituent upstairs. Thus R92b §2 applies at every step. The conjugate construction uses conjugate rank-one sheaves. The trace before the dilation is exactly
\[
 t_F(z)=(-1)^d p^{-d/2}
        \sum_{\prod t_\nu^{k_\nu}=z}\prod_\nu e_p(b_\nu t_\nu)\chi^{r_\nu}(t_\nu).
\]
Taking its unnormalized Mellin transform with plus sign gives \((-1)^d\prod_\nu g_{b_\nu}(k_\nu s+r_\nu)\). This proves the assertion by inversion, also when \(d=0\) or a cancellation leaves punctual mass.

## 4. Matching interface and its limits

Use [R92a §4](triangle.md) with fixed nonzero integers \(A,B,C=A+B\), \(p>\max(|A|,|B|,|C|,K_0)\) and \(c\in G\). For counting unit-ball vectors
\[
 \mathcal T=\sum_{i,j}g_c(i-j)a_i b_j f_{Ai+Bj}
 =\sqrt{m/p}\sum_{z,t\in G} e_p(ct) A_*(z^A t)B_*(z^{-B}t)C_*(z).
\]
The transform signs are \(+,-,-\). If **any one physical leg** is \(W/\sqrt m\) for (2), the other two arbitrary, then
\[
                     |\mathcal T|\ll_{A,B} C_{K_0}^d .               \tag{3}
\]
For the three prescribed legs the pairs (P, monomial in the argument of \(t_F\), ignoring a constant dilation and possible inversion) are respectively
\[
 (cz^B y,z^C y),\qquad(cz^{-A}y,z^{-C}y),\qquad(c\rho x^B y^A,x/y).
\]
The mixed monomials are transverse since \(A,B,C\) respectively are nonzero. The last formula is on each common coset \(\rho G^C\), with \(z=x/y,\ t=\rho x^B y^A\). The \(\gcd(C,m)\) lifts cancel the two norm multiplicities as in R92a §4, followed by Cauchy across cosets. Hence (1) proves (3).

For \(D(c)_{ji}=\sqrt p\,g_c(i-j)/m\), take a physical input leg \(a=W/\sqrt m\) (or prescribe b). Against any opposite unit vector the sum of the r largest absolute matching values, formed by grouping \(D(c)_{ji}a_i b_j\) by \(s=Ai+Bj\), is
\[
             \ll_{A,B} C_{K_0}^d\sqrt{r/p} .
\]
Indeed use the desired phases divided by \(\sqrt r\) on the r labels. In particular every such prescribed leg with \(d=o(\log p)\) admits **all** subsets of size at most \(p^{1-\epsilon}\), at cost \(p^{-\epsilon/2+o(1)}\). For a linear combination multiply by the absolute coefficient sum at the largest degree d. This is not an assertion that either true input has low cost.

Alternatively on two unrestricted inputs,
\[
      \left\|(D(c)_{ji}w_{Ai+Bj})_{j,i}\right\|
          \ll_{A,B} \sum_\nu |\alpha_\nu| C_{K_0}^{d_\nu},
       \qquad w_s=\sum_\nu\alpha_\nu W_s^{(\nu)}.                   \tag{4}
\]
Here one uses \(f=W/\sqrt m\), so \(\sqrt{p/m}\), **not** \(p^{-1/2}\), multiplies (3). Even a fixed product usually cannot have power-saving norm: for \(A=B=1\), each column has \(m-O(1+dK_0)\) entries of modulus \(\sqrt p/m\) for an unscaled product. A single product at scale one is controlled only by a bounded constant, despite the allowed nontrivial Gauss phases. Formula (4) still allows \(w_s=W_s u(s)\) with cost \(C_{K_0}^d\sum|\widehat u|\) by modulating \(\lambda\), using normalized Fourier coefficients.

For the actual complete \(L1_{\mathbb P},Lf'\) rows and \(h=\pm2\) of [R90 §2](../../round90/lead/bare.md), a sufficient signed test on one eligible \(p\parallel q,\ p>\exp((\log\log X)^2)\) is \(|w|\le1\) and right-hand cost in (4) at most \(p^{-\epsilon}\) (bounded A,B). As in R92b §4 this gives \(o(X)\) in log-weighted units, hence \(o(\mathfrak S_2X/\log^2 X)\) in counts, absorbing the old separated order cuts, forced terms and graph correction. This **does not** bound the dense unweighted remainder: neither the required sign of the integral nor a positive lower bound for twin primes follows. It is the physical input assertion of (3), or (4) at its stated normalization, that survives the test.
