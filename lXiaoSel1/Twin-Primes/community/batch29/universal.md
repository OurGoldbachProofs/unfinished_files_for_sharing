# One binary sparse completion, for every pair of vectors at once

Internal paper candidate; no priority claim. This strengthens the **order of quantifiers** in [R88a](../../round88/lead/completion.md) at a prime. It uses that the six-step estimate in [R87c §1](../../round87/lead/six-cycle.md) actually bounds the trace, not only the operator norm. The operator below is on the signed **enlargement**, not the target itself. No extra saving is assigned to the twin count.

## 1. Result and inputs

Let p be a sufficiently large prime, \(m=p-1,\ \Gamma=\mathbb Z/m\), and \(\chi\) a generating character of \(\mathbb F_p^\times\). For \(c\ne0\) let
\[
 D(c)_{ji}=m^{-1}\sum_{v\ne0}e_p(cv)\chi^{i-j}(v).
\]
For a real or complex mask W use entrywise multiplication \(D[W]\) with \(D=D(1)\); all vector norms are counting norms. Fix \(\kappa>0\) as small as in R88a §4, i.e. \(2000\kappa<\min(1/10,\epsilon_*,\sigma_*)\) with the two-axis constants there. For **each** \(S\subseteq\Gamma,\ |S|\le p^{1/2+\kappa}\), set \(T=\{(j,i):j+i\in S\}\).

**Theorem.** There is one binary graph E containing T, of maximum row and column degree \(\le p^{1-\kappa/4}\), such that
\[
           \big\|D(c)[1_E]\big\|_{\mathrm{op}}\le p^{-\kappa/10}
                          \quad\text{for every }c\ne0.                    \tag{1}
\]
In particular E works simultaneously for all complex vectors. It depends on p, the indexing and S, not on vectors tested later. The added edges can be individual edges, not necessarily whole matchings. Existence gives no efficient construction.

We need these inputs.

* D is unitary; \(|D_{ji}|\le2/\sqrt p\), with modulus \(\sqrt p/m\) except on the diagonal. Its **entrywise** square \(D^{\circ2}\) has operator norm \(O(p^{-1/2})\) by the complete Kloosterman calculation in R88a §2, eq. (3).
* Write \(K=D[1_T]\). Before bounding its largest singular value, R87c §1 gives
\[
    \operatorname{tr}((K^*K)^3)
       \ll |S|^3/p^2+E_3(S)/p^{5/2}\ll p^{5\kappa}.                  \tag{2}
\]
Here \(E_3(S)\le |S|^5\) by fixing five labels. Thus no assumption of low additive energy on S is made. Substituting just an operator-norm estimate into (2) would lose a dimension.
* R88a §4 gives the following geometry on \(I\times J\subseteq\Gamma^2\) with \(ab=|I||J|\le p^{1+16\kappa}\). The local targets can be enlarged to a binary subset of the block of cost \(O(p^{-4\kappa})\) in operator norm, adding at most \(p^{1/2+33\kappa}\) edges per row and column beyond T. For \(ab\le p^{1-8\kappa}\) use the targets alone. Above this, if there are fewer than \(p^{1-16\kappa}\) targets no addition is needed. Otherwise both side lengths are \(\le p^{1/2+33\kappa}\) by their degree and product bounds. In this case R88a's two independent extractions and the [R87d §2](../../round87/lead/affine.md) axis filters give norm cost \(O(p^{86\kappa-\sigma_*}+p^{-8\kappa})\) by taking the extracted cross-product plus the remaining target cells. This step is applied only on the p table, before any other masks.

## 2. A scalar test for every nuclear dual, including high rank

Use the real pairing \(\langle C,M\rangle=\Re\sum_{ji}\overline{C_{ji}}M_{ji}\) of complex matrices. For **each** C of nuclear norm at most one we construct a fractional mask W, depending on C, with
\[
 \begin{gathered}
 0\le W\le1,\qquad W|_T=1,\qquad
 \max\{\text{each row sum, each column sum}\}\le p^{1-\kappa/3},\\
             \langle C,D[W]\rangle\ \ll (\log p)^2 p^{-\kappa/6}.     \tag{3}
 \end{gathered}
\]
The inequality is one-sided. All constraints in the first line are independent of C and convex.

Factor \(C=UV^*\) by splitting singular values equally; \(\|U\|_F,\|V\|_F\le1\), where F denotes Frobenius norm. Group the row norms of U and of V dyadically down to \(p^{-5}\). On rows or columns below this cutoff take the targets only: their total contribution in absolute value is \(O(p^{-7/2})\), even bounding \(m^2\) entries separately. There are \(O((\log p)^2)\) remaining rectangles. In any such block of size \(a\times b\), set \(N=ab\), and restrict C to the block, padding by zeros. Denote that matrix by C again. Its nuclear norm is at most one: for any contraction M, \(|\operatorname{tr}(C^*M)|\le\|U\|_F\|MV\|_F\) with the corresponding restrictions. The row norms are bounded by \(2/\sqrt a\) and \(2/\sqrt b\), respectively. Thus
\[
 \|C\|_\infty\le4/\sqrt N,\qquad
 \|C^{\circ2}\|_*\le4/\sqrt N,                                       \tag{4}
\]
where \(\infty\) denotes the largest entry modulus and \(*\) as a norm means nuclear norm. Indeed the row tensor products \(U_j\otimes U_j,\ V_i\otimes V_i\) factor the entrywise square, and the two new Frobenius norms are at most \(2/\sqrt a,2/\sqrt b\).

For \(N\le p^{1+16\kappa}\) use the geometric input of §1. Its operator cost bounds the absolute pairing. Suppose henceforth \(N>p^{1+16\kappa}\). The fraction of targeted entries is
\[
           \le |S|/\max(a,b)\le p^{-7\kappa}.
\]
Write \(F=\|C\|_F\) on this block.

**If \(F^2\le p^{-6\kappa}\), take the targets alone.** This is the small-mass issue for a general nuclear dual, where no small-rank assumption is available. For singular values \(s_j\) of C and orthonormal singular vectors \(u_j,v_j\),
\[
 |\operatorname{tr}(C^*K)|\le
       \|(s_j)\|_{6/5}\left(\sum_j|u_j^*K v_j|^6\right)^{1/6}
       \le F^{1/3}\operatorname{tr}((K^*K)^3)^{1/6}
       \ll p^{-\kappa/6}.                                             \tag{5}
\]
Indeed \(\|s\|_{6/5}\le\|s\|_1^{2/3}\|s\|_2^{1/3}\), while the sixth powers are bounded by \(\langle v_j,(K^*K)^3v_j\rangle\) by Cauchy and Jensen. The power \(-\kappa/6\) is \((-1+5/6)\kappa\). K here is the **whole** matrix in (2); the rectangle is encoded in C, not by an arbitrary edge deletion in (2).

**If \(F^2> p^{-6\kappa}\), define \(x_e=\Re(\bar C_e D_e)\) in the block.** The missing diagonal has C-mass at most \(16/\max(a,b)\) by (4). Thus
\[
 \sum_e |C_eD_e|^2\gg F^2/p,\quad
 \left|\sum_e(\bar C_eD_e)^2\right|\ll (pN)^{-1/2}\le p^{-1-8\kappa},
 \qquad \left|\sum_e x_e\right|\le1 .                                \tag{6}
\]
The middle inequality uses (4) and the entrywise-square input; the last uses unitarity. Since \(2x^2=|z|^2+\Re(z^2)\) for \(x=\Re z\), we get \(\sum x_e^2\gg F^2/p\). With \(Z=\sqrt{N/p}\ge p^{8\kappa}\), (4) now gives
\[
       \sum_e |x_e|\gg p^{-6\kappa}Z,\qquad
       \sum_{e\in T}|x_e|\ll p^{-7\kappa} Z .
\]
For the first use \(\max |x_e|\le8/\sqrt{pN}\). By the last bound in (6), the negative mass outside T is at least a constant times \(p^{-6\kappa}Z\) for large p. Set weight 1 on T, \(p^{-\kappa/2}\) on negative entries outside T, and zero elsewhere in this block. The resulting pairing is nonpositive because \(-6.5\kappa>-7\kappa\). We have not replaced signed entries by magnitudes on a smaller target.

Adding the costs proves the second line of (3). On each row or column the target count is at most \(|S|\); dense additions have weight at most \(p^{1-\kappa/2}\) in total, and the geometric additions have size \(O((\log p)p^{1/2+33\kappa})\). Together these prove the first line.

## 3. One mask, and binary rounding

The image under \(W\mapsto D[W]\) of the constraints in (3) is compact and convex. It meets the operator-norm ball of radius \(\varepsilon=C_0(\log p)^2p^{-\kappa/6}\) with a sufficiently large fixed \(C_0\). Otherwise strict real separation and normalization in dual norm give a C of nuclear norm 1 with \(\inf_W\langle C,D[W]\rangle>\varepsilon\), contrary to (3). The real dual norm equals nuclear norm by singular value decomposition, maximizing at a partial isometry. Thus one common fractional mask works for all vectors.

Independently retain each edge with its assigned probability. All targeted edges remain. For \(B_0=p^{1-\kappa/3}\) each row or column count Y satisfies \(\mathbb E2^Y\le e^{B_0}\), so with probability tending to one all degrees are \(\le2B_0\). For the rounding error M, entries are centered independent with \(|M_e|\le2/\sqrt p\) and each row and column variance sum is at most \(v=4p^{-\kappa/3}\). For each fixed integer k,
\[
                    \mathbb E\operatorname{tr}((MM^*)^k)
                            \ll_k p\,v^k.                              \tag{7}
\]
To see this, expand into closed bipartite walks of length 2k. Every edge must occur at least twice or its term vanishes. Group by equality pattern of the vertices (at most \((2k)^{2k}\) patterns). Keep the variance of each of the t edges of a spanning tree, using two occurrences there, and bound every other factor by \(2/\sqrt p\). Independence permits this even for two unconjugated occurrences. Drop distinctness when summing the resulting nonnegative majorants; sum leaves first to get at most \(p v^t(4/p)^{k-t}\le p v^k\) per pattern. This proves (7).

Take \(k>12/\kappa\) fixed. The probability of \(\|M\|_{\rm op}>p^{-\kappa/9}\) is \(O_k(p^{1-k\kappa/9})=o(1)\). Both degree and norm requirements are met by some outcome. The constants and logs in the two terms fit (1) for large p. Finally \(D(c)_{ji}=\chi^{j-i}(c)D(1)_{ji}\), and the factor is separated into unit phases. This proves (1) simultaneously for every c. ∎

## 4. Compatibility, and a barrier to a stronger reading

At \(p\parallel q,\ p\ge q^\Delta\) for fixed \(\Delta>0\), tensor the chosen local mask with the full other indices. The passive factor is unitary by CRT. On applying the binary conductor and order mask of R88a §2, the cost increases by \(q^{o(1)}\): a synchronized disjoint rectangle list acts contractively on operator norm by orthogonality of both lists of axes; sum with the indicated mixture coefficients. This conclusion only needs the mask decomposition, not the lower Gauss bound in that section. The degree fraction is \(O(p^{-\kappa/4})\). The graph can be chosen before either input vector and for both shifts \(h=\pm2\); the local c's are nonzero in either case. The old adaptive graph, if used, must be intersected just once and charged separately by its original bound. With the complete-sum and integrated energy inputs of R88a §5 one gains \(o(X)\) before dividing by \(L^2\). This is an alternative completion, not an additional saving on the same changed sample.

For fixed S, simultaneous means **all test vectors**, not all S with one graph. The graph is allowed its added edges. An arbitrary subset of those edges need not be small. The theorem does not prove an energy estimate for the original target, control the whole surviving matrix, or settle the outstanding signed gap-two criterion. It has no formal-verification or priority claim.
