# Weighted diagonal stability for the fixed-even test

12 December 2026. Appendix to [the fixed-even paper](fixed-even.md). All references to tensor geometry below are to paper statements at the pinned revision. Results deduced from those statements are conditional on them. No independent validation of the full upstream proof or Lean execution is asserted.

## A. Which theorem is used

The local TeX source has Git blob 0a77d073455e0aad605714aed0fc009598b633a6 matching [OpenAI/math at revision 0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1). SHA-256 of the working file is 3845B2B415A617E2590060EB41541B374651C90B74CEA29297FF10EC996C5054. The directory and README say 11 December, the TeX date is 9 December and the [release entry](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/history.md#L7-L37) is 12 December. Line anchors below refer to the TeX file with blank lines included. The [earlier Euclidean manuscript](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/build/intro.tex) gives the background on compatibility, mean width and the failure of integrating cut ranks to give the required sum rule.

Place three sites at a unit equilateral triangle and put \(\Delta=3/2\). All tensor prices and logarithms in this appendix use bits. Write
\[
 \mathcal D(t)=\sum_{i=1}^M t_i e_i^{\otimes3},\qquad
 Y=\mathcal D({\bf 1}),\qquad
 R(A)=2^{\mathcal P(A)/\Delta},\qquad R(0)=0.
\]
Here \(\mathcal P\) is the pointwise supremum over compatible ordinary whole-plane systems over \(\mathbb C\). The diagonal has \(R(Y)=M\). Local linear maps cannot increase \(R\), sums satisfy \(R(A+B)\le R(A)+R(B)\) by adding separate blocks locally, and \(R(A^{\otimes n})=R(A)^n\). In the last equality the placement is fixed and copies at the same site are grouped. A wire of dimension \(D\) joining two vertices has \(R=D^{2/3}\). A weighted diagonal has \(R\) equal to its support size by local restriction and invertible rescaling on that support.

Four distinct inputs matter here.

1. [TeX 234–301](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L234-L301). For a product \(Y_0\) of shared indices with full entry count \(D_{Y_0}\), take \(Y_0=Z+G+E\), \(Z\in 2^{-b}\mathbb Z,\ G\in 2^\kappa\mathbb Z\) entrywise, \(b\ge0,\kappa\ge1\) integral. Set \(\epsilon=\|E\|_F/\|Y_0\|_F,\ \alpha=\log_2(1+3\epsilon),\ \beta=b/(b+\kappa),\ \theta=1-\alpha-\beta\). On the triangle, for \(\theta>0\),
\[
 \theta\big(\mathcal P(Y_0)-\mathcal P(Z)\big)
    \le(\alpha+\beta)\log_2 D_{Y_0}+\Delta\log_2 3.                 \tag{A1}
\]
The per-copy corollary takes powers of a fixed target, \(b/\kappa\to0\) and relative Frobenius error tending to zero. Its error term gives no prescribed saving of a small fraction of a bit at a moving \(N\).
2. [TeX 2030–2064 and 2461–2484](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2030-L2064). The stronger bound permits an even radix on a modular spectral flat. Its right side is \(\alpha K_E+\beta K_G+\Delta\mathsf h(\theta,\alpha,\beta)\), with \(\mathsf h\) entropy in bits and \(K_A=(\mathcal P(A)-\mathcal P(Y_0))_+\) for nonzero \(A\), zero at the zero tensor. In particular an integral tensor congruent to \(Y_0\) modulo two has price at least \(\mathcal P(Y_0)\) with **no loss**. The modular flat hypothesis is addressed by the preprint's [existence theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L1279-L1300). We use only radix two. For the exact congruence case one could alternatively tensor the integral congruence and let the power tend to infinity in (A1).
3. [TeX 2381–2418](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L2381-L2418). For \(A\) with absolute Frobenius cosine \(\gamma>0\) against \(Y\), one has \(R(A)\ge M\gamma^2\). This is a bound **from below on price**, hence from above on overlap given a price ceiling. No sign is recovered. The proof averages common permutations and matched signs.
4. [TeX 457–518](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L457-L518). For any cut, writing \(r\) for the target rank, the approximation has rank at least
\[
 (1-\epsilon^2)r
 \frac{\kappa-\log_2(1+\epsilon/\sqrt{1-\epsilon^2})}{\kappa+b}
 \quad (0\le\epsilon<1).
\]
This matrix statement is obtained by comparing a determinant lower bound from divisibility with an upper bound from singular values. A lower bound for each matrix cut does not imply the three-terminal price bound for a sum of differently placed wires.

The [finite-prime transfer theorem at TeX 6207–6240](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex#L6207-L6240) assumes a fixed finite place, family-specific approximation at positive place weight, a superpolynomial ratio of precision to scale and discounted complex polynomial certificates on a substantial set at every embedding. Knowing that a different odd prime \(q\) divides \(N-x\) in each arithmetic row gives none of those uniform approximations. In the present construction the actual finite-place input is the declared \(2^\kappa\)-divisible array, including the option \(G=0\). Its existence at a useful discount must be proved from arithmetic. The divisibility of an arithmetic summation index alone cannot serve as this array.

### Static source correspondence

The checked-in [price predicate](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Tensor/Price.lean#L69-L89) uses asymptotic supply by exact local images of wire networks and short sums. The [robust specification](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Tensor/Robust/Spec.lean#L22-L68) fixes a target generated by wires, triples, products, finite families and compatible reindexings. With nominal price \(w\), fixed \(g>0,h\ge0\), integers \(u,v\ge0\) and \(uh<vg\), it eventually excludes a pair with supply prices at most \((w-g)n,(w+h)n\), dyadic denominator \(2^{un}\), divisible term in \(2^{vn}\mathbb Z\) and absolute residual \(\ell^1\)-norm at most \(2^{-n}\). The [assembly at line 158](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/PadicLogarithms/Theorems.lean#L158-L162) names that specification. The three local files matched the pinned Git blobs 745efdd3b739f4b7942635081846d20a140f3f1f, a81065522e73ed86f6c30f278b29a5ac1af14bc0 and ed31a3e61d188a477cbb109dc29b19a2bc18ec45 respectively.

The specification bounds the supply cost of the divisible term and uses a fixed per-copy gap. For comparison, relative Frobenius error \(\epsilon\) on \(Y^{\otimes n}\) only gives the generic absolute \(\ell^1\) bound \(\epsilon M^{2n}\) by Cauchy. Taking \(\epsilon\to0\) leaves the requested \(2^{-n}\) bound unproved. Even changing a single one to zero has relative Frobenius error \(M^{-n/2}\) and absolute \(\ell^1\) error one when \(M\ge2\). This source correspondence does not establish (A1), the sharp cosine inequality, the entire paper or a kernel check. It agrees with the [existing statement map](../lean/claim-map.md).

## B. Weighted approximation without a divisible error

Sort \(|t_i|^2\) decreasingly as \(v_1,\ldots,v_M\). Write \(F_t(x)\) for the piecewise linear interpolation of \(\sum_{i>j}v_i\) at integers \(0\le j\le M\), extended by zero for \(x\ge M\). Thus \(F_t(x)\) is the remaining squared mass after removing the largest \(x\) entries, with fractional removal of the next one.

For a tensor \(A\) put
\[
 e_i=\sum_{j,k}|A_{ijk}|^2,\quad
 w_i=|A_{iii}|^2/e_i \quad(e_i>0),\qquad w_i=0\quad(e_i=0),\quad
 \Omega(A)=\sum_i w_i .
\]
In each row orthogonal projection onto the line spanned by that row of \(A\) gives
\[
 \|\mathcal D(t)-A\|_F^2\ \ge\ \sum_i |t_i|^2(1-w_i)
                    \ \ge\ F_t(\Omega(A)).                         \tag{B1}
\]
The last step maximizes the mass removed with \(0\le w_i\le1\) and the given sum.

Scale the first leg of \(A\) by \(\overline{A_{iii}}/e_i\) in row \(i\), or by zero if the row is zero. The resulting tensor has inner product with \(Y\) and squared norm both equal to \(\Omega(A)\). If positive, its squared cosine is \(\Omega(A)/M\). The preprint's correlation theorem and monotonicity give \(\Omega(A)\le R(A)\), also valid if \(\Omega=0\). Therefore
\[
 \boxed{\|\mathcal D(t)-A\|_F^2\ge F_t(R(A)).}                       \tag{B2}
\]
For every integer budget \(0\le r\le M\) the infimum over \(R(A)\le r\) is exactly \(F_t(r)\). Keeping the \(r\) largest entries gives equality. This proof requires the weighted row scaling. Applying the absolute cosine inequality once to the unscaled rows does not give (B2) for arbitrary signed weights.

## C. A finite bound at every dyadic precision

Let \(A=Z+G\) with the grids of (A1) and \(E=\mathcal D(t)-A\). The array \(\mathcal D(t)\) can have arbitrary real weights. Put
\[
 \eta_i=\operatorname{dist}(t_i,2^\kappa\mathbb Z),\qquad
 f_i=\min(\eta_i,2^{-b}).
\]
Then
\[
 \boxed{\|E\|_F^2\ge F_f(\lfloor R(Z)\rfloor).}                     \tag{C1}
\]

For the proof call a first-leg row good if \(Z_{iii}\notin2^\kappa\mathbb Z\) and every other \(Z_{ijk}\) in it belongs to \(2^\kappa\mathbb Z\). A bad row either has diagonal error at least \(\eta_i\), or contains an off-diagonal error of magnitude at least \(2^{-b}\) by the grid. Thus it costs at least \(f_i^2\). Restrict all three legs of \(Z\) to the good indices. Multiply by \(2^b\) and then divide row \(i\) by \(2^{\nu_2(2^b Z_{iii})}\). This exponent is between zero and \(b+\kappa-1\). The resulting entries are integral, the diagonal is odd and all other entries are even. These operations are local linear maps. The exact mod-two theorem bounds the number of good indices by \(R(Z)\). The empty case is automatic. This proves (C1).

Consequently, if \(|t_i|\le K,\ 2^\kappa\ge2K\), then
\[
 \|\mathcal D(t)\|_F^2
    \le K^2 R(Z)+\max(1,4^b K^2)\|E\|_F^2.                         \tag{C2}
\]
For an unscaled C4 block with \(t_q\) from (1) of the main note, \(1/6\le t_q\le 7/2\) on the heavy set for sufficiently small fixed \(a\) and all large \(N\). Even taking only \(\kappa\ge2\), its cardinal is at most \(R(Z)+\max(36,4^b)\|E\|_F^2\) by applying the good-row argument just to that set.

The \(b\)-dependence is real. Already for two labels set
\[
 Z=(e_1+2^\kappa e_2)\otimes(e_1+2^\kappa e_2)
                    \otimes(e_1+2^{-2\kappa}e_2).
\]
Here \(R(Z)=1\), \(b=2\kappa\), both diagonal entries are one, and the three large off-diagonal entries can be removed by a \(2^\kappa\)-divisible \(G\). The squared error left against the two-label diagonal is \(2\cdot 4^{-\kappa}+4^{-2\kappa}\). Thus an unrestricted two-error analogue of (B2) is false. This example also checks the direction of the denominator constraint.

## D. A stronger asymptotic bound when congruence bits dominate

The following deduction uses (A1), retaining both errors. Take \(N\to\infty,\ L=\log_2 N,\ 1\le M\le N\), real \(t\) with \(\|t\|_\infty\le K\) for fixed \(K\), and \(A=Z+G\) as in C. Assume
\[
 \frac{\kappa}{(b+1+\log_2 L)L(\log_2 L)^2}\ \longrightarrow\ \infty .      \tag{D1}
\]
Then
\[
 \boxed{\|\mathcal D(t)-Z-G\|_F^2\ge F_t(R(Z))-o_K(M).}             \tag{D2}
\]
The remainder divided by \(M\) tends to zero uniformly for families satisfying (D1) uniformly. If also \(b\to\infty\), the optimal squared error under an integer budget \(R(Z)\le r\) is \(F_t(r)+o_K(M)\), by rounding the \(r\) largest retained entries to the grid and taking \(G=0\).

**Proof.** We may assume the error is less than the norm of the target, so \(\|A\|_F\le2K\sqrt M\). By (B1) and the \(K^2\)-Lipschitz bound on \(F_t\), it suffices to prove \(\Omega(A)\le R(Z)+o_K(M)\). Suppose instead along a subsequence \(\Omega(A)\ge R(Z)+cM\) for fixed \(c>0\).

Round the real first-leg multipliers of B to the nearest multiple of \(2^{-u}\), \(u=\lceil2\log_2 L\rceil\). Write \(A',Z',G'\) for the scaled tensors. Compared to exact scaling the Frobenius error in \(A'\) is \(O_K(L^{-2}\sqrt M)\). Hence
\[
 \lambda=\langle A',Y\rangle/M=\Omega(A)/M+O_K(L^{-2}),\qquad
 \gamma^2=\frac{|\langle A',Y\rangle|^2}{M\|A'\|_F^2}
          =\Omega(A)/M+O_{K,c}(L^{-2}).
\]
In particular \(\lambda\) and \(\gamma\) are bounded above and bounded away from zero. The two grids now have parameters \(b+u,\kappa-u\).

Put \(n=\lceil(\log_2 L)^2\rceil,\ T=(A')^{\otimes n},\ V=(Z')^{\otimes n}\) and \(Y_n=Y^{\otimes n}\). In the expansion of \(T-V\) each term has at least one factor \(G'\), so the guaranteed divisibility exponent is \(\kappa-u-(n-1)(b+u)\). This is where the denominators of the other copies must be charged.

On the enlarged \(M^n\)-symbol labels average \(2^r\) independent local signed permutations, with
\[
 r=\lceil n\log_2(\gamma^{-2})+4\log_2 L\rceil.
\]
In each sample apply two independent uniform sign vectors on the first two legs, their coordinatewise product on the third, and one common uniform permutation of the labels. This kills mismatched triples in expectation and uniformly averages the diagonal. The expectation on \(T\) equals \(\lambda^n Y_n\). For the sampled average \(\bar T\) its expected squared error is at most
\[
 2^{-r}\|T\|_F^2\le L^{-4}\lambda^{2n}\|Y_n\|_F^2 .
\]
Fix a realization achieving this bound and average \(V\) with the same maps, obtaining \(\bar V\). Approximate \(\lambda^{-n}\) by the nearest multiple \(s\) of \(2^{-v}\), with \(v=\lceil n\log_2\max(1,\lambda)+2\log_2 L\rceil\). Then \(s\lambda^n=1+O(L^{-2})\). We have the exact decomposition
\[
 Y_n=s\bar V+s(\bar T-\bar V)+(Y_n-s\bar T).
\]
Its first and second summands have denominator and divisibility exponents
\[
 b'=n(b+u)+r+v,\qquad
 \kappa'=\kappa-u-(n-1)(b+u)-r-v.
\]
Thus \(b'+\kappa'=b+\kappa\), \(\kappa'\ge1\) eventually, and \(b'/(b+\kappa)=o(1/L)\) by (D1). Its last summand has relative Frobenius norm \(O(L^{-2})\). Since \(\log_2 D_{Y_n}=3n\log_2 M\le3nL\), (A1) gives
\[
 n\Delta\log_2 M-o(n)\ \le\ \mathcal P(s\bar V)
       \ \le\ n\mathcal P(Z)+\Delta r.
\]
The upper bound uses local restrictions, multiplicativity on powers, and the full price of summing \(2^r\) terms. The zero tensor cannot satisfy the lower bound. Divide by \(n\) and use \(r/n=\log_2(\gamma^{-2})+o(1)\) to obtain \(R(Z)\ge M\gamma^2\,2^{-o(1)}=\Omega(A)-o_{K,c}(M)\), a contradiction. This proves (D2).

For example \(b=O(L)\) and \(\kappa=\lceil L^3\rceil\) suffice. Such precision far exceeds what follows from a single divisibility \(q\mid N-x\). For polynomially bounded \(Z\) and bounded targets with error \(O(\sqrt M)\), a nonzero \(G\) at this example precision is impossible by entry size. In that case B already suffices. The proof is useful for ruling out hidden savings from *large* corrections. It is not a construction of them.

## E. Use at the C4 scale

Apply B, C or D to each block in [the main note](fixed-even.md). If \(\sum_Q R(Z_Q)/Q=o_a(1)\), the pure norm result or (D2) shows the best total squared error, with weights \(1/Q\), equals \(J(Y)+o_a(1)\), because \(\sum_Q M_Q/Q=O_a(1)\) and the zero tensor attains the upper bound. This observation and the separate elementary cube proof have different hypotheses. The cube proof allows arbitrary complex tables and arbitrarily large modular corrections at a fixed modulus, but requires the specific partition structure. The present bound under (D1) allows unrestricted tensors and is conditional on the finite planar theorem. Neither argument bounds the signed prime correlation by itself.
