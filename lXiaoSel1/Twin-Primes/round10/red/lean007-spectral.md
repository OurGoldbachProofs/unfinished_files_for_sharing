# R10 | 007 spectral / trace audit and the determinant-two test

**Status.** Static source audit, not a Lean run. For the new paper transfer see
[marked-fibers.md](../../round11/red/marked-fibers.md). The original integer target is
[power-fibers §5](../../round09/lead/power-fibers.md). No assertion of twins,
a new priority claim, or an independent kernel replay.

## 1. What was actually read

Pin for **every** path below:
[openai/math at 0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1).
[lean/docs/007.md](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/007.md)
identifies the statements. There is no need to infer an implementation from
the comparator stubs. The actual proof branch begins in
[lean/OAI/NumberTheory/TwoPointCorrelations/FinalMain.lean:10–16](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPointCorrelations/FinalMain.lean#L10-L16).
The root declaration is **OAI.OrdinaryTwoPointCorrelations.liouville_log_saving**.
It proves existence of one positive c, then **for each fixed** pair of natural
slopes \(a_i>0\) and intercepts \(b_i\ge0\) with
\(a_1b_2\ne a_2b_1\), a constant C depending on the forms such that
\(|\sum_{1\le k\le X}\lambda(a_1 k+b_1)\lambda(a_2k+b_2)|
\le CX(\log X)^{-c}\) for all real \(X\ge3\). This is unweighted.

The companion [TSV](lean007-spectral-paths.tsv) gives **68 selected proof-body
call edges in 54 files**, each with full name, path, declaration line and
actual use line (including field notation), checked against file text at the
pin. The first 63 are the quantitative branch; the last five identify the
public short-exponential wrapper through the binary theorem. Imports alone
are not counted. Static screening of these 54 solution files found no direct
sorry/admit/unsafe/axiom/opaque/native_decide tokens after simple comment
stripping. This is neither a check of every declaration in those files nor
a transitive axiom audit. In particular, no assertion here is based on
building a comparator statement. We did not audit all auxiliary proofs of
the circuit theorem, character estimates, rare-word enumeration, external
dependencies, or the whole qualitative Elliott section. "Proved" below
means an explicit source proof term, not a kernel rerun by us.

**Names and paths.** In this file each B/, W/ or S/ path abbreviates
**lean/OAI/NumberTheory/TwoPoint/** followed by **Bounds/**, **Walks/** or
**ShortIntervals/**, respectively, and an implicit .lean extension. Full
identifiers are given here or on both sides of the TSV. Every listed
conditional theorem has explicit hypotheses. In the root theorem the
input propositions are discharged: OAI.TwoPointCorrelations.modFiveThetaInput
(Fourier/ModFivePrimeNumberTheorem:116), OAI.TwoPointCorrelations.primeReciprocalInput
(B/PrimeReciprocalTheorem:28), OAI.TwoPointCorrelations.bravermanDepth22Input
(Circuits/BravermanDepth22Theorem:11), and OAI.TwoPointCorrelations.mrtLiouvilleShortInput
(S/MRTInputsTheorem:16–17). See the direct applications at Main:11,
MainWithMRTInputs:12 and PartiallyDischargedMain:14. These are not extra
conjectures at the root. The main proof uses B/QuantitativeFixedScale:16,
a conditional fixed-scale assembly, through B/ConditionalLiouville:22,46.

## 2. The useful declarations and the actual quantifiers

1. [B/SpectralTransfer:68–113](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/SpectralTransfer.lean#L68-L113):
**OAI.TwoPointCorrelations.noncommuting_spectral_transfer**, proved.
Finite family of self-adjoint operators \(B_i\) on a finite-dimensional
complex Hilbert space, self-adjoint idempotent P, \(m\ge0\);
\(\|B_i\|\le m\), \(\sum_i\|B_i v\|^2\le m^2\|v\|^2\) for \(Pv=v\),
and \(\rho(H)\le m\) for \(H_{ij}=1_{i\ne j}B_j\) imply
\(\|P\sum_i B_iP\|\le3m\). It is the common-m theorem actually invoked at
B/GraphSpectralTransfer:37. The max variant at lines 117ff is **not** the
invocation there. No commutation of different pieces is needed. The
projection does not eliminate the radius hypothesis on the full lift.

2. [B/MatrixSpectralTail:34–57,75–83](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/MatrixSpectralTail.lean#L34-L83):
**OAI.TwoPointCorrelations.FiniteLaw.matrix_spectral_tail** and
**OAI.TwoPointCorrelations.FiniteLaw.matrix_spectral_tail_add_one**, proved.
For any finite probability law, finite real matrices \(A_x\), \(k>0\)
integer, \(B\ge1\), a bound
\(\mathbb E\|A_x^k\|_F^2\le B^{2k}+1\) gives
\(\Pr(\rho(A_x)>2eB)\le e^{-2k}\).
The base version uses \(B>0\), no +1 and threshold \(eB\).
These apply also to nonsymmetric H. The moment is a **hypothesis**, not an
automatic consequence of sparsity. The +1 version is used at
B/ActualAffineSpectralTail:68.

3. [B/ActualAffineWordComparison:19–45](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/ActualAffineWordComparison.lean#L19-L45):
**OAI.TwoPointCorrelations.BravermanDepth22Input.eventually_actual_affine_word_comparison**,
proved from the named circuit input. There is \(A\ge1000\), then for **all
sufficiently large** U (the source calls this L), all admissible prime data
and closed words, and then **all** \(a,l,N\) with
\((l,p)=1\) for every pool prime and \(N\ge e^{U^A/2}\), the integer
average at \(a+lx\) differs from the residue-law average by at most
\(e^{-U^9}\). The detailed premises include prime bound \(B\le e^U\),
nonempty union, rank cutoff \(s\le U\), \(J+M'\le U^2\), pair count
\(\le e^{101U}\), word length \(r>0,\ r+1\le4U,\ rJ\le U^2\), disjoint
center bands, legal column assignments, padding degree \(\le100\log U\)
and zero displacement. This is **not** a theorem for arbitrary new edge
coefficients. Its use at B/ActualPrimeAffineWordComparison:59,106–115
is critical for the moving-modulus observation below.

4. [B/ActualAffineIntervalMatrix:14–46](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/ActualAffineIntervalMatrix.lean#L14-L46)
and [B/ActualAffineCompression:27–54](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/ActualAffineCompression.lean#L27-L54):
**OAI.TwoPointCorrelations.ModFiveThetaInput.eventually_actual_affine_interval_matrix_uniform**
and **OAI.TwoPointCorrelations.ModFiveThetaInput.eventually_actual_affine_compression_uniform**,
proved from prime and circuit inputs. The statements put \(A\ge1000\)
before fixed positive gap h, modulus l, fixed E containing their prime
divisors and \(W\ge1\); only **then** sufficiently large U. For each
\(0<\eta\le1\), eligible pairs satisfying PaddingPairEligible, a
**frozen** gate on tuple labels and two block coordinates, \(a,N\) with
\(N\ge e^{U^A/2}\), the first theorem gives the moment above for
\(k=\lfloor U\rfloor,\ J=\lfloor\log U/(1200W)\rfloor,\ K=e^{4J}\),
\(B=K(2e^{150}\sqrt W)^J\). For symmetric gates written with the numerical
product label, the second gives
\(\Pr(\|P\sum B_iP\|>6eB)\le e^{-2k}\), block size
\(M=\lceil e^{103U}\rceil\), origins \(a+lx,\ 0\le x<N\).
The P,Q pools, signed centers, padding weights, endpoint cuts and
forbidden-site mask are canonical. Arbitrary dependence of the gate on
the randomized origin is **not** among the premises. The proof uses the
actual residue trace B/ActualPrimeMatrix:31–59 via B/ActualBlockTrace:53,
and the integer comparison above, then B/PrimePhysicalMatrix:66,
B/GraphMatrixCompression:65,74 and the common-m transfer.

5. [W/BlockTesting:71–80](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Walks/BlockTesting.lean#L71-L80):
**OAI.TwoPointCorrelations.BravermanDepth22Input.eventually_padding_test_norm**,
proved given the circuit input. There is \(A\ge1000\); for large U, any
prime set \(Q_p\subset[2,e^U]\), any finite sites and any one-bounded
complex f, any \(a,N\) with \(N\ge e^{U^A/2}\), the consecutive-origin
mean squared norm of the degree-truncated
\(v_t(i)=5^{\omega_{Q_p}(i+t)/2} f(i+t)\) is \(\le2M S\),
\(S=\prod_{p\in Q_p}(1+4/p)\). The source uses the progression variant
through W/BlockTesting:110, B/ActualAffineTesting:47. The latter also
invokes **OAI.TwoPointCorrelations.projected_padding_graph_test**
(B/ProjectedGraphTesting:42–57) at line 97; for prime disjoint bands
of harmonic masses \(\le2W\), injective sites and nonnegative padding
coefficients it bounds the quadratic test even on bad blocks by
\(2MK(8W)^J5^{400\log U}\). These are genuine test-vector bounds,
not estimates for the uncentered product.

6. [W/CanonicalShiftedDeletion:34–52](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Walks/CanonicalShiftedDeletion.lean#L34-L52):
**OAI.TwoPointCorrelations.BravermanDepth22Input.eventually_canonical_shifted_source_deletion_uniform**,
proved given circuit and prime inputs. For fixed h,E as above, \(W\ge10\)
and fixed bin-count exponent, some C and all large U, it bounds the
**nonnegative** loss at arbitrary source translations per bin/d/q,
assuming the two eligibility implications, a polynomial bin count and
each length \(\ge e^{U^A/2}\). The exact bound divided by \(SV_*\) is
\(2^J(C/K+U^{-100}+e^{-2WJ})+2e^{-U^{.9}}\).
It is used at B/QuantitativeFixedScale:27,104–109 for the two endpoints.
It can dominate a subset of the original edges with arbitrary additional
one-bounded factors without changing the original cut system.

7. [S/MRTWeakVKApplications:39–44](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/ShortIntervals/MRTWeakVKApplications.lean#L39-L44):
**OAI.TwoPointCorrelations.MRTWeakHurwitzGrowthInput.liouville_distance**,
proved from the growth input, gives \(\mathbb D^2(\lambda,\chi n^{it};Z)
\ge .1\log\log Z-O(1)\) for large Z, every \(q\le(\log Z)^{1/125}\),
Dirichlet character and \(|t|\le Z\). Used at S/MRTWeakVKTheorem:16;
the growth input is furnished at Halasz/HalaszWeakHurwitzTheorem:13.
**OAI.TwoPointCorrelations.mrtShortExponentialInput** (S/MRTInputsTheorem:12–13)
proves the exact [PublishedInputs:39–61](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/PublishedInputs.lean#L39-L61)
general bound for **each** \(10\le H\le Z\), then **each** one-bounded
multiplicative f with squared-distance lower bound D for moduli
\(\le\min((\log Z)^{1/125},(\log H)^5)\) and \(|t|\le Z\), and all
fixed frequencies. Its normalized mean error is
\(O(e^{-D/20}+\log\log H/\log H+(\log Z)^{-1/700})\). The public
wrapper is used at Main:15 by the binary branch; the quantitative
Liouville branch *independently calls the underlying*
**OAI.TwoPointCorrelations.MRTWeakHurwitzGrowthInput.short_exponential**
at S/MRTWeakVKTheorem:16. No appeal here to the nonuniform final
qualitative Elliott conclusion.

8. [B/RoughFourierSieve:17–25](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Bounds/RoughFourierSieve.lean#L17-L25):
**OAI.TwoPointCorrelations.PrimeReciprocalInput.rough_fourier**, proved
given the prime reciprocal input. For large U, \(H\ge e^{U^{.995}}/2\),
positive h and any subset of \([H,2H)\) with no prime \(\le e^{U^{.99}}\),
the harmonic polynomial on frequencies hz has sup norm \(O(U^{-.99})\)
and fourth moment \(O(H^{-1}U^{-3.96})\). Used at
B/RoughLiouvilleShifts:27,45. It does not directly apply to shift z=1.

## 3. Actual obstruction on the integer determinant rows

In the notation of power-fibers write \(m=B_0d,\ m+2=Q_0e\).
Take a bipartite graph with two copies of the divisor vertices indexed by
d and e. Each label r (a row, box, or a subfamily) gives its nonnegative
weighted adjacency \(A_r\) after omitting nonsquarefree endpoints. The
Möbius-signed adjacency is **exactly**
\(C_r=U_0 A_r U_0\), where the same diagonal involution \(U_0\) on both
copies is the corresponding Möbius sign. Consequently the lift with
blocks \(1_{r\ne s}C_s\) is conjugate by \(I\otimes U_0\) to the unsigned
lift. Every Frobenius moment, spectral radius, one-piece norm and projected
norm with a coordinate projection is identical; so is the optimal square
bound. Arbitrary common congruence filters, row-length filters and
nonnegative weights do not change that fact. This applies to the **raw**
determinant adjacency, not to an additional genuinely centered dilation.

For \(B_0=Q_0=1\) the row is a matching and the odd squarefree pair mass
against smooth compact \(V\ge0,\ \int V=1\) is
\(\left(\frac12\prod_{p>2}(1-2/p^2)+o(1)\right)X\): impose finitely many
square restrictions by CRT, then bound the discarded tail by
\(O_V(X\sum_{p>Y}p^{-2}+\sqrt X)\) and let Y grow. The original double
logs multiply this by \((1/4+o(1))(\log X)^2\). Hence even this **actual**
one-row example rules out a uniform \(o(X)\) absolute spectral estimate
that must hold equally for the unsigned test. Under the different
\(\log B_0\log Q_0\) centering this row vanishes; instead take \(B_0=3\),
\(Q_0=5\): \(m=30j+3,\ d=10j+1,\ e=6j+1\). These affine forms have at most
two forbidden residues modulo every \(p^2\), none at 2, and for \(p=3,5\)
one is identically 1 mod p, so the same squarefree CRT argument gives
positive density and unsigned weight \(\asymp X\). This is a limitation
of the tested invariant, not a lower bound on the true signed sum.

## 4. Paper-only source map

The manuscript section named
[quantitative/07-spectral.tex](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/quantitative/07-spectral.tex)
is TeX, not a Lean filename. Its noncommuting, compressed-norm and testing
steps correspond to items 1–5. Its notation is useful together with
[01-setup](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/quantitative/01-setup.tex)
and [03-analytic](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/build/quantitative/03-analytic.tex).
The new frozen gates, local coefficient extraction and integer transfer in
the companion note are paper arguments, not source declarations.
