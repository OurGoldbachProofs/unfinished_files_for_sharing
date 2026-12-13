# R7: paying a signed portion of the third-integer covariance

**Paper derivation for review.** The arithmetic part here needs ordinary BV tools, not the OpenAI conjectural applications. We keep the complete marks and sum over the true fibers. We can pay the signed sum on all outputs rough to \(X^{1/10}\) up to an explicit error. The residual is a lower test on **composite** outputs. It is not proved. A change of scale alone is not evidence of approaching the truth of that test.

## 1. Variables and results

Use [R6 literature §§1–2](../../round06/literature/third-integer-covariance.md) and [the mark definitions](../../round06/literature/third-integer-normalization.md). Thus \(a=.175,\ X<qh\le2X,\ L=\log X,\ M_0=X/L,\ H=S M_0/L,\ S=\mathfrak S_2\), \(n=qh+2\). Prime q is in a fixed exponent cell \((l,v]\subset(a,1/2-\delta]\). Put \(\gamma=\min(v,.4)\), \(W=\exp(L^{.24})\), and, writing \(V(w)=\prod_{p\le w}(1-1/p)\),
\[
 J(h)=1_{P^-(h)>X^\gamma,\ \Omega(h)\in\{1,2\}},\qquad
 U(h)=\frac{1+[\log((t-\gamma)/\gamma)]_+}{t L V(W)}1_{P^-(h)>W},
 \quad t=\log_X h .
\]
A cell always specifies its own \(\gamma\); one may sum over any fixed finite partition. For a fixed j let \(B=B_j(qh-1)\) and \(m=m_K\); the unmarked version \(B=m=1\) also holds. With \(0\le\xi_q\ll1\), define
\[
 Z=\frac{1}{M_0}\sum_{q,h}\xi_qJ(h),\qquad
 R_F(Y)=\frac L{SmM_0}\sum_{q,h}\xi_q F(h) B\,1_{P^-(n)>Y},
\]
\[
 P_F=\frac L{SmM_0}\sum_{q,h}\xi_q F(h) B\,1_{n\ {\rm prime}},\qquad C_F(Y)=R_F(Y)-P_F,
 \qquad F=J,U .
\]
For fixed b and j in the R6 fiber notation, \(qh-1=bk\) with k its **entire** selected-band part. The output is \(bk+3\). These are the sum over b of the actual fiber sums, not of their absolute values. No arbitrary test depending on b is inserted in the following estimates.

For \(Y=X^{1/10}\) the bounds as X grows at fixed setup are
\[
 P_U=Z+o(1),\quad
 (5.59 Z-o(1))\le R_F(Y)\le5.64 Z+o(1),\quad
 |R_J(Y)-R_U(Y)|\le 4\rho(4)Z+o(1)<.020Z+o(1). \tag{1}
\]
Here \(\rho\) is the Dickman function. For zero total weight read the last bound as non-strict. For a signed selector split its two parts and charge the error against the mass of \(|\xi|\).

In particular
\[
 P_J-P_U=(R_J-R_U)-(C_J-C_U).
\]
A useful **open** sufficient condition for the first-moment gate is
\[
 \boxed{C_J(X^{1/10})\ \ge\ .95 C_U(X^{1/10})-o(1).} \tag{2}
\]
Here take \(\xi=1\) and either omit the marks, or average over j as in R6. Take the condition on an unbounded sequence with the fixed-setup losses in §4 tending to zero. The composite population in (2) is literally \(n=qh+2\) having \(2\le\Omega(n)\le10,\ P^-(n)>X^{.1}\). A possible tenth factor at the endpoint is included. A first-moment repackaging gives a baseline \(>.864\) for the ratio, or \(>.866\) with the R6 pooled improvement, **not** .95. Neither estimate establishes decorrelation within a single b.

## 2. Distribution in the simultaneous progressions

Let \(A_F=\sum_{q,h}\xi_q F(h)\). The two masses agree to \(O_A(XL^{-A})\) for every fixed A. Indeed for \(T=X/q\), the J mass on \(T<h\le2T\) has continuous density
\[
 \frac1{tL}+\frac1{2L}\int_\gamma^{t-\gamma}\frac{ds}{s(t-s)}
 =\frac{1+[\log((t-\gamma)/\gamma)]_+}{tL}
\]
where the integral is set to zero if its limits cross. This follows from PNT with arbitrary log savings for one prime and for two ordered primes above \(X^\gamma\): on \(rs\in(T,2T]\) integrate first over s for each fixed r, then over r by partial summation on the at most two pieces where the lower endpoint changes. Both prime axes exceed a fixed power of X, and the repeated factor error is \(O(\sqrt T)\). For U the same integral follows by consecutive Bonferroni truncations of order \(O_A(\log L)\) at W and partial summation. All divisors are \(X^{o(1)}\), the omitted principal gap is smaller than any prescribed log power by the factorial tail, and \(1/V(W)\ll L^{.24}\).

We use the following unmarked product discrepancy, valid for any fixed \(\epsilon>0\):
\[
 \sum_{d\le X^{1/2-\epsilon}}\max_{(r,d)=1}
 \left|\sum_{qh\equiv r\ (d)}\xi_q F(h)-A_F/\varphi(d)\right|\ll_A XL^{-A}. \tag{3}
\]
To verify it use the [R1 convolution argument §2](../../round01/repository/two-shell.md), now with h as the SW axis. Both coefficients are nonnegative bounded, supported on W-rough values. For any nonprincipal primitive character of conductor \(\le L^J\) the h-sum on each subinterval of a dyad of size T is \(O_{A,J}(TL^{-A})\). On J apply ordinary SW to the prime, or to the larger prime for each smaller fixed prime; on U use the same truncation as above with character, each progression sum \(O(L^J)\). Extra exclusions \((h,c)=1\), \(c\le X\), remove at most \(O(TL/W+L)\) integers since all prime divisors are \(>W\). For larger conductors \(f\sim R>L^J\) and fixed quotient \(c=d/f\), extract the coprimality with c in each variable. Cauchy and the multiplicative large sieve give, before the factor \(1/\varphi(c)\), at most
\[
 \ll X/R+X/\sqrt Q+X/\sqrt T+\sqrt X R
\]
for a rectangle of dyadic scales \(Q,T\) with \(QT\asymp X\). The maximum residue costs nothing after taking absolute values of the character contributions. Summing over dyads and c costs \(O(L^2)\). Principal coprimality costs \(O(XL^2/W)\) in aggregate by the W-rough support, or count missing products at each \(p>W\) by \(O(X/p)\) since a product can have at most a bounded number of q labels. Split the product interval into rectangles of relative side \(L^{-D}\); the intersected boundary rectangles cost \(O(XL^{1-D})\) plus their discrepancy, by positivity, the bounded q multiplicity and \(\sum1/\varphi(d)\ll L\). Take D large enough first, and J and the inner log accuracy larger still. This proves (3). A fixed power of \(\tau(d)\) in (3) is harmless: Cauchy with the trivial bound \(O(X/\varphi(d))\) on the discrepancy and \(\sum_{d\le X}\tau(d)^{O(1)}/\varphi(d)\ll L^{O(1)}\) absorbs it. The last estimate follows by an Euler product.

For odd squarefree \(d\le X^{1/2-\epsilon}\) we claim
\[
 \sum_{d}
 \left|\sum_{d\mid n}\xi_qF(h)B-\frac{\mu_{j,X} A_F}{\varphi(d)}\right|
 \ll_A XL^{-A},\quad \mu_{j,X}=m+o(1). \tag{4}
\]
The q,h summation inside the absolute value is understood. In the independent model on primes in the K groups let each p be selected with probability \(1/(p-1)\); \(\mu_{j,X}\) is the expectation of the exact mark B there. The Poisson limit with the group reciprocal sums tending to \(\log2\) gives the stated limit. Keep this exact common expectation rather than replacing it with its limit inside the error term.

Here is the truncation detail for (4). For a group with r distinct divisors the numerator of its mark is \(r2^{1-r}\). With odd \(M\asymp_A\log L\) it is bounded above by
\[
 T_M(r)=\sum_{\nu=1}^M \nu(-1/2)^{\nu-1}\binom r\nu
\]
and below by \(T_{M+1}\), by Bonferroni on the other \(r-1\) primes (or the Taylor remainder). Their difference is \((M+1)2^{-M}\binom r{M+1}\). The product of nonnegative uppers majorizes the product. Its excess is at most the sum of one such gap times all other uppers, by telescoping with nonnegative exact factors. Divide throughout by the group normalizers. The resulting divisors e of \(qh-1\) have size \(X^{o(1)}\) and bounded coefficients at fixed K. If \((d,e)>1\) the intersection is empty since all group primes exceed 3; otherwise \(qh\equiv-2\bmod d,\ qh\equiv1\bmod e\) gives one reduced class modulo de. Use (3) with margin \(\epsilon/2\); at most \(\tau(de)\) pairs contribute to a given modulus. For the main term delete from the group trials any primes of d. This changes the bounded full expectation by \(O_K(\sum_{p\mid d,\ p\ {\rm grouped}}1/(p-1))=O_A(L^{-A})\) since group primes exceed \(\exp(L^{.1})\). Each model gap is \(O_A(L^{-A})\) by the factorial moment bound for Bernoulli trials of bounded total mean; increase the accuracy to absorb \(\sum1/\varphi(d)\). This proves (4). In the unmarked case it is immediate from (3).


## 3. The two signed estimates

Sieve the nonnegative marked sequence on n using (4), with density \(1/(\ell-1)\) at each odd prime and zero at 2. The product is \(S_Y V(Y)\) with \(S_Y=2\prod_{2<\ell\le Y}(1-1/(\ell-1)^2)\). The pointwise linear upper and lower sieve of [Motohashi, Theorem 9, printed p. 78](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=90), as in [R1](../../round01/sieve/r1-bv.md), applies also to nonnegative real weights: every divisor bound is pointwise before summing. Take level \(X^{1/2-\epsilon}\), cutoff just above \(Y=X^{.1}\), and send \(\epsilon\) to zero after X. Then both \(R_J,R_U\) lie, up to \(o(1)\), in
\[
 [10e^{-\gamma_E}f(5)Z,\ 10e^{-\gamma_E}F_{\rm up}(5)Z],
\]
where \(\gamma_E\) denotes Euler's constant, not the exponent cutoff. The width equals \(4\rho(4)Z\) by [the delay-equation identity](../../round01/lead/BV-sharp-and-limit.md). Since \(f\le1\le F_{\rm up}\), \(.561<e^{-\gamma_E}<.562\), and \(\rho(4)<.005\), the asserted rough bounds follow. One may retain \(\epsilon>0\) through the proof and apply continuity to limsups and liminfs. No BV claim exactly at \(X^{1/2}\) is made.

For the prime term \(P_U\), extend [R6 (3)](../../round06/literature/third-integer-covariance.md) with the same mark expansion. Work first with \(\theta(p)=(\log p)1_{\mathbb P}(p)\) at \(p=n\). For fixed q, expand the W-sieve on h by consecutive Bonferroni sums on the odd prime factors (even h is impossible), including both expansions in the nonnegative product comparison just used. Write f for the resulting divisor of h and e for the divisor from B. If \((e,f)>1\) the progression is empty. Otherwise
\[
 p\equiv2\pmod{qf},\qquad p\equiv3\pmod e
\]
is one reduced class because group primes exceed 3. The modulus \(qef\le X^{1/2-\delta/2}\) for large X. The largest factor q is unique and the remaining multiplicity is at most \(\tau(ef)\). The maximal-endpoint [Bombieri–Vinogradov theorem](https://personal.science.psu.edu/rcv4/Bombieri.pdf) at the prime output, followed by partial summation against the h profile, pays this entire remainder with arbitrary log savings. To absorb \(\tau\) use Cauchy as in (3), with the trivial bound \(O(XL/\varphi(qef))\) for the prime discrepancy. The h profile and its total variation are \(O(1/(LV(W)))\).

For the principal term condition on no excluded odd prime \(\ell\le W\) dividing h. Each grouped p now divides \(qh-1\) with model probability \(1/(p-2)\), not \(1/(p-1)\): its residue 3 on n is still admissible after the residue 2 was excluded. No change occurs at 3 because 3 is not a grouped prime. The new mark expectation is \(m+o(1)\) by the same product calculation. Consecutive truncations have negligible principal gap by bounded group means and \(\sum_{2<\ell\le W}1/(\ell-1)=O(\log L)\); choose the orders sufficiently large. The remaining factors are \(S_W V(W)\) from the odd h exclusions and \(q/\varphi(q)\) from integration in p rather than h. The \(V(W)\) cancels the denominator in U, \(S_W\to S\), and \(q/\varphi(q)=1+o(1)\) uniformly. Thus the full main term is \((m S+o(1))A_J+o(M_0)\) by §2. Replacing the prime logarithm by L costs a relative \(O(1/L)\), proving \(P_U=Z+o(1)\).

## 4. Accounting in the original population

Use full \(\xi=1\), and as in R6 let X grow first, then take the fixed setups to vanishing cell mesh, endpoint loss \(\delta\), and, if marked, vanishing \(\sqrt{A_K/N}\) mark-normalization error. The averaging is \(N^{-1}\sum_j\) on quantities already divided by m. The [marked normalization](../../round06/literature/third-integer-normalization.md) and the boundary estimate in [R6 §2](../../round06/literature/third-integer-covariance.md) give \(P_J=N(E)/H+o(1)\) in these limits. Neither normalization uses the unknown covariance. The unmarked case needs only the boundary estimate. Also \(Z\to m_0\in(2.154,2.155)\) by [the .175 shell mass](../../round02/lead/two-shell-independent.json).

Consequently \(4.59m_0-o(1)\le C_U\le4.64m_0+o(1)\). Under (2),
\[
 P_J\le P_U+.020 Z+.05 C_U+o(1)\le(1+.020+.05\cdot4.64)m_0+o(1)<2.69806+o(1).
\]
With the [R6 first-moment gate](../../round06/lead/handoff.md), the conditional lower margin for twins is \(2.70230-2.69806=.00424\) in H units. More precisely (2) is sufficient along any sequence of fixed setups for which the errors just specified tend to zero and the inequalities hold at arbitrarily large X within each setup; the limits do not assume uniform marked estimates in growing K. For an entirely unmarked exact variant, define J by the true least-factor E populations and U using \(\gamma=\min(u,.4)\) separately for each q, \(u=\log_X q\). The same limiting estimates hold: approximate by the fixed cells first, with \(C_J\) as well as \(P_J\) changed by \(O(\delta+\text{mesh})+o(1)\). On a lost semiprime \(h=rs\) sieve \(s\) and \(qrs+2\) only to \(X^{.01}\); both rough-output and prime-hit cases satisfy those exclusions. The interval length is \(\gg X^{1/4}\), so the same R6 elementary estimate applies. On the thin q endpoint, only prime slopes occur; sieve \(h,qh+2\) to \(X^{.01}\). For U the profile change is \(O(\text{mesh}/(L V(W)))\) on W-rough h, and the [R6 two-sieve estimate §1](../../round06/literature/third-integer-normalization.md) bounds their simultaneous output survival to \(X^{.01}\), including for the endpoint rows, by \(O(X/(q L\log W))\). Thus after summing with the prime harmonic measure the stated losses hold for either statistic. The distinction between \(P^-(h)\ge q\) and \(>q\) costs \(O(X^{1-a}L)=o(M_0)\) even with log weights.

The existing [R5 pooled total](../../round05/lead/adaptive-debit.md) gives without (2)
\[
 \liminf C_J/C_U\ \ge\
 1-\frac{.020+3.451873/2.154-1}{4.59}>.864.
\]
Using the [R6 whole-prefix cap](../../round06/correlation/whole-prefix-fold.md) \(3.434833\) instead gives \(>.866\). This is a translation of the old input, not an independent improvement. Both bounds refer to the summed populations in the stated limiting sense. For comparison, forcing .95 still asks for a genuine correlation gain on the order of the original missing prime count.

## 5. What can a short-multiplier upper sieve actually see?

The same proof has a sharper conclusion in the subpower range \(W\le Y\le\exp(L/(\log L)^2)\). Instead of a fixed-argument linear sieve in §3 apply consecutive Bonferroni truncations of order \(O_A(\log L)\) to (4). Their moduli are \(X^{o(1)}\); the main gap is negligible by the same factorial tail. For every fixed A we obtain
\[
 \sum_{q,h}\xi_q(J-U)B\,1_{P^-(bk+3)>Y}\ll_A X L^{-A},
 \quad
 \frac{L}{SmM_0}\sum_{q,h}\xi_q(J-U)_+ B\,1_{P^-(bk+3)>Y}
 =(1+o(1))e^{-\gamma_E}\frac L{\log Y}\, Z+o(1).
\]
The second equality uses \((J-U)_+=J(1+O(L^{-.76}))\); the little-o multiplying the main term need not give an additive little-o on the diverging scale. At \(Y=W\) the positive-only cost is of order \(L^{.76}\) for a fixed full band. Even at the largest displayed Y this cost is of order \((\log L)^2\). Thus a nonnegative majorant paying **every** surviving output on the positive side cannot close the true budget.

This is relevant in a fixed b fiber: up to a negligible exception the entire k is below W. Indeed Rankin with exponent \(L^{-.2}\) applied to all divisors supported on the grouped primes gives \(O_K(X e^{-L^{.04}})\) for inputs with \(k>W\), since \(p^{L^{-.2}}\le e^2\) on the groups and their total harmonic mass is bounded. The number of q labels per input is bounded. A fixed pair b,q determines at most one such k from \(bk\equiv-1\bmod q\). The estimates above pay a signed term **after** the fibers are recombined. They do not assert an impossibility theorem for every fiber method, and give no right to put absolute values, a separate sign selector on b, or a joint adaptive selector on b and q inside the result.

**Replay.** Run **py -3 -B rough_floor.py** (it also runs **rough_check.py**). The script bounds \(\rho(4)\) via outward Riemann recursion on the decreasing nonnegative derivative magnitude \(\rho(t-1)/t\) and encloses \(e^{-\gamma_E}\) via \(H_{1000}-\log1001<\gamma_E<H_{1000}-\log1000\) and exponential series tails. Only deterministic constants are certified.
