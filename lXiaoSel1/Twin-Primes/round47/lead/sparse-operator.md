# R47 · Sparse prime sets in the list operator

**Scope and precise dependency.** This is a proof-level modification, **not** a statement quoted from [Hughes, arXiv:2612.15815v1, §§4–7](https://arxiv.org/html/2612.15815v1#S4). Equation, lemma and section references below are to that fixed version. The dense-band theorem alone is not used to infer the sparse bound. This note concerns its model moment only; the arithmetic transfer and application are separate.

## 1. Parameters and conclusion

Keep the data and definitions in §4 through (4.4) and the moment \(M_R\) immediately after it. Thus \(L=\log x\), \(c=2,\ \vartheta=.10,\ \kappa=.05\). Take a fixed \(K>10000\), \(E_*=.12K+150,\ A_0=K+E_*+10\),
\[
 J=\lfloor L^{.32}\rfloor,\qquad R=\lceil L^{.47}\rceil .
\]
These J,R **replace** the choices in the opening paragraph of the source §8. Let \(\mathfrak f\) exceed all fixed powers of L, with \(\log\mathfrak f\le L^\kappa\). The K separated logarithmic bands obey \(w_1\ge\log\mathfrak f,\ w_{i+1}\ge16w_i,\ 2w_K\le L^\vartheta\). In band i use **any subset** of its primes with
\[
             V_i=\sum_{p\ {\rm retained\ in}\ i}1/p\ \ge L^{-b},
               \qquad b=.005 .
\]
Only retained primes are used throughout, including in the second goodness test (4.3), the lists, and the product space. Keep \(Y\gg\mathfrak f,\ \log Y\ll_K L^\vartheta\), and all other conditions of the source model. The zero case when a list cannot be formed is harmless.

Then
\[
                   M_R^{1/(2R)}\le L^{-E_*}.                           \tag{1}
\]
The same bound holds for the version of the moment with the same specified list G on **both ends** (diagonal in G), with the extra factor \(\|\mathbf u_G\|^{1/R}\) on the right. More importantly the moments so rooted **sum** to at most \(L^{-2R E_*}\), without paying a count of lists. No equality of this sum with the unrestricted moment and no saving on summing mixed G,G' entries is asserted. These are bounds for sufficiently large x, uniform in the retained sets and the model data.

## 2. Tensor decomposition and the sector with no changes

Write \(P_0=\prod_i\max(1,V_i^{-1})\le L^{bK}\); this is a loss **per operator norm**, not a constant independent of x. With the new prime sets let \(\nu_i(p)=1/((p+1)V_i)\), \(m(a)=\prod_i\nu_i(a_i)\) for one retained prime per band. We have
\[
 \sum_p\nu_i(p)\le1,\qquad \max_{i,p}\nu_i(p)\le L^b/\mathfrak f .
\]
In [§5](https://arxiv.org/html/2612.15815v1#S5) the projectors, elementary tensor isometries and the decomposition (5.2) are algebraic. The vacuum start bound of Lemma 25 uses exactly the first inequality above: the squared norm summed over all unordered G is bounded by \(\prod_i(\sum_p\nu_i(p))^{J+1}\). Each operation changes at most K registers; hence (5.3)–(5.6) still hold with sector cutoff \(B=KR\). In particular it suffices to bound the sum of the norms for the \(4^K\) pairs of subsets of the K indices, a fixed number. None of this takes a uniform lower bound independent of x for \(V_i\).

For the pair of empty subsets use the proof of [Lemma 26](https://arxiv.org/html/2612.15815v1#S6). Here are the two changes and the intervening estimate. The order-of-lists isometry leaves the factors \(\sqrt{m(a)m(a')}\) in the replaced positions. On adjoining the possible coincidences, the two diagonal weights \(\sqrt{Y m(a)}\) and \(\sqrt{Y m(a')}\) at the display before the integer Fourier transform cost \(\ll P_0\) **in product** since the two arguments have size \(\asymp Y\). Their representations are unique. The lattice for a fixed shared product D has not changed: the first goodness condition gives reduced-coordinate lengths \(A',B'\) as in (6.1). After the Fourier transform one obtains the same minor-arc norm: the matrix with determinant phase factors into two one-dimensional bilinear phases, with normalized squared one-dimensional norm
\[
 \ll d^{-1}+Y^{-.1}\log(2Y)+d\log(2d)/Y
 \ll L^{\vartheta-A_0}+Y^{-.1}\log(2Y).
\]
Here \(L^{A_0}<d\le\lceil Y/L^{A_0}\rceil\) is the approximating denominator after inserting the smooth Fourier cutoff as in Lemma 26. Fixed arbitrarily high decay is available before paying \(P_0\). Restriction to a subset of the possible integers a is a contraction. Removing the coincidences again costs \(\ll_K(1+L^{3A_0})L^b/\mathfrak f\) by the two weighted Schur sums at the end of the proof, since at least one prime is prescribed under a \(\nu_i\) sum. Thus the whole contribution is
\[
                \ll_K P_0 L^{\vartheta-A_0}+O_{K,A}(L^{-A})
\]
for every fixed A. The denominator estimate and decay use that \(\mathfrak f\) grows faster than any power of L.

## 3. Nonempty changes

The pricing of [Lemma 27, (7.2)](https://arxiv.org/html/2612.15815v1#S7) is essential. In the forward Schur sum the explicit factor besides the omission probability \((J+1)^{-K}\) is \(\prod_{i\in I} V_i^{-1}\), at most \(P_0\); all other prime sums are with masses \(\nu_i\). In the backward sum the analogous multiplier for the outgoing set is also at most \(P_0\). We bound *both* by \(P_0\), including when one is empty.

For clarity the estimates after division by \(P_0\) are as follows. For an empty constrained set the raw sum is \(O(1)\) by (4.2) and total masses at most one. For nonempty I, fix the unconstrained coordinates and a prime from the excited set at \(i_*=\max I\), at most B choices. The prescribed projective line fixes the residue of the free integer in the determinant equation, since the shared and excited primes are disjoint. For a nonexceptional unconstrained product, the two possible approximations to the same residue would force two different products in (4.3) within \(32e^{-w_{i_*}}\) in that test, against its separation \(100e^{-w_{i_*}}\). So the product of shared and lower constrained primes is fixed. Its factorization fixes the omission and the remaining constrained entries. Only (4.2)'s bounded multiplicity remains, yielding \(O(B(J+1)^{-K})\). For the exceptional choices use (4.3)'s weight \(1/(pV_i)\ge\nu_i(p)\), total exceptional mass \(\le\mathfrak f^{-1/4}\), and the trivial \(B^K\) choices. Thus the nonempty raw sum costs
\[
                  O_K(B(J+1)^{-K}+B^K\mathfrak f^{-1/4}).
\]
For the comparison term the corresponding empty-set bound is \(O(L^{3A_0})\) by (4.2) and the arc measure. For a nonempty set the invertible matrix in (6.1) converts the prescribed line to one linear condition at the excited prime \(p_*\). It leaves \(O(A'B'/p_*+\max(A',B'))\) lattice points, so that the normalized comparison sum is
\[
             O_K(B^K L^{3A_0}(\mathfrak f^{-1}+Y^{-.1})).
\]
The backward estimates are the same with the outgoing set instead. At least one set is nonempty. Taking the geometric mean of each pair of Schur bounds, and restoring \(P_0\), gives for each nontrivial sector
\[
            \ll_K P_0\sqrt{B(J+1)^{-K}}+O_{K,A}(L^{-A}).
\]
This is not a uniform estimate for arbitrarily small positive \(V_i\): the loss from (7.2) cannot be silently removed.

Finally sum these norm bounds and the empty-sector bound. Besides arbitrarily small terms the exponents of L are at most
\[
       bK+\vartheta-A_0,\qquad bK+.235-.16K.
\]
Each is strictly less than \(-E_*\) for \(K>10000\). With fixed K all constants are absorbed by the slack. Now (5.4) gives (1), also for each root vector separately before summing its squared norm. For the arithmetic transfer the relevant size inequalities are \(J L^\vartheta/R\ll L^{-.05}\), \(R L^\vartheta\ll L^{.57}\), and \(R J L^\vartheta\ll L^{.89}\); they do not require \(J=L^\kappa\). Growth of the list normalizations adds at most \(O_K(RJ\log L)=o(L)\) in logarithmic absolute mass.
