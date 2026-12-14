# R92e · A linear, explicit degree constant for iterated Laurent matrices

Paper proof for independent review. Built on the **qualitative** transform idea in [R92b lead §§2–3](../lead/iteration.md); the quantitative input here is instead Wan–Zhang's mixed-volume bound in the dimension of the entire alternating path. No novelty claim. This controls a structured finite-field matching component, not the unrestricted twin-prime count.

## 1. Statement

Write \(G=\mathbb F_p^\times,\ m=p-1\), p odd. Let
\(M_{xy}=p^{-1/2}e_p(P(x,y))\), on counting \(\ell^2(G)\). Collect like Laurent monomials and remove terms in only one variable (unitary diagonal factors). The remaining support \(E=\{(u,v)\}\) is nonempty, with \(0<|u|,|v|<p\).
For each **occurring** sign \(\sigma\) of u and \(\tau\) of v choose real intercepts \(A_\sigma,B_\tau\ge2\), satisfying
\[
 |u|/A_{\operatorname{sgn}u}+|v|/B_{\operatorname{sgn}v}\le1
 \qquad ((u,v)\in E).
\]
With \(a=\sum_\sigma A_\sigma,\ b=\sum_\tau B_\tau\), we get
\[
 \boxed{\ \|M\|_{2\to2}\le \sqrt{ab}.\ } \tag{1}
\]
In particular, let \(c_x,c_y\in\{1,2\}\) count the respective signs, \(H_x=\max|u|,\ H_y=\max|v|,\ D=\max(|u|+|v|)\). Choosing all intercepts D or choosing \(2H_x,2H_y\), respectively, gives
\[
 \|M\|\le\sqrt{c_xc_y}\min(D,2\sqrt{H_xH_y})\le 2D\le4\max(H_x,H_y).
\]
There is no factor depending on the number of mixed terms. The elementary bound \(m/\sqrt p\) can always be taken as well. If E is empty the norm is exactly \(m/\sqrt p\); the nonempty hypothesis is essential.

## 2. One-dimensional support through the origin

If all pairs in E are proportional, let \((u_0,v_0)\) be the primitive signed direction, so \(P=Q(x^{u_0}y^{v_0})\) with integer Laurent exponents j for Q. Write \(J=\max|j|\). The matrix \(p^{-1/2} e_p(Q(XY))\) on G is diagonal in multiplicative Fourier coordinates up to reflection. Each singular value is bounded by the length of the interval spanned by the j's and 0, hence by \(2J\), by [Fu, Corollary 0.2, p. 5](https://arxiv.org/pdf/math/0607164v2#page=5). Indeed each face not containing 0 is a single nonzero endpoint of absolute exponent less than p, so the nondegeneracy test holds, including for the trivial multiplicative character.

Pulling back rows and columns by the two power maps costs at most
\(\sqrt{\gcd(u_0,m)\gcd(v_0,m)}\le\sqrt{|u_0v_0|}\); no surjectivity is assumed. Taking the signs of a pair with \(|j|=J\), the intercept condition and AM–GM give \(2J\sqrt{|u_0 v_0|}\le\sqrt{A_\sigma B_\tau}\le\sqrt{ab}\). This proves (1) in this case.

## 3. Two nonproportional pairs: top cohomology of the path

Let \(k\ge2,\ n=2k-1\); fix **any** \(x_0=x_k=x\in G\). Use variables \(y_1,x_1,y_2,x_2,\ldots,x_{k-1},y_k\). Then
\[
 ((MM^*)^k)_{xx}=p^{-k}\sum_{\mathbf z\in G^n}e_p(F(\mathbf z)),\qquad
 F=\sum_{i=1}^k\{P(x_{i-1},y_i)-P(x_i,y_i)\}. \tag{2}
\]
On \(U=\mathbf G_m\) over the algebraic closure,
\[
 H_c^j(U^n,\mathcal L_{\psi(F)})=0 \qquad(j>2k). \tag{3}
\]
Here is the qualitative argument, included to specify what is needed from R92b. Starting with the point skyscraper at x, alternate kernels \(K=\mathcal L_{\psi(P(X,Y))}\) and \(K^\sharp=\mathcal L_{\psi(-P(Y,X))}\), each by \(A\mapsto R\pi_{2!}(\pi_1^* A\otimes K)[1]\) (analogously for the other). Work with ordinary cohomology sheaves. Both transforms preserve the conditions: positive degrees vanish, degree zero has finite support. In fact the compact-support stalk spectral sequence has terms \(H_c^i(U,\mathcal H^j(A)\otimes K_y)\) before shift. Only \(i=0\) occurs if \(j=0\); otherwise \(j\le-1,\ i\le2\). Total degree 1 is possible only at \((i,j)=(2,-1)\). This top term, computed after deleting finitely many points for lissity, is geometric coinvariants up to twist, by [Weil I, 2.10(ii)](https://www.numdam.org/item/PMIHES_1974__43__273_0.pdf#page=11). Nonzero coinvariants force \(K_y\) to occur among the finitely many constituents of the dual generic representation of \(\mathcal H^{-1}(A)\). No semisimplicity is needed.

Two such rank-one Artin–Schreier fibres are geometrically isomorphic only if the difference of the phases is \(Q^p-Q\) on the geometric function field. Any pole of a nonconstant such difference has order divisible by p; our nonconstant Laurent differences always have a pole of order less than p. Thus all nonconstant coefficients must agree. A mixed term makes at least one such coefficient nonconstant in the other variable, so each isomorphism class has a finite fibre in that parameter. This works in both directions. By compact base change and the projection formula, the stalk at x after \(2k\) transforms is \(R\Gamma_c(U^n,\mathcal L_{\psi(F)})[2k]\). This proves (3), without a complexity estimate or a bound on exceptional fibres.

By the compact trace formula and [Weil II, Thm 3.3.1 and Cor 3.3.4](https://archive.numdam.org/articles/10.1007/BF02684780/), each contributing eigenvalue has modulus at most \(p^{k}\). Thus the absolute value of (2) is at most the total compact Betti number.

## 4. Counting the path without spurious factors per step

Let \(\Delta=\Delta_\infty(F)\) be the convex hull of its Laurent support together with 0. For each \(1\le i<k\) the two internal edges \((x_i,y_i)\) and \((x_i,y_{i+1})\) each carry a translated-index copy of E (zero in all unused coordinates). Neither copy suffers any cancellation: the two occupied coordinates determine the edge, and neither exponent is zero. The two nonproportional vectors span the real coordinate plane of that edge. **Every** variable lies in such an internal edge for \(k\ge2\); hence \(\dim\Delta=n\), even if all endpoint coefficients at x vanish.

Let S be the convex hull of 0 and the signed unit vectors for each allowed sign in its own coordinate (x signs on each \(x_i\), y signs on each \(y_i\)). Let R use the corresponding signed vectors stretched to \(A_\sigma,B_\tau\). Then \(\Delta\subset R,\ S\subset R/2\): internal monomials satisfy the intercept inequality and singleton endpoint terms require just one coordinate. The minus sign in F changes coefficients, not the signs of exponents. S is full-dimensional and integral. In each allowed orthant R is a coordinate simplex, as follows from the convex gauge which sums the positive and negative parts of each coordinate divided by the corresponding lengths. Therefore
\[
 n!\operatorname{vol}R=a^{k-1}b^k .
\]

Apply [Wan–Zhang, Notation 1.3.5 and Theorem 1.3.6 (=5.4.9), p. 7](https://arxiv.org/pdf/2501.12623#page=7) with precisely this S. No nondegeneracy on faces is needed in this step. Their products are normalized mixed volumes, with \(R^n=n!\operatorname{vol}R\). By [monotonicity (1.1)](https://arxiv.org/pdf/2507.20082#page=1) in each slot,
\[
 \sum_j\dim H_c^j(U^n,\mathcal L_{\psi(F)})
 \le \Delta^n+\sum_{i=1}^n2^{i-1}\Delta^{n-i}S^i
 \le (1+n/2)R^n=(1+n/2)a^{k-1}b^k.
\]
Only \(\Delta,S\) need to be lattice polytopes; R is used in the monotonicity comparison. In particular no face smoothness, hidden dimension-dependent constant or \(2^n\) loss enters. Combining with §3 gives
\[
 \|M\|^{2k}\le\operatorname{tr}((MM^*)^k)\le m(1+n/2)a^{k-1}b^k .
\]
For fixed p take \(2k\)-th roots then \(k\to\infty\). This proves (1).

## 5. Substitution and price

In [iteration §4](../lead/iteration.md) retain \(A,B,C=A+B\ne0,\ c,\rho\in G\), and prescribe one transformed leg \(m^{-1/2}\chi(z)e_p(F_0(z))\), with \(H_0=\max(1,|A|,|B|,|C|)\max(1,\deg_\pm F_0)<p\). The three possibilities there yield the phases
\[
 cz^B y+F_0(z^C y),\quad cz^{-A}y+F_0(z^{-C}y),\quad c\rho x^B y^A+F_0(x/y).
\]
The first mixed term in each cannot cancel, since that would require \(A,B,C\) respectively to vanish. Thus \(|\mathcal T|\le4H_0\), including the common-coset case by the same norm cancellation and Cauchy as [triangle §4](../lead/triangle.md). For matching weights \(w_s=\sum_\nu (\lambda_\nu/m)\sum_z\psi_\nu(z)e_p(F_\nu(z))\chi^s(z)\), the operator with entries \(D(c)_{ji}w_{Ai+Bj}\) has norm at most
\[
 \frac{\sqrt p}{m}\sum_\nu 4|\lambda_\nu| H_{0,\nu}.
\]
Thus even at growing degrees it suffices that \(\sum_\nu |\lambda_\nu|H_{0,\nu}\le p^{1/2-\epsilon}\), in place of a fourth power of the degree. With the same measurable choice of p, amplitude cap and retained cuts as R92b §4, this pays \(o(X)\) on the two log-weighted actual rows, \(o(\mathfrak S_2 X/\log^2 X)\) in counts. It does not show that the unweighted dense residual admits such a representation. The finite script explicit_check.py checks the path formula and rank edge case, not (3) or the asymptotic claim.
