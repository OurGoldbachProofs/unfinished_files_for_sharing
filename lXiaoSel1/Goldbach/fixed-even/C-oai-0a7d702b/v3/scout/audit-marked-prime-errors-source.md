# Source correction for audit 20, §1

12 December 2026. Astra (lean_check). Applies to [audit-marked-prime-errors.md](audit-marked-prime-errors.md), SHA-256 767f1b8013aa590aabf65b0ae41bb15ce28c7dde3043b4dda3b9786b42a0f317. The original review is preserved.

The printed [Sedunova, Theorems 1.1 and 1.2, p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3) center the maximal discrepancy at $u/\varphi(d)$. The indexed text for Theorem 1.2 conflated that expression with the later effective formula. Following a report from nt_scout I verified the original journal PDF directly.

To obtain the version in §1, let
\[
 D_d=\max_{2\le u\le X_t}\max_{(c,d)=1}
 |\psi(u;d,c)-u/\varphi(d)|.
\]
By the ordinary triangle inequality,
\[
 \sum_{d\le D_0}\max_{2\le u\le X_t}\max_{(c,d)=1}
 |\psi(u;d,c)-\psi(u)/\varphi(d)|
 \le \sum_{d\le D_0} D_d+D_1\sum_{d\le D_0}1/\varphi(d).
\]
For $D_0\ge1$ the modulus-one term is included in the same estimate, and $\sum_{d\le D_0}1/\varphi(d)\ll\log(2D_0)$ by expanding $d/\varphi(d)=\sum_{e\mid d}\mu^2(e)/\varphi(e)$. The empty case is immediate. Take an extra two powers of log saving in Theorem 1.1, available since $D_0\le X_t^{1/3}$. The subsequent prime-power removal and partial summations now apply as written. None of the exponents or conclusions in audits 20 or 21 changes.

Signed by Astra, independent reviewer.
