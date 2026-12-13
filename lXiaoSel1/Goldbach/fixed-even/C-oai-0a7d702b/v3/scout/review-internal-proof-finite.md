# Fixed-target finite sums and transfer to the two slope laws

12 December 2026, audit 101, second assignment, spectral. Independent local paper review of [the source note](internal-proof-finite.md) and [the variance argument](fourth-spectrum-slopes.md), SHA-256 respectively

* aeaaaed8461002cb9f0545de644a57d8d2087861027df9a8d04b5ee4b2a46914
* c389bc7109886a23153331d7def2d2fb4993531e9d6b60eed8d8f40eed615831

**Pass for the stated sampling estimates.** The C4 saving is in variance around the original off-diagonal mean. No upper bound for that mean, or lower probability for the desired staged sample, has been proved. I checked the four input digests and the 26 registered LF-normalized source blobs at 0a7d702ba75db81ba09de7600adeefcd637588c1. This review uses source statements and direct calculations. It includes no Lean execution, transitive axiom check or external search.

## 1. Completion boundaries

With the unnormalized character sum in DirichletL/Mellin/LogProfiles.lean lines 318–370 the squared Gauss norm cancels the Cauchy factor. Expanding the resulting additive square gives \(p\sum_z|\sum_{n_i=z}a_i|^2\). Distinct labels leave only \(p\sum_i|a_i|^2\), weaker than direct Cauchy for fewer than \(p\) labels. Taking all field labels and \(a_i=e_p(-hi)\) puts the entire transform outside any selected frequencies omitting \(h\ne0\), yet the multiplicative sum has magnitude \(\sqrt p\) for a nontrivial character. The unit-average normalization at JointDickman/Probability/ResidueFourierParseval.lean lines 69–74 costs \(p/(p-1)\). A full-slot mean must use the zero-padded transform. ShortEgyptian/FiniteFourier.lean lines 43–107 supplies \(\sqrt{p/(mJ)}\) for one separated unit phase with uniform inputs on \(m,J\) distinct residues. The advertised \(\sqrt{L/D}\) uses \(J\asymp Q/L\), which need not hold on a clipped block.

In the phase \(hv+gv'\) the coefficients below the constant are \(-(hA+gC)\) and \(-(hb+gd)\) in descending order. The determinant test means \(Ad-Cb\ne0\) **in the field**. For example \(A=1,C=2,b=(p+1)/2,d=1\) gives integer determinant \(-p\), and \((-2,1)\) is constant modulo \(p\) even with distinct slots \(j=2k\ne k\) for \(k\ne0\). This is a phase test independent of the prime filters.

The odd-field square calculation in MatrixPhases.lean lines 285–313 yields the complete \(\sqrt p\) after scaling a nonzero quadratic coefficient. Completing an interval costs \(O(\sqrt p\log p)\), useful against \(Q/(DL^9)\) if \(Q^{3/2}/(\sqrt N D L^{10})\to\infty\). For \(Q=o(N^{1/3})\) an invertible matrix realizes \((q-q_0)^2\) up to an additive constant, with variation \(O(Q^2/p)=o(1)\). For a nonzero linear coefficient \(\lambda\), the interval bound is \(\min(|I|,p/(2|\lambda|_p))\) with least absolute residue. At \(\lambda=1,\ Q=o(p)\) even prime labels see nearly constant values. No general weighted joint-prime gain follows. One qualification to the source description is that QuadraticUniformGauss.lean lines 12–25 needs the two sieve inputs on dyadic sublengths, while the joint cost is required only for \(D<4\cdot2^{i+j},\ 2^{i+j}\le2D\). Its Jacobi kernel is unused.

## 2. Fourth moment on the actual support

Keep the original fixed small \(a>0\), even \(N\), prime \(N^a<q\le N^{1/2-a}\) coprime to \(N\), \(N/Q<p<2N/Q\), \(L=\log N\), \(S=\mathfrak S(N)\). With \(B_q\asymp_a N/(qL)\) from [positive-graph §2](../deep/positive-graph.md), \(f=pF_{qk}/B_q\) has cap \(T=L^2/S\) for log primes and \(L^{1.1}/S\) for the model, up to fixed constants. The full squared weight stays in \(F\).

The normalized fourth sum equals the weighted congruence count divided by \(p^3\). Integer orthogonality alone misses the two nonzero carries. For \(K_4=k_1+k_2-k_3+\kappa p,\ \kappa=0,\pm1\), the four linear parts are pairwise independent. At \(17<\ell<z<q\), exclusions at zero and, up to \(z_1\), at \(N/q\) modulo \(\ell\) remove density
\[
 g_\ell=(4+4\,1_{\ell<z_1,\ \ell\nmid N})/\ell+O(\ell^{-2}).
\]
The correction for coincidence at divisors of \(N\) costs at most \(O(S^4)\) in the product, giving \(O(S^4/(\log z\log z_1)^4)\). Here \(z_1=z\) for log primes and \(e^{L^{1/10}}\) for the model.

* TwoPoint/Bounds/FiniteRoughSieve.lean lines 36–60 accepts arbitrary cube predicates by SieveIntersections.lean lines 48–90 and SieveModel.lean lines 171–188. With \(B_0=\log L,\ z=p^{1/(2000B_0)},\ r=\lceil100B_0\rceil\), the omitted symmetric term is at most \((9e/200)^{200B_0}\ll L^{-200}\), the CRT error \(p^{-.8+o(1)}\). Multiplying by \(T^4\) gives \(O_a(B_0^8)\) and \(O_a(B_0^4)\). This uses the general interface. The special \(2r+1\ge220B_0\) hypothesis would fail here.
* For the stronger paper estimate set \(z=p^{\min(.001,a/2)}\). In the Selberg square of radius \(p^{.05}\), the Euler law has expected log divisor at most \(8\log z+O(1)<.01\log p\). Markov retains at least four fifths of its mass. Möbius inversion gives \(\lambda_1=1,\ |\lambda_d|\le d\), and the lcm identity yields main density \(1/G_R\). The discrepancy \(O(p^2[d,e])\) sums with those coefficients to \(O(p^{2.30})\). Both fourth sums are now \(O_a(1)\). For proper powers \(O(\sqrt N L)\) slots give mean square \(N^{-a+o(1)}\) since \(p\gg N^{1/2+a}\). The fourth bound passes to the signed table by triangle.

## 3. Variance and the two diagonals

Put \(\mu_q=B_q/B,\ K_q(k,j)=1_{k\ne j}f(k)f'(j)\), using the second row \(f'\). Uniform independent intercepts give the exact mean
\[
 \sum_q\frac{(\sum F)(\sum F')-\sum FF'}{BB_q}.
\]
The intercept variance omits the constant mode. Completing each projected slope frequency costs \(D_{hg}=p\max_z\Pr(hA+gC=z)\) times label multiplicity \(M_0\), by grouping equal labels before Cauchy. The resulting bound is \(M_0\sum_q\mu_q^2\sum_{(h,g)\ne0}D_{hg}|\widehat K_q|^2\). At full slope length with distinct labels this is equality. The deleted slot diagonal costs at most \((p/m)T^2(T')^2/p\) per row in weighted energy by Parseval. Its subtraction in the mean is exact. The off-diagonal lower bound in JointDickman/Counting/OffDiagonalEnergy.lean lines 65–83 assumes positive energy and a separate small diagonal. It yields no upper estimate here.

For \(hg\ne0\) take shortest kernel vector norm \(\ell\) in the maximum norm. For \(\ell<m\) the projected fibre meets at most \(1+4m\ell/p\) lines by determinants, each with at most \(1+m/\ell\) points. For \(\ell\ge m\) it has at most one point. Hence \(D_{hg}\ll1+p/m^2+p/(m\ell)\). Each short relation fixes one ratio, of energy \(O_a(1)\) by Cauchy on the fourth sums. The \(8l\) vectors on shell \(l\) therefore give \(O_a(R+TT'/R)\) after weighting by \(1/\ell\). Taking \(R=\sqrt{TT'}\), adding the axes at cost \(p/m\) using bounded means, and absorbing \((1+p/m^2)TT'\) gives \(O_a((p/m)(T+T'))\). In the general finite-sieve version use \(R=\sqrt{TT'}/B_0^4\) and the prior positive mean bounds, losing \(B_0^4\).

For C4, \(M_0=1,\ \sum_{q\in[Q,2Q)}\mu_q^2\ll_a1/(QL),\ p/m\le Q/D,\ D=L^4W/S^2\). Thus the variance is \(O_a(S/(WL^3))\) per block and \(O_a(S/(WL^2))\) in total by independent blocks. Trimming after sampling loses \(O_a(L^{-3})\) in total by counting the short pieces. On central misses the prior mixed means give \(-4/3-4/3+1=-5/3\), taking \(N\) large first and \(a\) small afterwards. The threshold \(16/9\) consequently becomes \(1/9\) with the original first-moment inputs.

For the common-cofactor statistic at fixed \(s,d_0,\nu\), \(X_r\asymp U\), the extra local losses at \(\ell\mid r\) cost \(D_r^4\) and cancel in \(f_r^4\). At \(X_r\ge x^{d_0}\) there are \(m_r\asymp_{d_0}X_r/L\) prime slots. Dividing the removed diagonal by \(m_r^2\) costs \(O_{d_0}(L^3/(S^2X_r))\) by the pointwise prime cap. The relation \(J_sD_r^2\ll_s J_{2s}\) and [ordinary mean (B)](../round2/audit-jordan-signal.md) give \(\max\mu_r\ll U/x,\ \sum\mu_r\ll1/L\). Now \(M_0\ll x/U^2,\ m=\lceil TW\rceil,\ T=L^2/S\), so \(T/m\le1,\ mT/p=o(1)\). The variance per block is \(\ll(x/U^2)(p/m)T(U/x)/L\ll1/(WL)\). The saving to \(O(1/W)\) overall allows shorter slopes. It gives no uniform claim as \(d_0\downarrow0\) or \(s\) grows.

## 4. Staged sample and an exact one-sided simplification

For the staged \(G\), \(d_\alpha=0\) forces all squares to equal one, so \(G=d_b-1\ge0\) on the stated composite layers. Otherwise all coefficients are nonnegative. Pairing divisors at the least prime and using the fixed Lipschitz constants gives \(G\ll_K t(q)^2\). Counting the largest prime last yields the sum in (4), bounded by \(\ll_K\eta^{1/2}\sum_{q<x^\eta}t(q)/q\ll_K\eta^{3/2}\). Since the integer sum in (5) is **untruncated**, one can write exactly
\[
 T_K=B_{\rm int}-\mathbb EY-\Pi^{-1}
 \sum_{n\in\mathcal C,\ P^-(n)<x^\eta}G(n)a_n
 \le B_{\rm int}-\mathbb EY .
\]
Thus the small-prime error is unnecessary for that direction. On retained labels \(p>2x/Q\), \(\mu_q=p/(L\Pi)\ll1/Q\), \(p/m\le SQ/(L^2 W)\). The single-axis second moment \(O_{K,\eta}(L^2/S)\) yields \(O_{K,\eta}(1/(WL))\) per block. At \(W=L^4\) Chebyshev gives the stated \(O_{K,\eta,\epsilon}(L^{-4})\) upper probability for \(Y\ge B_{\rm int}-\kappa+\epsilon\) on the hypothesis \(\liminf T_K>\kappa\), for \((K,\kappa)=(8,.1606),(9,.095)\). An independent lower probability \(L^{-3}\) remains missing.

**Independent finite check.** I evaluated 78 exact integer covariance inequalities at \(p=3,5,7,11\), \(1\le m\le p\), labels \((0,1,2),(1,p+1,2),(1,p+1,1+2p)\), tables \(K_i(a,b)=(i+1)(a-b)(((a+ib+2)^2\bmod7)-2)\), \(i=0,1,2\). For each pair I summed products of the first table and the second translated by \((q_j-q_i)(A,C)\) over both slots and slopes, then subtracted the mean square. The bound used the integer line energies in the note's §6. All passed including equality at \(m=p\) with distinct labels. These checks concern finite identities only.
