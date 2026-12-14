# R87s · A product restriction that survives square and cube fibres

**Auxiliary paper calculation.** This changes the estimator in [R87a](../lead/matching.md) and [the all-interval calculation](../../community/batch28/matching-cdf.md). It does not improve the sharp price for their **full** product rule. It preserves a single exact product constraint on a specified subgroup throughout a sampled permutation, with unrestricted random bijections only inside the restriction fibres. It is not cheaper than fully unrestricted permutations. This is not an upper estimate on a genuine prime correlation.

## 1. Rule and price

Use the notation \(U,M,A,C,E,m_{\chi,\xi},b_E\) of [matching-cdf §1](../../community/batch28/matching-cdf.md); in particular the projective cost is \(q^{o(1)}\), an optional graph is cut last, and equality \(\chi=\xi\) is masked out for the interval version. For a prime power \(P=p^a\parallel q\) choose:
* \(J_P=U_P\) if \(a=1\);
* for odd p and \(a\ge2\), put \(h=\lceil a/2\rceil\), \(N_P=1+p^h\mathbb Z/P\mathbb Z\), and let \(J_P\) be the product of \(N_P\) and the \(p-1\) roots \(\zeta^{p-1}=1\) in \(U_P\), one per nonzero residue modulo p by simple lifting;
* for \(p=2,\ a\ge2\), take only \(N_P\) with the same h.

Put \(J=\prod J_P\subset U,\ D=|J|,\ l=M/D\). Then \(D\ge q^{1/2-o(1)}\). For odd square-free and odd cube-free q we keep the whole group. At \(p^3\) we keep \(p(p-1)\) of the \(p^2(p-1)\) possible labels, in the sense of D classes rather than M. The following random rule applies at any q.

Draw \(\eta\) uniformly in \(\widehat J\). For each \(\alpha\in\widehat J\), independently choose a uniform bijection of the l characters restricting to \(\alpha\) with the l characters restricting to \(\eta\bar\alpha\). These sizes follow from the elementary finite abelian character extension theorem (or extend one cyclic generator at a time, choosing an appropriate root). Together these maps give one permutation \(\pi\) with
\[
             (\chi\pi(\chi))|_J=\eta \quad\text{for every }\chi.
\]
For \(k\ne0\), write
\[
 D_{\xi\chi}(k)=\frac1M\sum_{u\in U}(\chi\bar\xi)(u)e_q(-ku),\quad
 W_{\chi\xi}(k)=m_{\chi,\xi}\,a_\chi\overline{c_\xi}D_{\xi\chi}(k),\quad
 Y(k)=M\sum_\chi W_{\chi,\pi(\chi)}(k).
\]
Then, with \(g=(k,q)\),
\[
 \mathbb E Y(k)=\sum_{\chi,\xi}W_{\chi\xi}(k),\qquad
 \boxed{\mathbb E|Y(k)|^2\le q^{1/2+o(1)}g\,E^2.}                   \tag{1}
\]
Each entry has selection probability \(1/(Dl)=1/M\). We prove the second moment below. One permutation uses only M selected pairs. This says nothing about efficient computation of their complete Gauss coefficients or of optimal denominator sampling weights.

## 2. The conditional mean

Write \(S_\eta(k)=\sum_{(\chi\xi)|_J=\eta}W_{\chi\xi}(k)\), so \(\mathbb E[Y(k)\mid\eta]=D S_\eta(k)\). Before masking, orthogonality on J gives
\[
 D\sum_\eta|S_\eta(k)|^2
     =D\,\mathbb E_{z\in J}
        \left|\sum_{v\in U}e_q(-kvz)A(vz^2)\bar C(v)\right|^2.       \tag{2}
\]
We bound the right side by \(q^{1/2+o(1)}\sqrt g\,E^2\). In the square take two coordinates \(v,v'\). At odd \(P=p^a,\ a\ge2\), separate \(v=v'\bmod p\) from \(v\ne v'\bmod p\).

**Near part.** Enlarging to equality modulo p (already the definition here), the slice bound in R87a §1 gives factor \(2/(p-1)\) before multiplication by \(|J_P|\): reduction of \(J_P\) to \(U_p\) is uniform and squaring has at most two preimages. This bound uses only absolute values after treating all other operator factors. The resulting local price is \(2p^{\lfloor a/2\rfloor}\).

**Far part, \(p\nmid k\).** Write \(\kappa=k(q/P)^{-1}\bmod P\), a unit. On the far subspace the local operator is the average of the contractions
\[
 (K_\zeta F)(v,v')=\mathbb E_{n\in N_P}
    e_P(-\kappa(v-v')\zeta n) F(v\zeta^2 n^2,v'\zeta^2 n^2).
\]
In fact its norm is at most \(1/(p-1)\), not just \(1/\sqrt{p-1}\). For \(n_0\in N_P\), evaluating this expression at \(vn_0^2,v'n_0^2\) and changing \(n\mapsto n_0 n\) gives
\[
 (K_\zeta F)(vn_0^2,v'n_0^2)
     =e_P(-\kappa(v-v')\zeta(n_0-1))(K_\zeta F)(v,v').
\]
Here \((n_0-1)(n-1)=0\bmod P\) since \(2h\ge a\). Average the inner product of two such outputs over \(n_0\), using invariance of the domain. At each pair \((v,v')\) its multiplier averages to zero for distinct \(\zeta,\zeta'\), since their difference and \(v-v'\) are units and \(a-h\ge1\). Thus the ranges are pairwise orthogonal. The adjoint is the same form with \(-\kappa,\zeta^{-1}\), by changing \(\zeta n\) to its inverse; its ranges are pairwise orthogonal too. The unnormalized sum has norm at most 1 by applying the contractions on the mutually orthogonal adjoint ranges and using orthogonality again at the output. Multiplication by \(|J_P|\) after averaging therefore costs only \(p^{\lfloor a/2\rfloor}\).

**When \(p\mid k\).** One must not pay p for each such prime and then take a frequency harmonic sum with a full gcd on the norm. If \(v_p(k)<a-h\), the same argument still gives \(1/(p-1)\). If \(v_p(k)\ge a-h\), use the trivial price \(|J_P|\). For \(a\ge4\) it is \(\le p^{a/2}p^{v_p(k)/2}\); for \(a=3\) the same holds. For \(a=2\), \(J_P=U_P\) and the full-group estimate from matching-cdf §1 gives \(O(p^{a/2}p^{\min(v_p(k),a)/2})\) after multiplying by \(|J_P|\). Explicitly the far adjoint-product bound on units has norm-squared \(O(p^{-(2-\min(v_p(k),2))})\) for the original operator. This handles even multiples of q at nonzero k.

At a single odd prime \(a=1\) use the same full-group estimate, i.e. \(O(\sqrt p\,\sqrt{(k,p)})\) including \(|J_P|\). At 2 the whole \(|J_P|\) is at most \(\sqrt P\) for \(a\ge2\) and 1 at \(a=1\); the trivial contraction suffices.

These costs multiply: fix the near coordinates and their z, apply the operator bounds on the tensor of the other coordinates, then use the two slice norms exactly as in R87a §1. Simultaneous reductions modulo the product of the near primes are uniform and have at most \(2^{\omega(q)}\) square roots. There are only \(2^{\omega(q)}\) choices of near primes. This proves the claimed bound on (2). Projectively separable masks preserve it up to \(q^{o(1)}\) by the triangle inequality over \(\eta\).

For an additional graph deletion with the stated budget, each restricted class consists of l full product classes. Cauchy over those classes gives \(D\sum_\eta|S_\eta^{\rm graph}(k)|^2\le M\sum_\psi |S_\psi^{\rm graph}(k)|^2\). The full graph term of matching-cdf (2) therefore suffices, with the weaker factor g. This is the conditional-mean part of (1).

## 3. Variation inside each fibre and the whole curve

For \(l=1\) the conditional variance vanishes. Otherwise, in an \(l\times l\) block B the variance of the sum along a uniform permutation is at most \(\sum|B_{ij}|^2/(l-1)\). Indeed double-center the matrix, which removes a constant from the sampled sum and decreases its squared Frobenius norm. For the centered matrix, expanding the squared modulus gives contributions \(1/l\) and \(1/(l(l-1))\) times its squared norm, respectively. Add the independent variances in a fixed \(\eta\) and then average \(\eta\). Each pair occurs in the conditional support for exactly one \(\eta\). Hence
\[
 \mathbb E\operatorname{Var}(Y(k)\mid\eta)
 \le \frac{M^2}{D(l-1)}\sum_{\chi,\xi}|W_{\chi\xi}(k)|^2
 \le \frac{qg}{D(l-1)} E^2\le \frac{2qg}{M} E^2 ,
\]
using \(|D_{\xi\chi}(k)|\le\sqrt{qg}/M\) as in matching-cdf. This proves (1), without assuming independence of different entries of a permutation.

Take the same permutation at all nonzero frequencies and throughout each original \(\beta\)-interval. The diagonal mask gives \(Y(0)=0\) identically. Thus the Fourier argument of matching-cdf §1 gives for the cumulative complex mass \(Y_{\rm cum}(t)\) of this sampled row
\[
 (\mathbb E\sup_t |Y_{\rm cum}(t)|^2)^{1/2}
 \ll q^{1/4+o(1)} E
        \sum_{1\le j\le q/2}\frac{\sqrt{(j,q)}}j
 \le q^{1/4+o(1)} E.
\]
Here each sampled term is the original numerator-character product divided by M, with the sampling multiplier M. Integrate using Minkowski. The denominator sampling and independent symmetrization in matching-cdf §3 now use \(\lceil Q^{1/2+\delta}\rceil\) draws on **every** dyadic denominator block, even one containing cubes, with the same \(X^{-.155\delta+o(1)}\) normalized RMS error under the same inputs. This saves samples by relaxing the exact symmetry, not by improving its fully constrained price.

## 4. Finite lower bound for this rule

Use the Hermitian vectors of matching-cdf §2 over an odd prime power \(p^a,\ a\ge2\), with the primitive/even quotient masks there. At \(z\in J_P\) the nonzero conditional cosine transform occurs exactly on \(z=\pm1\bmod p\): the lift sum otherwise vanishes. On these two classes \(z=\pm1\bmod p^h\), so \((z\mp1)^2=0\bmod p^a\) and the transform is \(1/2\). It is real and invariant under inversion, hence so are its conditional cosine coefficients in the sense of real values. Their squares sum to \(1/(2(p-1))\) by Plancherel. The real conditional mean already has variance
\[
       \frac{D}{2(p-1)}-\frac14=\frac{p^{\lfloor a/2\rfloor}}2-\frac14 .
\]
This is a lower bound on total variance, not an equality assertion for the internal permutation contribution. In particular even a full real-curve test still costs square-root order in the worst case at prime squares. At prime cubes this conditional variance is of order p rather than \(p^2\), but only for a product specified modulo restriction to J. The masks, vectors and the resulting sharpness example are **not** prime transforms. ∎
