# R41 · One-prime deletion, exact Ω and simultaneous signs

This is a paper deduction from the second estimates of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) as stated, ordinary prime Bombieri–Vinogradov and the linear sieve. It does not require a lower sieve, a distribution hypothesis, or a sign estimate for prime pairs. The new step is to move a K-coordinate conditional mean to a **single** deleted coordinate by orthogonal projection. The multiplier retains many other factors; this is not a deletion down to the multiplier 1.

## 1. A simultaneous single-band estimate

Fix a finite nonempty set \(\mathcal H\) of **nonzero even** integers and \(0<\alpha<\beta<1/2\). Write
\[
 L=\log X,\quad \ell=\log L,\quad H=2\prod_{p>2}(1-(p-1)^{-2})X/L^2,
 \quad G_h(d)=\prod_{\substack{p\mid dh\\p>2}}\frac{p-1}{p-2},
 \quad W_d=\log_X(X/d),\quad M_h(d)=\frac{H G_h(d)}{d W_d}.
\]
Here and below prime divisors of a negative integer are those of its absolute value. All multipliers constructed below are odd and coprime to every h for sufficiently large X.

Take \(A=50,\ c=2,\ \beta<\vartheta<1/2,\ 0<\kappa<\min(\alpha,\vartheta,(1-2\vartheta)/3)\) in Hughes 36, with its \(K=K_0,B,C_\flat\). Among its bands, starting with \(w_1=L^\kappa/2,\ w_{i+1}=16w_i\), take those
\[
 \mathcal P_i=(e^{w_i},e^{2w_i}]\cap\mathbb P,\quad
               L^\alpha\le w_i,\quad 2w_i\le L^\beta .
\]
Their number is \(N_*=(\beta-\alpha)\ell/\log16+O(1)<.182\ell\) eventually. Let \(b_i=\sum_{p\in\mathcal P_i}1/p=\log2+o(1)>.69\), uniformly. On any selected list choose a prime \(p_i\) independently in each band with probability \(1/(b_i p_i)\).

Choose **any** \(K\le n\le N_*\) bands, relabelled \(1,\dots,n\), and set \(d_i=\prod_{j\ne i}p_j\). At the parent \(d_i\) define
\[
 F_{h,i}(d_i)=
 \frac{\#\{p\in\mathcal P_i,\ q\ {\rm prime}:\ X<d_i p q\le2X,\
                                      d_i p q+h\ {\rm prime}\}}
      {b_i M_h(d_i)} .
\]
Then uniformly in those choices, for each h,
\[
          \frac1n\sum_{i=1}^n\mathbb E |F_{h,i}(d_i)-1|^2
               \ \le\ \frac{3(K-1)+o(1)}n .                           \tag{1}
\]
This is a statement about **true prime outputs** at the indicated shifts, and the exponent of each prime in \(d_i p q\) is one. In particular both p and q are genuinely prime, not merely rough. We only claim the stated average over i.

For every fixed \(0<\eta,\zeta<1\), and **every sufficiently large fixed integer n** with \(n>3|\mathcal H|(K-1)/(\eta^2\zeta)\), there is an index i for which a proportion at least \(1-\zeta\), in reciprocal weight on \(d_i\), satisfies
\[
             |F_{h,i}(d_i)-1|\le\eta\qquad(h\in\mathcal H).             \tag{2}
\]
Here \(n\ge K\) is understood. This is Markov's inequality applied to the sum of the squares. If n tends to infinity within the range, the fraction tends to one with \(\eta=o(1)\), even for all but a vanishing proportion of the choices of i; for example use \(\eta=\zeta=n^{-1/4}\). A positive proportion in (2) is not an assertion about **every** product of primes from the bands.

On these common parents, for each h separately there are at least
\[
             (1-\eta)(1-\zeta)H\prod_{j=1}^n b_j                     \tag{3}
\]
distinct outputs, with the shifted input having **exactly \(n+1\)** prime factors. Indeed \(M_h(d_i)\ge H/d_i\), and all the labels are recovered uniquely from that input, since \(q>\sqrt X\). For fixed n this is \(\gg H\). The different h can use different p and q. No simultaneous primality for multiple shifts of a single integer is asserted. Neither (1) nor (3) permits n below K by extrapolation.

## 2. Conditional means with K coordinates free

Write \(a=\prod_{i=1}^n p_i\), and let \(\Pi_h(a)\) count primes q with \(X<aq\le2X\) and \(aq+h\) prime, divided by \(M_h(a)\). All products a are at most \(\exp(O(L^\beta))\) by geometric spacing, so \(W_a=1+O(L^{\beta-1})\), \(G_h(a)=G_h(1)(1+O(n\exp(-L^\alpha)))\). Uniformly,
\[
                    0\le\Pi_h(a)\le 4+o(1).                         \tag{4}
\]
Indeed use ordinary prime BV for q at scale \(X/a\) and upper-sieve \(aq+h\) through \((X/a)^{.2}\) at level \((X/a)^{1/2-\varepsilon}\), then let \(\varepsilon\downarrow0\), as in [R40 joint-paths §3](../../round40/correlation/joint-paths.md). At odd primes dividing a or h there is no exclusion because \((a,h)=1\) and q exceeds the sieve cutoff. All other odd primes exclude a single reduced class; parity is automatic. Thus the normalization picks up \(G_h(a)\), and the upper price tends to \(4/W_a\). The same local factor applies in the model sum below.

For **every** K-subset T of the n coordinates, let \(\mathbb E_T\) average over those coordinates only, keeping the remaining primes fixed. We claim
\[
             \mathbb E|\mathbb E_T(\Pi_h(a)-1)|\ll L^{-1/3}.         \tag{5}
\]
Put \(a=eu\) where u is the product in T. In the outer average take arbitrary signs depending jointly on the other coordinates; they are functions of e by disjointness. The bare cancellation is
\[
 \sum_e\left|
       \sum_{u}\sum_{\substack{q\ {\rm prime}\\X<euq\le2X}}
       (\Lambda-\Lambda_w)(euq+h)\right|
       \ll XL^{-50}+X^{o(1)},                                      \tag{6}
\]
where \(w\asymp L^{|B|+4}\) is nonintegral and
\(\Lambda_w(m)=1_{P^-(m)>w}/\prod_{p\le w}(1-1/p)\).
In Hughes use shift \(-h\), prime weights 1 and the fixed K bands T. The required start is between \(C_\flat\log L\) and \(L^\kappa\). The free cofactor \(eq\) has q as its unique prime factor \(>\sqrt X\), hence the entire outer label is recovered. The absolute sum on that cofactor in the theorem permits (6) by the triangle inequality. Moving the endpoints by fixed h affects only \(O_h(1)\) integers with divisor multiplicity \(X^{o(1)}\). This uses no bound uniform over a growing set of shifts.

As in [R37b §2](../../round37/correlation/exact-neighbours.md), on each fixed a
\[
     \sum_{\substack{q\ {\rm prime}\\X<aq\le2X}}\Lambda_w(aq+h)
                  =(1+O(1/L)) L M_h(a).
\]
Use BV on q through the two Bonferroni orders around \(100\ell\). The moduli are at most \(\exp(O(\ell^2))\), the factorial tail is negligible, and the primes in ah above w have reciprocal sum \(O_h(L/w)\). The local factors are those just computed. Proper powers in the true output cost \(O(X^{1/2+o(1)})\) in total by the divisor bound; the logarithm on prime outputs is \(L+O(1)\).

For clarity, the weight of each full tuple in the expectation is \(1/(a\prod b_i)\). In the normalized comparison this cancels a exactly, leaving the factor \(W_a/(G_h(a)HL\prod b_i)\) in front of the two von Mangoldt sums. Replacing \(W_a/G_h(a)\) by \(1/G_h(1)\) costs \(O(L^{\beta-1})\) after integration by positivity of both raw sums, (4) and the model estimate. Also \((\prod b_i)^{-1}\le.69^{-n}\le L^{.08}\). Consequently (6) proves (5) with room, uniformly even when n grows. By (4), the **squared** \(L^2\) norm of the conditional deviation is also \(O(L^{-1/3})\).

## 3. Orthogonal deletion

Write \(f=\Pi_h(a)-1\), and let \(P_i\) be averaging in the i-th coordinate only. These are commuting orthogonal projections on this finite product probability space. Write
\[
 f=\sum_{S\subseteq[n]} f_S,\qquad
 f_S=\left(\prod_{i\in S}(1-P_i)\prod_{i\notin S}P_i\right)f .
\]
The components are mutually orthogonal. Every S with \(|S|\le n-K\) misses some T of size K. Hence
\[
 \sum_{|S|\le n-K}\|f_S\|_2^2
 \le\sum_{|T|=K}\|\mathbb E_T f\|_2^2
 \ll n^K L^{-1/3}=o(1/n).
\]
Here \(K\) is fixed even though potentially very large. Equations (4)–(5) give \(\|f\|_2^2\le3+o(1)\), since \(\Pi_h^2\le(4+o(1))\Pi_h\) and its mean tends to one. Therefore
\[
          \sum_i\|P_i f\|_2^2
               =\sum_S(n-|S|)\|f_S\|_2^2
               \le (K-1)(3+o(1))+o(1).
\]
Finally \(M_h(d_i p)/M_h(d_i)=p^{-1}(1+O(L^{\beta-1}))\) for \(p\in\mathcal P_i\), using disjointness and fixed h. Thus \(F_{h,i}=1+P_i f+O(L^{\beta-1})\) uniformly by (4). Summing the square errors costs \(O(n L^{\beta-1})=o(1)\), giving (1). The inequality in this last projection is sharp for general product-space functions supported on degree \(n-K+1\); it does not independently supply cancellation at the top degrees.
