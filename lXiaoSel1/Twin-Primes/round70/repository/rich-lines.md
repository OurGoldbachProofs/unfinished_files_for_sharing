# R70 · Rich lines, low-degree path masks and the five equal-height slots

**Status.** Local paper reconstruction, in particular a change to the proof of [Hughes v1, §§4–8](https://arxiv.org/html/2612.15815v1#S5), not his stated theorem. The argument requires [R68b propagation](../../round68/correlation/propagation.md), [R69b boolean](../../round69/correlation/boolean.md), [R69 odd-gap §2](../../round69/repository/odd-gap.md) including its single-full input [R67b](../../round67/correlation/disjoint-step.md), and one external incidence theorem specified in §3. The multiplier is **not** 1.

## 1. Parameters and target

Let \(K=2s+1=5,7,9\), and put
\[
 \delta_0=.001,\quad
 \epsilon=\frac{\delta_0}{1000K^2(8K)^2},\qquad
 \lambda=\frac{\epsilon}{10^4K},\qquad
 \vartheta=4\lambda,\quad\kappa=2\lambda,\quad
 j=1-20\lambda,\quad r=1-10\lambda.
\]
Use \(L=\log x,\ J=\lfloor L^j\rfloor,\ R=\lceil L^r\rceil\).
The K disjoint prime supports with harmonic masses \(1\ge V_i\ge L^{-\lambda}\), \(V=\prod V_i\), are in \((P_i,2P_i]\) with \(P=\min P_i\) larger than every fixed power of L,
\[
        2P_i\le P^{1+10^{-5}/K},\qquad \log P\le L^{\lambda}.
\]
In particular they may have exactly the same height. Write \(Y=\prod_iP_i\). The claim is the **rectangle** [R50 (1)](../../round50/repository/few-tags.md) for these slots, \(\nu=\pm2\), with
\[
                          E_*=s+\epsilon/4.                         \tag{1}
\]
The exponent in R50 is \(1+\kappa-\delta/2-E_*/2\), where \(\delta\) there is the sparsity cost, not \(\delta_0\). This is strictly less than \(-\delta-\epsilon/10\) for \(\delta=0,1,2\) respectively.

Take the tests and choices of R69 §2 for all proper nonempty sectors, the first goodness and strengthened small-divisor tests and the single-full treatment with [R67b (1)](../../round67/correlation/disjoint-step.md). Use **every** set of \(s+1\) anchors in the grouped raw filter instead of s. The least anchor/rest ratio is at least \(P^{1-10^{-5}}\). Thus at a frame endpoint any \(s+1\) arriving primes with their line values determine the transfer tuples; positions cost only a constant factor. Add R68b's further slope mask with the parameters above. In those finite estimates a bound \(B=C R\) with any sufficiently large **fixed** C instead of \(KR\) works: bounds on label ground sets and the entropy proof use B as the cardinality bound, and the congruence masks use \(J\le B\) and fixed polynomial powers of L.

All these are the **old masks** in this paper. For the operator before the extra mask in §2 write \(\mathbf A\). Retain the signed kernel and the factors from [R49](../../round49/repository/tensor-rows.md), and use the unchanged clean-block estimate, not its absolute matrix. By the previous proofs the comparison terms on dirty blocks, and all blocks with a proper nonempty excitation on at least one side, cost arbitrary log savings. The single-full against empty costs \(O_K(V^{-1/2}(J+1)^{-K/2})\) plus arbitrary log savings. What needs improvement is the raw double-full part. The earlier **numerical** sufficient condition \(2E_*<(j-\lambda)K-r\) from bounding dirty blocks is not used here.

## 2. The extra test

Write \(M=\lceil R^{.98}\rceil\) and use the notation of [R68 §1](../../round68/repository/cycle-filter.md). At a state \((z,G)\), let \(P_G=\prod G\), take an integral \(w_z\) with \(\det(z,w_z)=1\), and use \(v_z=\tau(w_z)/\tau(z)\), without reducing mod 1. Consider all rational directions H represented by
\[
 H=c z+P_G d w_z,\quad 0<|d|\le C_KY,\quad
               |c+P_G d v_z|\le C_KY^2,\qquad c,d\in\mathbb Z,        \tag{2}
\]
where \(C_K=10^5 4^K\) suffices. The family is unchanged if \(w_z\) is shifted by a multiple of z. There are \(P^{O_K(1)}\) directions. For each prime in the slots **outside G**, take \([H]_p\) from a primitive representative, dividing common content first. Count the matches with the actual register lines \(\ell_p\), not with excitation coordinates. Reject the state if any count is at least M. Write \(\mathcal D\) for multiplication by the pass indicator in the true product probability representation of Hughes Lemma 25. This places an additional projection on both sides of \(\mathbf A\); there is no assertion that it commutes with a degree cutoff.

It is also a test on genuine arithmetic states. At the primitive point Q replace \(z,w_z\) by \(Q,-\nu(c_Q,d_Q)\), using Hughes Lemma 31, and use as slope the ratio of first coordinates. For each H test divisibility of the first coordinate by p after removing content, only at \(p\nmid\nu\). Indeed the actual image of \(w_z\) differs from \(-\nu(c_Q,d_Q)\) by an integral multiple of Q and the linear map \(g\operatorname{diag}(1,-\nu)\) preserves the projective comparison at such p. The first coordinate of a tested vector cannot vanish: the absolute determinant with Q is \(|\nu|P_G|d|=x^{o(1)}\), positive and smaller than \(Q_1\). With \(\ell_p\) independent the conditional failure probability at a single state, even with both endpoint lists of one edge prescribed, is at most
\[
 P^{O_K(1)}\frac{\big(\sum_{p\in\cup_i\mathcal P_i}1/(p+1)\big)^{M-K}}{(M-K)!}.
\]
This is smaller than every fixed inverse log. The actual comparison and the multiple-state issue are addressed in §4.

## 3. Incidence estimate on the good line frame

Call a frame state acceptable if \(|E|\le B=C R\) and **fewer than \(2M\)** of its excitation labels match any one H at its current \((z,G)\). Use the raw double-full line matrix (Hughes (5.5)) restricted to these coordinates. First discard the exceptional arcs in R68b, on each side in turn. The corresponding norm is
\[
              O_K\big(V^{-1}(J+1)^{-K} B^{s+1-\epsilon/2}\big).        \tag{3}
\]
Every endpoint now sees at most \(B^{\delta_0}\) distinct common products D, where D is the product of the unchanged portion of G. For fixed D the disjoint common prime supports determine this common sublist. Throughout this block the union \(F=G\cup E\) and its full labeling, including \([z]_p\) for \(p\in G\), are unchanged.

Work at fixed \(D,F\) and labels. All positions lie in the lattice of determinant D cut by the common lines modulo the primes of D. Choose a positive basis and denote its coordinates by X. The retained vertices are \((X,a)\), where \(P_G=D a\), and raw neighbors satisfy
\[
                       \det(X,X')=a-b.                              \tag{4}
\]
This is a real affine point-plane incidence: a vertex \((X',b)\) on the right indexes the plane \(a=b+\det(X,X')\); distinct right vertices define distinct planes. The same description holds with roles reversed. Partition \(z_2/\tau(z)\) into intervals of length \(10^4 2^K DY\). Edges join equal or neighboring intervals since \(|\tau(z)|\in[1/16,16]\). In one interval there are \(O_K(1)\) primitive positions for each a: the corresponding lattice has determinant \(Da\asymp_K DY\), and the region lies in a parallelogram of area \(O_K(DY)\). Order the primitive directions by slope; consecutive distinct directions have determinant at least \(Da\), so the disjoint triangles from the origin give this bound. There is no further multiplicity in G or E. Each such block has at most \(O_K(B^K)\) vertices.

Here is a count valid for **any subset** of the two vertex sets in a block, of total size n. Apply [Rudnev, Theorem 3*, eq. (20), p.18](https://arxiv.org/pdf/1407.0426#page=18) over the reals, taking the larger side as points. Its restricted form counts incidences not lying along a specified finite collection of lines; the line multiplicity parameter is the maximum number of planes containing any *other* line. Exclude all lines contained in more than \(k_0=B^{s+.96}\) of our planes. These correspond by affine duality to collinear sets of right vertices in \((X',b)\) space. A common line at infinity is excluded by the same rule and contains no affine points; it never contributes. The nonexcluded contribution is at most
\[
             O(n^{3/2}+nk_0)=O_K(nk_0).                             \tag{5}
\]

It remains to count **actual** edges on the excluded lines, since many incidences may have been removed. There are \(O(n/k_0)\) excluded lines: in the affine space of plane parameters the corresponding distinct rich lines have pairwise intersections of size at most one, and Cauchy–Schwarz on \(k_0\) points per line gives this bound since \(k_0^2\gg n\). This use of plane parameters is just projective duality, or the invertible affine change from \((X',b)\) to the two linear coefficients and intercept. In the original point space the number of point-line memberships on the excluded lines, including repeats, is consequently \(O(n+(n/k_0)^2)=O(n)\), by the same pairwise intersection property.

Fix one such membership at a point \((X,a)\). Use now the lattice basis \(z,Dw_z\), in which this X is \((1,0)\). The actual neighbors on the specified dual line have coordinates \((h,a-b,b)\), with
\[
              |h+D(a-b)v_z|\le16 .
\]
If b is constant there are only boundedly many. Otherwise take the primitive integer direction \((u,d)\) in the first two coordinates, by differencing two such neighbors and dividing by their gcd. Then \(0<|d|\ll_K Y,\ |u+D d v_z|\le32\), and \(c=d h+u b\) is independent of the neighbor. It obeys (2) since
\[
        c+P_G d v_z=d\{h+D(a-b)v_z\}+b\{u+D d v_z\}.
\]
For every \(p\mid b\) one has \(H\equiv d z'\bmod p\). All these primes belong to E and carry the corresponding \([z']_p\) in the frame, and at most \(O_K(1)\) primes of our support divide d. Thus **all** b on this line are drawn from at most \(2M+O_K(1)\) choices per slot. By the grouped test on \(s+1\) slots there are at most \(O_K(M^{s+1})\) actual neighbors per membership. This is \(O_K(k_0)\), since \(.98(s+1)\le s+.94\). The excluded incidences therefore also cost \(O_K(n k_0)\).

The finite bipartite graph of actual edges consequently has degeneracy \(O_K(k_0)\): repeatedly delete a vertex of at most twice the average edge count per vertex in the current graph. Orient edges away from deleted vertices. Maximum total degree is \(O_K(B^{s+1})\) by grouping. Splitting the matrix into the two resulting orientations and using Schur gives unweighted norm
\[
       O_K\big((k_0 B^{s+1})^{1/2}\big)=O_K(B^{s+1-.02}).
\]
The interval blocks have bounded overlap, and the remaining blocks at fixed D are disjoint. Undo the D split by Cauchy–Schwarz on the input and output vertex restrictions, paying \(B^{\delta_0}\) in total, not the number of possible D's. Restoring absolute entry weights gives a better bound than (3). With (3), the earlier dirty and clean price list and our numerical choices,
\[
 V^{-1}(J+1)^{-K} B^{s+1-\epsilon/2}
       \ll L^{-s-\epsilon/2+21K\lambda}.
\]
This suffices with room to take (1). What has been bounded here is the full-double **line matrix on acceptable coordinates**, not the norm of the product of this restriction with repeated frame changes.

## 4. Price the product of the masks once on a path

For fixed parameters and a feasible length \(\le2R\) path, condition the actual random lines on the coherent labels required on \(S=\bigcup_i G_i\), of size \(O_K(R)\), exactly as in Hughes (8.8). Here and in this section "actual random lines" means the independent uniform lines of the comparison model, as opposed to excitation labels. Inconsistent paths are zero. We verify [R69b boolean, (1) and §5](../../round69/correlation/boolean.md) with \(\zeta=.02\). Its different types are different **rational projective directions** H; the permitted primes in a test at i are those outside \(G_i\).

Consider tests at i and l with \(u=|i-l|\), and let \(D_0\) be the product common to every list along that segment. Every consecutive position determinant is divisible by its common list product (also on comparison steps) and bounded by \(O_K(P_{G_j})\) in magnitude. Thus the positions all have the same line at each prime of \(D_0\). Use H representatives (2) **before** dividing content. Their determinant is a multiple of \(D_0\); every permitted prime agreeing at the two times divides this determinant and is coprime to \(D_0\).

For size, \(P_{G_j}/D_0\le(2\max P_i)^{Ku}\) on the segment. Telescoping \(z_{j,2}/\tau(z_j)\) gives
\[
 |\det(z_i,z_l)|\ll_K D_0(1+u)P^{O_K(u)}.
\]
Also \(|\tau(H_i)|\ll_K Y^2\) and
\(
 |(H_i)_2-\tau(H_i)z_{i,2}/\tau(z_i)|\ll_K P_{G_i}Y
\)
by (2), and likewise at l. Thus for distinct directions
\[
                 0<|\det(H_i,H_l)|/D_0\le P^{O_K(1+u)} .
\]
This proves the bounded agreement assumption, including equal times. Repeated directions use a single prescription after primitive reduction. The number and height conditions of R69b §5 hold since \(R^{.06}\log P=o(R\log R)\), \(R\log P=o(L)\), and the sum of the reciprocal primes is bounded.

Consequently, for any fixed A, the **entire product** of the extra tests on this path has an upper and lower cylinder-polynomial sandwich of degree \(T=C_A R\) on primes outside S (round up), conditional gap \(O(e^{-A R\log L})\) even in \(L^2\), and complexity, coefficient sum and cylinder moduli \(\exp(O_A(R\log P))\). This also applies to a prefix with its own S and the very same approximating polynomial after conditioning on up to another \(3KR\) labels. The constants in the degree may depend on K.

**Arithmetic comparison.** Use the slope net of [R48 §§3–4](../../round48/lead/slope-net.md) for counting the feasible paths, not for evaluating the tests. The only additional boundaries for a fixed path arise from (2). Choose \(w_z\) of size \(O(1+|z|)\) by Bézout. On the allowed \(\tau(z)\) range, possible c as well as \(P_G\), d and the position heights are \(\exp(O_K((1+J+R)(L^\vartheta+\log L)))=x^{o(1)}\), by the original position bound. Each membership inequality after clearing \(\tau(z)\) gives finitely many affine boundaries of that same complexity. Thus after subdivision in the real slope the collection of tests is constant on each cell. Boundary-only contributions are handled by the same cube error as R48. On each cell apply Hughes Lemma 35 to the cylinders including the fixed labels on S. Each costs at most \(x^{o(1)}\) over the original power-saving error, as do the total coefficient sum, the extra subdivision, and the path count with absolute weights. Apply the sandwich to individual **counts** before multiplying by the possibly complex weights.

To charge the integrated gap against the right scale, use the following elementary envelope. Start at any one list with its vacuum vector \(\mathbf u_G\), and replace *each* old scalar kernel by the sum of the absolute raw and comparison kernels, omitting the extra test. In the independent-line space, every product of t such operators or their transposes from this start has norm at most
\[
                   L^{C_1t}\|\mathbf u_G\|,\qquad 0\le t\le2R,       \tag{6}
\]
for some fixed \(C_1\). Indeed the degree is at most \(2KR\) by Hughes Lemma 25. Apply (5.5)–(5.6) and the weighted Schur sums (7.2): each activated choice costs at most \(2KR\), each unactivated prime sum at most 1, the omission an average, \(V^{-1}\le L^{K\lambda}\), and the absolute scalar sum over positions is \(O_K(1+L^{3A_0})\), \(A_0=K+E_*+10\). No cancellation of even the clean sector is needed here. In particular the absolute sum over closed paths against the coherent S-cylinder probabilities, including the start factors, is bounded by \(L^{2C_1R}\) after summing G. This is because in the common-line embedding all entries of the envelope are nonnegative; expansion there gives exactly the required path majorant. An identical bound with t in place of R holds for pairs of prefixes of length t meeting at a common endpoint.

Choose A larger than \(100(C_1+K+10)\). It follows that in the normalized size of Hughes (8.6) the price of the sandwich is at most \(O(e^{-(A-2C_1)R\log L})\) in addition to the original power-saving comparison error. For the arithmetic loss at a failed endpoint in (8.7), apply the same sandwich just on a single edge (and take the complement), with the failure probability in §2 and the one-step absolute prices of Hughes (8.7). This costs smaller than every fixed inverse log. We use this cost only on the extra masked states, leaving the old state and raw-edge loss estimates intact.

## 5. True prefixes and their line-frame coefficients

Fix the real parameters and one initial G. Write \(\mathbf U=\mathcal D\mathbf A\mathcal D\). For the word of length R used to bound the diagonal moment, take the actual prefixes \(v_t\), starting with \(v_0=\mathcal D\mathbf u_G\). Their norms \(a_t\) are at most \(L^{C_1t}\|\mathbf u_G\|\) by domination in the independent-line space. The extra initial mask is harmless since R is positive. Two estimates, with different reasons, allow us to apply §3 to their pairings.

**Degree tail.** For \(B=\lceil(C_A+4K+1)R\rceil\),
\[
        \|(1-\Pi_B)v_t\|\le e^{-A R\log L} L^{C_1 t}\|\mathbf u_G\| .
                                                                    \tag{7}
\]
In the expansion of each component of \(v_t\) into paths, replace the extra pass indicator by its §4 approximant. The prescribed lines outside the final list contribute at most \(|S|\) more degree, including when the component is written in the normalized register embedding of Lemma 25. Thus the replacement lies in \(\Pi_B\). Square the error by pairs of paths at a common final position and list. Incompatible pairs give zero. Given both line prescriptions, each path's conditional error has \(L^2\)-norm at most \(e^{-AR\log L}\) by the extra-conditioning clause, without changing the polynomial. Cauchy–Schwarz and the nonnegative prefix envelope (6) prove (7). This argument does **not** put a polynomial of degree T into each single transition.

**Many prescribed excitation labels.** At a fixed endpoint let f be a function supported on the passing *actual lines*. The line-frame coefficients are \(\iota^* f\) from Hughes (5.5), with \(\iota^*\) an isometry. Fix one direction H and abbreviate \(\mu_p=1/(p+1)\), \(\eta_p=[H]_p\), using only primes outside the current list. Their squared mass with at least \(2M\) excitation labels \(\eta_p\), even without a degree restriction, is bounded by
\[
 \sum_{|I|=2M}\Big\|\prod_{p\in I}\langle\eta_p|Q_p\,f\Big\|^2.
\]
Here products mean tensor contractions and the uncontracted coordinates carry their Hilbert norm: summing all remaining frame coefficients is exactly Parseval. Expand each bra as \(\langle\eta_p|-\sqrt{\mu_p}\langle0|\). A term with actual bras on a subset U of size \(\ge M\) vanishes by the support of f. By Cauchy–Schwarz over at most \(2^{2M}\) terms and dropping the norm-one vacuum contractions, the display is at most
\[
  2^{2M}\sum_{j'=0}^{M-1}
    \frac{(\sum_p\mu_p)^{2M-j'}}{(2M-j')!}
    {M-1\choose j'}\|f\|^2.                                        \tag{8}
\]
Indeed the sum of the squared norms of actual contractions on \(j'\) coordinates integrates \(|f|^2\) against the number of ways to select \(j'\) matches, at most the displayed binomial. No binomial over the whole register ground set multiplies (8). Summing over (2) still leaves \(O(e^{-cM\log M})\|f\|^2\), since \(\log P\ll L^\lambda\). This remains an upper bound when restricting to degree \(\le B\) **after** expanding in the frame: degree is just \(|E|\) there.

## 6. Closing the moment and the rectangle

Use \(a_{t+1}^2=|\langle v_{t+1},\mathbf A^{(*)}v_t\rangle|\) with the appropriate adjoint, since both true prefixes pass \(\mathcal D\). Cutting to degree B on both sides loses at most \(e^{-A R\log L/2}\|\mathbf u_G\|^2\) by (7) and (6). For this step one may use the crude full norm \(\|\mathbf A\|\le P^{O_K(1)}L^{O_K(1)}\): the joined list choices and position sums have these bounds in both directions and each register map is a contraction. Here \(\log P=o(R\log L)\).

On the compressed pairing use the clean estimate directly and the old dirty bounds outside the double-full raw part. In that last part pass to the single frame pairing as in Hughes (5.5). Terms with an unacceptable endpoint have size at most \(e^{-c'M\log M}a_t a_{t+1}\) by (8) and the polynomial absolute Schur estimate on degree B. Crucially this is **relative to the actual prefix norms**, not an additive contribution against the unrestricted paths. The remaining terms obey §3. No repeated insertion of a frame projection or exchange of \(\mathcal D\) and \(\Pi_B\) is used. For sufficiently large x the slack in (3), in the single-full estimate and in the clean exponent \(K\lambda+\vartheta-A_0\) now gives
\[
 a_{t+1}^2\le \tfrac12 L^{-E_*}a_ta_{t+1}
                 + e^{-AR\log L/2}\|\mathbf u_G\|^2 .
\]
Thus \(a_{t+1}\le\tfrac12 L^{-E_*}a_t+e^{-AR\log L/4}\|\mathbf u_G\|\). Iterate, square and sum G using \(\sum_G\|\mathbf u_G\|^2\le1\). We obtain \(\sum_G M_R^{(G)}\le L^{-2RE_*}\). By §4 this gives the same estimate up to constants in the arithmetic trace, with its original normalization.

Finally \(j+\vartheta+\kappa<r,\ r+\vartheta<1\), so the localization losses and the other size conditions in [R50 §§1–2](../../round50/repository/few-tags.md) hold, the small prime heights beat all fixed logarithms, and we did not alter the major-arc or Type I terms. This proves the claimed rectangle, using those proof-level inputs. In particular no moment saving was ascribed to an arbitrary uncompressed starting vector.

**One explicit interpretation.** Take \(U=\exp((\log Y_0)^{\lambda/4})\), with \(Y_0\) the row size, and all K slots in \((U,1.01U]\). The ordered distinct-tuple assertion [R69 (2)](../../round69/repository/odd-gap.md) now holds there with \(D=U^K\), \(m\le L^\lambda\), error \(O(D/(L^{1+10\lambda}\log U))\) and common exceptional proportion \(O(L^{-\lambda})\), without its imbalance requirement. Here \(L=\log Y_0\); one can change \(1.01\) to any fixed smaller ratio greater than one. Indeed every 1.1-piece of q and this whole multiplier range fit a single output dyad since \(1.1(1.01)^9<2\). Use the R69 coloring with zero-weight reserves in \((1.01U,2U]\) to get masses \(\asymp_K1/\log U\). The sparse-rectangle estimate above gives \(O_K(Y_0 D L^{-\delta-\epsilon/10}/(\log U)^K)\) with arbitrary signs on the q and full tuple axes. Use [R66 §3](../../round66/lead/small-balanced.md) with the extra product axis, including its model and higher-power bounds, unchanged except for the smaller modulus range. The dyadic range-grid factors are \(L^{o(1)}\), the union in m costs \(L^\lambda\), and Markov at the new error threshold has exponent at most \(-\epsilon/10+11\lambda+o(1)<-\lambda\). All axes may individually specify admissible unit residues and intervals of relative width \(L^{-\lambda/100}\) if the modulus is reduced to \(L^{\lambda/100}\): the main term then dominates the error by a power of L. For K equal to 5, 7, 9 the respective populations here are the odd integers, the primes and the two-prime population specified in R69. The exponents are very small and the claim is asymptotic. In particular even the first case has five genuine prime factors in the multiplier.
