# R92a · A triangle-scale estimate for two-monomial Fourier matrices

**Paper claim.** For a prime \(p\) put \(G=\mathbb F_p^\times\), \(m=p-1\). Write \(e_p(x)=\exp(2\pi i x/p)\), with the argument in \(\mathbb F_p\). All vector norms count points. Let \(a,b\ne0\), and let \(u,v,r,s\) be **nonzero signed integers**, of maximum absolute value \(H_0\), with
\[
                    k=rv-us\ne0,\qquad p>4H_0^2 .
\]
The matrix on \(G\times G\)
\[
 M(x,y)=p^{-1/2}e_p(a x^u y^v+b x^r y^s)
\]
satisfies, with an absolute implied constant,
\[
 \boxed{\quad \operatorname{tr}((MM^*)^3)\ll H_0^9 p,\qquad
                   \|M\|_{\rm op}\ll H_0^{3/2} p^{1/6}.\quad}       \tag{1}
\]
The sixth trace has the correct p-order for bounded exponents: the sum of squared singular values is \(m^2/p\), so the trace is at least \(m^4/p^3\). This does **not** say that \(p^{1/6}\) is the best bound on a single singular value. When \(v=s\), each row depends only on \(a x^u+b x^r\) and each column on \(y^v\). The two fibres have sizes at most \(2H_0,H_0\) respectively by clearing Laurent denominators and using \(u\ne r\). Thus full additive Fourier orthogonality already gives operator norm \(\le\sqrt2 H_0\); the sixth trace is \(O(H_0^4p)\) by the squared singular value sum. Likewise if \(u=r\). When \(u=r,\ v=s,\ a=-b\), outside the hypotheses, the operator norm is \(m/\sqrt p\).

The proof uses a two-ratio map and **an average over the common dilation**; no individual three-Airy correlation estimate is assumed. Apart from elementary character orthogonality and polynomial root bounds, the only geometric counting fact we need is the familiar plane bound on isolated simple intersections; a resultant proof is recalled below. No claim of priority, formal verification or of a bound for the full twin-prime remainder.

## 1. The triangle map

We now suppose \(v\ne s,\ u\ne r\). As a rational function put
\[
 R(x,y)=\frac{(x^r-y^r)^v}{(x^u-y^u)^s},\qquad
 L(t)=\frac{vr t^r}{t^r-1}-\frac{su t^u}{t^u-1}.
\]
It is homogeneous of degree k and its two logarithmic derivatives are \(L(x/y),k-L(x/y)\). Set \(x_1=1,x_2=X,x_3=Y,x_4=1\), \(R_j=R(x_j,x_{j+1})\). Remove pairs \((X,Y)\in G^2\) with any zero in the six base differences. Outside at most \(O(H_0^2 p)\) further pairs,
\[
             (X,Y)\longmapsto (R_2/R_1,R_3/R_1)                  \tag{2}
\]
has fibres of size \(O(H_0^4)\).

Indeed in three free variables the logarithmic derivative matrix of the three \(R_j\) has determinant
\[
             \prod_j L(t_j)+\prod_j(k-L(t_j)),\qquad
             t_j=x_j/x_{j+1}.
\]
It is not identically zero. If zero, \(\psi(t)=-L(t)/(k-L(t))\) has product 1 on \(t_1t_2t_3=1\). Since \(L(1/t)=k-L(t)\), this is the rational identity \(\psi(x)\psi(y)=\psi(xy)\) over the algebraic closure. Both functions \(L,k-L\) have a pole at 1, of opposite nonzero residues \(v-s,s-v\). A nonzero rational multiplicative function has no zeros or poles away from zero and infinity (multiply by an arbitrary regular nonvanishing value), and hence is \(t^n\) for an integer n. The case \(n=0\) would give \(k=0\bmod p\), impossible. Thus
\[
                     L(t)=\frac{k t^n}{t^n-1}.
\]
Its poles must be simple since 1 is simple, so \(p\nmid n\). At every finite nonzero pole \(\zeta\), the residue divided by \(\zeta\) must be \(k/n=v-s\). But at a root of \(t^r=1\) not of \(t^u=1\), it is v; at a root of the second equation alone it is \(-s\). Both are impossible. The root sets therefore agree and \(|r|=|u|\), so \(r=-u\). The common root set forces \(|n|=|r|\). Yet \(k=r(v+s)\) then gives \(k/n=\pm(v+s)\ne v-s\bmod p\). This proves nonvanishing including negative exponents.

For the three-variable matrix, subtracting the first row from the other two and taking the radial direction as one column leaves k in that column and zeros below. Thus the two-dimensional logarithmic Jacobian in (2) is not identically zero. The differences and their powers, after clearing, have degrees \(O(H_0^2)\), as do both ratios; the Jacobian numerator also has degree \(O(H_0^2)\). A nonzero polynomial of degree d has at most \(dp\) zeros on the plane over the field (sum the one-variable bounds, separating vanishing leading coefficients). Remove the Jacobian zeros. Each remaining fibre is cut out by two polynomials of degree \(O(H_0^2)\) with independent gradients at those points. To recall the counting argument, remove their common polynomial factors, which contain no such points. Coprime polynomials over the algebraic closure have finitely many common points: the nonzero univariate resultant restricts their first coordinates, and a whole vertical line is excluded by coprimality. After a generic linear projection separating the finitely many points, the resultant has degree \(O(d^2)\) by its Sylvester determinant of size at most \(2d\) with entries of degree at most d. This proves the asserted fibre bound.

## 2. Correlations of scaled sums

For any nonzero \(A\in\mathbb F_p\) put
\[
 F_A(w)=p^{-1/2}\sum_{y\in G}e_p(A y^v+w y^s).
\]
For any nonzero integer h and \(c\ne0\), \(|\sum_{y\in G}e_p(cy^h)|\le\gcd(h,m)\sqrt p\) by expanding the image subgroup in characters and using the elementary Gauss bound (the squared modulus of any nonprincipal sum is p by taking the ratio of the two variables). Thus \(|F_A(0)|\le H_0\). By additive orthogonality, for any \(t\in G\),
\[
 \sum_{w\in G} F_A(w)\overline{F_A(tw)}
       =\sum_{x^s=t}\ \sum_{y\in G}e_p(A(x^v-1)y^v)-|F_A(0)|^2 .
\]
Setting \(E=\{x^s:x^v=1\}\), the absolute value is \(O(H_0^2\sqrt p+H_0p\,1_E(t))\); \(|E|\le H_0\). Also \(\sum_{w\in G}|F_A(w)|^2\le H_0p\), directly from the at most \(H_0\) roots at \(t=1\).

For any three fixed nonzero \(A_i\) and \(|\lambda(w)|\le1\), define
\[
 Z(d,e)=\sum_{w\in G}\lambda(w) F_{A_1}(w) F_{A_2}(dw) F_{A_3}(ew).
\]
Expansion in the same two scales \((w,tw)\), and then summation in d,e, gives
\[
 \sum_{d,e\in G}|Z(d,e)|^2
   \ll H_0 p\sum_{t\in G}(H_0^4 p+H_0^2 p^2\,1_E(t))
   \ll H_0^5p^3.                                                    \tag{3}
\]
Here the first factor uses Cauchy for \(\sum_w|F_{A_1}(w)F_{A_1}(tw)|\). The weight \(\lambda\) must be the same for all d,e in (3); it may in particular be the indicator of a coset.

## 3. Sixth trace

Expand the trace using three successive rows. Take \(z\) in a fixed set of representatives for \(G/G^v\); write the three row arguments as
\[
                z t^v,\quad z t^v X,\quad z t^v Y .
\]
Every ordered row triple is counted \(\gcd(v,m)\) times when summing z,t,X,Y. Divide by this number, so it suffices to prove the same bound uniformly for each z. In each inner product replace its column variable by \(t^{-u}y\). With the same \(x_i\) as in §1, the three factors are now
\[
 p^{-1/2} F_{\alpha_i}(\beta_i t^k),\qquad
 \alpha_i=a z^u(x_i^u-x_{i+1}^u),\quad
 \beta_i=b z^r(x_i^r-x_{i+1}^r).
\]
We extend the definition of F to \(\alpha_i=0\). The factor \(p^{-3/2}\) is restored at the end.

If all three pairs \((\alpha_i,\beta_i)\) vanish, there are \(O(H_0^2)\) choices of X,Y, each costing at most \(p^{5/2}\) after summing t. If any two pairs vanish all three do. For any pair not identically zero the corresponding F has squared sum over t at most \(O(H_0^3p)\): use §2 with multiplicity at most \(|k|\le 2H_0^2\), or the pure monomial bound if just one coefficient vanishes. For every triple not all zero there are at least two such terms. Hence Cauchy and the trivial pointwise \(\sqrt p\) bound give cost \(O(H_0^3 p^{3/2})\) per pair X,Y. This handles all \(O(H_0^2p)\) pairs excluded in §1, except the already treated all-zero case.

For the other pairs choose \(\theta_i\in G\) with \(\alpha_i\theta_i^v=A_i\) a fixed representative of its coset. Put \(b_i=\beta_i\theta_i^s\); the factors without their outside normalization are \(F_{A_i}(b_i t^k)\). Group by the three values \(A_i\) and the coset \(b_1G^k\), at most \(2H_0^5\) groups. In each group the t-sum equals
\[
    \gcd(k,m)\, Z(b_2/b_1,b_3/b_1),\qquad \lambda=1_{b_1G^k}.
\]
A specified pair of arguments fixes the ratios in (2), since \(b_i^v=\beta_i^v A_i^s/\alpha_i^s\) and the monomial factors in a,b,z cancel in the ratios. Thus each group has multiplicity \(O(H_0^4)\) over each (d,e), regardless of the choices of roots. Cauchy across all at most \(p^2\) pairs X,Y and (3) bound their aggregate by
\[
  O\!\left(p\,H_0^2\big(H_0^4\cdot H_0^5\cdot H_0^5p^3\big)^{1/2}\right)
       = O(H_0^9p^{5/2}).
\]
Restoring \(p^{-3/2}\) gives (1). In particular the proof does not need special monodromy, an assumption of random phases, or division by a nonunit in the exponent group.

## 4. Actual matching interface

Use the [R91b](../../round91/lead/chirp.md) transforms of the three unit-ball vectors \(a_i,b_j,f_s\) on \(\Gamma=\mathbb Z/m\), as functions \(A_*,B_*,C_*\) on G. We take a generator \(\chi\) of multiplicative characters; the transform signs on the vectors are \(+,-,-\) respectively. For nonzero integers \(A,B,C=A+B\), the exact trilinear expression is
\[
 \mathcal T=\sum_{i,j}g_c(i-j)a_i b_j f_{Ai+Bj}
    =\sqrt{m/p}\sum_{z,t\in G}e_p(ct) A_*(z^At) B_*(z^{-B}t) C_*(z)
\]
with \(c\ne0,\ g_c(i)=p^{-1/2}\sum_{x\in G}e_p(cx)\chi^i(x)\).
If **any one** transformed leg is
\[
                 x\longmapsto m^{-1/2}\psi(x)e_p(b x^d),
         \qquad d\ne0,\quad b\ne0 ,
\]
with \(\psi\) any multiplicative character, then
\[
                 |\mathcal T|\ll H_0^{3/2}p^{1/6},                 \tag{4}
\]
where we may now take \(H_0=\max(1,|A|,|B|,|C|)\max(1,|d|)\) and \(4H_0^2<p\). Indeed after absorbing \(\psi\) into separate unit modulations the integer quadruples in (1) are:
* If \(A_*\) is prescribed, put \(y=z^{-B}t\). Use \((B,1,Cd,d)\).
* If \(B_*\) is prescribed, put \(y=z^At\). Use \((-A,1,-Cd,d)\).
* If \(C_*\) is prescribed, \(z^At\) and \(z^{-B}t\) lie in a common coset of \(G^C\). For each coset with representative \(\rho\) write them as \(\rho x^C,\rho y^C\), using \(z=x/y,\ t=\rho x^B y^A\). Use \((B,A,d,-d)\). Every original pair has \(\gcd(C,m)\) preimages, exactly compensated by the product of the two square-root multiplicities in the lifted vector norms. Sum over cosets by Cauchy.
The three determinants up to sign are \(Ad,Bd,Cd\). In the first two cases \(d=1\) is already an elementary Fourier folding, **not** an improvement from (1). The choice \(d=-1\) is a concrete nonlinear test. For instance \(A=B=1,\ C_*(z)=m^{-1/2}e_p(bz^3)\) gives \((1,1,3,-3)\).

An allowance of order \(p^{1/6}\) leads to two distinct uses:
1. If an actual unit input leg is projected onto a combination of these modes with summed absolute coefficients J, the largest r matching magnitudes on that component, tested against any unit vector on the opposite side, total at most
\[
          O\!\left(J H_0^{3/2}\sqrt r\,p^{-1/3}\right)
\]
for the original matrix \(D(c)=\sqrt p\,g_c/m\) of [R90](../../round90/lead/bare.md). This follows by taking \(f_s\) to be the chosen matching phases divided by \(\sqrt r\). In particular for bounded exponents and \(J\le p^{\epsilon/4}\) one may take \(r\le p^{2/3-\epsilon}\). There is no assertion of a small atomic norm for every prime vector.
2. Prescribe the **matching leg** instead. A weight \(w\) which is a combination of the inverse unitary transforms of the displayed modes, with absolute coefficient sum \(J\le p^{1/3-\epsilon}\), gives operator norm \(O(H_0^{3/2}p^{-\epsilon})\) on both completely free input legs. For example \(w_s=p^{1/3-\epsilon}m^{-1}\sum_z e_p(bz^{-1})\chi^s(z)\) is genuinely dense, by Gauss. Here \(A=2,B=3\) gives \((3,2,-1,1)\) with no one-variable folding. This controls the signed full support with these amplitudes, **not** the unscaled all-one matching mask, whose operator norm is 1.

For one eligible \(p\parallel q\) per [R90 §2](../../round90/lead/bare.md) complete row, \(p>\exp((\log\log X)^2)\), bounded exponents, and any fixed small \(\epsilon>0\), the second use goes through with the actual \(L1_{\mathbb P},L f'\) vectors and either shift \(h=\pm2\). If restoring the inherited conductor/graph masks require \(|w|\le1\) as there. The example satisfies this directly. The unforced branch uses (4), the forced and sparse corrections the old bounds, without charging a sum of individual prime gains. The \(O(X\log X)\) energy then gives \(o(X)\), or \(o(\mathfrak S_2 X/\log^2 X)\) in counts. This is a family of signed tests: neither the full-square gain over \(p^{1/4}\) for arbitrary inputs nor the required scalar threshold \(\liminf R_{f'}\le.71512\) is proved.
