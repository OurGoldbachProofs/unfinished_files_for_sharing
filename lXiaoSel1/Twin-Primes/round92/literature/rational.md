# R92f · Linear constants with poles and the exact zero convention

Paper argument for checking. This uses the qualitative transform of [lead R92b §§2–3](../lead/iteration.md), and [R92e §§3–4](explicit.md). The new steps here are a projected Betti estimate not requiring full-dimensional exponent support, and a local denominator encoding that keeps the loss linear, not quadratic, in the degree. No priority claim; no use of a twin-prime conjecture.

## 1. The kernel

Fix an odd prime p and let \(G=\mathbb F_p^\times,\ m=p-1\). Take \(P,Q\in\mathbb F_p[X,Y]\), \(Q\ne0\), of degrees in X at most \(d_x\), in Y at most \(d_y\), with \(1\le d_x,d_y<p\). Laurent numerators and denominators can first be multiplied by a common monomial, so the d's can be taken as the widths of their joint support. Require
\[
   F=P/Q\ne f(X)+g(Y)\quad\text{in }\overline{\mathbb F}_p(X,Y).
\]
Do **not** cancel common factors in the vanishing mask. For the matrix
\[
 M_{xy}=p^{-1/2}1_{Q(x,y)\ne0} e_p(P(x,y)/Q(x,y))
\]
(the value is 0 when Q vanishes), on counting norms, we have
\[
                         \boxed{\ \|M\|_{2\to2}\le72\sqrt{d_xd_y}.\ } \tag{1}
\]
The constant is not optimized. If one uses the full affine line instead of G for either index, deleting its origin and applying the torus statement costs at most 1 per additional row or column by its Euclidean norm. If F is additively separable and \(Q=1\), already the exact norm is \(m/\sqrt p\).

The kernel is the Artin–Schreier sheaf of F on \(Q\ne0\) extended by zero; the adjoint has phase \(-F(Y,X)\) and the transposed mask. It has the two variation properties of R92b: for each geometric y whose denominator is not identically zero, the orders of all poles in X are at most \(d_x<p\), including at infinity. The difference of two such fibres still satisfies the same order bound (take the maximum at each pole). Geometric generic isomorphism would thus make the two phases differ by a constant, by the Artin–Schreier pole test. If this happened for infinitely many y with the same fibre as \(y_*\), choose \(x_*\) with \(Q(x_*,y_*)\ne0\); excluding finitely many y with \(Q(x_*,y)=0\) yields
\[
 F(X,y)-F(X,y_*)=F(x_*,y)-F(x_*,y_*).
\]
Clearing denominators and using infinitely many y makes this an identity, contrary to nonseparability. Identically zero denominators give the zero sheaf on the fibre and have no constituents. The other direction is identical.

Consequently for any k with \(x_0=x_k=x\) and \(n=2k-1\), the path in [R92e (2)](explicit.md) over \(G^n\) is a sum with \(N=2k\) signed edges and with **all** N denominators required nonzero. For its zero-extended rank-one sheaf \(\mathcal A\) on the geometric torus we have \(H_c^i(\mathcal A)=0\) when \(i>N\) by the identical two-sided compact pushforward argument of R92e §3. This needs variation, not lissity everywhere. The trace formula and the weight bound then give
\[
       |((MM^*)^k)_{xx}|\le \beta(\mathcal A),\qquad
       \beta(\mathcal E)=\sum_i\dim H_c^i(\mathcal E).
\]
No bound on a sum with the denominators deleted is being substituted.

## 2. Toric estimate, including deficient exponent support

Let W be any polynomial on a torus with coordinates \(Z_1,\ldots,Z_b\). Suppose numbers \(B_i\ge2\) are given such that every exponent vector v in its polynomial support satisfies \(\sum_i v_i/B_i\le1\). Then
\[
          \beta(\mathcal L_{\psi(W)})\le(1+b/2)\prod_i B_i .          \tag{2}
\]
In the full-dimensional case this is exactly [Wan–Zhang, Notation 1.3.5, Thm 1.3.6 (=5.4.9)](https://arxiv.org/pdf/2501.12623#page=7) with S the positive coordinate simplex and the [R92e §4](explicit.md) monotonicity argument. The Newton polytope includes 0. No assumption on critical faces is needed.

If the real span of the support has dimension r, take the saturated lattice which is its intersection with \(\mathbb Z^b\). Extending a basis of that lattice to a unimodular basis splits the torus so W depends on just r coordinates, say via a Laurent polynomial \(W_*\). By Künneth the total Betti number is \(2^{b-r}\beta(\mathcal L_{\psi(W_*)})\), since the geometric one-torus has total compact Betti number 2. If \(r=0\) this already suffices.

Choose r of the **original** coordinates I so the coordinate projection to I is injective on this span. Set the other coordinates equal to 1. The resulting \(W_I\) retains its distinct monomials and has full exponent span, with the inequalities for \(B_i,\ i\in I\). This restriction pulls \(W_*\) back by a finite surjective isogeny \(\pi\) of r-tori: the exponent map is the integer \(r\times r\) matrix of the restricted projection on the chosen basis, of nonzero determinant. Smith normal form reduces it to nonzero integral power maps; the determinant need **not** be prime to p.

Over the algebraic closure, the constant sheaf is a direct summand of \(R\pi_!\overline{\mathbf Q}_\ell\). Indeed by finite proper base change the stalks are concentrated in degree zero and are functions on the finite sets of geometric preimages, ignoring nilpotents. The geometric points of the kernel act transitively on each such set, so the invariants are the constants via the unit map; averaging over that finite group splits the unit in characteristic-zero coefficients. The projection formula and compact pushforward thus give \(\beta(\mathcal L_{\psi(W_*)})\le\beta(\mathcal L_{\psi(W_I)})\). This proves (2), as each deleted intercept pays at least 2.

## 3. Denominator encoded on each edge

Write \(P_e\) for the signed numerator on edge e of the path and \(Q_e\) for its actual denominator. Introduce one new \(z_e\in\mathbf G_m\) and \(t_e\in\mathbb A^1\) per edge, using the polynomial
\[
         W=\sum_{e=1}^N \big[z_eP_e+t_e(z_eQ_e-1)\big].              \tag{3}
\]
Compact pushforward of its Artin–Schreier sheaf onto the original path is exactly \(\mathcal A[-2N] (-N)\). To see this, integrate out all t first. The affine-line Artin–Schreier sheaf of a nonzero linear form has zero compact cohomology, whereas the trivial sheaf gives one dimension in degree 2 with twist \((-1)\). For instance these assertions follow from the Artin–Schreier cover of the affine line: translation acts trivially on its sole top compact cohomology, leaving no nontrivial character summand. By compact base change the pushforward is supported on \(z_eQ_e=1\) for every e; on that closed set it is the stated shift and twist of the sheaf for \(\sum z_e P_e\). Its projection to the path identifies that set with the simultaneous nonvanishing open. In particular \(\beta(\mathcal A)=\beta(\mathcal L_{\psi(W)})\) on this product of affine lines and tori.

Separate the t variables into zero and nonzero strata. By the open-closed exact sequence total Betti numbers are **subadditive** for this partition. On a stratum with j nonzero t's there are \(b=n+N+j\) torus variables. In (2) set the original x and y intercepts to \(6d_x,6d_y\), and each z and nonzero t intercept to 3. Every monomial of (3) qualifies: the two original variables cost at most \(1/6+1/6\), and the two auxiliary variables at most \(1/3+1/3\). Endpoints and vanishing coefficients cost no more. Hence
\[
 \beta(\mathcal A)
 \le (1+(n+2N)/2)(6d_x)^{k-1}(6d_y)^k 3^N
                       \sum_{j=0}^N {N\choose j}3^j
 = (1+(n+2N)/2)(6d_x)^{k-1}(6d_y)^k 12^N .
\]
Multiplying by m for the diagonal trace, taking \(1/(2k)\)-th powers and then \(k\to\infty\) at fixed p gives (1). The auxiliary-variable count does not turn the degree into its square: only the original path variables see the large intercepts. Summing strata **before** applying the weight bound would be unjustified if one lost the qualitative vanishing; the weight bound is applied to \(\mathcal A\) itself.

## 4. Dense pole modes on the matching axis

In [R92b §4](../lead/iteration.md) take \(F_0(z)=N_0(z)/D_0(z)\), polynomials of degrees at most d, retaining the zero mask at every zero of \(D_0\). Suppose the reduced function has a genuine pole at a geometric \(\alpha\ne0,\infty\), and \(A,B,C=A+B\ne0\). For the matching choice the phase is
\[
             c\rho x^B y^A+F_0(x/y).
\]
It has an irreducible mixed polar component \(x=\alpha y\) inside the torus. A sum of one-variable functions cannot have such a pole. After clearing Laurent denominators its joint widths are at most \(d+|B|,d+|A|\), so if each is less than p the actual \(\mathcal T\) is at most \(72\sqrt{(d+|B|)(d+|A|)}\) by the same coset norm accounting as R92b. For example \(F_0(z)=1/(z-1)\) gives the mode
\[
 w_s=\frac1m\sum_{z\in G,\ z\ne1}\chi^s(z)e_p(1/(z-1)).
\]
At \(A=B=1\) its weighted D operator has norm at most \(144\sqrt p/m\) and \(|w_s|\le1\). For \(p>3\) every label is nonzero: over the cyclotomic field of m-th roots a primitive p-th root has minimal polynomial \(1+X+\cdots+X^{p-1}\), whereas the p-term coefficient vector here has exactly two zero positions (0 and \(-1\)), all others nonzero by injectivity of \(z\mapsto1/(z-1)\). Neither masks nor signs are averaged. Under precisely the old [R90 row hypotheses](../../round90/lead/bare.md) used in R92b, bounded weights in these modes with \(\sum_\nu |\lambda_\nu|\sqrt{d_{x,\nu}d_{y,\nu}}\le p^{1/2-\epsilon}\) pay \(o(X)\) in unscaled log-weighted units. This leaves arbitrary dense matching weights unpaid. A finite real-row comparison is in pole_check.py.
