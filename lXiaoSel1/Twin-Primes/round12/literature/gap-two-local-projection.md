# R12 / Sharp energy of the two-sided local polynomial approximation

**Status.** Paper derivation using classical Bombieri–Vinogradov and elementary Hilbert space arguments. The motivation is [the integer correction to field interpolation](../../round11/literature/integer-interpolation.md), not a claimed Lean proof of the statements below. In particular the source chain is OAI.NumberTheory.Transcendence.MixedTate.Interpolation.ArithmeticInterpolation.assembled, [openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1, CommonPeriodFields.lean:223–226](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/CommonPeriodFields.lean#L223-L233), applying Transfer.lean:290–307 to Sampling.assembled. The field quantifier of Spec.lean:55–68 does **not** hold here: the integer pair −m/2,(m+2)/2 has disjoint positive odd-prime valuations. We keep that relation throughout. The projection is our specialization of a classical local/divisor-sum method, not a novelty or solution claim.

## 1. Space and result

Write I for odd integers X<m≤2X, M=|I|=X/2+O(1), L=log X. The inner product is the sum on I divided by M (linear in the first slot). Use θ_a(m)=log(m+a) 1_{m+a prime}, a=0,2. Take B sufficiently large and fixed, and R=√X/L^B. Let 𝒟 be **any divisor-closed collection of odd squarefree d≤R containing 1**. The space V_𝒟 allows every complex linear combination of
\[
      \prod_{p\mid d} 1_{\{p\mid m+\sigma_p\}},\qquad
      d\in\mathcal D,\quad \sigma_p\in\{0,2\}.
\]
This includes tests using *both* sides together, with arbitrary coefficients even chosen after seeing the primes. It is **not** the space of all functions of the residues modulo d, nor the algebra generated without a cap on the resulting monomial modulus. Write P for empirical orthogonal projection onto V_𝒟. Set
\[
 h_{p,a}(m)=\frac{1-p\,1_{\{p\mid m+a\}}}{p-1},
 \qquad F_a(m)=2\sum_{d\in\mathcal D}\prod_{p\mid d} h_{p,a}(m).
\]
Uniformly in 𝒟, for each a,
\[
 \|P\theta_a-F_a\|_2\ll L^{-5},\quad
 \|P\theta_a\|_2^2=4\sum_{d\in\mathcal D}1/\varphi(d)+o(1),\quad
 \langle P\theta_0,P\theta_2\rangle
   =4\sum_{d\in\mathcal D}\mu(d)/\varphi(d)^2+o(1). \tag{1}
\]
In particular for the maximal family,
\[
 \|P\theta_a\|_2^2=2\log R+O(1),\quad
 \inf_{G\in V_\mathcal D}\|\theta_a-G\|_2^2
       =2(L-\log R)+O(1), \tag{2}
\]
and for smaller families the best squared error is at least this large up to O(1). Hence the largest possible fraction of squared norm captured here tends to **1/2**, not 1. This is an energy threshold on this space, not a bound on the proportion of primes or pairs.

For maximal 𝒟 write S=2∏_{p>2}(1−1/(p−1)²). Then
\[
 \frac1X\sum_{X<m\le2X}\theta_0(m)\theta_2(m)
 = S + \frac12\langle (1-P)\theta_0,(1-P)\theta_2\rangle+o(1). \tag{3}
\]
Thus it would suffice along unbounded X to bound the residual pairing below by −2S plus fixed positive slack. The missing signed estimate is **not** inferred from (1). In particular a residual correlation coefficient as small as a negative constant divided by L could already cancel the whole expected main term. Orthogonality to these functions cannot by itself rule that out.

## 2. The independent model and a relative norm bound

Use the product law where m is independently uniform modulo each involved odd prime. Its norm is denoted by ∥·∥₀. For each d, σ set
\[
 e_{d,\sigma}(m)=\prod_{p\mid d}\frac{1-p1_{\{p\mid m+\sigma_p\}}}{\sqrt{p-1}} .
\]
These span V_𝒟 by divisor closure. Distinct d give orthogonal blocks under the product law. Each block's Gram matrix is the tensor product over p|d of the two-by-two matrices with diagonal 1 and off-diagonal −1/(p−1); here 0 and −2 are distinct modulo every p. Its smallest eigenvalue is ≥∏_{2<p≤R}(1−1/(p−1))≫1/L by Mertens, since each factor divided by (1−1/p) is 1−1/(p−1)². In particular for G=Σ c_{d,σ} e_{d,σ},
\[
                \sum |c_{d,\sigma}|^2 \ll L\|G\|_0^2 . \tag{4}
\]
The model inner product is also the uniform inner product over a full common CRT period. Expand V_𝒟 in additive frequencies of reduced odd denominators ≤R, grouping equal frequencies. On passing to m=2t+1 the frequencies retain distinctness and spacing ≥R^−2. The geometric sum on M consecutive t has off-diagonal magnitude O(1/‖α−β‖); at each frequency the sum of these bounds is O(R² log(2R)) by spacing. Using 2|ab|≤|a|²+|b|², then the Hermitian operator norm, gives
\[
 |\langle F,G\rangle-\langle F,G\rangle_0|
 \ll (R^2 L/X)\|F\|_0\|G\|_0 \qquad(F,G\in V_\mathcal D). \tag{5}
\]
This proves relative control, not an entrywise estimate followed by a loss for the number of tests. It also makes the empirical representation injective for large X.

For each p the density relative to uniform of avoiding m+a≡0 is 1+h_{p,a}. In the model a prime-weight functional is thus integration against 2∏(1+h_{p,a}), the 2 accounting for parity. Its projection onto V_𝒟 is F_a: every missing product has a centred coordinate outside the support of any block that could pair with it. More explicitly, two products of centred coordinates are orthogonal whenever their supports differ. Also the model inner products of h_{p,a} with itself and h_{p,2−a} are respectively 1/(p−1) and −1/(p−1)². This gives the two main terms on the right of (1) in the model.

## 3. Arithmetic verification of the functional, including all coefficient losses

For odd t≤R let
\[
 E_t=\max_{a=0,2}\max_{(b,t)=1}
 \left|\sum_{\substack{m\in I\\m+a\equiv b\pmod t}}\theta_a(m)-2M/\varphi(t)\right|.
\]
The large primes are already odd; no factor two is lost in passing to I. By [Bombieri–Vinogradov as stated by Maynard, (1.2)](https://arxiv.org/pdf/2006.06572#page=2), applied at each common prefix endpoint comparable with X, partial summation with log, and the ordinary PNT with arbitrary log savings,
\[
 \sum_{t\le R,\ t\ {\rm odd}} E_t\ll X L^{-100},\qquad
 E_t\ll XL/t. \tag{6}
\]
For instance take B≥20 sufficiently larger than the exponent required for log saving 105 in the cited counting theorem. The second bound uses the elementary progression count and t/φ(t)≪L. Partial summation integrates the **sum** of endpoint discrepancies; no different cutoff per t is used.

For any d,σ expand e_{d,σ}. Its t|d term is ±t/√φ(d) times one CRT residue class. If that class forces a divisor of m+a, the θ_a contribution and the model contribution are both zero. Otherwise the model gives 2/φ(t) and the arithmetic error at most E_t/M. Consequently with Δ_{d,σ}=⟨θ_a,e_{d,σ}⟩−⟨F_a,e_{d,σ}⟩₀,
\[
 |\Delta_{d,\sigma}|\le\frac{\sum_{t\mid d}t E_t}{M\sqrt{\varphi(d)}}
 \ll\frac{L\tau(d)}{\sqrt{\varphi(d)}}.
\]
Multiply these two estimates, sum over the τ(d)=2^ω(d) choices of σ, and use d/φ(d)≪L:
\[
 \sum_{d,\sigma}|\Delta_{d,\sigma}|^2
 \ll L^2 \sum_{d\le R}\tau(d)^2\sum_{t\mid d,\ t\ {\rm odd}}(t/d) E_t/X
 \ll L^6\sum_{t\le R,\ t\text{ odd}}\tau(t)^2 E_t/X .
\]
Here Σ_{s≤R}τ(s)²/s≪L⁴. By Cauchy, (6), and Σ_{t≤R}τ(t)^4/t≪L^16, the final weighted sum without L⁶ is O(L^(-50+17/2)). These divisor estimates follow from τ^k≤τ_{2^k} by the threshold encoding in [R10 §3](../../round10/literature/determinant-two-liouville.md) and harmonic sums. By (4), for any G∈V_𝒟,
\[
 |\langle\theta_a,G\rangle-\langle F_a,G\rangle_0|
       \ll L^{-17}\|G\|_0 .
\]
Since ∥F_a∥₀≪√L, (5) and duality yield ∥Pθ_a−F_a∥₂≪L^−5. This proves (1) including the remainders after taking scalar products. The argument needs ordinary BV on reduced classes only; for these specific two labels even the nonzero discrepancies in the expansion are at single shifted residues.

## 4. Evaluation and scope

For odd squarefree d, Σ_{d≤R}1/φ(d)=(1/2)log R+O(1). To see this, the series of 1_{d odd} μ²(d)/φ(d) multiplied by d^(-s) and summed is ζ(1+s) times
\[
 (1-2^{-1-s})\prod_{p>2}(1+p^{-s}/(p-1))(1-p^{-1-s}).
\]
The latter product is absolutely convergent around s=0, has value 1/2 there, and its coefficients have finite absolute logarithmic moment. Convolution with 1/n proves the estimate. The crossed sum in (1) converges absolutely to S/2 before the factor 4. Partial summation of PNT gives ∥θ_a∥₂²=2L+O(1), establishing (2). Identity (3) follows from orthogonality and M/X=1/2+O(1/X). Proper prime powers contribute o(1) on the scale in (3) if replacing θ by Λ.

For literal degree D on primes p≤z take 𝒟={d odd squarefree: p|d⇒p≤z, ω(d)≤D}, requiring z^D≤R. Even if D varies, (1) applies without a dimension penalty. For fixed D, Σ_{d∈𝒟}1/φ(d)≪_D(1+log log z)^D by the exponential series, so the captured fraction in that case goes to zero. For a prescribed z but no fixed D, one must still obey the monomial modulus cap; nothing is asserted about a nonlinear decoder of the full small-prime pattern.

**Why the input matters.** This proof pays (5) on H=M≍X and (6) on the prime scale X. On an individual determinant row of length H≈X/(2BQ), (5) would instead cost R² log R/H after restricting to active primes, and (6) would require a separate arithmetic estimate for that row's progressions. Neither this proof nor the OpenAI integer analogy transfers that prime equidistribution to every short row.
