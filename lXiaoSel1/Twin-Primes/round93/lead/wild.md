# R93a · Dilation differencing on wild inertia

**Paper proposition.** This is a companion to [R92b](../../round92/lead/iteration.md) and [R92c](../../round92/lead/transverse.md). We give a several-slope argument, without a rank bound, commutativity assumption on inertia, or assumption that the sheaves descend through one common dilation. No novelty or global prime-correlation claim is made.

## 1. Statement

Let \(G=\mathbb F_p^\times,\ U=\mathbf G_m\) for p odd. Use the coefficient/complexity conventions of R92b. Take finitely many ordinary constructible sheaves \(L_\nu\) on U, mixed of weights \(\le0\), together with \(L_\nu^\dagger\) of the same kind realizing the complex conjugate traces. Take monomials \(f_\nu(x,y)=\rho_\nu x^{u_\nu}y^{v_\nu}\) with \(\rho_\nu\in G,\ u_\nu v_\nu\ne0\). Slopes may repeat and parameters need not be invertible in the exponent group. Let P be Laurent with absolute individual exponents \(\le H<p\). Suppose some nonzero coefficient \(c_{rs}\) satisfies
\[
                 rs\ne0,\qquad u_\nu s-v_\nu r\ne0
                       \quad\text{for every }\nu.                  \tag{1}
\]
For counting norms the following bound holds:
\[
 \left\|\left(p^{-1/2} e_p(P(x,y))\prod_{\nu}t_{L_\nu}(f_\nu(x,y))
                                             \right)_{x,y\in G}\right\|
   \ll (1+H)^4\prod_\nu C_{u_\nu,v_\nu}
           \sqrt{c(L_\nu)c(L_\nu^\dagger)}.                          \tag{2}
\]
Here and below an absolute prefactor is permitted, and the C's for a fixed finite list of exponents are independent of p, the sheaves and the number of occurrences. We can also add **one** complex \(F,F^\dagger\) in the R92b class \(\mathscr C\) on one more monomial f satisfying (1): in this case replace the factor \(p^{-1/2}\) on the left of (2) by \(t_F(f(x,y))\) and include its complexity factor on the right. The distinction avoids charging punctual values as if they had size \(O(p^{-1/2})\).

The proof uses quantitative sheaf theory and the Weil inputs listed in R92b. What changes is the **qualitative obstruction** in degree 2. An exact local character integral tests the occurrence of even one invariant. Repeated differencing on that integral erases the unknown local representations, leaving a pole with order prime to p. Arbitrarily long runs are used in an algebraic closure at *fixed* p; no uniform numerical dependence on the number of colours, wild ranks or possible exceptional sets is required.

## 2. A compact-group lemma

Let \(\mathcal P\) be a compact group, \(\sigma\) a continuous automorphism, and \(a_1,\ldots,a_J\) integers (zero or negative entries allowed). Write \(D_{a,h}\theta_k(g)=\theta_{k+h}(g)\overline{\theta_k(\sigma^{a h}g)}\) for a sequence of continuous unitary one-dimensional characters of \(\mathcal P\). For any interval I of N integers suppose that
\[
               D_{a_J,h_J}\cdots D_{a_1,h_1}\theta_k
                      \quad\text{is a nontrivial character}           \tag{3}
\]
whenever each \(h_i\ne0\) and all cube vertices \(k+\sum_{i\in E}h_i\) belong to I. If \(F_j\) are measurable functions of modulus at most one, then with probability Haar measure,
\[
 \left|\sum_{k\in I}\int_{\mathcal P}
       \theta_k(g)\prod_{j=1}^J F_j(\sigma^{a_j k}g)\,dg\right|
                        \ll_J N^{1-2^{-J}}.                        \tag{4}
\]
For \(J=0\) the sum is zero. To remove one function change \(g\mapsto\sigma^{-a_1 k}g\), and apply Cauchy in g after taking the k-sum, removing \(F_1(g)\). Expand the square with indices \(k+h,k\); inside each integral change \(g\mapsto\sigma^{a_1(k+h)}g\). The new character is \(D_{a_1,h}\theta_k\), and the new factors at \(\sigma^{a_j k}g\) are \(F_j(\sigma^{a_j h}\cdot)\overline{F_j(\sigma^{a_1 h}\cdot)}\). The zero increment costs at most N; each nonzero increment leaves the shorter interval \(I\cap(I-h)\) with the required remaining cube condition. Thus induction bounds the squared modulus by \(N+O_J(N^{2-2^{1-J}})\). This proves (4), including for nonabelian \(\mathcal P\).

## 3. No persistent coinvariants

We prove the following fact over \(\overline{\mathbb F}_p\). Fix any constructible sheaf B on U and any ordinary constructible sheaves \(E_\nu\) on U (no weight condition in this step). Then the y with
\[
 H_c^2\left(U,\ B\otimes\mathcal L_{P(\cdot,y)}
                      \otimes\bigotimes_\nu f_{\nu,y}^* E_\nu\right)\ne0
                                                                    \tag{5}
\]
form a finite set. By compact base change and constructibility, if the set is infinite it is cofinite. Excision and the curve coinvariant formula of R92b show that for each such y the generic x-tensor has a nonzero geometric trivial quotient. A sheaf of generic rank zero cannot occur here since \(u_\nu\ne0\); assume all ranks positive.

Use the local field \(\overline{\mathbb F}_p((1/x))\) at infinity if \(r>0\), or \(\overline{\mathbb F}_p((x))\) at zero if \(r<0\). The wild inertia \(\mathcal P\) is pro-p and the quotient of the local absolute Galois group by it is pro-prime-to-p (the residue field is algebraically closed): see [Stacks, Lemma 58.13.5](https://stacks.math.columbia.edu/tag/0BUA) and [Lemma 15.114.5](https://stacks.math.columbia.edu/tag/09EE). In particular it is preserved by valuation-preserving field automorphisms. The \(\overline{\mathbf Q}_2\) representations here restrict to **finite image** on \(\mathcal P\): work over a finite coefficient extension, preserve a lattice by compactness, and use the pro-2 kernel of reduction. Thus their traces, interpreted in \(\mathbb C\), are bounded by their ranks. For each y in (5), restriction to this group still has a trivial quotient. The integral of the character of the tensor is a **positive integer**, by averaging in its finite image. This works even for restrictions containing irreducibles of dimension \(\ge p\). Only the Artin–Schreier phase needs to be rank one.

Choose an integer \(V>0\) divisible by all \(|u_\nu|\) and put \(a_\nu=Vv_\nu/u_\nu\); include also \(a_0=0\) for B. Let J be the total number including B. For arbitrarily large N take \(I=[1,N]\) and \(\lambda\in\overline{\mathbb F}_p^\times\) of order exceeding
\(N\max_{0\le\nu<J}|Vs-a_\nu r|\) (number the moving factors from 1 to \(J-1\)). This is possible even with p fixed. Set \(y_k=(t\lambda^k)^V\), with t chosen below. Choose **one** extension of \(x\mapsto\lambda x\) to a separable closure of the local field. It gives an automorphism \(\sigma\) of \(\mathcal P\), choosing the conjugation convention so that pullback by \(x\mapsto\lambda x\) acts by \(F(g)\mapsto F(\sigma g)\) on trace functions. Conjugating a Galois element by two different choices changes it by inner conjugation in the full local Galois group, which preserves traces of the restricted representations. For all integer dilations take powers of the one choice.

For \(E_\nu\), fix the representation at \(y=t^V\). Its trace at \(y_k\) is \(F_\nu(\sigma^{a_\nu k}g)\) before dividing by rank: indeed
\[
       \rho_\nu x^{u_\nu}(t\lambda^k)^{V v_\nu}
            =\rho_\nu(\lambda^{a_\nu k}x)^{u_\nu} t^{Vv_\nu}.
\]
Let \(\theta_k\) be the Artin–Schreier character for \(P(x,y_k)\) on \(\mathcal P\). In its J-fold difference (3), the coefficient of \(x^r\) in the resulting phase is
\[
       \sum_b c_{rb} t^{Vb}\lambda^{Vbk}
           \prod_{\nu=0}^{J-1}
             \left(\lambda^{V b h_\nu}-\lambda^{r a_\nu h_\nu}\right).
                                                                    \tag{6}
\]
The term \(b=s\) is nonzero by (1) and the choice of order for every admissible list of nonzero increments. This is a nonzero Laurent polynomial in t. Exclude the finitely many roots over all \(k,h_\nu\) for this N and the finitely many t for which any \(y_k\) fails (5). Every resulting difference then has a pole at the chosen place of order between 1 and \(H<p\): the nonzero coefficient at r suffices, even if a higher pole of the same sign is present. Thus the Artin–Schreier character is nontrivial there, since a pole of \(R^p-R\) has order divisible by p, and is nontrivial on \(\mathcal P\) as its order is p. Condition (3) holds.

After dividing all traces by their ranks, the absolute sum on the left of (4) is **at least** \(N/(\operatorname{rank}B\prod_\nu\operatorname{rank}E_\nu)\). The ranks do not change with N, and (4) contradicts this for large N. This proves the finite-set assertion. The transposed conjugate case follows by interchanging x and y, since (1) holds in both directions.

## 4. Closing the iteration

For (2) use the shifted complex transform of [R92b §§1–2](../../round92/lead/iteration.md), with ordinary kernel \(\mathcal L_P\otimes\bigotimes f_\nu^*L_\nu\). The degree-one term before shifting is (5) with \(B=\mathcal H^{-1}(A)\) for the current input complex A. Section 3 therefore gives the necessary finite support at **every** step. No derivative of an earlier output or assumption on its ranks is used. For the additional complex F use the unshifted transform of [R92c §2](../../round92/lead/transverse.md), with the extra ordinary tensor factors present. The only new top term there is (5) with the list augmented by \(\mathcal H^{-1}(F)\); terms with \(\mathcal H^0\) still have the stated finite-support argument. In both cases all weights, shifts and twists are unchanged.

[Quantitative sheaf theory](https://javier.fresan.perso.math.cnrs.fr/conductors.pdf), Theorem 6.8, Proposition 6.19 and Corollary 7.7, as in R92b, bound each transfer by complexity of the input times \(O((1+H)^4)\prod C_{u_\nu,v_\nu} c(L_\nu)\), including the analogous term for F when present. The tensor-product constant is charged once per factor. Apply the same estimate to the adjoint and take high even roots at fixed p as in R92b. This proves (2) and its variant. In particular the many differencings in (4) do **not** enter the numerical p-exponent: their only task was to rule out a cofinite set.

## 5. A matching prescription with auxiliary slopes

Use \(A,B,C=A+B\ne0\) in the matching coordinates of [R92c §4](../../round92/lead/transverse.md). In the transformed matching sum with variables z,t and phase \(e_p(ct)\), allow additional factors
\[
                    \prod_j t_{L_j}(\rho_j z^{\alpha_j}t^{\beta_j}).
\]
If the prescribed physical leg is the matching index, of the shifted Gauss-product form (2) of R92c divided by \(\sqrt m\), pass to each common coset \(z=x/y,\ t=\rho x^B y^A\). The phase is \(c\rho x^B y^A\). For each new factor, the slope is
\((u_j,v_j)=(\alpha_j+B\beta_j,-\alpha_j+A\beta_j)\).
The determinant against \((B,A)\) is \(C\alpha_j\); thus require \(\alpha_j\ne0\). A vanishing \(u_j\) or \(v_j\) just gives a one-variable multiplier, bounded by the QST stalk estimate and absorbed into the corresponding vector. The complex factor F of R92c is on the transverse slope \(\pm(1,-1)\). The common-coset multiplicities and Cauchy in the sum of cosets are unaltered. Consequently the resulting trilinear observable on two free legs has the R92c bound times the product of the ordinary factors in (2). This tests slopes **in the transformed variables**, not arbitrary extra masks on the original character indices. If \(\alpha=0,\beta=1\), the rank-one twist \(e_p(-ct)\) cancels the phase and can remove all saving. For instance prescribe \(f_s=g_1(s)/\sqrt m\), so \(C_*(z)=e_p(z)/\sqrt p\); take \(A_*=B_*=1/\sqrt m\). Include the two extra factors \(e_p(-ct), e_p(-z)\); only the former violates the condition. The sum has magnitude \(m^{3/2}/p\), even within the Gauss-product prescription.

The bound with or without extra slopes leaves the required genuine fixed-gap sign and the unweighted paired integral unresolved.
