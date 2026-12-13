# R3 / source integrity: two distinct Ratliff records

Checked 2026-12-13 UTC. Reading the author's files is not certification of their claims. No attached program was run. All records below are public preprints, not evidence of peer review.

| Subject | Concept | Actual version chain by publication date | Latest PDF MD5 |
|---|---:|---|---|
| [Quotient-weighted Type II](https://zenodo.org/records/20287705) | 20287704 | [one record only](https://zenodo.org/api/records/20287705/versions): 20287705 (2026-05-19); [latest](https://zenodo.org/api/records/20287705/versions/latest) still resolves to that same ID | fe1c14bd3c2f179940100f10dc0e3e50 |
| [Rough Chen](https://zenodo.org/records/24441524) | 20337410 | [four records](https://zenodo.org/api/records/24441524/versions): 20337411 (05-22), 20377159 and 20383867 (05-25), then [24441524](https://zenodo.org/api/records/20377159/versions/latest) (2026-11-22) | 804542be15dfdd754112824404ea1c3a |

The Type II source on the latest listing has MD5 dd88ae260d2af5ae9307baeff053a330 for the TeX; that and the PDF agree with [the repository seat's downloaded originals](../../round02/repository/ratliff-audit.md). The filename contains v2_8; that is not evidence of a revision after May 19. The [broad-coefficient obstruction](../../round02/lead/ratliff-independent-review.md) therefore still addresses the record's displayed Type II estimate. It does **not** refute a locally corrected prime-input estimate. No correction of the Type II paper is inferred from a different concept's later date; no claim about all other possible hosting sites.

## What the newer companion actually says

I verified the MD5 of the [30-page PDF](https://zenodo.org/api/records/24441524/files/rough_chen.pdf/content), 600432 bytes, and inspected the following statements:

* pp. 1--2, 24, Thms. 1.1, 7.1. With \(\Pi_2(x)=2C_2 x/\log^2 x\), its advertised lower bounds on the **liminf**, in these units, are 0.000002, 0.00025, 0.0129 and 0.0766 for \(\beta=0.300816,0.3008,0.3000,0.296\) respectively. The count runs over \(5\le p\le x\), \(p\) prime, \(\Omega(p-2)\le 2\), and \(P^-(p-2)>(p-2)^\beta\). This is a **union**: the admitted semiprimes can by themselves hold the entire certified lower mass. No stand-alone lower bound for the prime member follows. This is not a bound on a fixed-prime slope's residual or a second moment. Earlier coefficients should not be attributed to this record.
* p. 22, **Lemma 6.1(ii)**, a genuine match in *exponent geometry* but not a black-box for our tail. For independent boxes of **two or three** prime variables (scale product comparable to \(X\)), exponents in a compact subinterval of \((0,1)\), choose a **single prime** of scale \(N=X^s\). Sift their product plus 2 by odd primes below \(y\), smaller than every product prime. The claimed upper sieve is valid for
\[
 s<\alpha<\min(1-s,(2+3s)/5),\qquad D=X^\alpha.
\]
Here the margins are fixed, \(\log y/\log X,\ \log D/\log y\) remain in compact subsets of \((0,1),(1,\infty)\); box mass \(B\) yields main term \(BV(y)(F(\log D/\log y)+O(\xi)+o(1))\), plus \(O_A(X/\log^A X)\). Part (i) instead allows \(\alpha<3/5\) when \(s\le 1/3+o(1)\), under the same box and cutoff restrictions. The proof of (ii) splits capacities at \(X^{s-2\epsilon}, X^{\alpha'-s+2\epsilon},1\) for \(\alpha'>\alpha\) and uses the same two strict inequalities as our [independent derivation](../../round02/literature/pascadi-two-factor.md), with a different construction of sieve coefficients.
* The paper's statement cannot be cited directly when selecting a product group instead of a single prime, for four or five factors, or with sieve primes above one product prime. Our derivation uses separate multiplicity, Siegel--Walfisz and coprimality estimates to address these differences. Conversely, we do **not** claim priority for the common two-factor distribution geometry.
* On p. 23 the references to “Theorem 6.1” in the box application appear to point to the lemma on p. 22. We rely on the numbered statement, not the editorial label.

**Disposition.** The newer paper is a useful parallel reference for product-box sieve architecture; it is neither a replacement for a fixed-shift prime-quotient moment nor a repair of the older paper. No part of the campaign's one-sided target is treated as proved by these preprints.
