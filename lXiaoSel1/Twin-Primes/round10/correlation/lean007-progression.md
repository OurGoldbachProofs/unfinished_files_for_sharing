# R10. OpenAI 007: a genuine progression transfer with growing square truncations

**Status.** Static source audit plus a **paper adaptation**, not a claim that the growing-modulus version below occurs verbatim in Lean. No Lean execution, comparator replay, or independent kernel checking here. The output is an unweighted estimate for a slowly growing family of the actual determinant-two rows. Its savings suffice with the new log B log Q weights, but are **too small** after the original two logarithms of [power-fibers §5](../../round09/lead/power-fibers.md). No upper bound of the needed strength is claimed.

## 1. Scope, pin, and actual proof uses

Pin throughout: [openai/math at 0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1). [Docs 007](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/007.md) maps two comparator challenges to the manuscript; the scope here is the **quantitative Liouville branch** of [OrdinaryTwoPointCorrelations.json](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/ComparatorChallenges/OrdinaryTwoPointCorrelations.json), not the separate Elliott challenge. Comparator statements with placeholders are not used as evidence of proofs. In the solution, paths below use base **lean/OAI/NumberTheory/TwoPoint/** unless otherwise stated, and declaration names use prefix **OAI.TwoPointCorrelations.** unless a full name is given.

[lean007-paths.tsv](lean007-paths.tsv) lists 71 selected directed source edges with repository-relative paths, **fully qualified** names, declaration lines and **proof-body use lines**. It is a textual dependency witness for the branches below (not an import graph or a kernel dependency check). The entry edge is [lean/OAI/NumberTheory/TwoPointCorrelations/FinalMain.lean:10–16](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPointCorrelations/FinalMain.lean#L10-L16), **OAI.OrdinaryTwoPointCorrelations.liouville_log_saving** invoking **OAI.TwoPointCorrelations.liouvilleLogSaving** at Main.lean:10–11. It concludes an absolute $c>0$, then for any positive slopes and nonnegative intercepts with unequal cross products a form-dependent constant, and then a prefix bound $C X/\log^c X$ on Liouville pairs. The chain through MainWithMRTInputs.lean:11–12 and PartiallyDischargedMain.lean:12–14 goes to Bounds/ConditionalLiouville.lean:43–46, which invokes both quantitative affine transfer and the progression theorem.

The intermediate lemmas below do have hypotheses; in the source solution these are filled by proved declarations, **not** supplied to the top-level statement as unproved hypotheses. The four witnesses are **OAI.TwoPointCorrelations.modFiveThetaInput** (Fourier/ModFivePrimeNumberTheorem.lean:116), **OAI.TwoPointCorrelations.primeReciprocalInput** (Bounds/PrimeReciprocalTheorem.lean:28), **OAI.TwoPointCorrelations.bravermanDepth22Input** (Circuits/BravermanDepth22Theorem.lean:11), and **OAI.TwoPointCorrelations.mrtLiouvilleShortInput** (ShortIntervals/MRTInputsTheorem.lean:16). The comparator permits propext, Quot.sound, and Classical.choice. Static token screening of 1,465 files under TwoPoint and the one FinalMain file returned no direct sorry/admit/axiom/unsafe outside stripped comments. This is not a claim about the transitive axiom set; not all files were read semantically. The individual inspections were on the selected paths below. Neither the fixed-parameter theorem nor its proof-body adaptation gives a certified Lean statement about twins.

### A. The actual progression estimate

[Bounds/ConditionalLiouville.lean:15–41](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/ConditionalLiouville.lean#L15-L41), **OAI.TwoPointCorrelations.conditional_liouville_progression**, assumes the four inputs above. It supplies absolute $c>0$, then for each $h,l>0$ and natural b there exist $C>0$ and a sufficiently large X threshold, giving
$$
 \left|\sum_{1\le n\le X,\ n\equiv b\ (l)}\lambda(n)\lambda(n+h)\right|
 \le C X/(\log X)^c .
 \tag{1}
$$
The definition is Basic.lean:33–34. The **ambient** X is not divided by l. The intermediate [Bounds/QuantitativeFixedScale.lean:16–51](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/QuantitativeFixedScale.lean#L16-L51), **OAI.TwoPointCorrelations.quantitative_fixed_scale**, places $A\ge1000,W\ge10$ before h and l; for fixed h,l its bound and threshold are already uniform in b. It gives a bound on the mean for $X\ge\exp(U^A)$ in terms of $\exp(-J)$ where $J=\mathrm{primeSupplyCount}(W,U)$. Here **U denotes the source variable L**, to distinguish it from $\log X$. Bounds/LogSavingScale.lean:10–26 (used at ConditionalLiouville:38) gives, with $U=(\log X)^{1/A}$,
$$
 e^{-J}\le e(\log X)^{-c},\qquad c=\frac1{1200WA}\le \frac1{12000000}.
$$
This upper bound concerns the exponent actually extracted by this proof, not a barrier for all methods.

### B. What the rough correlation really tests

[Bounds/RoughLiouvilleShifts.lean:16–26](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/RoughLiouvilleShifts.lean#L16-L26), **OAI.TwoPointCorrelations.rough_liouville_shifts**, assumes only the prime reciprocal and Liouville MRT inputs. For fixed positive integer h, there is C, and for all large U, **uniformly** for $Y\ge e^{U^{1000}/2}$, $e^{U^{199/200}}/2\le D_0\le e^{2U}$, all positive moduli l, all classes b and arbitrary finite $Z\subset[D_0,2D_0)$ avoiding primes $\le e^{U^{99/100}}$,
$$
 \left|\frac1Y\sum_{n\le Y,\ n\equiv b\ (l)}
      \sum_{z\in Z}\frac{\lambda(n)\lambda(n+hz)}z\right|
 \le C U^{-21/20}.
 \tag{2}
$$
See Bounds/RoughShiftAverage.lean:19–23 and Bounds/WindowPolynomialBounds.lean:115–116. The source uses this through **OAI.TwoPointCorrelations.quantitative_rough_real_bin**, then **OAI.TwoPointCorrelations.quantitative_residue_bin** (cost l), partial tuples, canonical nonraw bins and centering, up into quantitative_fixed_scale; use lines are in the table.

For h=2, (2) bounds an average over **gaps $2z$**, not gap 2; $z=1$ is excluded. Restricting to n divisible by z and dividing by z would cost the lost density, and b,l must be common to the whole shift set in (2). Even isolating one allowed z permits an unweighted error $CzY U^{-21/20}\gg Y$. Thus the valid transfer to fixed gap 2 is through the centering, deletion and spectral assembly, not by substituting a singleton shift. It is also not a test of $P^-(n)>X^\alpha$ for the running n.

## 2. Paper uniformization of A for h=2

We claim that for the **same witnesses** A,W as in the construction and all sufficiently large U,
$$
 1\le l\le U,\quad X\ge e^{U^A},\quad b\in\mathbb N
 \quad\Longrightarrow\quad
 |\text{left sum of (1) at }h=2|\ll l^2 X e^{-J}.
 \tag{3}
$$
The constant and U threshold here do not depend on l. This is a paper rerun with uniform inputs, **not** the inference that fixed-l eventual quantifiers can be interchanged. Here are the replacements needed in the proof. Use $E=$ primes dividing $2l$ as at QuantitativeFixedScale:33–42; $E\subset[2,2U]$.

1. **The two supplies.** Bounds/PrimeSupplyGeometry.lean:14–22, Fourier/ModFivePrimeBands.lean:27–28 and Fourier/ModFivePrimes.lean:25–40 distinguish the centered bands ($p\equiv1\bmod5$) from padding ($p\not\equiv1\bmod5$). All centered bands start above $\exp(U^{199/200})>2U$ by their endpoint formula. Thus the entire centered supply, including every slice, is independent of E in this range. In Bounds/PrimeSupplyScale.lean:43–58 use **OAI.TwoPointCorrelations.ModFiveThetaInput.eventually_actual_prime_supplies** at empty E. Do **not** make the same deletion-free equality for padding. The upper harmonic and log moments for padding are monotone under removal: [Bounds/PaddingDegreeTail.lean:50–83](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/PaddingDegreeTail.lean#L50-L83) and Bounds/PaddingLogMoment.lean:25–80 use the constants for empty E, by nonnegativity. This makes the bounds on the padding mass, degree, count and log means simultaneous for all E. In particular the retained probability, total mass and pool thresholds are uniform; see Bounds/PaddingRetainedProbability.lean:61–68, Walks/CanonicalRetainedMass.lean:14–24 and Bounds/ActualPrimeScale.lean:43–72.
2. **The exceptional reverse inequality has a controlled loss.** [Bounds/PaddingPrimeOscillation.lean:71–111](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/PaddingPrimeOscillation.lean#L71-L111), **OAI.TwoPointCorrelations.ModFiveThetaInput.padding_oscillation** and **OAI.TwoPointCorrelations.ModFiveThetaInput.padding_small_ball**, are proved using ModFiveThetaInput. For all $U\ge1,|t|\le2$, subtracting E from the empty-E oscillation loses at most $2\sum_{p\in E}1/p$ since $0\le1-\cos(t\log p)\le2$. Thus the lower bound $\frac34\log(1+U|t|)-C_0$ loses that much and no more. The small-ball constant at line 108 becomes
$$
 C_p=20\exp\left(\tfrac85(C_0+2\sum_{p\in E}1/p)+\tfrac{64}5\right)
 \ll(1+\omega(2l))^{16/5}\ll l^2,
$$
because the j-th distinct prime is at least $j+1$, and $\omega(2l)\le\log(2l)/\log2$. This bound is simultaneous; no further large-U condition is introduced by small-ball. The path up to the deletion coefficient is linear: Bounds/PaddingResidueTilt:91–92, ActualPaddingResidues:66–67, ActualPaddingMarginal:71–72, ActualPaddingCuts:48–49 and 149–152, PaddingCutCost:73–75, VariablePaddingDeletion:87–89, ShiftedPaddingBound:39–41, then Walks/CanonicalShiftedDeletion:59–62. Each uses the *same* witness C. The additional eventualness at the keep-loss step is the padding degree tail paid in item 1. The separate rare-event and tuple-degree branches use only fixed h,W, absolute cutoffs and the same uniform pool bounds (Bounds/ShiftedRareDeletion:41–45 and 129–135, ActualProhibitedDensity:35–38, ActualRareRow:72–73, ShiftedDegreeDeletion:34–36). Therefore $C_d=C_p$ suffices. Bounds/FinalCorrelationBound.lean:11–20 is a numerical inequality for every nonnegative C, with no threshold depending on C.
3. **Centering.** In Bounds/QuantitativeTupleBins.lean:55–80 the constant and U threshold precede l, the tuple parameters, and the unit condition. In Walks/CanonicalPartialCentering.lean:59–64 the next constant is exactly $lC$, and the extra eventual statements use the uniform centered slices, extracted windows and pool bounds above. Unit conditions in Walks/CanonicalTupleSlices.lean:46–55 and Bounds/QuantitativeCenteringAssembly.lean:71–73 use deletion of the primes of l, which is why E was retained. Walks/CanonicalCenteringBins.lean:72–74 multiplies by 101 and QuantitativeCenteringAssembly:38–40 preserves that constant. Hence $C_c\ll l$ with a common threshold.
4. **Spectral part.** In Bounds/ActualAffineWordComparison.lean:19–37 the eventual quantifier precedes the modulus, subject to coprimality with the pool. This holds by Bounds/ActualPrimeAffineWordComparison.lean:14–27,115. The progression test norm in Walks/BlockTesting.lean:100–109 has its eventual quantifier before all positive moduli. Following the path in the table back through the comparison, interval matrix, spectral tail, compression, affine testing, block testing and retained prefix, the other eventual bounds are absolute, fixed-h,W or uniform pool bounds. In particular the interval matrix uses Bounds/ActualPrimeMatrix.lean:59–60 through ActualBlockTrace:53. In Bounds/ActualRetainedBin.lean:43–45, the separate eventual condition on l is just $l\le\exp(U/4)$ (Walks/RetainedRowScale.lean:67–72), automatic above one fixed threshold. The final multiplier in Walks/RetainedFinalScale.lean:107–145 is $C_s=1212\,e\,l^2+606$, where e is Euler's number.

Finally Bounds/QuantitativeFixedScale.lean:43–51,103–108,127–130 uses $C_s+4C_d+2C_c+19\ll l^2$ and otherwise only the preceding estimates, numerical bounds for fixed A,W and the fixed shift. This proves (3) on paper. The explicit exponent c is expressed in terms of absolute existence witnesses; no practicable numerical starting X is certified.

## 3. A real determinant-two rectangle; distinguishing the two choices of logarithms

Write $L=\log X$, $D=\sqrt X\exp(-L^{1/10})$, $T=L^{c/56}$ and $R=T^4$. Use odd coprime positive $B,Q\le T$, $d=m/B,\ e=(m+2)/Q$ integral, and odd $m\in(X,2X]$. Then $d,e>D$ and $de>X^{51/50}$ automatically for large X. The congruences select one class modulo $2BQ$, and $Qe-Bd=2$; thus these are the actual rows, not an auxiliary shift average. For example $B=3,Q=5$ forces $m=30j+3$, $d=10j+1,\ e=6j+1$ with $5e-3d=2$. We prove
$$
 \sum_{B,Q}\ \sup_{X\le Y\le2X}
 \left|\sum_{\substack{X<m\le Y,\ m\ \mathrm{odd}\\ B\mid m,\ Q\mid m+2}}
          \mu(d)\mu(e)\right|
 \ll X L^{-c/56}.
 \tag{4}
$$

Indeed $\mu(d)=\lambda(d)\sum_{r^2\mid d}\mu(r)$ and similarly for e. Truncate both square-divisor sums at R. Since $\lambda(d)\lambda(e)=\lambda(B)\lambda(Q)\lambda(m)\lambda(m+2)$, each truncated pair $r,s$ gives one class or none modulo $l=2BQr^2s^2$: both square factors must be odd and any common divisor of $Br^2$ and $Qs^2$ divides 2. The modulus obeys $l\le2T^{18}\le L^{1/A}$. In (3) take $U=L^{1/A}$ for **both** endpoints, obtaining $\ll l^2 X L^{-c}$ per difference. Summed over all rows and r,s this is $\ll T^6 R^{10} X L^{-c}=X L^{-10c/56}$.

For the tails let $A_R(n)=\sum_{r>R,\ r^2\mid n}1$ and $A_0$ denote the same without truncation. Uniformly in M,
$$
 \sum_{n\le M} A_R(n)^2\le M\sum_{r,s>R}[r,s]^{-2}
 \ll M\sum_{g\ge1}g^{-2}\min(1,g/R)^2\ll M/R
$$
for $R\ge1$, on writing $r=gu,s=gv$ with coprime u,v. The full squared mass is $\ll M$ by the same convergent series. Bound the product error by $A_R(d) A_0(e)+A_0(d) A_R(e)$; each argument is injective as m runs in its row. Cauchy gives $O(X/\sqrt{BQR})$ per row, hence $O(TX/\sqrt R)=O(X L^{-c/56})$ in all, also for all prefixes. This proves (4).

* In the original (5) of power-fibers, partial summation against $V(m/X)\log(d/D)\log(e/D)$ costs $O_V(L^2)$ by sup norm and variation. The bound is **not** $o(X)$.
* In the alternative exact expansion $\Lambda(m)=\sum_{d\mid m}\mu(d)\log(m/d)$ on **both** sides, the long-long weight on these rows is $V(m/X)\log B\log Q$. Thus (4) and partial summation give the genuine aggregate absolute-row bound
$$
 O_V\!\left(X L^{-c/56}(\log T)^2\right)=o(X).
 \tag{5}
$$
This use requires rechecking the short terms with the new weights; it is not permission to swap logarithms solely in one term of the old identity. Rows with B or Q equal to 1 now have zero weight. This removes only the corner $B,Q\le T$ in the alternative decomposition. It does not handle the family up to $BQ<5X^{49/50}$ or provide a positive lower bound on twin counts.
