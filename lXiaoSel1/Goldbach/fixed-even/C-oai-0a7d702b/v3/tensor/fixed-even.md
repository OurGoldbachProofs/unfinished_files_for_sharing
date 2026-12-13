# Arithmetic tensor geometry at a fixed even integer

12 December 2026. C4 and C1. Paper derivation for batch 04, pending independent review. The binary Goldbach problem remains open in this analysis. No Lean execution, build, formal proof credit or external action.

## Result and decision

A central miss forces an order-one squared norm of a diagonal tensor on common least-prime labels. Its coordinates are computable from doubly composite inputs and a deterministic comparison term. For the normalization below the required exclusion threshold is **strictly below \(1/9\)**.

There is a particular reason to test three terminals. At the vertices of a unit equilateral triangle, a wire of size \(M\) costs \(\log_2 M\) and copying the same label to all three costs \(\frac32\log_2 M\). A sum of three pairwise terms can have full cut ranks and still be much cheaper than the diagonal. This is the setting in which geometric tensor price might improve on a matrix argument.

The test has two outcomes.

* The elementary inequality (5) below rules out a concrete family of discounted approximations. Each summand can process any two labels exactly and see a partition of the third. With sublinear total class count, even allowing arbitrary entrywise multiples of a sufficiently large fixed power of two, the best squared error is \(J(Y)+o_a(1)\) on the C4 scale. This argument is independent of the tensor preprint.
* In the [weighted stability appendix](weighted-stability.md) the finite and correlation theorems of the preprint imply an exact best-error formula without a divisible residual, an explicit bound at any dyadic precision and an asymptotically sharp formula when congruence precision dominates. At the indicated rates these convert a spectral saving into a necessary estimate on the actual arithmetic rows. No such saving has been obtained.

The limit here concerns specific encodings. General tensor networks, arithmetic cancellation within a row and a different target decoded without first copying the label remain separate questions.

## 1. Arithmetic input and the sign of the test

Use the notation and the estimates (1), (3), (4), (6), (9), (10) of [the fixed common-prime calculation](../slopes/joint.md). We rely on those local paper inputs for the number theory in this section. We give the reduction explicitly so that changes to those inputs can be checked separately.

Let \(L=\log N\) with natural logarithm, \(H=N/2,\ T=H/L\), \(I=[N/4,3N/4]\), and \(a>0\) sufficiently small and fixed. All limits in \(N\) are through even integers. As there, \(o_*(1)\) means the absolute limsup tends to zero as \(a\downarrow0\). The label \(q\) is a prime in \((N^a,N^{1/2-a}]\) not dividing \(N\). Put \(K_q=H/q\). The unit slopes satisfy \((k,N)=1,\ x=N-qk\in I\). The weight \(w_{qk}\) vanishes unless \(qk\) is squarefree and has least prime factor \(q\). Thus on its support \(qk\) is composite and each complete complement is assigned to one label.

Write \(S,D(k),U(x)\) for the singular factor, local comparison weight and nonnegative Selberg square in the linked note. In particular \(U=1\) on primes in \(I\). Use
\[
 X(x)=1_{\mathbb P}(x)\log x/S,\qquad
 Y(x)=1_{x\ {\rm composite}}U(x)\log x/S,\qquad D_0=X+Y.
\]
Set \(V_q=\sum_kD(k),\ A_q=\sum_k w_{qk}D(k),\ B_q=A_q+K_q/L^2,\ B=\sum_q B_q\), and \(\mu_q=B_q/B,\ h_q=A_q/B_q\). Define
\[
 u_q(F)=B_q^{-1}\sum_k w_{qk} F(N-qk),\quad
 v_q(F)=h_q V_q^{-1}\sum_k F(N-qk),\quad z_q(F)=u_q(F)-v_q(F).
\]
For \(C_N=L/(S H_N(R))=1/(1/4-a)+o_a(1)\), form the signed scalar
\[
 t_q=(C_N-1)h_q-u_q(Y)
   =B_q^{-1}\sum_k w_{qk}\big((C_N-1)D(k)-Y(N-qk)\big).       \tag{1}
\]
In the second term \(N-qk\) and \(qk\) are both composite wherever the summand is nonzero. In the comparison term \(N-qk\) can be prime. No prime-pair value is needed to evaluate (1).

Use the \(L^2(\mu)\) norm. The row estimates give
\[
 u(D_0)=C_Nh+o_{L^2}(1),\qquad
 v(D_0)=C_Nh+o_{L^2}(1),\qquad v(X)=h+o_{L^2}(1).
\]
Consequently \(t=-z(Y)+o_{L^2}(1)=z(X)+o_{L^2}(1)\). In particular the sign in (1) is chosen so that a miss gives a **positive** mean. Since \(0\le u(Y)\le u(D_0)\) and \(0\le h\le1\), we have \(t\le C_N-1<4\) eventually for small fixed \(a\), and \(\|(-1-t)_+\|_2=o_a(1)\). Clip \(t\) to \([-4,4]\), writing \(\bar t\) for the result. Clipping costs \(o_a(1)\) in this norm. With \(G_N\) the ordered central count divided by \(SH/L^2\), the first moment and the already costed diagonal removal give
\[
 \mathbb E_\mu\bar t=(1-G_N)/3+o_*(1),\qquad
 \mathbb E_\mu \bar t^2=J(Y)+o_a(1).                               \tag{2}
\]
Here \(J(Y)\) uses the original centered slopes \(w_{qk}-A_q/V_q\) and omits \(k=j\). Equation (2) uses the C4 proof of the negligible diagonal before any tensor construction. The three equal labels below are copies of \(q\), distinct from that deleted slope diagonal.

On \(G_N=0\), the mass of \(t_q\ge 1/6\) is at least \(1/20\) for small fixed \(a\) and large \(N\). Indeed \(\mathbb E_\mu t\le 1/6+(C_N-1-1/6)\mu\{t_q\ge1/6\}\), and the limiting lower bound is \(1/17\). Also \(J(Y)\ge1/9-o_*(1)\) by Cauchy.

### From weighted rows to ordinary Euclidean norm

Use powers of two \(Q\) to partition the allowed labels into \(\mathcal I_Q=\{q:Q<q\le2Q\}\) intersected with the allowed range. Omit empty blocks and write \(M_Q=|\mathcal I_Q|\). Define
\[
 d_q=\sqrt{Q\mu_q}\,\bar t_q,\qquad
 T_Q=\mathcal D(d)=\sum_{q\in\mathcal I_Q} d_q\, e_q\otimes e_q\otimes e_q .
\]
By \(A_q\ll_a K_q/L,\ B/T=3+o_*(1)\), there is a fixed \(K=K(a)\ge1\) with \(|d_q|\le K\). The elementary prime harmonic bound gives \(\sum_Q M_Q/Q\le 2\sum_{N^a<q\le N^{1/2-a}}1/q=O_a(1)\), also by summing the Chebyshev upper bound on these blocks. Thus
\[
 \sum_Q Q^{-1}\|T_Q\|_F^2 = J(Y)+o_a(1).                            \tag{3}
\]
This normalization avoids replacing the weighted distribution by a counting measure. For example, since \(\mu_q\ll_a 1/Q\), the heavy labels on a miss occupy a fixed positive fraction of the primes in at least one block. The incomplete first and last blocks together have \(\mu\)-mass \(O_a(1/L)\) by Chebyshev. A full such block has \(M_Q\asymp_a Q/L\) by the prime number theorem.

## 2. What the cheap three-terminal construction can compute

For labels \(i,j,k\) in one block allow **arbitrary** complex tables and three independent partitions. Write their class maps as \(a_1,a_2,a_3\), with \(C_r\) nonempty classes each and \(C=\sum_r C_r\). Test
\[
 Z_{ijk}=F(a_1(i),j,k)+H(i,a_2(j),k)+K'(i,j,a_3(k)).                \tag{4}
\]
For example the first table can compute any two complete arithmetic rows at \(j,k\), including all slope correlations, and weight this by a congruence class or size interval of \(i\). Each partition may depend on \(N\) and the arithmetic data. A sum using more partitions on one leg is covered when their common refinement on that leg still fits the class budget.

The preprint's planar sum and wire rules give
\[
 \mathcal P(Z)\le \log_2 M_Q+\tfrac32\log_2 C .
\]
Indeed each class gives its indicator on one terminal times a matrix of rank at most \(M_Q\) on the other two. This is a restriction of a single wire. Taking a direct sum and locally adding the outputs costs at most the displayed overhead. The bound gives a growing discount against a full shared label when \(C=o(M_Q^{1/3})\). Even the choice that simply sums the three pairwise equality tests has odd diagonal and large cut ranks. Modulo two the unwanted cells with exactly two equal labels remain. The next lemma allows arbitrary choices of all three tables to cancel such cells.

### An elementary obstruction with arbitrary divisible noise

Let \(\mathcal I\) have size \(M\). For any diagonal coefficients \(d_i\), any integer \(\kappa\ge1\) and any \(G\) taking values in \(2^\kappa\mathbb Z\), put \(E=\mathcal D(d)-Z-G\) and \(\eta_i=\operatorname{dist}(d_i,2^\kappa\mathbb Z)\). Then
\[
 \boxed{\displaystyle
 \|E\|_F^2\ge\sum_i\eta_i^2-47 C\|\eta\|_\infty^2.}                  \tag{5}
\]
There is no denominator or height restriction on \(Z\). The proof works for any additive subgroup in place of \(2^\kappa\mathbb Z\) with the corresponding distance.

**Proof.** Let \(s_{r,i}\) be the size of the class of \(i\) in partition \(r\). Remove from consideration each initial label \(i\) with some \(s_{r,i}<7\). There are at most \(6C\) such labels. Write \(A\) for the remaining initial labels. Class sizes still refer to the full original set. For \(i\in A\) put
\[
 u_{r,i}=1/(s_{r,i}-1),\qquad b_i=\sum_{r=1}^3 u_{r,i}\le1/2 .
\]
Choose \(x_r\) independently uniformly in the class of \(i\) in partition \(r\), excluding \(i\). Denote each unconditioned probability by \(p_{r,i}(x)\). The chance some two choices coincide is at most \(b_i\), by bounding the three cyclic equality probabilities by \(u_{1,i},u_{2,i},u_{3,i}\), respectively. Condition on the choices being distinct. This costs at most a factor two in every marginal.

Apply the alternating sum over the cube \(\{i,x_1\}\times\{i,x_2\}\times\{i,x_3\}\), with positive sign at \((i,i,i)\). Each term of \(Z\) cancels in its partition coordinate. The sum for \(G\) belongs to \(2^\kappa\mathbb Z\). The sum for \(\mathcal D(d)\) is exactly \(d_i\) because all four labels are distinct. Thus \(\eta_i\) is at most the sum of \(|E|\) over the eight corners.

For nonempty \(B'\subseteq\{1,2,3\}\) let \(p_{B',i}\) be the conditional distribution of the corner that replaces the coordinates in \(B'\). Average the last inequality, multiply by \(\eta_i\) and sum over \(i\in A\). The diagonal coefficient vector has squared norm \(S_0=\sum_{i\in A}\eta_i^2\). For the seven other corners write \(c_{B'}=\sum_{i\in A}\eta_i p_{B',i}\), all supported off the diagonal.

If \(|B'|<3\) a retained coordinate determines \(i\), so for that subset the supports are disjoint across \(i\). The maximal conditional probability gives
\[
 \|c_{B'}\|_2^2\le 2\sum_{i\in A}\eta_i^2\prod_{r\in B'} u_{r,i}.
\]
For the last corner, use \(p_{\{1,2,3\},i}(x,y,z)\le2 p_{1,i}(x)p_{2,i}(y)p_{3,i}(z)\). Since \(\sum_{i\in A}p_{1,i}(x)\le1\) for each \(x\), Cauchy with these weights and then summation over \(x,y,z\) give
\[
 \|c_{\{1,2,3\}}\|_2^2\le4\sum_{i\in A}\eta_i^2 u_{2,i}u_{3,i}.
\]
The squared norm of the sum of seven vectors is at most seven times the sum of their squared norms. Using \(2b_i+2b_i^2+4b_i^2\le5b_i\), their total coefficient vector therefore has squared norm at most \(35\sum_{i\in A}\eta_i^2 b_i\). Cauchy over all cube entries now yields
\[
 S_0^2\le\|E\|_F^2\big(S_0+35\sum_{i\in A}\eta_i^2 b_i\big).
\]
If \(S_0=0\) the claim is immediate. Otherwise use \(s^2/(s+x)\ge s-x\) and \(\sum_{i\in A} b_i\le(7/6) C\), by summing \(s/(s-1)\) on classes of size \(s\ge7\). Including the removed labels costs at most \((6+35\cdot 7/6)C\|\eta\|_\infty^2\). This proves (5).

### At the actual C4 threshold

Choose \(2^\kappa\ge2K\). Then \(\eta_q=|d_q|\) throughout. For every collection of (4), with \(E_Q=T_Q-Z_Q-G_Q\), (3) and (5) imply
\[
 J(Y)\le\sum_Q Q^{-1}\|E_Q\|_F^2
           +47K^2\sum_Q C_Q/Q+o_a(1).                              \tag{6}
\]
For instance take \(C_Q\le 3+\delta_N M_Q\) with \(\delta_N\to0\) uniformly. Then \(\sum_Q C_Q/Q=O(N^{-a})+O_a(\delta_N)\). More generally it suffices that this sum tend to zero. Taking \(Z_Q=G_Q=0\) attains (3), so under such class budgets the infimum of the first sum on the right of (6) equals \(J(Y)+o_a(1)\). The zero choice uses one class per leg. A central miss forces that infimum to be at least \(1/9-o_*(1)\).

This is a lower bound on approximation error. A contradiction to a miss would require an **upper** bound below the threshold for the genuine composite data. Even if one of the three tables contains an exact two-row formula, the missing three-way label cannot be inserted at negligible cost by (4).

## 3. What the full geometry would have to buy

The calculations in the [appendix](weighted-stability.md) use the [pinned arithmetic preprint](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L288). Use \(R_Q=2^{2\mathcal P(Z_Q)/3}\), with zero for a zero tensor. This is a spectral budget, not matrix rank. For general tensors without a divisible error, and also at the high congruence precision of the appendix with dyadic \(Z_Q\),
\[
 J(Y)\le\sum_Q Q^{-1}\big(\|E_Q\|_F^2+K^2 R_Q\big)+o_a(1).           \tag{7}
\]
The same pattern holds at any dyadic precision by the appendix's finite residue inequality, with \(\|E_Q\|_F^2\) replaced by \(\max(1,4^bK^2)\|E_Q\|_F^2\) for grid \(2^{-b}\) and \(2^\kappa\ge2K\). For (7) the \(o(M_Q)\) errors there are uniform and \(\sum_Q M_Q/Q=O_a(1)\). The full weighted tail formula is sharper than the term \(K^2R_Q\).

In particular under the preprint hypotheses a fixed positive discount in the exponent of a full triple, \(\mathcal P(Z_Q)\le(3/2-\delta)\log_2 M_Q\) for fixed \(\delta>0\), makes the budget sum negligible. To see this even for partial blocks, use \(R_Q/Q\le Q^{-2\delta/3}\) for \(0<\delta\le3/2\), and sum over dyadic \(Q\gg N^a\). The pure norm theorem shows why an attempted proof by constructing that approximation already needs the arithmetic energy on the discarded labels to be small. A direct computation of \(T_Q\) first shares \(q\) at all three vertices and then scales one leg locally. It pays exactly the full triple cost for all nonzero labels, however small their entries. Signs and magnitudes of nonzero diagonal entries cannot lower this exact cost since the local scaling is reversible on the support.

## 4. A second input using the full C1 count

Take all primes \(p\le N-2\), let \(M\) be their number and set \(d_p=1_{\{N-p\ {\rm composite}\}}\). This uses exact primes, including \(2\), and no window. The support size of \(\mathcal D(d)\) is \(M-r_2(N)\) with ordered pairs. The [finite residue bound](weighted-stability.md) for **integral** \(Z\) and \(\kappa\ge1\) gives
\[
 r_2(N)\ \ge\ M-\lfloor 2^{2\mathcal P(Z)/3}\rfloor
                     -\|\mathcal D(d)-Z-G\|_F^2.                   \tag{8}
\]
It is sharp for the diagonal subproblem. Keeping any \(R\) active labels exactly costs \(\frac32\log_2 R\) and leaves \(M-r_2(N)-R\) squared error. For a two-terminal matrix the same dimension bound follows by rank modulo two after deleting corrupted rows and columns.

The [C1 version 2 consequence](../short-spectrum-v2.md) has size \(r_*=N^2/(\varphi(N)L^{2+\alpha}\ell\log\ell)\), \(\ell=\log L\), \(\alpha=3.01(\pi-3)/2\). To recover a constant times this count by (8) the dimension saved from \(M\) must exceed the squared error by \(\gg r_*\). A saving comparable to \(r_*\) only tolerates \(O(r_*)\) squared error, a relative norm of order \(\sqrt{(N/\varphi(N))/(L^{1+\alpha}\ell\log\ell)}\) on a miss by \(M\sim N/L\). A general dyadic grid incurs the finite factor \(4^b\). This compares the scales of the counts. The count would not itself prove the signed zero estimate (S), whose negative terms require separate control.

Here is an actual low-cost attempt. On a composite complement put \(p\) in the class of its least prime factor \(l\le\sqrt N\). Let \(v_l\) be the indicator vector of the class, of size \(m_l\). The integer tensor \(Z=\sum_l v_l^{\otimes3}\) has the correct diagonal and spectral budget at most \(D=\pi(\sqrt N)\). Every off-diagonal one survives modulo \(2^\kappa\), so for every allowed \(G\),
\[
 \|\mathcal D(d)-Z-G\|_F^2\ge\sum_l(m_l^3-m_l)
       \ge (M-r_2(N))^3/D^2-(M-r_2(N)).
\]
On a miss this is \(\gg N^2/L\), exceeding even \(M\) by order \(N\). Splitting each class into exact triples instead leaves disjoint blocks of total size \(\sum m_l=M-r_2(N)\). Local reindexing makes their sum exactly a diagonal of that size. There is then no unearned saving.

The direct additive kernel \(1_{i+j=N}\) after relabeling one leg is an identity matrix. Its restriction to primes has rank exactly the number sought. In the spectral expression, a matrix of rank one can have diagonal contraction of either sign, or vanish after reflection. The [absolute cosine inequality](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2392) yields an upper bound for absolute overlap of a low-price tensor. It cannot infer a positive prime overlap from a large price. In particular none of the displayed lower price bounds controls the sign of \(Q_N\) or of the [off-band derivative integral](../dilation-filter.md).

## 5. Scope for an independent test

A further tensor proposal should specify where a cheap tensor comes from **before** the common label is copied, identify the bound on its off-diagonal entries after all modular corrections, and show that these two costs together beat (6), (7) or (8) at one fixed even \(N\). A distinct arithmetic test would work on the uncontracted variables \(q,k,j\) of C4 and bound the centered interaction before forming a diagonal, with a sign-sensitive estimate. No such estimate follows from these results. The classical [Friedlander–Iwaniec bilinear hypothesis (B)](https://arxiv.org/pdf/math/9811186#page=3) also requires signed cancellation of its own and does not supply the specific centered row estimate here. This pass does not make any claim of literature exhaustion or of a proof for all even integers.
