# Two Lean source closures, 2026-12-12

Pinned tree `openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`. Run `py -3 -X utf8 static-check.py` from this directory. The script reads local data and disables lazy object fetching. No Lean, Lake, comparator, or upstream executable was run.

## Result

Both solution roots have all statically detected OAI imports present in the expanded checkout. Each file below is counted once per root, including the root file. Counts describe module imports, which can include declarations unused by the particular theorem.

| Root under OAI.NumberTheory | OAI files | Source lines | Normalized bytes | Distinct Mathlib imports | Distinct Lean imports |
| --- | ---: | ---: | ---: | ---: | ---: |
| Transcendence.Exponential.FourExponentials | 4,807 | 1,161,974 | 45,779,782 | 1,322 | 14 |
| ExtendedRiemannHypothesis.FormalConjectures | 1,081 | 199,784 | 8,190,240 | 434 | 3 |

264 shared files give a union of 5,624 files. All were on disk. After CRLF to LF normalization their Git blob IDs matched the pinned tree. No unresolved OAI imports or anomalous import lines were detected. External counts are distinct literal names imported directly by the scanned OAI modules. Their own dependencies were outside this check.

* Four exponentials uses 4,806 Transcendence files and one Approximation file.
* GRH uses 631 ExtendedRiemannHypothesis files and 377 Transcendence files. The initial restricted checkout stopped at TensorRate/MeanWidth.lean lines 2–3 and TensorRate/FlatLaw.lean line 8. After including LinearAlgebra/SpectralBooks, WidthSphere.lean line 1 and AngularWidth.lean line 3 led outside that directory. The expanded checkout supplied all 73 additional files, comprising 36 LinearAlgebra/SpectralBooks, 36 Probability/Perceptron and one Analysis/AffineBernstein file.

## Statement and proof entry points

* `lean/formalization.yaml` lines 1304–1306 and `ComparatorChallenges/ComplexFourExponentials.json` select `four_exponentials_logarithm`, the algebraic-coefficient logarithm form, at FourExponentials.lean lines 25–28. It projects the second conjunct of `four_exponentials`. The rational version `four_exponentials_conjecture` projects the first and has a separate comparator configuration. Proofs/JointPeriods.lean lines 372–375 supplies `MixedTate.FourExponentials.assembled` via `assemblyStep` and `Exponential.LogAI.assembled`.
* `lean/formalization.yaml` lines 1512–1514 and `ComparatorChallenges/ExtendedRiemannHypothesis.json` identify `GRH.generalized_riemann_hypothesis` at FormalConjectures.lean lines 179–208. A primitive complex Dirichlet character of nonzero modulus and a zero outside the specified integer trivial zeros imply real part one half. The modulus-one branch uses RH. The other branch excludes both half planes outside the open strip then applies `regularOffLine`, whose lines 124–154 use cyclotomic Artin L-functions and Euler-factor comparison. The same comparator also covers ordinary RH and Dedekind ERH.

## Limits

The lexical scan masks strings and comments, including nested block comments. It found no listed flags such as `sorry`, `sorryAx`, `admit`, `axiom`, `native_decide`, or `unsafeCast` in either solution closure. The statement templates under ComparatorChallenges contain deliberate `sorry` stubs outside both solution closures. Both JSON configurations permit propext, Quot.sound and Classical.choice. This is a declared policy only.

The script is a lexical approximation. It cannot establish elaboration, semantic equivalence of declarations, absence of hidden axioms, correctness of metaprograms, or kernel acceptance. Reproducing a proof would require the pinned Lean v4.34.1 and dependencies including mathlib `d13f23b723b8a846827a245b89c10fc7d3f11612`, actual builds, and independent statement and axiom checks. No such verification is claimed.
