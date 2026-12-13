# Actual least-divisor pairs without a rank restriction on the signs

**Scope.** Partial paper result for [DQ](both-least.md#3-the-proposed-question-fluctuation-on-actual-rows). The estimate below is on a subregion with positive limiting mass. It does **not** control the full energy. No novelty or formal verification is asserted. The analytic inputs are ordinary prime Bombieri–Vinogradov, the multiplicative large sieve, and the one-dimensional calculations referenced below. Neither a conjectural distribution level nor a random choice of an origin is used.

## 1. The subregion

Use \(X,L,H,\mathfrak S,M_{pq},N_{pq},a=1/12\) of [both-least](both-least.md). Put
\(u=\log_Xp,\ v=\log_Xq,\ t=\min(u,v),\ \omega_t=\omega((1-t)/t)\).
Throughout this note the sums use **ordered** distinct primes in \((X^a,\sqrt X]\). If \(s>2,\ a<b,\ (s+3/2)b<1/2\), define
\[
  l_s(t)=\frac{\omega(s)-\rho(s-1)/s}{\omega_t},\qquad
  h_s(t)=\frac{\omega(s)+\rho(s-1)/s}{\omega_t},
\]
using Buchstab and Dickman as in [R13 §5](../../round13/sieve/rosser-sign.md). Then
\[
 \sum_{t\le b}\!\left\{(N_{pq}-h_s(t)M_{pq})_+
                +(l_s(t)M_{pq}-N_{pq})_+\right\}=o(H).                \tag{1}
\]
In particular, for every fixed \(a<b<1/7\) almost every such pair by product weight M has \(N/M\) bounded away from zero: choose a fixed \(s>2\) as above and use \(e^\gamma(\omega(s)-\rho(s-1)/s)=f(s)>0\). This is not a statement for every pair as in [the shorter range](every-row.md).

For a numerical version fix \(b=.08355,\ s=4.48\). Then
\[
   .200 < \lim H^{-1}\!\sum_{t\le b} M_{pq}< .201,\qquad
   \limsup H^{-1}\!\sum_{t\le b}\frac{(N_{pq}-M_{pq})^2}{M_{pq}}
                       <9.34\cdot10^{-6}.                            \tag{2}
\]
All these pairs satisfy \(pq\le X^{.58355}<X^{.70}\). The mass .200 is in H units, **not a fraction** of the full product mass (about 31.96). Even the small numerical energy in (2) cannot be used again for the missing region of (Q).

## 2. Why a row-dependent selection can be kept

Orient so the lesser tag is p; use either shift \(h=\pm2\). Write \(n\) for the p side, \(m=n+h\) for the q side, \(X<n\le2X\). Reversal translates the endpoint by only two integers; aggregated over rows this costs \(O(1)\). Tests on n will have modulus \(d=pe\) with e odd squarefree and each of its prime factors strictly below p. Thus \(d\) is squarefree, and every m with least factor \(q>p\) is coprime to d.

First restrict p to an exponent interval with upper endpoint U, and restrict m to a product of primes in fixed strictly ordered exponent intervals, least q and largest y, with at least two factors. Require the q interval to start at an exponent \(\ge U+\epsilon\) for some fixed \(\epsilon>0\). Use a fixed smooth compactly supported weight on \(m/X\) near \([1,2]\). Let \(w=m/y\), and assign **arbitrary** weights \(0\le\xi_{pq}\le1\). They need not be separable. For each p the input is the product of a prime coefficient on y, independent of p, and a bounded coefficient on w containing \(\xi_{pq}\), since q is specified by w. The restrictions on the factors are independent in this ordered box. Dyadically split y and w with scales \(Y,Z\gg X^{U+\epsilon}\), \(YZ\asymp X\). Constants in \(\gg\) absorb dyadic factors.

For \(D\le X^{1/2-U/2-\delta}\) with any fixed \(\delta>0\), the sum over these p and eligible \(e\le D/p\) of the absolute discrepancies
\[
 \left|\sum_m a_p(m)
      \left(1_{m\equiv h\bmod pe}-1/\varphi(pe)\right)\right|
                   \ll_A X L^{-A}                                    \tag{3}
\]
for each fixed A. Here \(a_p\) denotes this weighted input, including the smooth factor. Modulus restrictions may be imposed before the absolute sum. In particular one can also use a bounded signed coefficient on e depending on p. We prove (3), not a separate asymptotic for all individual progressions.

Separate the smooth factor by Mellin as in [R31 §2](../../round31/repository/signed-second.md); frequencies above \(L^B\) are negligible for sufficiently large B. Indeed the original dyadic progression has \(O(X/d+1)\) possible products of bounded multiplicity for each d and \(O_a(1)\) choices of the tag \(p\mid d\). At the remaining frequencies use the prime coefficient \(\alpha\) on y and \(\beta_p\) on w with the corresponding unit twists; partial summation on a prime interval costs at most polynomial logarithms.

By character orthogonality write the nonprincipal terms by primitive conductor \(f>1\), \(d=fz\), retaining the coprimality to z on both axes. Choose
\[
             U/2<\lambda<\min(a,(U+\epsilon)/2).
\]
This is possible since \(U\le b<1/7<2a\).

**Smaller conductors \(f\le X^\lambda\).** Here \(p\mid z\). Keep the character sum intact until after projection to residue classes. Fix z,p and a single admissible w, so the class on y modulo f is \(c=h\bar w\bmod f\). For every \(j\mid f\) let
\[
 \Delta(j,c)=\sum_{y\equiv c\bmod j}\alpha(y)
                       -\frac{1}{\varphi(j)}\sum_y\alpha(y).
\]
Every prime y in support exceeds f. Without the restriction \((y,z)=1\), Möbius inversion of character orthogonality yields
\[
 \sum_{\chi\bmod f}^{*}\overline{\chi(c)}\sum_y\alpha(y)\chi(y)
             =\sum_{j\mid f}\mu(f/j)\varphi(j)\Delta(j,c).
\]
The omitted principal means cancel for \(f>1\). Deleting y dividing z changes the left side by \(O_a(\varphi(f))\) since only boundedly many such primes occur. After taking the maximum over reduced c and summing with factor \(1/\varphi(f)\), the bound is
\[
 O_a(X^\lambda)+O\left(L\sum_{j\le X^\lambda}
                         \max_{(c,j)=1}|\Delta(j,c)|\right)
                \ll_{A,B}Y L^{-A}
\]
by ordinary prime Bombieri–Vinogradov with its endpoint maximum and partial summation (\(X^\lambda<Y^{1/2-\delta'}\) for some \(\delta'>0\)). Here \(\sum_{f:j\mid f}\varphi(j)/\varphi(f)\ll L\) in the stated range. We can restrict f before taking the bound. Sum trivially over w, then z with weight \(1/\varphi(z)\), using at most \(O_a(1)\) tags p dividing z. This proves the desired saving for the small conductors. An estimate that first took absolute values on each individual primitive character would not justify this step.

**Larger conductors \(f\asymp R>X^\lambda/2\).** Keep only the part \(f>X^\lambda\). For fixed z apply Cauchy to the sum over f, primitive characters and \(p\mid fz\) of the absolute product of the two twisted sums. In the first square remove p at bounded cost, since \(\alpha\) is independent of p and each \(fz\) has \(O_a(1)\) eligible p. In the second square sum over p separately, dropping the divisibility constraint after fixing p. There are at most \(X^U\) choices, and \(\beta_p\) is bounded for each. For each fixed z both coprimality restrictions remain on the coefficients. The ordinary primitive multiplicative large sieve on each square gives the price
\[
 \ll\frac{L^{O(1)}X^{U/2}}{\varphi(z)R}
          \sqrt{X(Y+R^2)(Z+R^2)}
 \ll \frac{L^{O(1)} X^{U/2}}{\varphi(z)}
     \left(\frac X R+\sqrt{X(Y+Z)}+\sqrt X R\right).
\]
The three positive exponent margins are respectively \(\lambda-U/2,\ \epsilon/2,\ \delta\), using \(R\ll D\) and \(Y,Z\gg X^{U+\epsilon}\). This proves (3) after summation. In contrast with using a fixed multiplier in a dispersion estimate, the square-root loss \(X^{U/2}\) here is explicit and paid in the sieve depth.

## 3. From (3) to true row signs

For p in such a box choose residual level \(p^s\). Use a small common cutoff \(X^\eta\) with odd-prime comparison supported up to \(X^\tau\), for some
\(0<\tau<1/2-(s+3/2)b\). Its Bonferroni comparison is [every-row §2](every-row.md), now with one forbidden condition per prime and independent probability \(1/(\ell-1)\) in the **main term**, not \(2/\ell\). All these probabilities are at most \(1/2\) and each band has bounded sum. Choose K large, then \(\eta\ll\tau/K\) as there. For the remaining primes \(X^\eta<\ell<p\) use one upper or lower Rosser test. Combine the two polynomials by (3) of that note. The coefficients remain bounded (disjoint bands and coprime with p) and
\[
           pe\le X^\tau p^{1+s}
                      \le X^{1/2-U/2-\delta}
\]
for a fixed \(\delta>0\). The divisibility is \(pe\mid n\), so (3) with \(m\equiv h\bmod pe\) applies. Every m is odd, hence n is odd.

For each p the main term per selected m has upper and lower prices
\[
 \frac1{p-1}\prod_{2<\ell<p}\left(1-\frac1{\ell-1}\right)
 \begin{cases}F(s)+o(1)\\ f(s)-o(1)\end{cases}
   =\frac{\mathfrak S}{pL}\frac{e^{-\gamma}}{u}
 \begin{cases}F(s)+o(1)\\ f(s)-o(1).\end{cases}
\]
These are inequalities in the appropriate directions, with arbitrarily small fixed presieve slack before taking limits. Indeed the harmonic sum and first-failure proof of [every-row §3](every-row.md) is unchanged when \(1/\ell\) is replaced by \(1/(\ell-1)\) above \(X^\eta\), with total error \(O(X^{-\eta})\) times a constant for fixed \(\eta\). For \(s>3\) the single odd failure vanishes and the later upper sum there is \(s^{-1}\int_{s-1}^\infty(1-f(r))dr=F(s)-1\). For \(2<s\le3\) the formula there applies unchanged. Mertens gives the displayed product; all \(\ell\) here are primes. Since \(A_p/X=(\omega_u+o(1))/(puL)\) uniformly by [both-least §2](both-least.md), these prices are precisely \((\mathfrak S A_p/X)\) times \(h_s(u)\) or \(l_s(u)\) up to vanishing relative errors. Errors are summed against ordinary unweighted inputs of total \(O(X/L)\) per p, and \(\sum_p1/p=O(1)\) in the exponent range.

Here are the extensions needed for (1).

* Take upper and lower smooth approximations to the exact interval on m. Their ordinary excess over the target interval is \(O(\epsilon' X/L)+o(X/L)\) on the unrestricted prime-product input at fixed roughness, by the ordinary prime number theorem on the factor boxes; a translation of two endpoints is harmless. Nonnegative selections are dominated by that comparison. For the true sifted count, bracket with the smooth weights **before** using the polynomials, so no signed truncation is applied to an interval error.
* At fixed resolution use finitely many exponent boxes, discarding \(0\le v-u\le\epsilon'\) and the cells meeting that strip. Their mass is \(O(\epsilon')+o(1)\) after normalizing, by (2) of the main note and \(N/M\le200\) there. In the rest, use boxes small enough to have the positive \(\epsilon\) separation of §2. The prime factors of m are all at least q, hence of bounded number and there are at least two. Use strictly increasing exponent boxes, dropping repeated boxes. To justify this last drop, the full ordinary mass of products with two exponents at distance at most twice the mesh is \(o_{\rm mesh\to0}(1)\) in \(X/L\) units: the fixed sum simplex has bounded density for exponents above a, the tie faces are null, and repeated primes cost \(O(X^{1-a})\). In actual counts drop all selections and bound these m against \(P^-(m-h)>X^a\) by the ordinary half-level upper sieve from [both-least §1](both-least.md) on the covering prime-product boxes. This costs at most a fixed multiple per ordinary unit: [R31 §2](../../round31/repository/signed-second.md) applies to arbitrary fixed labelled boxes and the upper-sieve calculation just used needs only level \(X^{.4}\) without the p tag. Thus the true loss is also vanishing on the H scale. Each n occurs at most once. On the product comparison use \(\sum_p A_p=O(X/L)\).
* For fixed boxes send X to infinity with all choices fixed; then remove presieve and approximation tolerances and shrink the mesh. The upper comparison holds for every \(0\le\xi_{pq}\le1\), in particular the selection \(N_{pq}>h_s(t)M_{pq}\), and the lower one for \(N_{pq}<l_s(t)M_{pq}\). Use the same full integer rows to define these signs even on the restricted input. No division by a selected density is required. This proves (1).

## 4. Centered squares and opposite corrections

For the stated b and s, row_price.py gives
\[
   \sup_{a<t\le b}\max(h_s(t)-1,1-l_s(t))\le d_*<.006824,\qquad
   2c_1 m_1d_*^2<9.34\cdot10^{-6},
\]
where \(c_1=5.738\) bounds c of the main note, and \(m_1\) bounds \(m=\int_a^b\omega_t\,dt/t^2\). The visible mass is \(2cm-m^2\). On \(0\le N/M<200\), the squared distance to 1 exceeds its value on clipping to \([l_s,h_s]\) by at most 400 times the absolute clipping error. Thus (1) proves (2), **without forming squares of estimates after averaging q**.

For reproducibility, on a grid of denominator \(n=10^5\) with scale \(10^{14}\), the script encloses \(x\omega(x)\) by integrating its delay equation. At grid index j, divide the lower value by \((j+1)/n\) and the next upper by \(j/n\) to bound \(\omega\) across that cell, by monotonicity of \(x\omega(x)\). The resulting minimum and maximum \(b_0,b_1\) on \([10,11]\) enclose every later value by the same delay equation and hence enclose \(e^{-\gamma}\). For Dickman use decreasing \(\rho(x-1)/x\) with both endpoints directed. This suffices since \((1-b)/b>10\). Output floats are diagnostic only.

Finally restrict to \(a<u\le b\). On the two intervals in v below the ratios \(TV/M\) from [the translation test §2](translation-test.md) are at least \(b_0^2/(b_1(43/82))+o(1)\) and at most \(b_1^2/(b_0(47/53))+o(1)\), respectively. With \(f(v)\ge4\) in the notation of (2) of the main note, (1) now proves the **actual** arithmetic biases
\[
 \begin{aligned}
 \liminf H^{-1}\!\sum_{1/3<v<.344}(TV-N_{pq})&>.000046,\\
 \liminf H^{-1}\!\sum_{.47<v<.49}(N_{pq}-TV)&>.00050 .
 \end{aligned}
\]
Here T and V are row-dependent. These rectangles use **different u** from the necessary tests of [translation-test §2](translation-test.md). They show that opposite signs really occur, not that the needed larger rectangles are controlled.
