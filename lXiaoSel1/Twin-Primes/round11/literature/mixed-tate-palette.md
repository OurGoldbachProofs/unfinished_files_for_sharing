# R11 / A simultaneous prime colouring for actual determinant-two rows

## A. What the Lean source actually proves

All links fixed to **0a7d702ba75db81ba09de7600adeefcd637588c1** in openai/math. Use path prefix [lean/OAI/NumberTheory/Transcendence/](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence), namespace prefix **T=OAI.NumberTheory.Transcendence**, **I=T.MixedTate.Interpolation**. I/ paths abbreviate MixedTate/Interpolation/. No Lean build or independent axiom audit here.

1. [I/Sieve.lean:382–494](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Interpolation/Sieve.lean#L382-L494). I.paint (385) independently colours the elements of a finite set S of naturals uniformly into three colours. I.swatch (392) weights a set s by 3^|s| if all its sites have colour i and by zero otherwise. I.avg_swatch (411) gives expectation 1 for s⊆S, I.swatch_cov (431) zero covariance on disjoint sets and absolute covariance ≤3^|s| otherwise. **OAI.NumberTheory.Transcendence.MixedTate.Interpolation.swatch_variance** (467–494) applies to any type A, a finite law μ, sites(x)⊆S on its support, a single i and f:A→ℂ with |f|≤1 there. The second moment of the μ-average of (swatch−1)f is at most the μ-average of 3^|sites(x)| times the probability an independent μ-label y shares a site with x. The proof at 474 and 494 actually invokes I.Law.avg_sq_repr (456) and I.swatch_cov, which invokes I.avg_swatch at 435/441. The lemma is finite probability; it does not require a period conjecture.
2. Proof-body trace upward: private I.discrepancy_price in the same file 610–632 calls swatch_variance at 618–623 with the finite jitter law, S=canvas F, f=green drum times wave ξ. I.fair_palette:646–672 uses discrepancy_price at 661 and I.Law.exists_le_avg at 664. I.generate (I/SlotGen.lean:536–547) uses fair_palette F at 541; I.generate_ready (I/Prune.lean:221–224) uses generate F. I.Sampling.assemblyStep (I/Sampling.lean:521–535) at 528 calls generate_ready on the two jobs (m,d+n),(m+d,n), n=max(2 tagExp(F,m),2 tagExp(F,m+d))+1. The later stages now use totally complex fields and additional hypotheses. These are not the parameters of the finite colouring lemma.
3. The [assembled proof terms](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/CommonPeriodFields.lean#L219-L250) pass this exact argument as follows: Proofs/CommonPeriodFields.lean:219–221 I.Sampling.assembled → :223–226 I.ArithmeticInterpolation.assembled (application at 226) → :228–233 T.MixedTate.PathSpan.SpanningTheorem.assembled (233) → :240–250 T.MixedTate.MT.Ensemble.assembled (249). The latter is the first explicit argument at [Proofs/JointPeriods.lean:541](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/JointPeriods.lean#L538-L546) to T.MixedTate.MT.Brown.MZVEvaluation.assemblyStep, producing **OAI.NumberTheory.Transcendence.MixedTate.MT.Brown.MZVEvaluation.assembled**. The assembly step is in MixedTate/MT/BrownProof.lean:123–132; the result in MixedTate/MT/Brown.lean:62–78 is existence of a universal package and, for every package, the multiple-zeta evaluation result including injectivity and image. This is a source-level terminal proof, **not identified as a comparator endpoint**. No implication from merely importing a module is used.
4. Paper match: Brown.lean:62 explicitly references eq:mzv-eval, [Algebraic independence of odd zeta values, TeX 1164–1172](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Algebraic-independence-of-odd-zeta-values-December-11-2026/build/main.tex#L1164-L1172); this matches the evaluation statement, not a paper claim about shifted primes or colouring. I/Spec.lean:10–16 also identifies a related source, “Classical polylogarithms, zeta values, and depth over global fields”. We do not identify the binary shear at arithmetic-tensor-geometry TeX line 3405 with this proof. These source declarations have explicit proof bodies; none of the individual finite-law lemmas is an axiom. External trust closure was not checked by a kernel here.

## B. Application to the actual +2 problem (our paper argument)

Retain every row and both families of [R10](../../round10/literature/determinant-two-liouville.md). Thus m=Bd, m+2=QZ, both odd, step l=2BQk²j², H=X/l, 1≤k,j≤J=L^300 and H≫exp(T)/J⁴ where L=log X and T=√L/log log L. There are O(H) consecutive admissible points per row, even when the individual interval is shorter. The proof also works for the unlifted rows k=j=1. Fix any finite band S⊆{p prime : R<p≤2X+2} with R>J. At x=(d,Z), use sites s(x)={p∈S:p|d}, t(x)={p∈S:p|Z}. They are disjoint because gcd(d,Z)|2 and d,Z are odd.

For **one** fixed i, take A to be the positions of a subinterval of a row, μ the uniform law there, f an arbitrary predetermined complex weight bounded by 1, sites=s∪t. This is a literal instance of the source lemma. For distinct i,i′ use
\[
 W_x=\operatorname{swatch}_i(s(x))\operatorname{swatch}_{i'}(t(x)).
\]
This two-colour extension is **our calculation**, not the statement of the displayed Lean lemma. Put U_x=s(x)∪t(x). Then E W_x=1. For x,y the expectation of W_x W_y is zero if they impose contradictory colours, and otherwise equals 3^|U_x∩U_y|, by independence. In either case
\[
 |\mathbb E(W_x-1)(W_y-1)| \le 3^{|U_x|}1_{U_x\cap U_y\ne\varnothing}.
\]
Only the band is split: small factors are not magically separated. The retained weights factor as multiplicative masks of **d** and **Z**, not necessarily as fixed multiplicative masks of m and m+2 after summing over rows.

For y in a consecutive block of N points and any p∈S, either p|Q and p cannot divide d_y by the equation, or the step 2Qk²j² in d is a unit at p, giving at most N/p+1 hits. The same argument for Z uses the step 2Bk²j². Consequently the number of y conflicting or overlapping with each x is ≪L(N/R+1), since #U_x≪L. Expanding the square gives
\[
 \mathbb E\left|\sum_{\text{block}} f_x(W_x-1)\right|^2
 \ll L(N/R+1)\sum_{\text{block}}3^{|U_x|}.
\]
The diagonal is included. Pad to a power of two with zeros; any consecutive subinterval is the union of O(L) dyadic nodes. Cauchy and summation over all nodes charge each point at most once per depth; the sum of node lengths along a leaf is O(H). Hence
\[
 \mathbb E\sum_r H_r^{-1}\max_{I'\text{ subinterval of }r}
 \left|\sum_{x\in I'} f_x(W_x-1)\right|^2
 \ll L^2(1/R+L/H_{\min})\sum_{r,x}3^{|U_x|}.
\]
The pointwise weight is at most τ(m)²τ(m+2)². Each m occurs at most O(τ(m)²τ(m+2)²) times, by the two divisor choices and their square cuts. The final sum is ≪XL^255 by the τ⁸ argument in R10. With no square cuts the smaller exponent 63 suffices.

**Uniform consequence.** Take R=exp(L^(1/128)) and any band above it. For every family of at most L^C predetermined one-bounded tests (functions may depend on the row and the point), one palette works simultaneously: sum the estimates and select a palette no worse than the expectation. For each test, Cauchy with ΣH≪XL² gives
\[
 \sum_r\max_{I'\subset r}\left|\sum_{x\in I'} f_x(W_x-1)\right|
 \ll_A X L^{-A}
\]
for every fixed A, with maxima over consecutive subintervals. This permits **arbitrary row signs and interval choices after seeing the palette**. It does not permit arbitrary pointwise tests chosen after seeing it. For R=L^a with a>300 the explicit right side before absorbing powers is O(X L^((259+C)/2)(1/R+L/H_min)^{1/2}). In particular one may use the normalized R10 weights f_x=b(d)v(m+2,Q) f_i(m)/L² up to an absolute rescaling, paying L² at the end. The estimate also applies to unnormalized μ(d)μ(Z) after division by any necessary logarithmic factors.

**Boundary.** The conclusion transfers the real signed problem to weight systems whose two operands have disjoint allowable prime supports inside S. It is not an estimate of their correlation. Equal-class and different-class choices can all be imposed for a finite list. At R=X^ε the individual mask cost is bounded in terms of ε but the masks alter the prescribed large-prime signs needed by Hughes Theorem 2. At R=exp(L^(1/128)) and upper band exp(L^(1/64)) large-prime signs are unchanged, but factors of 3 per retained prime are not unit-disc weights. In neither case does the comparison by itself resolve the missing sign. A bound only for a favourite colouring, rather than uniformly or on a provably intersecting large set of palettes, would not suffice.
