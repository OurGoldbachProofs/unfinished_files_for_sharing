# R7 / What the marked estimate pays about the **whole** small-prime pattern

**For independent paper review.** A consequence of the [checked coefficient criterion](type-ii-audit.md), not a claim to have proved its upstream preprint estimates. This is a joint signed-variation bound in the erased index and the entire small-prime part of the actual output, including repeated prime factors. It does not detect the absence of divisors up to a fixed power of X; the remaining gap to primality is essential.

## 1. Statement

Use one fixed exponent cell and one array j in [R6](../../round06/literature/third-integer-covariance.md). Write \(L=\log X,\ M_0=X/L,\ W=\exp(L^{.24})\), \(q\) a prime in the cell, \(X<qh\le2X\), \(n=qh+2,\ qh-1=bk\) with the entire selected prime part k removed. Write
\[
 \mu(q,h)=\xi_q(J_\gamma(h)-U_\gamma(h))B_j(qh-1),\quad
 m_K=\exp(-K\log(2)/2),\qquad |\xi_q|\le C.
\]
Use the exact bounded marks of [R6 normalization](../../round06/literature/third-integer-normalization.md). For any fixed \(A>0\) put
\[
 z=L^A,\qquad a_z(n)=\prod_{2<p\le z}p^{v_p(n)},\qquad
 V_*(z)=\prod_{2<p\le z}(1-1/(p-1))\asymp1/\log z .
\]
On our support n is odd. For any fixed \(\epsilon>0\), with K sufficiently large depending on the fixed setup, A and \(\epsilon\), then for all sufficiently large X,
\[
 \boxed{\displaystyle
 \sum_{b,\ell}\left|\sum_{q,h:\ b_j(qh-1)=b,\ a_z(n)=\ell}\mu(q,h)\right|
     \le \epsilon m_K M_0,}                                               \tag{1}
\]
and, at the **smaller natural scale of the sifted output**,
\[
 \boxed{\displaystyle
 \sum_b\left|\sum_{q,h:\ b_j(qh-1)=b,\ P^-(n)>z}\mu(q,h)\right|
     \le \epsilon m_K M_0 V_*(z).}                                        \tag{2}
\]
The b and \(\ell\) in (1) can thus be used jointly in an arbitrary bounded test, even selected from the data. There is no bound on the number of allowed patterns in the statement. Bounds (1) and (2) hold for all selectors common to the b's. Constants outside vanishing errors below will be uniform in K; otherwise choosing K after the approximation accuracies could invalidate the argument.

## 2. The positive comparison carrying the marks

For a fixed q put \(T=X/q\ge\sqrt X\). For \(z_0=X^{.01}\) or \(W\), let \(\mathcal R(h)\) be the Selberg square supported on divisors \(d\le z_0\) from primes \(z<p\le z_0\), sieving h alone:
\[
 \mathcal R(h)=\left(\sum_{d\mid h}\lambda_d\right)^2,\quad
 G=\sum_{d\le z_0}\prod_{p\mid d}\frac1{p-1},\quad
 \sum_{r\mid d,\ d\le z_0}\frac{\lambda_d}{d}
       =\frac{\mu_{\rm Mob}(r)}G\prod_{p\mid r}\frac1{p-1}.
\]
The r,d in these formulas are squarefree and on the indicated support. As in [R6 normalization §2](../../round06/literature/third-integer-normalization.md), \(\lambda_1=1, |\lambda_d|\le1,\sum_{d,e}\lambda_d\lambda_e/[d,e]=1/G\); \(G\asymp\log z_0/\log z\) by Mertens and retaining only primes through \(z_0^{1/8}\) for the lower bound (expected log divisor \(\le(.125+o(1))\log z_0\)). Thus \(1_{P^-(h)>z}\mathcal R(h)\ge1_{P^-(h)>z_0}\). The choice \(z_0=X^{.01}\) dominates J, while \(z_0=W\) with extra factor \(O(1/(LV(W)))\) dominates U. Here \(V(y)=\prod_{p\le y}(1-1/p)\).

Let \(P(n)\ge0\) be a polynomial in events \(d\mid n\), with odd \(d\le L^{D_0}\) supported on primes through z and total absolute coefficient mass at most \(L^{D_0}\); \(D_0\) is any fixed constant. Combine monomials by lcm first. In the comparison model h is a uniform unit at each prime \(p\le z\), independently including the corresponding higher digits, and \(n=qh+2\). Hence the odd-prime powers have probabilities \(\Pr(p^e\mid n)=1/\varphi(p^e)\), independently at distinct p. Write \(\mathbf E_*P\) for this expectation.

The bound needed below, for any prescribed fixed \(D_1>0\), is
\[
 \begin{split}
 \sum_{T<h\le 2T}1_{P^-(h)>z}\mathcal R(h)B_j(qh-1)P(qh+2)
 \le \frac{T V(z)}G \left((m_K+o(1))\mathbf E_*P+O_K(L^{-D_1})\right).       \tag{3}
 \end{split}
\]
Constants in the vanishing errors may also depend on \(A,D_0,D_1\). Here is a direct uniform proof, avoiding any independence assumption inside a true prime set.

First omit \(B_j\), and insert \(d'\mid qh-1\), with \(d'\) a product of any fixed number r of distinct group primes. These primes exceed z, are below both choices of \(z_0\), and are distinct from q. Replace \(1_{P^-(h)>z}\) by the two consecutive Bonferroni orders \(2\lceil\log L\rceil\) and the next odd order. Their main-term difference is smaller than every negative power of L even after expansion of P: ignoring incompatible odd moduli, the error is bounded by a fixed log power times \((\sum_{p\le z}1/p)^j/j!\) at the first omitted order j. Here \(\sum_{p\le z}1/p=O_A(\log\log L)\). For each modulus term the exact small-prime density is \(V(z)/\varphi(d)\) for \(d\mid n\). Indeed at each prime of d the solution for h is a unit; at all other small primes require a unit.

At larger primes the CRT main factor for \(\mathcal R\) is restricted to \(([e,f],d')=1\) because h cannot vanish at a prime dividing \(qh-1\). This changes \(1/G\) by at most
\(O(\prod_{p\le z_0}(1+3/p)\sum_{p\mid d'}1/p)\), smaller than every negative log power. The extra density is \(1/d'\). The rounding cost, even summed over all r-tuples, is \(O(X^{.02+o(1)})\): at most \(z_0^2\) pairs of square divisors, \(z^{O(\log L)}=X^{o(1)}\) small divisors, log-power coefficient mass from P and \(\exp(O_r(L^{.2}))\) choices for \(d'\). Consequently the joint factorial moments of the K group counts, under the nonnegative weight \(1_{P^-(h)>z}\mathcal R(h)P(qh+2)\) divided by \(T V(z)/G\), equal
\[
  \big((\log2)^r+o(1)\big)\mathbf E_*P+O_{D'}(L^{-D'})
\]
for every fixed total order r and every \(D'\). Distinct-prime harmonic products give the factor \((\log2)^r\); a repeated prime in such an expansion costs its squared reciprocal, negligible in these bands.

For \(\mathbf E_*P\ge L^{-D_1}\), normalize by total mass, taking \(D'\) larger, and apply the fixed-dimensional Poisson moment argument of R6 §2. The expectation of the bounded mark tends to \(m_K\), uniformly by applying the argument along every admissible sequence. For smaller expectation the degree-zero bound and \(\sup B_j=O_K(1)\) suffice. This proves (3).

Multiply by the indicated coefficients for J and U and sum over q, using \(\sum_q1/q=O(1)\). In both cases \(V(z)/G\ll1/\log z_0\). We obtain
\[
 \sum_{q,h}|\mu(q,h)|P(n)
 \ll_C M_0\left((m_K+o(1))\mathbf E_*P+O_K(L^{-D_1})\right).              \tag{4}
\]
The implicit leading constant is independent of K, z and the accuracies of the log-power polynomial. The small errors are not uniform if those parameters vary with X.

## 3. Remove all patterns of large product together

Choose fixed \(B>A\), ultimately sufficiently large. When \(a_z(n)>L^B\), the nonnegative polynomial
\[
 P(n)=\frac1{B\log L}\sum_{2<p\le z}\ \sum_{\substack{e\ge1\\p^e\le L^{B+A}}}
          (\log p)1_{p^e\mid n}
\]
is at least 1. If a single prime power is truncated, even that one prime already contributes \(B\log L\) to the numerator; otherwise this is the ordinary logarithm of the small-prime part. Its expectation is
\[
 \le\frac1{B\log L}\sum_{2<p\le z}\frac{p\log p}{(p-1)^2}\ll A/B.
\]
Use (4) to charge all omitted \(\ell>L^B\). This is \(O_C(A/B)m_KM_0+o_K(M_0)\), with the leading constant independent of K.

## 4. Pay the exact remaining patterns by a polynomially supported sieve

For each odd z-smooth \(\ell\le L^B\), the exact pattern is \(\ell\mid n\) and \(p\nmid n/\ell\) for all \(2<p\le z\). Conditional on \(\ell\mid n\), the events \(p\mid n/\ell\) in the model are independent with probabilities \(g_\ell(p)=1/p\) if \(p\mid\ell\), \(1/(p-1)\) otherwise. Write \(\pi_\ell=\Pr_*(a_z(n)=\ell)\); then \(\pi_1=V_*(z)\) and \(\sum_{\ell}\pi_\ell=1\).

We need a relative, not absolute, approximation. Split the odd primes into blocks \(z^{2^{-i-1}}<p\le z^{2^{-i}}\), \(i\ge0\), omitting empty blocks. In each the sum of the probabilities is uniformly bounded by some C' by Mertens, and the probability of no event is uniformly bounded below since each is at most \(1/2\). Take consecutive Bonferroni upper and lower polynomials \(U_i,L_i\) at orders \(2(J+i)\), \(2(J+i)+1\), respectively, for a large fixed integer J. With \(E_i\) the exact indicator in the block,
\[
 0\le\prod_i U_i-\prod_i E_i
 \le\sum_i(U_i-L_i)\prod_{j\ne i}U_j .
\]
This follows by telescoping and \(0\le E_i\le U_i\), even if \(L_i<0\). The expectation of each block gap is at most \((C')^{2(J+i)+1}/(2(J+i)+1)!\). By independence across blocks and the lower bound for their empty probabilities, the expectation of the right side is at most \(\eta_J\prod_i\mathbf E_*[E_i\mid\ell\mid n]\) in the conditional model, with \(\eta_J\to0\) uniformly in z and \(\ell\). Indeed the sum of relative gaps tends to zero and the product of one plus these gaps is bounded by the exponential of their sum.

Multiply the product upper and the displayed gap polynomial by \(1_{\ell\mid n}\); denote the resulting polynomials \(U_\ell^*,P_\ell^*\), zero if \(\ell\nmid n\). They use only divisibilities \(\ell d\mid n\), with \(d\le z^{\sum_{i\ge0}(2J+2i+1)2^{-i}}=z^{4J+6}\), because there is one squarefree selection per block. Coefficient masses are fixed log powers (at most one choice per d and block configuration, and only \(O(\log\log z+1)\) nonempty blocks). Moreover
\[
 0\le U_\ell^*-1_{a_z(n)=\ell}\le P_\ell^*,\qquad
 \mathbf E_*P_\ell^*\le\eta_J\pi_\ell.
\]
Apply (4) to all the nonnegative \(P_\ell^*\), choosing \(D_1>B+3\). The summed loss is \(O_C(\eta_J)m_K M_0+o_K(M_0)\), and the loss for \(\ell=1\) alone is \(O_C(\eta_J)m_K M_0 V_*(z)+o_K(M_0V_*(z))\).

Finally every event \(\ell d\mid qh+2\) in the upper polynomials is a condition on the residue pair \((q,h)\) to a fixed log-power modulus. The [sharp erased-fiber estimate](../literature/sharp-erased-fiber-tests.md) bounds the b-sum of the absolute signed contributions at every prescribed log saving; equivalently, split the pair into log-power-many classes and use the character-twisted coefficient test with a phase for each b. All moduli, pattern counts and coefficient costs are fixed log powers, so their entire contribution is \(o_K(M_0V_*(z))\) after requesting the corresponding accuracy and taking K sufficiently large. Choose B and J to make the two approximation losses fit \(\epsilon\), then the accuracy, K and bands, then X. This gives (1)–(2) simultaneously.

**Limit of the result.** Taking the sieve up to \(L^A\) does not sift up to \(X^c\) even for tiny fixed c. Weighting the zero pattern by its inverse natural density costs \(O(\log z)\), while the actual prime weight is of order L. The proof pays arbitrary dependence on the small-prime pattern jointly with b, not the remaining signed correlation with primes on the unsieved part.
