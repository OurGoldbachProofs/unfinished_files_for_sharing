# R4 lead: safe use of the large-divisor sign in the true pair moment

This paper note has two purposes: isolate the actual signed quantity left in the true pair problem, and spell out why a naive combination with an input-side Buchstab subtraction has the wrong sign. No estimate for the final large-factor residual is claimed.

## 1. Common cutoffs, positive rows, exact divisibility

Keep [the R3 true-row notation](../../round03/lead/true-row-moment.md): \(a=.175,\ \mathcal H_q=\{h:m=qh\in E_2\cup E_3,\ q=P^-(m)\}\), \(M_q=|\mathcal H_q|,\ M=\sum M_q,\ n=m+2,\ A_q=\sum_{h\in\mathcal H_q}\Lambda(n)\), \(M_0=X/\log X,\ L=\log X,\ S=\mathfrak S_2\). Omit empty rows; \(M<2.155 M_0\). Use **the same cutoffs on the whole population**
\[
 U=V=X^{1/8},\qquad c_U(e)=\sum_{\ell\mid e,\ell>U}\Lambda(\ell).
\]
Define
\[
 Z^{\rm sm}(n)=\sum_{\substack{d\mid n,\ d>U\\P^+(d)\le U}}\mu(d)c_U(n/d),
\quad R(n)=\sum_{\substack{\ell\mid n,\ \ell>U\\ n/\ell>1,\ P^-(n/\ell)>U}}\Lambda(\ell)\ge0.
\]
The correlation seat's sign identity is exact even on powers. For \(n>U\),
\[
 \sum_{\substack{d\mid n\\P^+(d)\le U}}\mu(d)c_U(n/d)
 =\sum_{\substack{\ell\mid n,\ \ell>U\\P^-(n/\ell)>U}}\Lambda(\ell)=\Lambda(n)+R(n),
\]
using \(P^-(1)=\infty\). Since the unrestricted d sum is \(\Lambda(n)\), the part of the Vaughan remainder with \(P^+(d)>U\) is precisely \(-R(n)\). The restriction \(d>U\) is automatic there. On a rough composite n, \(R(n)=\log n-\Lambda(n)\); in particular its value is \(\log n\) on non-prime-power rough composites.

Consequently, for **arbitrary** nonnegative row weights \(\xi_q\le C L\), uniformly,
\[
 \sum_q\xi_q A_q=S\sum_q\xi_q M_q+
 \sum_{q,h}\xi_q\big[Z^{\rm sm}(qh+2)-R(qh+2)\big]+O_J(X/L^J).\tag{1}
\]
The short d sum with \(d\le U\) is the ordinary pair of Type I sums at \(UV=X^{1/4}\), giving S and zero by [R2 §3](../../round02/correlation/vaughan-reduction.md). For an arbitrary row sign, use the product BV proof of [R3 §4](../../round03/lead/true-row-moment.md), with the last prime of h as the SW factor; here both modulus ranges are comfortably inside ordinary BV. The extra power of L can be absorbed. No SW condition is asserted for the weighted q coordinate itself.

## 2. A lower credit which works even on rows selected by their outcomes

Let \(R_0(n)=R(n)1_{U<P^-(n)\le X^{2/15}}\), \(R_1=R-R_0\ge0\). Then
\[
 \sum_{q,h}\xi_q R_0(qh+2)\ \ge .20 S\sum_q \xi_q M_q-o(M_0).\tag{2}
\]
In fact, take \(p=P^-(n)\in (U,X^{2/15}]\). Such n is composite; a proper prime power contributes an error of at most \(O(\sqrt X L^3)=o(M_0)\) across all rows since labels are unique. For the others \(R(n)=\log n\ge L\). Given p, start with \(p\mid n\) and sieve out every prime below p from n. The mass is \(M_\xi/\varphi(p)\) with \(M_\xi=\sum\xi_q M_q\), the odd local density \(1/(r-1)\) and the density at 2 zero. Use a lower sieve at depth \(D_p=X^{1/2}L^{-B}/p\). The discrepancy is the actual discrepancy at \(pd\) for squarefree d with \(P^+(d)<p\); the moduli across p are distinct by their greatest prime. Thus their total absolute error is \(O_J(X/L^J)\) for B sufficiently large by the same signed product BV. This argument requires a nonnegative population on which to use the **lower** sieve, which our \(\xi_q\) supplies. The [dimension-one factors](../../round01/lead/BV-sharp-and-limit.md) apply with \(s_p=\log D_p/\log p\in[11/4-o(1),3]\). The Mertens product is \((1+o(1))S e^{-\gamma}/\log p\), uniformly. After multiplication by L the coefficient of \(S M_\xi\) is at least
\[
 (e^{-\gamma}f(11/4)+o(1))\sum_{X^{1/8}<p\le X^{2/15}}\frac{L}{(p-1)\log p}
 =\frac{2\log(7/4)}{11/4}\left(8-\frac{15}{2}\right)+o(1)>.20.
\]
The prime sum follows by partial summation of the PNT; the strict inequality follows already from \(\log(7/4)>2(3/11+(3/11)^3/3)>.55\). This is a true lower credit, not an assumption about the conditional distribution of the output. The logarithmically small additive errors are uniform in the choice of \(\xi\); the strict margin absorbs sieve-factor errors relative to \(M_\xi\).

## 3. Eliminate the unknown mixed first moment

Set \(\alpha=.80,\ \xi_q=A_q/M_q+\alpha S\), so these weights are nonnegative and \(O(L)\) even when \(M_q=1\). Applying (1) and (2) gives
\[
 \underbrace{\sum A_q^2/M_q}_{\mathcal P(\Lambda)+O(\sqrt X L^2)}
 +\alpha S\sum A_q
 \ \le\ \alpha S\big(\sum A_q+\alpha S M\big)
 +\sum_{q,h}\xi_q[Z^{\rm sm}(qh+2)-R_1(qh+2)]+o(M_0).
\]
The unknown mixed term cancels **with the same coefficient on the two sides**, not by substituting its predicted value. Hence the sole remaining sufficient test here is
\[
 \boxed{
 \sum_{q,h}\left(A_q/M_q+.80S\right)
 \Big[Z^{\rm sm}(qh+2)-R_1(qh+2)\Big]
 \le 1.870\,S^2M_0.
 }\tag{3}
\]
Indeed \(.80^2\cdot2.155+1.870=3.2492<3.25\), so (3) implies the [R3 pair target](../../round03/lead/true-row-moment.md). It has **not** been proved. In particular \(Z^{\rm sm}\) is still signed, and \(R_1\), while nonnegative, should not be discarded casually. The prime values still appear in the first slot of the row weight. This is a rearrangement with a rigorously isolated lower contribution, not a guarantee that the rearranged estimate is easier.

## 4. Why input-side Buchstab and the output sign do not commute freely

For a coarser set \(G_q=\{X/q<h\le2X/q:P^-(h)>z_0\}\), \(z_0<X^a\), one has \(G_q=\mathcal H_q\ \dot\cup\ \bigsqcup_j D_{q,j}\), for instance by classifying bad cofactors by their least factor and multiplicity. All row weights chosen above are nonnegative, but the coefficient of \(D_{q,j}\) in \(\mathcal H_q=G_q-\sum D_{q,j}\) is **negative**. At any fixed cutoff pair, \(-R\) on a bad branch becomes \(+R\) on subtraction. A pointwise nonpositivity bound on the sum *before* subtraction does not authorize dropping it *after* subtraction.

A correct extension uses \(R_{U,V}(n)=\sum_{\ell\mid n,\ell>V,\ n/\ell>1,\ P^-(n/\ell)>U}\Lambda(\ell)\), nonincreasing in each threshold. If cutoffs \(U_0,V_0\) on the coarse term are coordinatewise at most the branch values \(U_j,V_j\), then the combined negative contribution is exactly
\[
 -\sum_{\mathcal H_q}R_{U_0,V_0}
 -\sum_j\sum_{D_{q,j}}\left(R_{U_0,V_0}-R_{U_j,V_j}\right)\le0.
\]
It is safe to keep a proved credit on the first sum and/or a separate lower bound on the differences. **This does not cancel the other short and smooth pieces across unequal cutoffs.** In (1)–(3) the parameters are deliberately common, so every recombination is exact on the actual prime or semiprime h.

## 5. Cost check: ordinary BV alone will not close (3)

At \(U=V=X^\kappa\), \(0<\kappa<1/6\), the entire smooth d sum is just \(\log n\,1_{P^-(n)>U}\) up to large powers of primes \(\le U\). Their total over n is negligible: terms with \(p^j>U,\ j\ge2,\ p\le U\) have reciprocal sum \(O(U^{-1/2})\), by separating \(p\le\sqrt U\) and \(p>\sqrt U\). A direct BV upper sieve gives coefficient \(e^{-\gamma}F(1/(2\kappa))/\kappa\). Charging every admissible *least* prime between \(X^\kappa\) and \(X^{1/6}\) by the lower-sieve argument in §2 removes coefficient
\[
 e^{-\gamma}\int_\kappa^{1/6} f\big(1/(2v)-1\big)\,\frac{dv}{v^2}
 =2e^{-\gamma}\left(s F(s)-2e^\gamma\right),\qquad s=1/(2\kappa).
\]
The last equality uses \((sF(s))'=f(s-1)\) for \(s\ge3\). The net coefficient is exactly **4**. Thus pairing a classical upper sieve with all the matching classical lower credits only recovers the familiar factor-four envelope. A useful advance must change the actual estimate, e.g. by using stronger distribution on a structured least-factor slice, not by counting that elementary credit twice.
