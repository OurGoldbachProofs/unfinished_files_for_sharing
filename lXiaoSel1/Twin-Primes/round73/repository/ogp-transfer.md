# OurGoldbachProofs: fixed +2 transfer audit, 2026-12-13 UTC snapshot

**Finding.** Of 11 public repositories at the sampled heads, the most useful exact integer input outside the collection is the source proof of ordinary Bombieri–Vinogradov in Nero. It pays a genuine fixed-residue remainder after removing the primality condition on the quotient. It does not supply the missing semiprime-only bound with a useful constant. The finite-field theorem, the conic operator and the energy estimates do not supply that bound either. No proof of the twin-prime conjecture is asserted here.

## 1. Inventory and deduplication

See ogp-pins.tsv, SHA256 323c8821f2053247ef4b6cd90cfc2a2a4a6ac55644185c66b2c0b08e79071dc7. Public organization API enumeration (public repositories, 100 per page, 11 results) followed by Git HEAD and branch match and a read-only source snapshot of each main branch. Per-repo counts by Git tree path: 4,218 file entries, 3,833 Lean, 31 TeX, 48 Python and 40 PDF. Across the 3,864 Lean/TeX paths there are **3,060 distinct blob IDs**, including the effects of vendoring. No two root trees coincide, but none of the five separate subject mirrors should be counted as an independent mathematical confirmation. The last TSV column compares exact Lean/TeX blobs to the collection; source revisions below need not have the same blob ID. Only shortlisted statements and proof edges were inspected in depth. No Lean replay, no third-party scripts executed, no claim of exhaustively checking 3,060 blobs or eliminating all axioms.

| Repository (all full heads in TSV) | Assessment |
|---|---|
| [anon-manuscript](https://github.com/OurGoldbachProofs/anon-manuscript/tree/66d7489e5d813a3902999a437c9fa6b7950aa173) | Current collection: 00, Elliott extensions 01–07, intermediate 08–10, conditional 11 and subjects 12–19. Paths moved since R13. |
| fouvry-iwaniec-bv-and-artin | Same 12 paper, changed author metadata/text, not a second bound. |
| general-skolem-decidability | 13, metadata differences; recurrence zeros/positivity. |
| non-cm-elliptic-artin | Same 14 family. The collection adds a quotient-distribution input file and statement, not the same revision; no applicable linear pair theorem identified. |
| abelian-surface-uniform-torsion | 15 family; 16 of 18 source blobs shared, main papers not identical. |
| beal-darmon-witt2-closures | 16 family; 32 of 33 source blobs shared and paper name metadata differs. |
| [Our-Proof-Nero](https://github.com/OurGoldbachProofs/Our-Proof-Nero/tree/ee2ee21bd4c36ef7533072a0280c80b0212f4bea) | 15 project folders with Lean. The prime-gap project supplies §2. The two other prime-titled projects concern prime pyramids and symmetric sums/products. |
| erdos-p953 | Square-root area bound. |
| vilenkin-dirichlet-pairing | Digit pairing and Vilenkin–Dirichlet cross-basis coherence, not a bound for primality after multiplication. |
| gaussian-five-prime-squares | At fd618e18, Conjectures/Goldbach/AlgfWaringGaussianFiveOddPrimeSquaresConjecture.lean:88–96: *five* squared Gaussian primes represent \(a+bi\) iff \(a\) is odd and \(4\mid b\). No size or two-input constraint corresponding to this target. |
| math-repository-standard | Repository conventions, not a theorem. |

## 2. A usable integer input and its precise limit

File root inside Nero: `Erdős Problem： The order of consecutive prime gaps/Lean/`. In the following named chain the call is visible in the body, not inferred from imports.

* GapsBV.lean:5–6, `Gaps.bombieriVinogradov`, calls `BombieriVinogradov.PrimeCountingConversion.weighted_to_prime_counting` (BombieriVinogradov/Assembly/PrimeCountingConversion/Main.lean:25–32), which uses `BombieriVinogradov.WeightedBombieriVinogradov.weighted_bombieri_vinogradov` (Assembly/WeightedBombieriVinogradov/Main.lean:31–36). BombieriVinogradov/Definitions/Statement.lean:26–31 is the public type: for all fixed \(\theta<1/2,\ A\ge1\), a \(C>0\) exists so that every \(x\ge3\) has
\[
 \sum_{q\le x^\theta}\max_{a\in(\mathbb Z/q)^*}
 |\pi(x;q,a)-\pi(x)/\varphi(q)| \le Cx/(\log x)^A .
\]
  These are proof bodies, not hypotheses in those declarations. No independent kernel verification here. The eight raw text hits of lines starting with “axiom” across Nero are in two vendored combination-tactic example blocks repeated twice, not evidence of a dependency of this result. No assertion about the complete transitive proof closure.
* The dyadic specialization `Gaps.bv` at GapsBV.lean:8–13 has level \(N^{1/3}\), via GapsBVInterface.lean:6–13. The unreduced statement is actually used at GapsMain.lean:62. The separate `Gaps.Sieve.pair_upper` at GapsSievePairUpper.lean:6–12, invoked in GapsSieve.lean:25, assumes \(m>0,\ K\ge3,\ \log K\le193m\), Good, \(W\le N^{.01}\), and VarEstimates. It bounds a particular squared sieve weight on **two shifted primes** \(n+H_i,n+H_j\), not a prime quotient. See GapsSieveBase.lean:10–23 for the weight and the Good conditions (including \(\max H_i\le\log N\)); one cannot discard the weight or set a variable slope \(r\) as a shift.

**Paper instantiation, not a declaration in Nero.** Write \(\beta=.30350,\ H=2C_2X/\log^2 X\). For a strip \(X^u<r\le X^v,\ \beta\le u<v\le1/3\), take \(r\) prime and \(m=rs,\ p=m+2\) prime. Drop primality of \(s\), and upper-sieve it at \(z=X^{.075}\) with odd level \(D=X^{1/2-v-\varepsilon}\), meaning odd sieve divisors up to \(D\), for sufficiently small fixed \(\varepsilon>0\). Parity of \(s\) is automatic apart from the irrelevant prime 2. For odd \(d\le D\), \(d\mid s\) is the prime class \(p\equiv2\bmod rd\). Each \(rd\) occurs only once since \(d<r\); the two endpoint estimates at \(X+2\) and \(2X+2\), using \(\theta=1/2-\varepsilon/2\), pay the whole absolute remainder, with any fixed log saving. The main term per row is \(X/((r-1)\log X)\) times local densities \(1/(\ell-1)\) on odd sieve primes. The standard dimension-one upper linear sieve has \(2<\log D/\log z<3\), \(F(t)=2e^\gamma/t\); its product is asymptotic to \(2C_2 e^{-\gamma}/\log z\). Therefore this strip costs at most
\[
 (2\log(v/u)/(1/2-v-\varepsilon)+o(1))H.
\]
Refine a fixed mesh, let \(\varepsilon\downarrow0\), and use prime Mertens. The resulting coefficient over just \(\beta<\log_X r\le 1/3\) is \(4\log(2(.5-\beta)/\beta)=1.033712\ldots\), enormously larger than a .0002378-scale threshold. This recovers a classical input, **not** a new improvement. In particular no estimate of the sign of the uncovered semiprimes follows.

## 3. Transfer boundaries for the other short-listed arguments

**Conic graph test requested by the coordinating reviewer.** In the [FI separate paper](https://github.com/OurGoldbachProofs/fouvry-iwaniec-bv-and-artin/blob/c2efbcab55bc9a58e7d257318d7dfa0e8a12113e/paper/main.tex#L1003-L1009) and the collection's 12 paper, equation (E) at raw lines 1003–1008 concerns
\[
 K_a f(x)=\mathbb E_{y\in\mathbb F_p^2}p\,1_{Nx\,N(y-x)=a}f(y),\quad a\ne0 ,
 \qquad\|K_a-J\|_{2\to2}\ll p^{-1/8}.
\]
The draft's distribution assertions at lines 70–100 concern primes of forms such as \(\ell^2+m^2\) with \(\ell\) prime: levels \(<1/8\) or \(<3/22\) on specified factorizable moduli, with the latter taking the supremum over **one fixed** residue outside the sum. Its zero hypotheses are discussed at line 164. Neither the prime variable nor its representation matches \(rs+2\). More decisively, for the actual forbidden relation \(rs=-2\) over \(\mathbb F_p^\times,\ p>2\), the normalized adjacency is \(Uf(r)=f(-2/r)\). It permutes the probability space and fixes constants, so \(\|(U-J)f\|_2=\|f\|_2\) on the entire mean-zero subspace, and \(\|U-J\|=1\). Even a tensor product of the same local permutations stays a permutation. A genuine extra averaging parameter or restrictions coupling different moduli would be needed; (E) cannot simply be transplanted.

**Collection 17, 18.** The [17 paper](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/17-small-q-fq-twin-primes-and-goldbach/paper/main.tex#L74-L108) really states a uniform \(\Lambda(F)\Lambda(F+h)\) asymptotic on monic degree \(n\) polynomials over fixed odd fields of size at least 1511, \(0\ne h\in\mathbb F_q[T]_{<n}\), with error \(O_q(q^{(1-10^{-7})n})\). Thus constant \(h=2\) is possible in odd characteristic, but the limit is \(n\to\infty\) over polynomial rings, not integer size. In characteristic two a literal shift 2 is zero. The [18 paper](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/18-thin-prime-and-fixed-q-goldbach-exceptional-sets/paper/main.tex#L85-L117) explicitly leaves isolated exceptions, and its near-unit level at lines 115–116 averages over residues with weight \(1/d\); dropping that average to retain only \(a=2\) loses a factor as large as \(d\). It does not give fixed-shift distribution of the desired strength. Both are paper-only folders here.

**Signs and true support.** In 00-all-scales-eps-elliott/lean/AllScalesEPSElliott/UnconditionalMain.lean:105–118, `AllScalesEPSElliott.unconditional_superpolynomial_rough_liouville_mobius` quantifies over one-bounded multiplicative \(g\), \(z\le\exp((\log X)^{c_z})\) with an existential exponent, and bounded log-power shifts and moduli. The exact prime indicator is not multiplicative and the theorem does not specify a log saving sufficient for replacing the true prime input. At elliott-extensions/03-polylog-short-interval-elliott/paper/main.tex:314–342, (T) allows arbitrarily good log savings for \(G(n)=G_0(s(n))\mu(r(n))\) on squarefree large parts against a shifted product carrying one prime from each of \(K\) chosen bands. That side cannot be the original prime for \(K\ge2\). Finally conditional-reductions/11-rci-hardness-implies-goldbach-and-hl/lean/FullHardyLittlewood.lean:93–102, `RciGoldbach.family_rci_implies_hl_asymptotic`, explicitly assumes two-sided data and a vanishing normalized advantage at each fixed outer index. The Lean implication alone does not construct those inputs at gap 2.
