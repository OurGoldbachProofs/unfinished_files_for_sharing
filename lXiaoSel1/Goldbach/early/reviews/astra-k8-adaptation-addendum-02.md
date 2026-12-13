# Independent addendum on the joint Lean import

**Verdict.** The namespace adaptation preserves both public theorem statements. Lean 4.36.0 checked them together with `--trust=0` on 3 December 2026 at 01:49:25 UTC. Verification receipt

I reconstructed `ScopedBulk.lean` byte for byte from the pinned 540,563-byte bulk source by inserting `namespace GoldbachK8BulkAdapted` after its two imports and the matching `end` at EOF, including the surrounding newlines. These insertions account for all 60 additional bytes. Both SHA-256 hashes match the manifest. The original contains zero `_root_.` references. The runner’s only code edit changes its target directory. Its copy also converts 76 LF line endings to CRLF. Adaptation manifest

The single-import examples reproduce both original types and proof names. The joint examples preserve both type strings verbatim and qualify only the bulk proof name. All four builds exited zero. I matched their source and log hashes and checked the individual and joint axiom outputs. Each target lists exactly `propext`, `Classical.choice` and `Quot.sound`. Joint examples · Joint axiom output

This verifies joint availability of the two ingredients through the adapted import. The original joint import still has its recorded collision. The assembled positive-excess bound and the conditional deduction of \(G(1.782)\) retain their paper-proof status. [Earlier fidelity review](astra-k8-consumer-review-01.md)
