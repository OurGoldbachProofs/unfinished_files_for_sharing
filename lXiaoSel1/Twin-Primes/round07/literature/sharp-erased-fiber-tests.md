# R7 / Maximal erased-fiber cancellation under adaptive sharp cuts and residues

**Paper consequence for independent checking.** This strengthens the conditional-mean part of [R6](../../round06/literature/third-integer-covariance.md), using the same OpenAI manuscript's analytic inputs. No pointwise assertion on a single fiber, no estimate on the remaining within-part covariance, no GRH or Artin assumption. The argument uses a twist of the scalar criterion, not a claim that primality is invariant under insertion of marks.

## 1. Notation and statement

Use one fixed exponent cell of R6, \(m=qh\in(X,2X]\), \(q\) a prime in the cell and \(\alpha_\gamma(h)\) the two-shell-minus-proxy coefficient. Put \(L=\log X\). Fix one array j and write
\[
 t=qh-1=bk,\qquad
 k=\prod_{p\in\cup_i G_{ji}}p^{v_p(t)},\qquad b=t/k,
 \qquad B_j(t)=\prod_i \frac{\omega_{ji}(t)2^{1-\omega_{ji}(t)}}{V_{ji}} .
\]
Every selected prime in k is \(>\exp(L^{.1})\). Let \(\xi_q\) be any real or complex selector of modulus at most a fixed C. Fix \(A,E>0\) before choosing the number K of bands.

For each b choose **independently and even from the data** up to \(L^E\) tests \(R_{b,r}\). A test consists of three ordinary interval restrictions on q, h, k (each can be omitted, intervals can be singletons), and one restriction that the residue triple \((q,h,k)\bmod d\) lies in a chosen subset, for some integer \(1\le d\le L^E\). Both d and the subset can depend on b and r. Tests can overlap. Then for sufficiently large fixed K, independent of the band exponents but depending on the fixed setup and accuracies,
\[
 \boxed{\displaystyle
 \sum_b\sum_r\left|\sum_{\substack{q,h:\ b_j(qh-1)=b\\
                         (q,h,k)\in R_{b,r}}}
      \xi_q\alpha_\gamma(h) B_j(qh-1)\right|
 \ll_{A,E} XL^{-A}.}                                               \tag{1}
\]
All summands respect the original cell and product cut. Constants can also depend on C, the fixed cell and the fixed band choices. The selector \(\xi_q\) is common to all b. The statement does not authorize a separate arbitrary selector \(\xi_{q,b}\). Neither an exponential number of strata nor an interval union of unbounded complexity is included.

## 2. Uniform power twists

Pin: [OpenAI Artin manuscript, lines 99–122, coefficient criterion](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/build/sections/08-type-ii.tex#L99-L122). The proof of [R6 (4)](../../round06/literature/third-integer-covariance.md), using [source lines 454–526](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/build/sections/08-type-ii.tex#L454-L526), is uniform for the modified h coefficient
\[
 \alpha_\gamma(h)\,h^{i\tau}\,1_{h\equiv r \pmod d},\qquad
 |\tau|\le X^2/2,\quad d\le L^{E'}
\]
for any fixed \(E'\). Indeed h on the support has no prime factor below \(W=\exp(L^{.24})\), so nonunit classes vanish and the remaining indicator is an average of Dirichlet characters with absolute coefficient sum 1. Multiplication into the character of the scalar criterion increases its modulus by at most \(L^{E'}\). For every frequency \(|u|\le 2H_1 H_2 L^B\) tested there, \(|u+\tau|<X^2\) eventually since \(H_1 H_2\asymp X\). Use the low-frequency proof if the shifted frequency has modulus at most \(L^{B_2}\), and the long-prime and proxy bounds otherwise, with \(B_2\) chosen as in R6. This checks the actual requirement; the bare low-frequency Siegel--Walfisz estimate alone would not suffice. The source criterion is applied **after** this uniform check. The q coefficient may contain any unit phase and residue restriction without a character hypothesis.

Consequently the erased-test estimate [R6 (5)](../../round06/literature/third-integer-covariance.md) holds with an arbitrary prescribed log saving, these extra coefficients and any bounded \(F(b)\). For a specified accuracy use relative q cells \(1+L^{-R}\) with R sufficiently large to absorb the product cutoff error and increase the requested rectangle accuracy accordingly. Every later loss will be a **fixed** log power chosen before K.

## 3. A residue on k, including noninvertible b

Let \(g=g_d(b)=\prod_{p\mid d}p^{v_p(b)}\). It is also the complete d-prime part of \(qh-1\), since \((k,d)=1\) for large X. For any fixed \(B_*>0\), discard pairs for which \(g_d(b)>L^{B_*}\) for some \(d\le L^E\). The number discarded is
\[
 \ll X\sum_{d\le L^E}\!
      \sum_{\substack{g>L^{B_*}\\p\mid g\Rightarrow p\mid d}}\frac1g
 \ll X L^{-B_*/2+3E}.
\]
Indeed there are at most \(2X/g\) positive t up to \(2X\) divisible by g, and at most a bounded number of q for each \(t+1\) by \(q>X^a\). Rankin at \(1/2\) gives a product \(\prod_{p\mid d}(1-p^{-1/2})^{-1}\le4^{\omega(d)}\le d^2\). The discarded condition depends on b alone, so it can equally be inserted as a factor of F in the tests. Taking \(B_*>2(A+4E+5)\) covers even the \(L^E\) repetition cost in (1), since the original marks and coefficients are bounded.

For the rest, split according to \(g\le L^{B_*}\), \(d\le L^E\), and the two residues of q and h modulo \(gd\). These are only polynomially many logarithmic choices. If \(g\mid qh-1\), the class of \((qh-1)/g\bmod d\) is known; otherwise the term is absent. The class of k is
\[
 k\equiv ((qh-1)/g)\,(b/g)^{-1}\pmod d.
\]
The inverse now exists. Hence any specified subset of the residue triples is tested by a bounded function of b on each split. This avoids incorrectly dividing by b when it shares prime factors with d. The cost \(E'=B_*+E\) in §2 remains fixed.

## 4. Exact interval endpoints with one common Mellin truncation

Choose phases outside the innermost sum of (1) to realize the absolute values. Enumerate the r positions, filling missing positions by zero. After the residue split in §3 it remains to impose interval endpoints that depend on b. For example, \(k\le T_b\) means exactly
\[
 qh\le b\lfloor T_b\rfloor+1.
\]
The right side is an integer; clip it to \([0,\lfloor2X\rfloor]\). Similarly the restrictions on q and h are integer thresholds on the variables themselves. Splitting intervals as differences of initial intervals, there are at most eight products of three threshold tests. For a positive integer \(y\le2X\) and an integer threshold \(0\le J\le2X\), write \(\lambda=1/L,\ U=X^{3/2}\). The truncated step identity is
\[
 1_{y\le J}=\frac1{2\pi}\int_{-U}^{U}
   \frac{((J+1/2)/y)^{\lambda+iv}}{\lambda+iv}\,dv+O(X^{-1/2}).       \tag{2}
\]
Indeed inversion of \(e^{-\lambda s}1_{s>0}\) at \(s=\log((J+1/2)/y)\) gives the full integral after multiplication by \(e^{\lambda s}\). Integration by parts on each omitted tail bounds the error by \(O(e^{\lambda s}/(U|s|))\). The half-integer gap gives \(|s|\gg1/X\), and \(e^{\lambda s}\ll1\).

For \(y=q,h,qh\) multiply (2). All factors of \((J_b+1/2)^{\lambda+iv}\), including the b-dependent phases and residue choices, enter F with bounded modulus, and the integrated kernel has absolute cost \(O(L^3)\). The q factors are allowed in the arbitrary selector. The h factors give \(h^{-2\lambda-i(v_h+v_{qh})}\) with \(|v_h+v_{qh}|\le2X^{3/2}<X^2/2\); \(h^{-2\lambda}\) may be inserted by partial summation on the h dyad using the uniform interval form of §2. Missing cuts can be treated by a full endpoint. Thus the signed part is controlled with any fixed log accuracy after allowing for the polynomial number of choices. The pointwise error of the product is \(O(X^{-1/2})\), because each truncated factor itself is bounded by (2). It costs \(X^{1/2}L^{O_{A,E}(1)}\) overall: the number of original pairs \(q,h\) is \(O(X)\) by prime harmonic measure. This proves (1).

## 5. Meaning for the open statistic

In [the R6 covariance](../../round06/literature/third-integer-covariance.md), one may now stratify each erased fiber according to **any partition of the stated complexity** and subtract the actual weighted prime-label mean on each stratum, retaining the same overall signed residual up to \(O_A(X L^{-A})\). The means are \(O(L)\), harmless in (1). For example, for each b one can choose a different partition of the k range into relative widths \(L^{-B}\), with \(O(L^{B+1})\) cells since \(k\le2X\); q and h may be partitioned too. One may even choose strata using the observed output distribution or its quantiles. No estimate transferring the *full* prime predicate is inferred.

In particular a possible solution now has the following exact obligation. For nonnegative weights \(w_{ij}\) and signs \(s_i\) of R6, let \(\widehat z_i\) be any bounded-by-\(2L\) predictor constant on the permitted strata, depending on the array j. Then (6) in R6 also holds with covariance numerator replaced by
\[
 \sum_{j,i}w_{ij}s_i\big(\theta(qh+2)-\widehat z_i\big).
\]
A small enough **signed** error at this point would be sufficient. The result above shows why dependence on a coarsened marked multiplier is already paid, but does not bound this error when primality varies rapidly within a stratum. The [Boolean witness](covariance-witness.md) passes all these projections for the same reason as §2.3 there: (1) is uniform in the choice of bounded tests. Reclassifying one erased fiber into many visible bins does not itself reduce the required genuine correlation.
