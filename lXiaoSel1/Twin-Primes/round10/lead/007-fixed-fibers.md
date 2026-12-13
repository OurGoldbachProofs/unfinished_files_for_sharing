# R10 | 007: putting the actual affine theorem on the long determinant-two rows

**Status.** A paper deduction using the statement of OpenAI/math 007 as an input. Source-level dependency check, no rebuild or independent kernel replay, no formalization of this deduction. We obtain cancellation in entire finite rectangles and a diagonal slow-growing rectangle. We do **not** get a prescribed growth rate from the final statement, nor a bound for the entire family. The short-divisor argument in [R9](../../round09/lead/power-fibers.md) is separate from 007.

## 1. The pinned statement, not an inference from a paper title

Pin **0a7d702ba75db81ba09de7600adeefcd637588c1**. Paths below are relative to [lean/OAI/NumberTheory](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory). The public declaration [TwoPointCorrelations/FinalMain.lean:10-16](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPointCorrelations/FinalMain.lean#L10-L16) is
**OAI.OrdinaryTwoPointCorrelations.liouville_log_saving**:
\[
 \exists c>0\ \forall a_1,a_2,b_1,b_2\in\mathbb N,\
 a_1a_2>0,\ a_1b_2\ne a_2b_1\ \Longrightarrow\
 \exists C>0\ \forall Y\ge3:\quad
 \left|\sum_{1\le k\le\lfloor Y\rfloor}
 \lambda(a_1k+b_1)\lambda(a_2k+b_2)\right|
 \le C Y/(\log Y)^c. \tag{1}
\]
Here \(\lambda(n)=(-1)^{\Omega(n)}\) for positive integers. The exponent comes **before** the affine data, but C comes **after** those data. The source is complex-valued; the absolute value here is its norm. There is no oddness, prime-output or squarefree hypothesis in (1). Not the qualitative Elliott conclusion and not a result about the logarithmically weighted mean.

### Actual proof spine

Each name in the following list has the fully qualified prefix **OAI.TwoPointCorrelations.** (except the external input with its own prefix). Paths in this list start with **TwoPoint/**. These are term or tactic references in proofs, not counts of imports.

* The outer wrapper uses **liouvilleLogSaving** at [Main.lean:10-11](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Main.lean#L10-L11). Its type **LiouvilleLogSaving** is in Statements.lean:13-18; **affineSum** and **liouville** are in Basic.lean:20-34.
* Main passes **mrtLiouvilleShortInput** to **liouvilleLogSaving_of_mrt** (MainWithMRTInputs.lean:11-12), which passes **bravermanDepth22Input** to **liouvilleLogSaving_of_circuit_mrt** (PartiallyDischargedMain.lean:12-14). This in turn passes **modFiveThetaInput**, the circuit input, **primeReciprocalInput**, and the short-interval input to **conditional_liouvilleLogSaving** at Bounds/ConditionalLiouville.lean:43-46.
* The latter calls **liouvilleLogSaving_of_progression** with **conditional_liouville_progression** (same file:15-41). The progression proof directly invokes **quantitative_fixed_scale** (Bounds/QuantitativeFixedScale.lean:16-49,97-130), **progressionLiouvilleMean_eq** (Bounds/ProgressionMeanIdentity.lean:14-24) and **primeSupplyCount_log_saving** (Bounds/LogSavingScale.lean:10ff). It selects \(c=1/(1200WA)\), with \(A,W\) set in advance. The eventual threshold and constant at the fixed scale can depend on shift and modulus; uniformity in the residue by itself does not remove that dependence. The fixed-scale proof uses **ModFiveThetaInput.eventually_canonical_retained_weighted_saving** (Walks/RetainedFinalScale.lean:107-130), **quantitative_centering_assembly** (Bounds/QuantitativeCenteringAssembly.lean:23-37), and **correlation_normalized_bound** (Bounds/FinalCorrelationBound.lean:42ff).
* The affine transfer (QuantitativeAffineTransfer.lean:130-187, especially 138-141 and 174) uses modulus \(l=a_1a_2\), offset \(b=\min(a_2b_1,a_1b_2)\), shift \(h=|a_1b_2-a_2b_1|\), then applies **liouville_affine_sum_endpoints_all** (Bounds/AffineTransfer.lean:93-108). Its ordered version **liouville_affine_sum_endpoints** (67-81) uses **liouville_affine_ordered** (Basic.lean:69ff); see also **liouville_affine_dilation**, **liouville_mul**, **liouville_sq** in Basic.lean:43-65.
* The four named hypotheses are real parameters of the conditional lemma, not four added assumptions of the wrapper. The supplied proof bodies are **modFiveThetaInput** (Fourier/ModFivePrimeNumberTheorem.lean:116-118), **primeReciprocalInput** (Bounds/PrimeReciprocalTheorem.lean:28-32, uses the Mertens result Erdos970.Mertens.sum_prime_div_eq_log_log), **bravermanDepth22Input** (Circuits/BravermanDepth22Theorem.lean:11-16, invokes **bravermanDegree_logarithmic_budget** and **AC0Circuit.dyadic_comparison**) and **mrtLiouvilleShortInput** (ShortIntervals/MRTInputsTheorem.lean:16-17; short and prime-sparse bounds using **mrt_weak_hurwitz_growth**). See also [the direct-edge register](../correlation/lean007-paths.tsv).
* The [comparator specification](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/OrdinaryTwoPointCorrelations.json) is separate. The allowed base axioms there are propext, Classical.choice and Quot.sound. A placeholder in the challenge statement is not a proof or an admission in the solution. No claim is made here of reproducing a transitive kernel axiom report.

## 2. Change the divisor weights first

Simply applying (1) to the previous R9 sum risks losing two powers of log. Keep its \(X,L,V,D,S,B_V\), with \(m\) odd and \(n=m+2\), but replace the **whole** divisor split by
\[
 A'(m)=\sum_{d\mid m,d\le D}\mu(d)\log(m/d),\qquad
 R'(m)=\sum_{d\mid m,d>D}\mu(d)\log(m/d).
\]
Thus \(A'+R'=\Lambda\) exactly. The three short-containing terms
\(A'(m)\Lambda(n), \Lambda(m)A'(n), A'(m)A'(n)\)
still give \(SX+o(X)\) each after summation. Here are the checks necessary to reuse R9:

1. In each single-short main term the added factor is \(\log(m/D)\) or \(\log(n/D)\) times
\(\sum_{d\le D,\ d\ {\rm odd}}\mu(d)/\varphi(d)\ll_A L^{-A}\)
for every fixed A, by the same PNT convolution as R9 with the unweighted harmonic sum. The added profiles have sup norm plus variation \(O(L)\) and fit ordinary BV. To see the harmonic saving, factor the Dirichlet series as \(\zeta(1+s)^{-1}\) times an absolutely convergent series even at \(\Re s=-1/8\); split its coefficient index at \(\sqrt D\).
2. In the double-short CRT integral put \(z=m/X\), and use \(J(Y)\) of R9 and \(K(Y)=\sum_{k\le Y}\mu(k)/k\). Its scalar before \(X/2\) is the integral against \(V(z)\) of
\[
 \sum_{i,j}c_{ij}\{J(D/i)+\log(Xz/D)K(D/i)\}
 \{J(D/j)+\log((Xz+2)/D)K(D/j)\}.
\]
For \(i,j\le\sqrt D\), \(K\ll_A L^{-A}\); all terms with an index larger than \(\sqrt D\) cost \(O(L^4D^{-1/16})\) by the weighted absolute summability from R9. What remains tends to \(2S\). The lattice error is still \(O_V(D^2L^2)\).
3. For both-long \(de\le X^{1.02}\) split the two factors as \(\log(X/d)+\log z\) and \(\log(X/e)+\log(z+2/X)\). All four profiles formed from V are uniformly smooth on its fixed support. The zero frequency uses the same coprime PNT with weights at most logarithmic. The separated weights and derivative losses in the nonzero-frequency estimate in R9 are unchanged, including the half-integer product cutoff. Thus all this contribution is \(o(X)\) in signed sum.

Consequently with the geometric rows of R9 section 5, now writing B for \(B_0=m/d\), \(Q=n/e\),
\[
 L^2 B_V=SX+\sum_{B,Q}\log B\log Q\,C_{B,Q}(X)+o(X),\qquad
 C_{B,Q}(X)=\sum_{j} V(Bd/X)\mu(d)\mu(e).                 \tag{2}
\]
The exact row restrictions are \(B,Q\) positive odd coprime, \(BQ<5X^{.98}\), \(d=u+Qj,e=v+Bj>D\) with **both** \(d,e>D\), \(Qv-Bu=2\), \(0\le u<Q\), \(X<Bd\le 2X\), \(de>X^{1.02}\), and j in the parity giving odd d,e. The short geometric rows discarded in R9 remain negligible. In this representation the full edges \(B=1\) or \(Q=1\) are zero, not bounds inferred for the old representation.

## 3. Actual fixed-gap example and the squarefree correction

Write \(j=2k+\rho\), \(\rho=0\) or 1. The two forms are
\[
 (a_1,b_1)=(2Q,u+Q\rho),\quad(a_2,b_2)=(2B,v+B\rho),
 \qquad a_1b_2-a_2b_1=4.
\]
At \(B=3,Q=5\), one has \(u=v=1,\rho=0\), hence \(m=30k+3,n=30k+5\). The genuine row is
\[
 \log 3\log 5\,\sum_{X<30k+3\le 2X} V((30k+3)/X)\,
             \mu(10k+1)\mu(6k+1).
\]
For all large X the remaining divisor restrictions are automatic here. The input to (1) before removing square factors is \((10,6,1,1)\). The affine transfer uses \(l=60,b=6,h=4\); both progression arguments are twice \(m,n\), so complete multiplicativity gives back shift 2 after cancelling \(\lambda(2)^2=1\). The row includes composite values and is not itself a twin-prime count.

In any fixed row the correct identity is \(\mu(t)=\lambda(t)1_{\mathrm{squarefree}}(t)\). Fix \(K>\max(a_1,a_2)\) and impose only \(p^2\nmid a_i k+b_i\) for \(p\le K\) on both forms. This is an exact periodic mask modulo \(M=\prod_{p\le K}p^2\), also handling primes that divide a slope. For \(1\le k\le Y\) all larger bad primes are at most \(O_{a,b}(\sqrt Y)\), and each has at most \(Y/p^2+1\) hits on each form since its slope is invertible. Therefore the absolute truncation error is
\[
 O(Y/K)+O_{a,b}(\sqrt Y).
\]
On each retained residue \(k=Mt+r\), \(0\le r<M\), the new slopes are \(Ma_i\), intercepts \(a_i r+b_i\), and the determinant is \(4M\ne0\). A possible \(t=0\) endpoint costs at most one per class. Use (1) on each of these finitely many forms, first letting \(Y\to\infty\) for this K, **then** \(K\to\infty\). This proves \(o_{B,Q}(Y)\) for the unweighted Möbius prefix. It does not assume the error constant of (1) is bounded as M grows. Differences of prefixes and partial summation against the fixed smooth profile give \(C_{B,Q}(X)=o_{B,Q}(X)\).

## 4. What is really removed

For every fixed integer T the sum of \(|\log B\log Q\, C_{B,Q}(X)|\) over \(B,Q\le T\) is \(o_T(X)\). This is the absolute sum of the **signed row sums**, not the absolute summand mass. Choose \(X_j\) strictly increasing to infinity so that this total for \(T=j\) is at most \(X/j\) whenever \(X\ge X_j\). Then \(T(X)=\max\{j:X_j\le X\}\to\infty\) removes a growing rectangle in (2) for \(o(X)\). No explicit lower rate of growth follows by this argument. One may cap it from above by any prescribed divergent function. An explicit growing modulus estimate requires new work inside the source proof or an additional theorem.

The full cost before cancellation is bounded trivially by \(O(X L^4)\), from the length \(O(1+X/(BQ))\), the two logs, and the harmonic sums. A uniform little-oh of \(L^{-4}\) relative to \(X/(BQ)\) per retained row would suffice, but is much stronger than necessary. The target is a lower bound \(-(S-\varepsilon)X\) for the **aggregate** in (2) on arbitrarily large X. The untreated family still includes polynomially growing B and Q. Neither (1) nor the squarefree argument gives that lower bound.
