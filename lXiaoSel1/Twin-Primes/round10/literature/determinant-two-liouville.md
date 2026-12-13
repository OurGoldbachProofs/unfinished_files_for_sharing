# R10 / The determinant-two pullback of the whole long sum

Paper calculation. Input: [R9, (2)](../../round09/literature/integer-short-cap.md), using there the quoted BFI results. The new calculation below does **not** assume a uniform Chowla theorem. In fact the algebraic part is elementary. The OpenAI tool correctly identifies the surviving statistic; its asymptotic theorem has different quantifiers.

## 1. Actual Lean declaration and use

All repository paths in this note have prefix [openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory) / lean/OAI/NumberTheory/. Abbreviate namespace T = OAI.TwoPointCorrelations; path P = TwoPoint/. The fixed paper [ordinary two-point correlations, introduction](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/introduction.tex) is indexed by lean/docs/007.md. This is the solution module in lean/ComparatorChallenges/OrdinaryTwoPointCorrelations.json, not the stub or the other Elliott implementation.

* [T.liouville_affine_sum_endpoints_all](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/AffineTransfer.lean#L93-L108). All natural a₁,a₂,b₁,b₂,N with positive a₁,a₂. Set l=a₁a₂, b=min(a₂b₁,a₁b₂), h=|a₁b₂−a₂b₁|. The sum of λ(a₁j+b₁)λ(a₂j+b₂) over 1≤j≤N equals λ(l) times the sum of λ(m)λ(m+h) for b<m≤lN+b, m≡b mod l. Lines 105,108 invoke T.liouville_affine_sum_endpoints (same file 67–82), with the two factors possibly swapped. No analytic input, no nonzero determinant needed for this equality.
* Actual proof-call path, from final to sublemma: OAI.OrdinaryTwoPointCorrelations.liouville_log_saving, TwoPointCorrelations/FinalMain.lean:10–16 → T.liouvilleLogSaving (P/Main.lean:10–11) → T.liouvilleLogSaving_of_mrt (P/MainWithMRTInputs.lean:11–12) → T.liouvilleLogSaving_of_circuit_mrt (P/PartiallyDischargedMain.lean:12–14) → T.conditional_liouvilleLogSaving (P/Bounds/ConditionalLiouville.lean:43–46) → T.liouvilleLogSaving_of_progression (P/QuantitativeAffineTransfer.lean:130,174) → the equality above. The same call at ConditionalLiouville:46 consumes T.conditional_liouville_progression (:15–41), which calls T.quantitative_fixed_scale (P/Bounds/QuantitativeFixedScale.lean:16–24). It first fixes A≥1000 and W≥10, then h,l>0, then C and a sufficiently late starting scale, then allows every b and X≥exp(scale^A). The progression statement is a bound C X/log^c X (no 1/l), with the constructed c=1/(1200WA)≤1/12000000. The final theorem has ∃c>0 ∀fixed nonproportional affine forms ∃C>0 ∀real X≥3. Neither statement gives C uniform in growing l. This is a bound on the exponent produced by this proof, not an upper limit to what is true.
* Status: all are proof-bearing source declarations; the intermediate hypotheses ModFiveThetaInput, BravermanDepth22Input, PrimeReciprocalInput, MRTLiouvilleShortInput are supplied by the wrapper chain above via modFiveThetaInput, bravermanDepth22Input, primeReciprocalInput, mrtLiouvilleShortInput. The manifest *permits* propext, Quot.sound, Classical.choice. This is not a replay or a new axiom audit.
* In our row d=u+Qj, Z=v+Bj with Qv−Bu=2, choose (a₁,a₂,b₁,b₂)=(Q,B,u,v). Hence h=2, b=Bu, l=BQ. Directly, m=Bd, m+2=QZ give λ(d)λ(Z)=λ(BQ)λ(m)λ(m+2). This pointwise form avoids any endpoint convention or sign for the initial j, and holds for changing rows.

## 2. All coefficients, not one fixed row

Put I=(X,2X], L=log X, T=√L/log log L, D=√X exp(T), J=L^300, b(d)=log(√X/d). For n=m+2>1 put v(n,Q)=log(√n/Q). By pairing divisors Q,Z with QZ=n we have exactly
\[
 \Lambda(n)=\sum_{QZ=n,\ Q<Z}v(n,Q)[\mu(Q)-\mu(Z)] .
\]
A square tie contributes zero. Replacing θ by Λ in the long term of R9 costs at most X^{1/2+o(1)} by prime powers. Thus its long term is
\[
  \sum_{m\in I,\ m\ {\rm odd}}\ \sum_{\substack{Bd=m,\ d>D\\ QZ=m+2,\ Q<Z}}
       b(d)v(m+2,Q)\,\mu(d)[\mu(Q)-\mu(Z)].
\]
Write μ(t)=λ(t)Σ_{k²|t} μ(k). Apply this to d and Z only. For each B,Q,k (respectively B,Q,k,j) retain B≤2√X exp(−T), Q≤√(2X+2), 1≤k,j≤J, all odd. In the first family put j=1 *without* a j sum. For either family set U=Bk², V=Qj²; discard gcd(U,V)>1 because it would divide 2. Let
\[
 l_r=2UV,\quad H_r=X/l_r,\qquad
 a_r\equiv 0\pmod U,\quad a_r\equiv -2\pmod V,\quad a_r\equiv1\pmod2,
 \quad I_r= I\cap\{m>BD,\ m>Q²-2\}.
\]
The congruences define a unique class modulo l_r. Define
\[
 M_i(r)=\sum_{m\in I_r,\ m\equiv a_r\ (l_r)} b(m/B)v(m+2,Q) f_i(m),
 \quad f_1=\lambda,\qquad f_2(m)=\lambda(m)\lambda(m+2).
\]
Then R9 gives, with S its usual singular series,
\[
 \boxed{\sum_{m\in I}\Lambda(m)\theta(m+2)
 =SX+\sum_{r\in R_1}\mu(k)\mu(Q)\lambda(B)M_1(r)
   -\sum_{r\in R_2}\mu(k)\mu(j)\lambda(BQ)M_2(r)+o(X).}
\]
No rough restriction was inserted. If an additional selection is imposed it must remain in M_i. This representation replaces the two variable slopes in the pair by the *fixed shift two* and a sparse structured class selector. The single λ term is separate; one cannot simply delete it.

## 3. Uniform error, diagonal and sufficient non-diagonal bound

The omitted terms occur only if m or m+2 has a square divisor k² with k>J. Counting multiples gives O(X/J+√X) exceptional m. Before or after truncation the total absolute coefficient per m is at most O(L² τ(m)²τ(m+2)²), allowing both the row choices and the square sums. By two applications of Cauchy–Schwarz the tail is
\[
 \ll L² (X/J+\sqrt X)^{1/2}(X L^{255})^{1/2}=o(X).
\]
Indeed τ(t)^8≤τ_{256}(t) by prime powers: encode eight exponents in {0,…,a} by the 256 multiplicities of threshold bit-vectors over thresholds 1,…,a. Summing τ_{256} up to 3X is O(X L^{255}) by 255 harmonic sums. Thus the truncation is simultaneous even with arbitrary further bounded row or point masks.

Here l_r≪X exp(−T)J⁴, hence H_r≫exp(T)/J⁴. Also Σ_r H_r≪XL² by harmonic B,Q sums and convergent square sums, and #R_i≪X exp(−T) J². These are bounds on nominal lengths, not the lengths of I_r. On each I_r the weight divided by L², denoted w_r(m), is bounded by an absolute constant and has total variation O(1). For example b changes by at most log 2 and v by at most (log 2)/2.

Define the positive quadratic functional
\[
 E_i=\sum_{r\in R_i} H_r^{-1}
       \left|\sum_{m\in I_r,\ m\equiv a_r\ (l_r)} w_r(m) f_i(m)\right|^2.
\]
Each signed contribution above is ≪ X^{1/2}L³ E_i^{1/2}. Thus E_1+E_2=o(X/L⁶) suffices. Its diagonal is ≪Σ_r(H_r+1)/H_r≪X exp(−T)J²=o_A(X/L^A) for every fixed A. Repeated representations of a given l_r are already charged; no claim of independence is used. The unsolved off-diagonal for each i is
\[
 2\sum_r H_r^{-1}\sum_{1\le t\le H_r}
 \sum_{\substack{m,m+tl_r\in I_r\\m\equiv a_r\ (l_r)}}
 w_r(m)w_r(m+tl_r)f_i(m)f_i(m+tl_r).
\]
For i=2 this is a four-point product at 0,2,tl_r,tl_r+2, not the two-point theorem. Even the possible overlap tl_r=2 requires l_r=2,t=1, a single row contributing O(1). This sufficient test is stronger than necessary: a one-sided signed estimate beating −SX in the boxed formula would suffice.

**No solved claim.** The OpenAI source gives an exact change of variables and fixed-form cancellation but neither the row-uniform X/l_r scale nor this averaged off-diagonal. In particular the arithmetic coefficients cannot be treated as bounded multiplicative test functions of m. Prime powers on the first argument also contribute X^{1/2+o(1)} before inferring twins from a positive linear lower bound.
