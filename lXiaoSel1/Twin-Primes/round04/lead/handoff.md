# R4 freeze: upper bounds on actual rows; no twin-prime proof

This is a research-group paper audit, not a formal proof, a publication, or an external referee decision. Sources, dependencies and open tests are kept separate. No numerical claim in this sheet establishes an individual new twin, let alone infinitely many.

## 1. The common target and what changed

Keep [round three's true-row contract](../../round03/lead/true-row-moment.md). Write \(I=(X,2X]\), \(L=\log X\), \(M_0=X/L\), \(S=2\prod_{p>2}(1-(p-1)^{-2})\), \(t=S/L\), \(H=tM_0\). Put \(a=.175\), \(R_a=\{m\in I:P^-(m)>X^a\}\), \(E_j=\{m\in R_a:\Omega(m)=j\}\), and \(E=E_2\cup E_3\), counted with multiplicity in \(\Omega\). Denote by \(N(F)\) the number of \(m\in F\) with \(m+2\) prime. The [two-shell budget](../../round02/lead/two-shell-audit.md) gives \(B=N(E_1)>2.6479H-N(E)\), \(M=|E|<2.155M_0\).

For each nonempty true row let \(q=P^-(m)\), \(m=qh\), \(h\in\mathcal H_q\), \(M_q=|\mathcal H_q|\), \(A_q=\sum_{h\in\mathcal H_q}\Lambda(qh+2)\). Here q is the **smallest true prime**; the [rotated large rough q](../../round03/sieve/r3-kernel.md) belongs to a different problem. Define
\[
  \mathcal P=\sum_q M_q^{-1}\sum_{h\ne h'\in\mathcal H_q}
         \Lambda(qh+2)\Lambda(qh'+2).
\]
The inner sum is ordered. The omitted diagonal is \(O(\sqrt X L^2)=o(M_0)\), and \(L N(E)\le\sum A_q\le\sqrt{M(\mathcal P+o(M_0))}\). Thus a sufficient **open** gate on unbounded scales is \(\mathcal P\le(3.25+o(1))S^2 M_0\), since \(2.6479-\sqrt{3.25\cdot2.155}>.0014\). A simpler first-moment gate is \(N(E)\le1.22tM\). Neither is known here.

The following limsup ceilings are on the **same actual quantity** \(\mathcal P/(S^2M_0)\), all with the **same rough-total ceiling** \(U_*\) below. They are not observed counts.

| Row input | Upper bound |
|---|---:|
| Ordinary product-BV, row factor 4 | 14.208965 |
| Adaptive Buchstab with separate shells | 12.359237 |
| Adaptive Buchstab with joint shell cutoff | **12.31512** |
| Sufficient target, not proved | 3.25 |

The third ceiling improves the first by 13.3% as a bound. It is not 13.3% of a proof: Cauchy would still allow \(N(E)/H\) up to about 5.15, larger even than the rough-total bound. No new positive lower bound for B follows. The earlier singular-series value near 2.155 is a *model*, not a bound on this quantity.

## 2. Independent checks of the true-pair proof

I reviewed the [full argument](../repository/adaptive-double-hit.md), the [joint-shell addendum](../repository/joint-cutoff.md), and the [R2 Rosser transfer](../../round02/repository/pascadi-upper.md), and replayed [the rational arithmetic](../repository/constant-bound.py). No blocking issue found in this paper check. The short version of the audit is as follows.

1. **Correct weight and modulus.** Apply a fixed nonnegative Rosser upper majorant on \(n=m+2\), with odd divisor modulus and residue \(-2\) on m. For \(D=X^\theta\) split off an independent small-prime upper weight of depth \(X^{\delta/10}\) at \(v=X^\eta\), \(\eta\ll\delta\). For the remaining Rosser mean first use the allowed \(v_*=\exp(\log D/(\log\log D)^2)\) in [Motohashi, §§3.1–3.3 and Thm 9](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=90). On the independent Bernoulli model computing that *divisor mean only*, condition on no prime in \([v_*,v)\). Positivity gives the upper bound for the restricted weight divided by the no-prime probability. The normalized coefficient is at most \((2/\theta) F(\delta/(10\eta))\) in the limit, and \(F\to1\) as \(\eta\) decreases. This argument does not treat actual primes as independent.
2. **Where the row sign goes.** Work on \(u=\log_X q\in[u_0,u_1]\subset[a,1/2)\), with arbitrary bounded nonnegative \(\xi_q\). It may be selected from the outcomes. For \(q\le\sqrt X\) and \(Z=(2X)^{1/3}\) one has exactly
\[
  1_{\mathcal H_q}(h)=1_{P^-(h)>Z}
       +\sum_{h=rs,\ r,s\ {\rm prime},\ q\le r\le s,\ r\le Z}1.
\]
Indeed \(h<Z^3\); if \(q>Z\), then \(h<Z^2\), so the rough branch is prime and \(h>X/q\ge q\). The two branches are disjoint, including equalities and repeated prime factors. This cutoff would be invalid for prime h alone.
3. **First crossing.** For the rough branch expand in descending least primes down to \(w=X^{1/(\log L)^2}\), stopping at the first product \(r\ge X^\beta\), with \(0<\beta<\min(1/20,1-u_1-\theta)\). The remaining cofactor may still contain the last prime. Before crossing, \(s\) is only w-rough: Bonferroni at order \(O_A(\log L)\) has cost \(X^{o(1)}\); the total rounding cost is \(X^{u_1+\beta+\theta+\delta/10+o(1)}=o(XL^{-A})\) after choosing small enough \(\delta\). At a crossing, \(r\le\max(Z,X^{2\beta})=Z\); fixing all but its smallest prime leaves that prime on an interval above w, so Siegel–Walfisz (SW) applies. The complementary variable carries \(\xi_q\), with bounded multiplicity since \(q>X^a\). For the second branch use r itself as SW, with the ordered pair qs carrying \(\xi_q\). No arbitrary prime-row coefficient is declared SW. A log mesh of high enough fixed order handles ordering and endpoints; the negligible same-cell or boundary tuples are paid **after** divisor-weight Cauchy bounds.
4. **Distribution, not a signed inequality.** [Pascadi v2, Props. 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S4) supply the dispersion input for the appropriate positive support, not arbitrary moduli at level .6. The SW factor \(N\) is in \([X^{2\delta},X^{1/3+\delta}]\); take \(\theta<\min(.6,1-u_1)\) with fixed margins. Use the same upper weight across all signed expansions. Freeze a valid assignment of divisor variables in each dyadic box, insert the small divisor into the first group, and separate the ordering and prefix inequalities by the finite Fourier procedure of R2. The conditions are \(Q_1\le NX^{-\epsilon},\ N^2Q_2Q_3^2\le X^{1-15\epsilon},\ N^2Q_2^5Q_3^2\le X^{2-40\epsilon}\); the small extra factor fits the slack. Only the **signed progression errors** are expanded. Principal masses are restored to the original joint population before using the upper inequality.
5. **Passage to a second moment.** This proves the uniform one-sided bound \(\sum \xi_q A_q\le S\sup_J f_*\sum \xi_q M_q+o(M_0)\) on J, where \(f_*(u)=\max(10/3,2/(1-u))\). By the [R3 uniform row bound and endpoint audit](../../round03/repository/factorial-moment.md), \(\xi_q=A_q/(C M_q)\) is admissible for \(q\le\sqrt X\) with a fixed C, and \(q>\sqrt X\) contributes \(O(X/L^2)\) to the second moment. First keep the partition and the distance to \(1/2\) fixed; then shrink the mesh and discard the vanishing endpoint. This is a uniform weighted estimate, not a relative bound on every row.
6. **Common total and high-end surcharge.** For the total use the **upper** well-factorable linear sieve at \(4/7-\epsilon\) on the prime sequence with residue \(+2\) for divisors of \(p-2\), by [Lichtman, Thms. 2.2 and 2.10](https://arxiv.org/pdf/2109.02851#page=5) with [R2 support restrictions](../../round02/sieve/r2-bfi.md). After \(\epsilon\downarrow0\), \(s=160/49\), so
\[
 \limsup\frac{\sum A_q}{SM_0}\le U_*=
 \frac72\left(1+\int_0^{13/49}\frac{\log(1+y)}{2+y}\,dy\right)<3.5522410602.
\]
For \(u>.4\) only prime h occurs, with limiting row mass \(du/[u(1-u)]\) in units \(M_0\). Applying the same bound without a row weight to this range gives
\[
 \limsup\frac{\mathcal P}{S^2M_0}
 \le \frac{10}3 U_*+
 \int_{.4}^{.5}\left(\frac2{1-u}-\frac{10}3\right)\frac2{1-u}\frac{du}{u(1-u)}
 =\frac{10}3 U_*+\frac{14}9-\frac83\log(3/2)<12.31512.
\]
An independent antiderivative for the surcharge is
\(-\tfrac83(\log(u/(1-u))+1/(1-u))+2/(1-u)^2\).
A lower bound for the logarithm is \(2\sum_{j=0}^5(1/5)^{2j+1}/(2j+1)\). The original separate-shell calculation also charged a low-end surcharge; the joint split eliminates that charge. No improvement from a different total ceiling has entered this comparison.

## 3. Independent sign and composite checks

I also checked the [fixed-band correlation argument](../correlation/signed-rough-refund.md). On \(X^{.205}<q\le X^{.207}\) the R2 upper weight covers **all** \(X^{.20}\)-rough n because its largest large-prime divisor label has cube below \(X^{.6}\). To remove actual composites, count \(\ell\mid n\), \(X^{.20}<\ell\le X^{.204}\) prime, \(P^-(n/\ell)>X^{.204}\). The least label is unique. Lower-sieve the quotient at depth \(X^{.417}\), split as .25 plus .167 with \(\ell\) first. The worst exponents in the last two dispersion conditions are .998 and 1.998, and .204 is strictly below .205. The exact correction to the model density \(1/(\varphi(d)\varphi(\ell))\) is the factor \(1-1_{\ell\mid d}/\ell\). The debit per composite is the whole \(\log n\), not merely \(\log\ell\). The gain is at least
\[
 \log(1.02)\frac{2}{.417}\log(.417/.204-1)>.0040995.
\]
Hence the true **local** factor drops from \(10/3\) to less than 3.32924. It is not subtracted a second time from the preceding global result. [The expanded integral](../correlation/refund-integral.md) is a separate research draft not needed for this freeze.

For a sign-safe combined test see [the lead calculation](sign-safe-combination.md). With common \(U=V=X^{1/8}\) and \(c_U(e)=\sum_{\ell\mid e,\ell>U}\Lambda(\ell)\), the remaining Vaughan sum is exactly \(Z^{\rm sm}(n)-R(n)\), where the first sum has \(d>U,P^+(d)\le U\), and
\(R=\sum_{\ell\mid n,\ell>U,\ n/\ell>1,\ P^-(n/\ell)>U}\Lambda(\ell)\ge0\).
The portion \(R_0=R1_{U<P^-(n)\le X^{2/15}}\) pays at least \(.20 S\sum \xi_qM_q-o(M_0)\) on genuine nonnegative weighted rows, by ordinary product BV and linear lower sieving. With \(\xi_q=A_q/M_q+.80S\), the unknown mixed first moment cancels. A sufficient **unproved** single remaining estimate is
\[
 \sum_{q,h}\xi_q[Z^{\rm sm}(qh+2)-(R-R_0)(qh+2)]\le1.870\,S^2M_0,
 \qquad .80^2(2.155)+1.870<3.25.
\]
Changing cutoffs without restoring each signed branch separately would invalidate this deduction. In particular a negative branch flips the sign of the debit. With ordinary equal-depth upper/lower sieve only, the integrated debit exactly recovers the classical factor 4.

## 4. Separate evidence and issues not booked in the true bound

- [Localized parity models](../literature/localized-parity-models.md), [nonreduced detectors](../red/detectors-and-repair.md), and [the all-BV model](../../round03/sieve/r3-parity-full-bv.md) test what the paid marginal information can distinguish. The unrestricted Liouville counterfeit fails a global multiplicative test; moving the change onto a subpower-rough set avoids some such tests but still fails the actual prime support on nonreduced progressions. These are altered output tables, never twin counterexamples.
- [The multiplicative Sidon formulation](../literature/multiplicative-sidon-row-bridge.md) identifies global constraints missed by local tests. Its main bottleneck remains the true-prime subpopulation. No decrease of the actual moment is credited to it.
- [The separate SW projection proposal](../sieve/r4-sw-projection.md) at higher q and the broader refund are reserved for further audit. The joint bound above does not depend on the projection.
- No RCI hardness conjecture, conditional prime-pair asymptotic, or general Type II hypothesis was used for the ceilings. The missing upper estimate is still a genuine large-factor, parity-sensitive correlation. A sufficient gate is not a proved estimate.
