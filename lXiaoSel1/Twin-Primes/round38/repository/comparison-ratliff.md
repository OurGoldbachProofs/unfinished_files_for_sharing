# R38 · What is comparable with Ratliff v4?

Checked 2026-12-13 UTC. This is a comparison of an external preprint claim with an internal paper deduction, **not** a claim of publication, priority, a record, or a solution of the twin prime conjecture.

## Sources and scope

* [Ratliff v4](https://doi.org/10.5281/zenodo.24441524), posted 2026-11-22, [PDF pp. 1–2, Theorem 1.1](https://zenodo.org/records/24441524/files/rough_chen.pdf#page=2), MD5 804542be15dfdd754112824404ea1c3a. The count is cumulative: primes \(5\le p\le x\), \(n=p-2\), \(\Omega(n)\le2,\ P^-(n)>n^\beta\). At \(\beta=.300816\) the claimed liminf after division by \(\Pi_2(x)=2C_2x/\log^2 x\) is at least .000002. It uses blocks \((Y/2,Y]\), an intermediate cutoff exponent .28035128923, and its own ledger (pp. 2, 24). Its symbol H on p. 2 is not our normalization.
* **Correction is unpaginated.** The explicit withdrawal appears in the [v4 record](https://zenodo.org/records/24441524) under Author’s correction ([API field metadata.notes](https://zenodo.org/api/records/24441524)), not in the PDF. It withdraws the \(1/3\) and .384419721409368… claims and supersedes v1–3. See the earlier abstracts on [v1 PDF p. 1](https://zenodo.org/records/20337411/files/twin_balanced_rough_chen_acta_final_v5.pdf#page=1) and [v3 PDF p. 1](https://zenodo.org/records/20383867/files/twin_rough_chen_acta_final_v9.pdf#page=1). The [v2 metadata](https://zenodo.org/records/20377159) still describes the first claim, while its attached PDF p. 1 describes the second. The v4 PDF p. 2 merely says earlier constructions are unused.
* [R38](../lead/rough-302.md) gives an internal liminf \(>.000297\) for \(X<n\le2X,\ n+h\) prime, \(\Omega(n)\le 2,\ P^-(n)>X^{.302}\), per \(H=\Pi_2(X)\), for each fixed \(h=2,-2\) **separately**. Here \(C_2=\prod_{p>2}(1-(p-1)^{-2})\). The comparable sign is \(h=+2\); no simultaneous-neighbours statement follows.

## Endpoint conversion, proved separately

For any fixed \(\beta<.302\), e.g. .3019, eventually \(X^{.302}>(2X)^\beta\); no extra estimate is needed. To obtain the actual .302 endpoint do **not** assume a shrinking-band asymptotic from R20. For each fixed \(0<\delta<1/3-.302\), all losses for large X are semiprimes with smaller prime \(t\in(X^{.302},X^{.302+\delta}]\); the larger exceeds \(\sqrt X\). By the ordinary product BV upper estimate [dense-core §2 (1)](dense-core.md) with that selected first axis, and PNT, their normalized limsup is at most
\[
 4\int_{.302}^{.302+\delta}\frac{dv}{v(1-v)} .
\]
Send \(\delta\downarrow0\) **after** the limsup, proving loss \(o(H)\). For the cumulative comparison sum the first J disjoint blocks \(X_j=(x-2)2^{-j}\), \(1\le j\le J\). The ratios \(H(X_j)/\Pi_2(x)\to2^{-j}\); fix J first, then send J to infinity. This retains the R38 coefficient on the exact \(p-2\) scale, conditional only on the local paper deductions cited here.

## What actually pays the .302 balance

[Directed replay](../lead/rough_302.py) gives .886308685031935 less .321932377353664 (least-factor strip .265 to .279), .199218795095362 (all triples above .279) and .364860009165596 (semiprimes with least exponent in (.279,.302]), retaining \(>.00029750\). At .279 one switches to exact product classes. The [R36b rejected-pair gain](../../round36/correlation/outside.md) .006888833836265 **replaces** .003458420006558: increment .003430413829707. Its part strictly beyond \(u+3v=.6\) alone is .000274677572732, not the whole increment. Reverting to the old payment loses the result at these settings. The folded [R20 A](../../round20/correlation/folded-semiprime.md) price \(10/3-.055563963194215-.009447478752333<3.268322\) includes the [fourth-position change](../../round20/correlation/fourth.md); omitting that change also costs more than the margin on the combined product mass .17258972….

The actual analytic input is [Pascadi v2, Prop. 4.4 (4.15)](https://arxiv.org/html/2505.00653v2#S4) on a **three-factor modulus** with separated bounded coefficients, each modulus factor coprime to the fixed nonzero residue, with a 1-bounded Siegel–Walfisz axis of scale N supported on \(P^-\ge X^{1/(\log\log X)^3}\), bounded complementary axis and \(MN\asymp X\). One needs
\(Q_1\le NX^{-\epsilon},\ N^2 Q_2 Q_3^2\le X^{1-15\epsilon},\ N^2 Q_2^5 Q_3^2\le X^{2-40\epsilon}\).
The comparison is coprime mass divided by the totient. For the ordinary upper support see Prop. 5.2 and [R5 §§2–3](../../round05/repository/prime-support-transfer.md); changed or lower supports require their own placement, finite Fourier cuts, slack, and the prime-input HB/long-factor treatment. [R26 §2](../../round26/lead/two-slots.md) supplies the switch on the least-factor strip. The two product subtractions each have a genuine prime SW axis (least occupied dyad), residue \(-h\) for sieving \(n+h\); the prime-input sieve uses \(h\). This is **not** arbitrary signed prime progression control to level \(5/8\), nor a direct substitution into Theorem 1.3(ii).
