# R6 / An explicit third-integer covariance for either gate

**Paper transfer for review, conditional on the cited preprint estimates, not assuming Artin or GRH.** This is a reduction, not an upper bound on the final covariance. It gives genuinely small terms against a large class of tests, but the test that retains the actual output primality is outside that class. In particular the residual can be the same order as the starting discrepancy.

## 1. Scalar targets and exact secant

Use \(L=\log X,\ M_0=X/L,\ H=S X/L^2,\ S=2\prod_{p>2}(1-(p-1)^{-2})\), [the R5 row convention](../../round05/lead/adaptive-debit.md), \(a=.175,\ X<m=qh\le2X,\ n=m+2\), with prime \(q=P^-(m)>X^a\). The target rows have \(\Omega(h)\in\{1,2\}\), \(M_q\) entries, and \(A_q=\sum_h\Lambda(qh+2),\ w_q=M_q/M_0,\ x_q=A_q/(S M_q)\) for nonempty rows. Include \(q\le\sqrt{2X}\). Put \(m_0=\sum w_q=2.1548838\ldots+o(1)<2.155\), and for uniformly bounded real selectors, possibly chosen after seeing the rows,
\[
 D(\xi)=\sum_q w_q\xi_q(x_q-1).
\]
The true first moment in H units is \(m_0+D(1)+o(1)\), since the log weights may be replaced by L at relative error \(O(1/L)\) and prime powers cost \(o(M_0)\). For \(K_0=12/5\) define
\[
 \xi_{K_0}(x)=
 \begin{cases}1+x&0\le x\le K_0,\\
 K_0+(K_0-1)/(x-1)&x>K_0 .
 \end{cases}
\]
Then \(1\le \xi_{K_0}\le3.4\), and exactly \(x\min(x,K_0)-1=\xi_{K_0}(x)(x-1)\). By the diagonal estimate in R5,
\[
 \mathcal P_{K_0}/(S^2M_0)=m_0+D\big((\xi_{K_0}(x_q))_q\big)+o(1).     \tag{1}
\]
Thus an upper bound .492 on the first scalar, or 1.095 on the second, suffices for the R5 first-moment or leave-one-out gates respectively. The secant in (1) uses the **whole** row; the only replacement error for the original leave-one-out definition is its negligible diagonal.

For orientation, write \(T=\sum w_q x_q,\ C=\sum w_q x_q\min(x_q,K_0)\). For every \(0\le t\le K_0\),
\[
 tT-t^2m_0/4\le C\le K_0 T,\qquad
 C=tT-t^2m_0/4+\sum_q w_q d_t(x_q),
\]
where \(d_t(x)=(x-t/2)^2\) up to \(K_0\), and \((K_0-t)x+t^2/4\) above it. Hence a first-moment bound alone below \(2.6479\) need not give \(C\le3.25\) without dispersion control: any abstract mass \(m_0\) split with unit mass at \(x=K_0\) and the rest zero has \(T=2.4,\ C=5.76\). Conversely \(C\le3.25\) implies \(T\le3.25/K_0+K_0 m_0/4<2.6479\). The two conditions are not logically equivalent for abstract rows. For the R5 witness neither clipping nor excluding the current hit fixes the problem.

## 2. A proxy removable on the whole two-shell quotient

Let \(\theta(n)=(\log n)1_{\mathbb P}(n),\ W=\exp(L^{.24}),\ V(W)=\prod_{p\le W}(1-1/p)\). Choose \(0<\delta<.02\). Restrict q to \(a<u=\log_X q\le1/2-\delta\); omitting larger q in D costs \(O_C(\delta)+o(1)\) for \(|\xi_q|\le C\), by the [uniform slope bound and thin endpoint of R3](../../round03/repository/factorial-moment.md). Partition this fixed exponent range into finitely many half-open cells \((l,v]\) of mesh at most \(\sigma<.01\), including a cut at .4, and set \(\gamma=\min(v,.4)\) in each cell. Define, for \(t=\log_X h\),
\[
 J_\gamma(h)=1_{P^-(h)>X^\gamma,\ \Omega(h)\in\{1,2\}},\qquad
 d_\gamma(t)=\frac{1+[\log((t-\gamma)/\gamma)]_+}{t},\qquad
 U_\gamma(h)=\frac{d_\gamma(t)}{L V(W)}1_{P^-(h)>W},\qquad
 \alpha_\gamma(h)=J_\gamma(h)-U_\gamma(h).
\]
All t lie in a compact subset of \((\gamma,1)\). We claim
\[
 D(\xi)=\frac1{S M_0}\sum_{\rm cells}
   \sum_{\substack{q\ {\rm prime},\ l<u\le v\\X<qh\le2X}}
    \xi_q\alpha_\gamma(h)\theta(qh+2)
   +O_C(\delta+\sigma)+o(1).                                         \tag{2}
\]
The proper power error is \(X^{1/2+o(1)}/M_0\). At \(u>.4\) both populations of slopes contain only primes. Otherwise moving the least-factor cutoff to \(X^\gamma\) loses only semiprime slopes with smaller factor \(q\le r\le X^\gamma\). For fixed \(q,r\) sieve \(s,qrs+2\) on \(X/(qr)<s\le2X/(qr)\); \(r\le\sqrt{2X/q}\) if a lost slope \(h=rs,\ r\le s\) is possible. The number is \(O(X/(qrL^2))\) by [the elementary two-form estimate](../../round05/literature/row-psd-radius.md). The prime harmonic cost over r is \(O(\sigma)+o(1)\) uniformly by Mertens. Multiplying by \(O(L)\) and summing q with \(\sum 1/q=O(1)\) proves the claimed cost. This also handles ties, without requiring any uniform theorem at varying \(\gamma\).

To evaluate the proxy, on each cell \(d_\gamma(\log_X h)=g(u)+O(\sigma+1/L)\), where \(g(u)=(1+[\log((1-2u)/u)]_+)/(1-u)\). For every bounded choice of \(\rho_q\),
\[
 \sum_{q,h}\rho_q\frac{1_{P^-(h)>W}}{V(W)}\theta(qh+2)
   = S_W X\sum_q\frac{\rho_q}{q-1}+O_{C,A,\delta}(X L^{-A}),           \tag{3}
\]
with the same q and product bounds as (2), and \(S_W=2\prod_{2<p\le W}(1-(p-1)^{-2})\). Indeed, use consecutive Bonferroni orders \(2J,2J+1,\ J=\lceil c_A\log L\rceil\) on the odd prime divisors of h at most W. The even condition is automatic because the prime \(qh+2\) is odd. The extra squarefree modulus e is \(\le W^{2J+1}=X^{o(1)}\), so \(qe\le X^{1/2-\delta/2}\); it determines q and e uniquely. The class \(2\bmod qe\) is reduced. Ordinary Bombieri--Vinogradov on the two endpoints gives arbitrary log savings for the sum of absolute errors. The principal truncation gap after division by \(V(W)\) is negligible by \(\sum_{2<p\le W}1/(p-1)=O(\log L)\) and the factorial tail; use separate positive and negative selectors. The normalized principal product is \(S_W\). No information on the distribution of primes at a fixed large modulus is required. With \(\rho_q=\xi_q g(u)\), and \(\rho_q=1\) to control the error by positivity, (3) gives
\(\sum \xi_q U_\gamma(h)\theta(qh+2)=S\sum_q\xi_q M_q+O_C(\sigma M_0)+o(M_0)\)
over these cells, by \(M_q=(g(u)+O(1/L))M_0/q\) and \(S_W=S+O(1/W)\). This proves (2). In particular the semiprime proxy is on h **as a whole**, not two separately presieved factors requiring a possibly too large modulus \(qr\).

## 3. Exact external input and the truncated coefficient check

Pin: [openai/math, tree 0a7d702ba75db81ba09de7600adeefcd637588c1, Artin paper, build/sections/08-type-ii.tex](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/build/sections/08-type-ii.tex#L64-L122). File SHA-256 97b1d9b0456a5951a25bbd9ee297da2c275a9c63e202aef139ad63e2c834794e. We use the **coefficient criterion for the marked estimate**, label lem:marked-coefficient-transfer, lines 99–122; the preceding one-sided theorem alone would not cover our two-shell input. The source derives the criterion from the Poisson--Dirichlet manuscript's operator and major-term estimates. Its statement does not assume Artin, GRH or the prime-pair conjecture. The preprint and all its upstream analytic results have not been independently re-proved here.

The required scalar hypothesis, on any dyad \(h\asymp H_1,\ H_1\gg X^{.49}\), is
\[
 \left|\sum_{h\in J'}\alpha_\gamma(h)\chi(h)h^{it'}\right|
    \ll_{A,B,A_0,\gamma} H_1 L^{-A}
 \quad(k\le L^{A_0},\ \chi\bmod k,\ |t'|\le2XL^B),                 \tag{4}
\]
for every fixed \(A,B,A_0\) and every subinterval \(J'\) of the dyad. The proof of the source's [rough-factor proposition, L321–536](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Primitive-roots-for-every-admissible-integer-base-October-4-2026/build/sections/08-type-ii.tex#L321-L536) applies with its finite sum over prime products restricted to \(j=1,2\). We spell out this modification; the proposition's full rough coefficient is not our coefficient.

* Use the single-prime count above \(X^\gamma\) and half the ordered two-prime count with both factors above \(X^\gamma\); repeated prime error is \(O(\sqrt{H_1})\), including after twisting. The continuous principal density is \(d_\gamma(t)/L\): the first contribution is \(1/(tL)\) and the second \(1/(2L)\int_\gamma^{t-\gamma} ds/[s(t-s)]\) when \(t>2\gamma\), zero otherwise. This is a bounded Lipschitz profile on the stated compact intervals.
* On every interval the character count at zero frequency has this integral main term for principal characters and zero otherwise, with arbitrary log savings by applying Siegel--Walfisz on each prime dyad, then replacing one variable at a time as in lines 386–427. The proxy has the same density by the small-prime character estimate in lines 428–436 and partial summation. Equivalently, truncate inclusion-exclusion on \(P^-(h)>W\); the moduli are subpower and each progression sum of a nonprincipal character is \(O(k)\) when the divisor is coprime to k and zero otherwise. For a principal character all rough h are units, and the rough count follows by ordinary CRT. Partial summation now absorbs any fixed low range \(|t'|\le L^{B_2}\).
* For larger \(|t'|\), the long prime polynomial estimate in lines 454–477, citing Prime Predecessors, Lemma 3.1, gives arbitrary log savings for a single prime interval of scale between \(X^{\gamma/2}/2\) and \(X^{.91}\) against \(\chi(p)p^{it'}\) once \(B_2\) is large enough. Fix the other prime if present; the cutoff leaves an interval, and only \(O(L^2)\) dyadic boxes occur. For the proxy use lines 479–526, citing the proof of Poisson--Dirichlet Lemma 5.2. Its coefficient \(1/(V(W)\log h)\) is multiplied by \(t d_\gamma(t)\), of bounded variation. The source's large-frequency bound survives partial summation. After fixing \(A,B,A_0\), take \(B_2\) sufficiently large for these two estimates; the required upper endpoint is \(<X^2\). This yields (4) on the whole stated range.

Both axes are W-rough. The other coefficient \(\beta_q=\xi_q1_{q\ {\rm prime}}\) restricted to any cell or interval is bounded, with **no SW assertion** on the selector. In the source's notation the scale product \(H_1 H_2\asymp X\) may differ by a fixed factor from X; (4) allows increasing B. Since \(H_2\gg X^a\) both axes have fixed positive power size. The source applies uniformly with the marks \(B_j\) of [the standalone lemma](third-integer-normalization.md) to any function depending only on
\[
 b_j(t)=t\bigg/\prod_{p\in\cup_i G_{ji}}p^{v_p(t)}.
\]
Removal of the **entire** marked part, not one selected occurrence, is essential. For each fixed \(j\) and cell let \(F\) be any function with \(|F|\le2L\). Then
\[
 \sum_{q,h}\xi_q\alpha_\gamma(h) B_j(qh-1)F(b_j(qh-1))
           \ll X L^{-3},                                           \tag{5}
\]
once K is sufficiently large for all the finitely many cells. To include the exact product cut, split q into dyads then relative cells of width \(O(L^{-8})\) and use constant h endpoints approximating \(X/q,2X/q\) on each, split into dyads if needed. Per q the error counts \(O(X/(qL^8)+1)\) integers, with coefficient \(O_K(L)\), hence negligible even for (5). There are \(O(L^{10})\) rectangles; normalize F by \(2L\) and ask for accuracy 20. K is fixed before choosing N because the source's lower requirement on K does not depend on the particular band exponents. The constant and threshold may depend on the exponent choices. This proof does not take \(\gamma\) varying with q inside a cell.

## 4. What is removed, and what still costs the entire budget?

For each fixed j and exponent cell, partition pairs i = \((q,h)\) by \(b=b_j(qh-1)\). Give pair i nonnegative weight
\[
 w_{ij}=|\xi_q\alpha_\gamma(h)| B_j(qh-1),\qquad
 s_i=\operatorname{sgn}(\xi_q\alpha_\gamma(h)),\qquad
 z_i=\theta(qh+2),\qquad R_{jb}=\sum_{i:\ b_j=b}w_{ij}.
\]
The b in \(R_{jb}\) also specifies the cell. Omit zero masses. Use the weighted conditional mean \(\bar z_{jb}\) on each part as F in (5); it is bounded by \(2L\) and is genuinely one function of b, not separate functions of q. The source allows dependence of the chosen function on the data. Combining (2), [normalization (4)](third-integer-normalization.md), and (5), we obtain
\[
 \boxed{\displaystyle
 D(\xi)=
 \frac{\sum_{\rm cells}\sum_{j,b}R_{jb}
       \operatorname{Cov}_{w,j,b}(s,z)}
      {N m_K S M_0}
 +O_C\big(\delta+\sigma+\sqrt{A_K/N}\big)+o(1) .}                    \tag{6}
\]
Indeed the weighted residual sum of \(s_i(z_i-\bar z_{jb})\) is exactly the indicated mass times covariance. No absolute values were taken on the covariance sum. First fix the desired accuracy, then \(\delta,\sigma\), the finite cell partition, K as required in (5), N sufficiently large, and all band exponents; only then let X grow. The bounded constants for the three displayed error terms come from the elementary estimates and fixed compact q range; the \(o(1)\) depends on all preceding choices. Equivalently take a sequence of these fixed setups, letting X tend to infinity first in each. No uniformity for moving parameters follows.

This gives two precise sufficient tests: a limsup of at most .492 for the normalized covariance with \(\xi=1\), or 1.095 with the exact secant selector of (1), as the three fixed-setup errors are sent to zero. **Neither is proved.** In fact (5) applies equally to \(F=0\); the projection by itself does not make the signed residual smaller. Its content is insensitivity to *all* bounded tests on the forgotten-mark quotient. It does not license omitting the covariance, or assuming independence in the fibers.

For a concrete reason the primality test does not transfer, write \(qh-1=bk\), k the full selected-band part. Then \(z_i=\theta(bk+3)\) depends on k. For example even the predicate \(t\mapsto1_{\mathbb P}(t+3)\) is not invariant under all multiplications by a group prime: at \(t=2\) it is 1, whereas \(2p^j+3\) is divisible by 5 and greater than 5 when \(p>5,\ j=4\). More structurally, for fixed b and q the congruence \(bk\equiv-1\bmod q\) determines k uniquely whenever \(1\le k<q\). The range \(k\ge q\) costs \(o(M_0)\) for fixed groups even with bounded log losses: Rankin with \(\rho=L^{-.2}\) bounds the number of \(t\le2X\) having such a band part by
\[
 2X X^{-a\rho}\prod_{p\in\cup_i G_{ji}}(1-p^{-1+\rho})^{-1}
 \ll_K X e^{-a L^{.8}},
\]
using \(p^\rho\le e^2\), the fixed total harmonic mass and \(q>X^a\). Each t gives only boundedly many q by divisibility of \(t+1\). Thus allowing an arbitrary adaptive \(F(b,q)\) would almost recover the full output test and is **not** contained in (5). It is exactly the within-b dependence across the different compatible marked multipliers that must be estimated. The source gives no such estimate here.
