# R92b · A power argument for finite-field oscillatory matrices

**Paper proposition (for checking).** Let \(p\) be an odd prime, \(G=\mathbb F_p^\times\), \(m=p-1\), and \(e_p(a)=\exp(2\pi i a/p)\). Suppose \(P\in\mathbb F_p[X^{\pm1},Y^{\pm1}]\), with each individual exponent of absolute value at most \(H_0<p\). Collect like monomials first. If \(P\) has **one nonzero mixed coefficient**, meaning \(X^uY^v\) with \(uv\ne0\), then on counting \(\ell^2(G)\)
\[
        M(x,y)=p^{-1/2}e_p(P(x,y)),\qquad
        \boxed{\quad \|M\|_{2\to2}\ll(1+H_0)^4.\quad}                 \tag{1}
\]
The implied constant is absolute. In particular the p-exponent is zero for fixed degrees, with no exceptional input vectors. If no mixed coefficient exists, the norm is exactly \(m/\sqrt p\). For every phase the Hilbert–Schmidt bound from below is \(\|M\|\ge\sqrt{m/p}\). Thus the p-exponent in (1) is optimal; no optimality in \(H_0\) is asserted. If the characteristic restriction is dropped, \(P=(X^p-X)Y\) shows that a formal mixed term need not give a varying family. The argument below uses geometric variation, not nondegeneracy of any Newton face.

The new step in this note is to **iterate** a quantitative cohomological transform on a stable class, alternately using the kernel and its adjoint. The trace of a high matrix power costs only a fixed geometric factor per step. We do not assert literature priority. This is not an estimate for three arbitrary legs of the matching sum, nor for the full prime correlation.

## 1. Complexity inputs and a curve lemma

Write \(U=\mathbf G_m/\mathbb F_p\) and fix \(\overline{\mathbf Q}_2\) coefficients and an embedding into \(\mathbb C\). All kernels in this proof are **ordinary constructible sheaves** (in degree zero) mixed of weights at most zero. Complexes are bounded constructible. All statements about geometric constituents refer to semisimplified representations of the geometric fundamental group on a common lisse dense open, allowing restriction to a smaller such open. Restriction preserves irreducibility since the map of geometric fundamental groups is surjective. Equivalently one can compare representations at a geometric generic point with its geometric function-field Galois action.

Use the complexity \(c\) of [Sawin, Forey, Fresán and Kowalski, *Quantitative sheaf theory*](https://javier.fresan.perso.math.cnrs.fr/conductors.pdf), with standard fixed embeddings \(U\hookrightarrow\mathbf P^1,\ U^2\hookrightarrow\mathbf P^2\). We need only the following consequences:

* By Theorem 6.8 (6.2), (6.5), (6.6), for the two projections \(\pi_i\) from \(U^2\),
\[
 c\!\left(R\pi_{2!}(\pi_1^*A\otimes K)\right)\le C c(K)c(A).
                                                              \tag{2}
\]
This is the transform in Example 7.19 (p. 716); using the three inequalities directly allows our specified embedding. The factors for the projections and inclusions used here are uniformly bounded by Proposition 6.19, applied to the fixed families over \(\mathbb Z[1/2]\). Crucially C depends **neither on the cohomological amplitude nor the number of earlier transforms**. Complexity is geometric (Remark 6.9); a shift or constant rank-one scalar Frobenius twist does not change it.
* The total stalk Betti number of \(A\) at any geometric point is at most \(C c(A)\), by (6.5) with the point inclusion, also a bounded family. The point skyscrapers have uniformly bounded complexity.
* Corollary 7.7 (pp. 709–710) gives \(c(\mathcal L_{e_p(P)})\ll(4+6H_0)^4\): use denominator \((XY)^{H_0}\), numerator of total degree at most \(4H_0\), and restrict the zero extension back to \(U^2\) by (6.5). The same holds after transposition and negation.

**Variation test.** Call \(K\) varying in the input x if each fixed irreducible geometric generic constituent occurs in \(K_y=K(\cdot,y)\) for only finitely many geometric \(y\in U(\overline{\mathbb F}_p)\). The finite set need not be uniformly small. Let \(K^\sharp\) be another weight-at-most-zero sheaf with
\(t_{K^\sharp}(y,x)=\overline{t_K(x,y)}\) on rational points, varying in its own input y. If \(K\) is varying in x, then
\[
        \|p^{-1/2}(t_K(x,y))_{x,y\in G}\|\ll\sqrt{c(K)c(K^\sharp)} .
                                                              \tag{3}
\]
Here \(t\) is the trace of geometric Frobenius, alternating for complexes. No assertion is made that every mixed K automatically has such an adjoint sheaf.

## 2. Iteration without discarding exceptional fibres

Consider the class of mixed complexes \(A\) on U with
\[
 \mathcal H^b(A)=0\ (b>0),\qquad \dim\operatorname{supp}\mathcal H^0(A)\le0,
              \qquad \mathcal H^b(A)\text{ of weights }\le b.
\]
These are **ordinary**, not perverse, cohomology sheaves. Put
\[
       \Phi_K A=R\pi_{2!}(\pi_1^*A\otimes K)[1] (1/2),
\]
where the scalar twist has geometric Frobenius \(p^{-1/2}\). Such an unramified scalar exists since \(p\ne2\); the chosen square root maps to the positive one. We claim \(\Phi_K\) preserves the class.

Before shift and twist the stalk at y has the compact-support spectral sequence
\[
 H_c^a(U_{\overline{\mathbb F}_p},\mathcal H^b(A)\otimes K_y)
       \ \Longrightarrow\
 \mathcal H^{a+b}\big(R\pi_{2!}(\pi_1^*A\otimes K)\big)_y .
\]
We use compact-support base change, with exact pullback and tensor over the coefficient field. Weights are at most \(a+b\) by [Deligne, *La conjecture de Weil II*, Theorem 3.3.1 and Corollary 3.3.4](https://archive.numdam.org/articles/10.1007/BF02684780/); after the shift, degree j comes from \(a+b=j+1\), so after the twist its weights are at most j. There is no \(a>2\), and \(b=0\) requires \(a=0\) because the support is finite. Hence before shifting there is no degree above 1, and the only possible term of total degree 1 is
\[
                  H_c^2(U_{\overline{\mathbb F}_p},\mathcal H^{-1}(A)\otimes K_y).
\]
We may remove finitely many points to make both factors lisse: compact cohomology of a finite set vanishes in degrees 1 and 2. Top compact cohomology on the resulting smooth connected curve is geometric coinvariants up to twist, by [Deligne, *La conjecture de Weil I*, scholie 2.10(ii)](https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf#page=11). A nonzero term requires a nonzero map from the tensor product to the geometric trivial representation, hence a shared constituent between \(K_y\) and the dual of the generic \(\mathcal H^{-1}(A)\). The latter has only finitely many constituents. Variation excludes this for all but finitely many y. After shifting, degree 0 therefore has finite support. This proves preservation, including all special fibres; there is **no** iteration of a generic-only estimate.

The same holds for \(\Phi_{K^\sharp}\). On the class, \(|t_A(x)|\le C c(A)\) at every rational x: all stalk eigenvalues have complex absolute value at most one. The compact-support trace formula gives
\[
              t_{\Phi_K A}(y)=-p^{-1/2}\sum_{x\in G}t_A(x)t_K(x,y).
\]
Apply \((\Phi_{K^\sharp}\Phi_K)^k\) to a point skyscraper with trace 1 there. In row-vector convention the resulting trace is the corresponding row of \((MM^*)^k\), now with \(M=p^{-1/2}(t_K(x,y))\). Both minus signs cancel. By (2) each entry has modulus \(\le C_0(C^2 c(K)c(K^\sharp))^k\). Consequently
\[
       \|M\|^{2k}\le\operatorname{tr}((MM^*)^k)
             \le m C_0(C^2c(K)c(K^\sharp))^k.
\]
For **each fixed p** take \(2k\)-th roots and then \(k\to\infty\). This proves (3). The growth in k is controlled by the quantitative theorem on complexes, not by fixing k first in an unspecified Betti bound.

## 3. Checking variation for the Laurent kernel

Take the rank-one Artin–Schreier sheaf for P with trace \(e_p(P)\) and use \(-P(Y,X)\) for the adjoint. Both are lisse of finite order on \(U^2\) and pure of weight zero. Two x-fibres with the same geometric generic local system must have difference of phases of the form \(Q^p-Q\) in \(\overline{\mathbb F}_p(X)\): the corresponding Artin–Schreier torsor is split, since the nontrivial character of the order-p group is faithful. Constants are immaterial over the algebraic closure. Any pole of such a difference has order divisible by p, whereas a nonconstant Laurent polynomial in X of exponents in \([-H_0,H_0]\) has a pole at zero or infinity of order between 1 and \(H_0<p\). Thus the coefficients of all nonzero X powers must coincide. At least one of them is a nonconstant Laurent polynomial in y, so a fixed value is attained only finitely often. The transpose obeys the same argument. Formula (1) follows from (3) and Corollary 7.7 above.

This proof covers, for example, \((xy)^3+x/y-y/x\), and also \((xy)^3+xy\) with proportional exponent pairs. If P is a sum of a function of x and a function of y, the matrix is rank one. These checks distinguish mixed coefficients from a determinant test, or a nonsingularity test on all faces.

## 4. What this buys on the R92a matching rows

We retain the exact notation and three unitary conventions of [triangle §4](triangle.md). In particular \(A,B,C=A+B\) are nonzero integers, \(c\in G\), and
\[
 \mathcal T=\sqrt{m/p}\sum_{z,t\in G} e_p(ct)
         A_*(z^At)B_*(z^{-B}t)C_*(z).
\]
One and only one leg need be prescribed: take \(m^{-1/2}\psi(x)e_p(F(x))\), where \(\psi\) is any multiplicative character and F is any Laurent polynomial. The others range freely in the counting unit ball. Put \(H_0=\max(1,|A|,|B|,|C|)\max(1,\deg_\pm F)\), with \(\deg_\pm\) the largest absolute exponent (0 for constants), and suppose \(H_0<p\). Absorb \(\psi\) by separate unit modulations. In the order \(A_*,B_*,C_*\) the two-variable phases become respectively
\[
      c z^B y+F(z^C y),\qquad c z^{-A}y+F(z^{-C}y),\qquad
      c\rho x^B y^A+F(x/y).
\]
The last formula is on each common coset \(\rho G^C\): \(z=x/y,\ t=\rho x^B y^A\), with the two square-root norm multiplicities cancelling \(\gcd(C,m)\) and Cauchy across cosets as in R92a. The first monomial is mixed in each formula and cannot cancel: matching its exponents would require \(A=0,\ B=0,\ C=0\), respectively. Thus
\[
                     |\mathcal T|\ll(1+H_0)^4.                     \tag{4}
\]
The normalisation is \(1/\sqrt p\), with no exponent-group invertibility assumption.

* On a prescribed **input** component of total coefficient mass J in these modes, the largest r matching magnitudes sum to \(O((1+H_0)^4 J\sqrt{r/p})\) against any unit vector, using matching phases divided by \(\sqrt r\) in (4). Thus for bounded degrees and \(J\le p^{\epsilon/4}\), all \(r\le p^{1-\epsilon}\) are allowed. This does not assert that every input has such a representation.
* Prescribe instead the **matching** weights
\[
 w_s=\sum_\nu\frac{\lambda_\nu}{m}\sum_{z\in G}
           \psi_\nu(z)e_p(F_\nu(z))\chi^s(z),\qquad
          \sum_\nu|\lambda_\nu|(1+H_{0,\nu})^4\le p^{1/2-\epsilon}.
\]
Then \(D(c)_{ji}w_{Ai+Bj}\), with \(D(c)_{ji}=\sqrt p\,g_c(i-j)/m\), has norm \(O(p^{-\epsilon})\) on **two arbitrary input vectors**. In R92a's monomial class the coefficient allowance was \(p^{1/3-\epsilon}\) at bounded degrees. For a single inverse monomial \(F(z)=1/z,\ \psi=1\) and \(J=|\lambda|\), all labels are nonzero by Gauss. The estimate has the right order: choose \(A=B=1\), so each column traverses all labels, all but at most two entries having modulus \(J\sqrt p/m^{3/2}\). Hence the norm is at least \(\sqrt{m-2}\,J\sqrt p/m^{3/2}\). Taking \(J=m/\sqrt p\) gives \(\|w\|_\infty=1\) and no power saving. A combination with \(\ell^1\)-cost merely of order \(\sqrt p\) cannot in general be included.

For the actual \(L1_{\mathbb P},Lf'\) and either shift \(h=\pm2\) on the complete rows of [R90 §2](../../round90/lead/bare.md), choose **one** eligible \(p\parallel q,\ p>\exp((\log\log X)^2)\) per row, or none. Use the second assertion with \(|w|\le1\) if restoring the older graph and conductor cuts. Choices can depend measurably on the displacement and both input vectors. Separated order phases cost \(p^{o(1)}\); forced and graph corrections retain the bounds there by the amplitude cap. Thus this signed observable contributes \(o(X)\) in log-weighted units, \(o(\mathfrak S_2 X/\log^2 X)\) in counts, by the same two \(O(X\log X)\) energies. This is a control of a structured signed family, **not** a bound for the unweighted dense remainder. In particular no positive twin-prime lower bound and no \(\liminf R_{f'}\le .71512\) follow here.
