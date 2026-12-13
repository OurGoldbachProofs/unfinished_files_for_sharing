# R11 / What survives Kummer interpolation on genuinely integral gap-two rows

## 1. Lean theorem and an actual obstruction

Pin [0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence). Let I mean OAI.NumberTheory.Transcendence.MixedTate.Interpolation, and take paths below relative to lean/OAI/NumberTheory/Transcendence/.

* **OAI.NumberTheory.Transcendence.MixedTate.Interpolation.ArithmeticInterpolation** is the **proposition**, not itself a proof: [MixedTate/Interpolation/Spec.lean:29–33,55–68](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/MixedTate/Interpolation/Spec.lean#L53-L68). For every totally complex number field F, finite J, complex vector space V, additive label x on Additive Fˣ spanning V, open O in the archimedean product avoiding coordinates 0,1, and continuous-on-O f into ℂ^J with a specified algebraically independent logarithmic grid: every complex polynomial test P on (V×V)×ℂ^J of linewise degree ≤d and linewise degree ≤1 in the second label, vanishing on **every field pair** a,b≠0 with a+b=1 and a realized in O, must vanish identically. The grid includes the logarithms of z and 1−z at the infinite places and their conjugates, besides the prescribed outputs.
* The proof-bearing endpoint is **OAI.NumberTheory.Transcendence.MixedTate.Interpolation.ArithmeticInterpolation.assembled**, [Proofs/CommonPeriodFields.lean:223–226](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/Transcendence/Proofs/CommonPeriodFields.lean#L219-L233). I.ArithmeticInterpolation.assemblyStep in MixedTate/Interpolation/Transfer.lean:290–307 takes I.Sampling, creates the finite requests r from determining_set at line 300 and calls sample r at 307. The assembled term passes I.Sampling.assembled at 226. Use upward via PathSpan.SpanningTheorem at 233 and MT.Ensemble at 249 to MT.Brown.MZVEvaluation.assembled, Proofs/JointPeriods.lean:538–546; see [proof-body and paper chain](mixed-tate-palette.md). Source proof with assumptions discharged at assembly, not a new kernel replay or a claim that an associated comparator uses this path.
* For the integer embedding take F=ℚ(i), a=−m/2, b=(m+2)/2 and use the additive valuation at the inert prime 3, viewed in ℂ. It spans the line since x(3)=1. The degree-two polynomial P(u,v)=uv is linear in v. It vanishes on all these integer samples: 3 cannot divide both m and m+2. It is **not** the zero polynomial and at a=−1/6,b=7/6 it equals 1. Thus the field quantifier cannot just be replaced by the integer samples; denominators matter. This is an obstruction to applying the theorem, not a counterexample to it. There is no need to certify a transcendence hypothesis on an archimedean window in order to see that the required field vanishing fails on any window containing this example.

## 2. A replacement over the quotient with an explicit quantitative norm (our paper argument)

Let d=d₀+at, Z=Z₀+bt be the two varying factors on a row Bd+2=QZ, over H consecutive integer values of t. Thus Qb=Ba, QZ₀−Bd₀=2. Let P be any subset of odd primes p≤z not dividing abBQ. At each such p the two forbidden classes d=0 and Z=0 are distinct (otherwise 2=0). Set u_p=1_{p|d} and v_p=1_{p|Z}. The variables obey
\[
       u_p^2=u_p,\qquad v_p^2=v_p,\qquad u_p v_p=0.
\]
Reduce a polynomial to a sum of distinct labelled monomials
\[
 F=\sum_{|S|\le D} a_S \prod_{(p,i)\in S} x_{p,i},
 \qquad x_{p,0}=u_p,\quad x_{p,1}=v_p,\qquad d_S=\prod_{(p,i)\in S}p
\]
where a labelled set has at most one label at any p; include the empty set. Here D is an arbitrary nonnegative integer. There are absolute constants C and z₀ so for z≥z₀ and **z^(D+C)≤H**,
\[
 \frac1H\sum_t |F(t)|^2 \ \gg\
    2^{-D}(\log z)^{-4}\sum_{|S|\le D}\frac{|a_S|^2}{d_S}. \tag{1}
\]
In particular, vanishing on the row is equivalent to vanishing in the quotient in this range. No assumptions of randomness on the actual inputs are needed.

### Counting every prescribed support

Fix S with |S|≤D. Prescribe the selected residues by CRT, leaving N=H/d_S+O(1) consecutive quotient parameters. For each remaining p there are exactly two distinct residues to avoid in this new parameter, since p∤d_S. We establish a lower bound ≫N/(log z)² for total avoidance, uniformly in S and P.

Split the remaining primes into blocks (z^(2^(-j-1)),z^(2^(-j))] indexed by j≥0, ignoring empty blocks. Mertens' prime reciprocal estimate, with a larger constant for bounded endpoints, gives a uniform bound M for each block's Σ2/p. The product V_j=∏(1−2/p) in each block is ≥exp(−3M), by log(1−x)≥−3x for 0≤x≤2/3. For the event of no forbidden hit in block j take the Bonferroni upper sum U_j of order 2(r+j), and the lower sum U_j−A_j obtained by including the next term. Thus U_j≥indicator≥0, and A_j is the nonnegative elementary sum of products of exactly 2(r+j)+1 bad-site indicators. By telescoping, the indicator of no hit in any block is at least
\[
                   \prod_j U_j-\sum_j A_j\prod_{i\ne j}U_i.
\]
Under independent uniform local residues, E A_j ≤ M^{2(r+j)+1}/(2(r+j)+1)! and E U_j≥V_j. Choose the absolute integer r so the sum of these factorial bounds times exp(3M) is ≤1/2. The expectation of the displayed lower polynomial is ≥(1/2)∏V_j ≫(log z)^{-2}, the latter by Mertens and convergence of ∏_{p>2}(1−1/(p−1)²).

Every product term involves a squarefree modulus at most z^{Σ 2^(-j)(2r+2j+1)}=z^{4r+6}. A modulus occurs at most once: either all block degrees stay within their even cutoffs, or exactly one block exceeds its cutoff by one. Each modulus h contributes its independent mean times N with error at most 2^{ω(h)}, by CRT. Hence the total counting error is O(z^{4r+6} log z) by 2^ω≤τ and the harmonic sum. Taking C=4r+8 makes the error smaller than the main term for all z≥z₀ because N≥z^C−1. Thus the exact support S occurs ≫H/(d_S log²z) times. This proves uniformity even as D grows subject to the displayed restriction.

### Recovering coefficients

Write F[T] for the value at exact support T, equal to Σ_{S⊆T} a_S. The support counts and disjointness imply that the left side of (1) is ≫(log z)^−2 Σ_{|T|≤D}|F[T]|²/d_T. By Möbius inversion on subsets, |a_S|²≤2^D Σ_{T⊆S}|F[T]|². For each T the reciprocal sum over supersets is ≤d_T^−1∏_{p∈P}(1+2/p)≪d_T^−1 log²z. This proves (1). The same reasoning recovers a_S with absolute error at most 2^|S| times the largest error in the sampled values.

### Alternative short-frequency range

Each degree ≤D monomial has period d_S≤z^D. Expand in reduced additive characters and group equal frequencies. Their pairwise circle distances are at least z^(-2D). The finite geometric sum gives a bound O(1/‖α−β‖) for each off-diagonal entry of the length-H Gram matrix. Summing in increasing distance from each frequency gives a maximum row sum O(z^{2D} log(2 z^D)). The inequality 2|a b|≤|a|²+|b|² then bounds the quadratic error by this row sum times the squared coefficient norm. On the full CRT period that norm is exactly E_local |F|², with independent states of probabilities 1/p,1/p,1−2/p. Therefore
\[
 H^{-1}\sum_t|F(t)|^2 =
 \left(1+O(z^{2D}\log(2z^D)/H)\right)\mathbb E_{\rm local}|F|^2 .
\]
This is a near-isometry when the error tends to zero; it is *not* asserted up to the stronger injectivity threshold of (1).

## 3. Limitation

This measurable replacement uses only the real gap-two congruences, not all the number-field samples. It controls local polynomials, not the projection of μ or λ onto their orthogonal complement. Even the all-zero local state says only that d and Z avoid the selected odd primes up to z. For example at B=Q=1, on odd m the full primality sieve would need z of order √(2X+2), whereas z^(D+C)≤H here keeps z well below that for H≍X. A compressed identity among local indicator monomials is ruled out in the stated range; a signed arithmetic estimate beyond those tests is still needed. No claim of historical novelty is made.
