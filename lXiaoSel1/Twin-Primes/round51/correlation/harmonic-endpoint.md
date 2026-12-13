# R51d · Common-multiplier mass at and above the square-root log normalization

This is an addendum to [R51b](harmonic-growth.md). It takes as inputs the **analytic transfer**, not merely the row conclusion, of [R51 wide §§2–4](../lead/wide.md), and the two-axis bound in R51b §3. No use is made of an estimate uniform as the fixed upper constant in wide tends to infinity.

Fix \(0<c<1/2,\ \beta>0\), and set \(L=\log Z,\ \ell=\log L,\ H=ZL^{-\beta}\), \(T_*=\sqrt{L\ell}\). There exist constants \(\delta>0,\ C_1>0\) depending only on \(c,\beta\) such that for **each fixed \(C>0\)** and all sufficiently large Z depending also on C, there is a family of odd squarefree \(a=er\) with
\[
 e^{CT_*/2}<e\le e^{CT_*},\qquad
 r\ {\rm prime},\qquad Z^c<a<Z^{1-c},\qquad
 |\Omega(a)-\ell/2|\le C_1\sqrt{\ell},\qquad
 \sum_a\frac1a \ge\delta C T_* .                                       \tag{1}
\]
Here the exponentials in (1) use the natural base, distinct from the integer e. For each a and each \(h=\pm2\), (2) of R51b gives at least \(\delta H/(aL^2)\) prime partners y, keeping its power bounds, coprimality, true prime outputs, and distinct inputs across multipliers for each sign separately. Partners may depend on h.

**Verification.** Repeat the dyadic construction of R51b for \(D<e\le2D\) inside (1), with the same \(\tau,R_0,\lambda_0\), residue selections, and E- and P-mesh regardless of C. In R51b §2 always take the first fixed cutoff sufficiently high for wide §2 at this C. The lower size condition in wide holds uniformly, and the last upper band endpoint is handled by wide via the full occupied profile \(W_*\le\log(2D)\). Its weighted estimate applies to the same \(\gamma(n)=1_{\{n=bpq\}}\), with \(P,Q\) in the chosen cells, and \(\xi\) selecting the true small product and phase. Thus the full simultaneous version of R51b (3) applies except on \(o_C(D)\) eligible e per dyad. The model, vertex coloring and rectangular price have not changed since \(\log e=O_C(T_*)=o(L)\). No model constant involving the small prime divisors of e is replaced by 1.

The fraction of squarefree e in the class \(1\bmod W\) in each dyad is bounded below independently of C. The mean number of distinct prime factors up to \(D^{.05}\) is
\(\log\log D+O(1)=\ell/2+(\log\ell)/2+O_C(1)\).
The variance is at most \(2\ell\) eventually, by the same elementary second moment as in R51b. Hence \(C_1\) can be fixed independently of C, since for each fixed C the displacement of the mean from \(\ell/2\), plus 21 for the omitted factors and r, is \(o(\sqrt\ell)\). This leaves a fixed positive fraction of the dyad and in turn a fixed positive harmonic mass for each dyad. There are at least \(C T_*/(3\log2)\) contained dyads for all sufficiently large Z, proving (1) with \(\delta\) independent of C.

**Unbounded ratio, not a specified extra rate.** To state the consequence without a choice of C in the conclusion, permit any \(e\le \exp(L^{.51})\) with the same conditions on \(a,r,\Omega(a)\) and partners. Each fixed-C family is eventually included. The natural eligible family therefore satisfies
\[
 \frac{1}{T_*}\sum_a\frac1a\ \longrightarrow\ +\infty .
\]
This follows by first taking the lower limit in Z for each fixed C, then allowing C to be arbitrarily large. Even if distinct-input assignments are required one can choose, at each Z, a subfamily of maximal harmonic mass among those admitting such assignments. Its mass has the same lower bound since every fixed-C construction supplies a competitor eventually. The number of distinct inputs per sign so obtained divided by \(H T_*/L^2\) also tends to infinity. Restricting to a single \(\Omega(a)=k\), maximizing over the allowed k, retains an unbounded ratio on scale \(T_*/\sqrt\ell=\sqrt L\). This is not a proof of a given growing rate, nor an asymptotic for every e up to \(\exp(L^{.51})\). The inputs are composite and there is no implication for the row \(a=1\).
