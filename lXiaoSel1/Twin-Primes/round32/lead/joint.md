# R32 · Combining the two marked samples without moving the subsequence

This is just an algebraic corollary of [the centered test, (1)](centered.md) with B=414 and [the two-composite identity of batch 05, (1)](../../community/batch05/arithmetic-targets.md). In particular it inherits their assumptions, includes their rounding margins and gives no new estimate on the outstanding signed expression. The Z here is the genuine **composite-only** witness count, not a sieve weight and not the single three-prime entry called Z in a different set of rounds.

Use e=.00005, the same V everywhere, \(PP=[P,P]\), \(ZZ=[Z,Z]\), and \(\overline{\mathcal D}^*=(\mathcal D^*_{2,\sigma}+\mathcal D^*_{-2,\sigma})/2\) with the **centered** price. In particular this is not the price of [the square-root-filtered variant](../repository/giant-filter.md). Since \(f>.10639\), the two orientations in (1) imply
\[
 \liminf_{\sigma\downarrow0}\liminf_{X\to\infty}
  \big\{PF/2+c_{-1}PP-\overline{\mathcal D}^*\big\}\ge .19207.
\]
The composite identity gives \(PP\ge ZZ+PF/2-3.6099879500324-o(1)\). Thus
\[
 \frac{89}{12}\limsup_{X\to\infty} PP
 \ \ge\
 \limsup_{\sigma\downarrow0}\limsup_{X\to\infty}
       \{ZZ+\overline{\mathcal D}^*\}
        - 3.4179179500324.                                             \tag{1}
\]
Here \(1+c_{-1}\le1+154/24=89/12\). The inner inequality is obtained by evaluating both observables at the same X before taking any limits. An eventual lower bound on the difference passes to any subsequence; letting the cutoff tend to zero last gives exactly the displayed order. A joint upper-limit lower bound **3.418** would therefore suffice. It has not been established. No separate limsup estimates coming from different X can be added.

Keeping the same proof but changing **both** the cutoff and the price to those for e=.0002 raises the sufficient threshold in (1) to \(3.4800179500324\). The largest required divisor in the signed test is then below \(X^{.9998}\); the much stronger distribution that might suffice to control such a sum is not available. Neither threshold is a bound observed in the data. The known lower bound for ZZ alone is insufficient even if the signed discrepancy vanished.
