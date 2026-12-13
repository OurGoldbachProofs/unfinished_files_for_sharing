# Seven research questions, NOT seven proved lemmas

These B cards remain outside the ordinary proof queue. They are conjectural local targets, not assertions of novelty, public assignments, settled theorems, or an implication that any solver must establish the conjecture. No computational sample alone can establish a statement about unbounded X. A useful negative result must respect the specified genuine coefficients or explicitly delimit a weaker method that fails.

**Common notation.** X runs through positive integers tending to infinity; I=(X,2X]∩ℕ, n=m+2, L=log X, S=2∏_{p>2}(1−1/(p−1)²), M₀=X/L, H=SX/L². B(X) counts m∈I with m,n prime. Ω counts factors with multiplicity, λ=(−1)^Ω, μ is Möbius, P⁻ is least prime factor (infinity at 1), R_a={m∈I:P⁻(m)>X^a}. M(f)=Σ_I f, N(f)=Σ_I f(m)1_{n prime}; a set denotes its indicator. Use T_a=N(R_a), D_a=N(λ1_{R_a}). Supplied intermediate coefficients below are **dependencies of the application**, not assumed cancellation of the object in the question. A bound on an unbounded subsequence must hold jointly with any other subsequence input, not on two unrelated subsequences.

## ZB · A genuine primitive-conductor slice, not a height average

For this card replace X by N, set L=log N, Y=N+2, j=⌊L/log L⌋. Define
\[
 K_N(s)=\frac{N^s-N^{s/100}}{s(1+s/L)^{j+1}},\quad
 A_f=\sum_{\substack{k\le Y,\ k\ {\rm odd}\\ f\mid k}}
       \frac{\mu(k)\log(Y/k)}{\varphi(k)} .
\]
For odd squarefree \(N^{2/3}<f\le N^{3/4}\), sum over primitive characters ψ modulo f of order greater than L/(5 log L). Retain zeros ρ=β+iγ of L(s,ψ) with multiplicity, .37<β<.74, |γ|≤L^{7/4}. Is
\[
 \operatorname{Re}\sum_f A_f\sum_\psi\overline{\psi(-2)}
                   \sum_{\rho} K_N(\rho)=o(N)\ ?
\]
Do not replace f by k, discard lifts, use GRH silently, or average −2 over shifts. 

**Attack.** Open A_f and use primitive orthogonality before taking absolute values; split k/f into dyads and keep the same induced contribution for all copies of a primitive character. An alternative is a bilinear estimate for the character-weighted zero trace after Mellin inversion, carrying the corrections at primes dividing k/f. **Milestone**: a power or logarithmic saving against N after summing all copies on a fixed positive-width subinterval, or a theorem conditional on one named density input with exact remaining loss. **Use**: the Turán correction, before its minus sign, needs to be below (S−η)N. This would remove only this band; its complement still needs the sign. Source map: R13 correlation §§1–4; ZA is a finite audit for the grouping, not an estimate for these zeros.

## HB · A moving determinant-two block of the double-long Möbius sum

Fix any real nonnegative smooth V compactly supported in (1,2) with integral one. Let B,Q run over coprime odd integers with \(X^{2/5}<B,Q\le X^{9/20}\). Let d,e be positive odd integers with \(Bd\in I,\ Qe-Bd=2\). Is
\[
 \sum_{B,Q}\log B\log Q \sum_{d,e}
       V(Bd/X)\mu(d)\mu(e)=o(X)
\]
as X tends to infinity? There is **no** presieve here and no prime restriction on B,Q. The logarithms sit on the complementary factors. Neither the absolute sum of row errors nor a varying shift is being requested.

**Attack.** Parameterize the odd progression as in HA. For square divisors larger than a polylogarithmic cutoff, test the sum over all B,Q by divisor switching *before* summing boundary losses row by row. Then compare dispersion after differencing the short j-variable with the method keeping the Poisson index as a third variable. **Milestone**: a signed bound o(X) on a fixed positive-area exponent rectangle inside the given one with square-tail payment; recording the exponent at which a trilinear estimate loses its saving is a method diagnostic, not a proof. **Use**: d,e exceed X^.55 and de exceeds X^1.10. This is a real portion of the recentered unrestricted double-long correction in R13 sieve §4; it cannot be subtracted from a *rough* version without a new transfer. Fixed affine constants in 007 do not sum uniformly over B,Q. Even full success here leaves all other rectangles.

## PB · A one-sided bias for rough lower neighbours of primes

At a=53/200, can one prove \(D_a\le(7/50)T_a\) on an unbounded sequence with \(T_a>0\)? Equivalently, among the actual prime hits n with m=n−2 in R_a, at least 43% have odd Ω(m). The cutoff is strict, repeated factors count, and the denominator is the true number of hits, not the size of R_a. 

**Attack.** Keep the least two prime factors ordered until the switch to the progression n≡2 mod q; use the opposite sign m≡−2 only when sieving the output. Seek one-sided cancellation in a balanced two-factor range by coupling it to an odd three-factor range, retaining the parity of the unexposed factor. **Milestone**: a uniform nontrivial improvement on the even-hit fraction for a positive-width region together with bounds on both discarded signs. **Use**: for large X, Ω(m)≤3, so the odd count is B(X)+C₃, C₃=N(R_a∩{Ω=3}). Given the *separate* bounds liminf T_a/H≥.74529544 and limsup C₃/H≤.320021, one gets limsup B(X)/H≥.43(.74529544)−.320021>.0004. The latter cost uses the PA rebate and product-distribution estimates; the PA integral is not that distribution theorem. No claim that λ has mean zero on a fixed-power sifted population. Source: R6 sieve §§1–3 and R6 lead §1.

## MB · Isolate the nonleast labels without a diluting common term

Set a=7/40, b=31/64, y=L⁸, \(z_q=\exp((L/2-\log q)/2-\sqrt L)\) for prime \(X^a<q\le X^b\). For Z=z_q let \(\mathcal D_Z\) be the squarefree d≤Z all of whose prime factors exceed y (include 1), and use G and c_d from MA for this family. Define
\[
 U_Z(h)=1_{P^-(h)>y}\left(\sum_{\substack{d\mid h\\d\in\mathcal D_Z}}c_d\right)^2,\quad
 Q_*(m)=\sum_{\substack{X^a<q\le X^b,\ q\ {\rm prime}\\q\mid m,\ q>P^-(m)}}U_{z_q}(m/q).
\]
Sum once per distinct q. Can one prove \(N(Q_*)/H-M(Q_*)/M_0\ge-.45\) on unbounded scales? The two terms are subtracted, not divided.

**Attack.** Detect nonleast by a smaller witness, separating the unique least witness from all others. Compare second-label conditioning in MA against the true shifted measure with the modulus q[d,d′] and the additional witness; record the first unsupported modulus range. Do not treat q as an independent random label. **Milestone**: an additive saving for a fixed subband with all excluded labels priced in the correct direction. **Use**: removing the nonleast restriction gives W with normalized discrepancy o(1) by the separate BV calculation in R9 sieve §4 (subinterval of its label range). A least label contributes one since z_q<q, hence Q_*=W−1_{R_a}+1_{R_b}. Thus the discrepancy is \((T_b-T_a)/H+(|R_a|-|R_b|)/M_0+o(1)\). With c=log(33/31), \(|R_b|/M_0=1+c+o(1)\), \(0\le(T_b-B(X))/H\le4c+o(1)\). Given limsup |R_a|/M₀≤3.20846 and liminf T_a/H≥2.88049478, the target yields limsup B(X)/H≥2.88049478−3.20846+1−3c−.45>.034. This restriction avoids the common growing term. Neither the unrestricted square nor MA proves the sign. Bound inputs: R2 lead mass and R6 lead §2.

## FB · Signed overlap after discarding sparse peaks

Let \(E=R_{7/40}\cap\{\Omega=2\text{ or }3\}\), \(g=1_E\), \(W=\prod_{p\le\log L}p\), \(h(m)=\log(n)1_{n\ {\rm prime}}-(W/\varphi(W))1_{(n,W)=1}\). Fix real nonnegative smooth v compactly supported in (1,2), integral one, and even real smooth ψ compactly supported in (−1/5,1/5), ψ(0)=1. Put \(\widehat\psi(t)=\int\psi(r)e^{-itr}dr\),
\(F_{f,s}(\tau)=X^{-1}\sum_{m\in I} f(m)e^{i\tau\log(s+m/X)}\).
Partition \(X^{17/20}<|\tau|\le XL\) by dyads \(U<|\tau|\le2U,\ U=2^j X^{17/20},\ j\ge0\), shortening the last. Let A_U comprise points (s,τ) in this dyad with 1≤s≤2 and \(L^{-5}\le\sqrt U|F_{f,s}(\tau)|\le L^8\) for **both** f=g,h. Is the following possible on unbounded scales, for each fixed such pair of test functions?
\[
 \frac{L}{2\pi S}\operatorname{Re}\sum_U
   \iint_{A_U}v(s)\widehat\psi(\tau/X)F_{g,s}(\tau)
       \overline{F_{h,s}(\tau)}\,d\tau\,ds\le .547\ ?
\]

**Attack.** Decompose by the relative argument of the two transforms and seek a deficit of near-aligned mass after subtracting the wheel term. Compare a positive-measure dyadic range with its complementary angles retaining the real sign. **Milestone**: a saving for the *signed sum* over a positive-measure band with a usable bound on the rest; an L⁴ estimate eliminating only vanishing area does not qualify. **Use**: R7 lead §1 and R8 lead §§1–3 identify the integral with \(N(E)/H-|E|/M_0+o(1)\). Under limsup |E|/M₀<2.155 and liminf (B(X)+N(E))/H≥2.70230 this yields positive margin .00030. The test is an alternative representation, not an independent extra saving. Averaging centers is not averaging gaps.

## RB · Distinct hits on the largest least-prime rows

Use E from FB. For primes q let \(\mathcal H_q=\{h:qh\in E,\ P^-(qh)=q\}\), \(m_q=|\mathcal H_q|\), \(a_{qh}=\Lambda(qh+2)/S\) with the usual von Mangoldt weight. Ignore empty rows. Put \(J=\{q:X^{2/5}<q\le\sqrt X\}\). Can one prove
\[
 \limsup_{X\to\infty}
 \frac1{M_0}\sum_{q\in J}\frac1{m_q}
       \sum_{h,h'\in\mathcal H_q,\ h\ne h'}a_{qh}a_{qh'}\le .55\ ?
\]
These are ordered, not unordered, distinct hits. For large X only two-factor rows survive on J: h is prime and h≥q. Neither q nor h may be replaced by arbitrary integers.

**Attack.** Group h′−h before estimating the three simultaneous primality constraints, preserving the local exclusion factors at primes dividing the difference. Keep q prime until an explicitly priced replacement. **Milestone**: a genuine joint estimate beating the independent rowwise upper envelope on a fixed positive-width interval, not a second application of a one-hit cap. **Use**: the expected denominator mass on J is ∫_{.4}^{.5}du/[u(1−u)]=log(3/2); this is not an expectation for the pair sum. A complementary raw bound ≤2.83 in the same normalization would give ≤3.38 overall. RA then gives \(N(E)/H\le\sqrt{2.155\cdot3.38}+o(1)<2.70230\) under the same separate inputs as FB. The diagonal is at most O(√X L²)/M₀=o(1) in these units by counting rows, including q up to √(2X). The .55 target alone does not bound the complement. Source: R5 lead §1, R6 lead §§2–3.

## CB · True leave-one-out clipping

Use the same definitions of E, q, m_q and a_{qh} as RB but **all** nonempty rows, including those with q>√X. Fix K=12/5. Can one prove along unbounded X
\[
 \frac1{M_0}\sum_{q,h} a_{qh}
       \min\left(K,\frac1{m_q}\!
                \sum_{\substack{h'\in\mathcal H_q\\h'\ne h}}a_{qh'}\right)
 \le 3.38+o(1)\ ?
\]
The sum over h is in \(\mathcal H_q\). Divide by the full size even after deletion, and count prime powers in both slots.

**Attack.** Use layer cake in the inner slot; split the distribution above and below K/2 before replacing any prime by a majorant. A useful starting test is to prove a lower bound for the actual shortage relative to K on a positive fraction of the *hit-weighted* rows. Replacing the other slot by its expectation assumes an independence that is not given. **Milestone**: a bound beating the baseline 7.98952 in these units using joint hit information and not just another first-moment allowance. **Use**: CA and the diagonal estimate of RB give \(N(E)/H\le 3.38/K+(K/4)2.155+o(1)\) under the same mass bounds; the remaining margin exceeds .00096. This test is genuinely weaker than the raw all-row bound: a relaxed mass .4 at row mean 3 gives 2.88 clipped but 3.6 raw, with negligible diagonal for long constant rows. It is not an improvement of the raw constant. Source: R5 lead §4 and R6 lead §§2–3.

### Evidentiary limits

An explicit counterexample to a finite *strengthening*, or a proof that a particular relaxation cannot suffice, earns its own diagnostic record, not a refutation of an asymptotic target. For every route report the exact sign, endpoint, normalization, surviving set, and dependency being replaced. A claim using an unverified preprint must carry that dependency. All bands are fixed at shift +2.
