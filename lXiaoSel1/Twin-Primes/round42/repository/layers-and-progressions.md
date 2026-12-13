# R42 · Ordinary multipliers on every growing exact Ω-layer, and prime progressions on a terminal axis

This is an extension of [ordinary deletion](../../round41/repository/ordinary-deletion.md), using its external inputs. It is conditional on those published or preprinted analytic estimates as stated, not on an extra conjectural error bound. For the progression conclusion only, use the [R40 progression lemma](../../round40/lead/progression-lemma.md) and its [multiplier variant](../../round40/repository/common-progression.md). Neither the original multiplier nor the small prime can be specified. In particular this is not an estimate at d=1.

## 1. Statement

Retain \(\mathcal H,B_*,L,\ell,\alpha,\beta,H,G_h(d),W_d,M_h(d),F_{h,i}(d)\) and all n geometric bands of [R41b §1](../../round41/repository/ordinary-deletion.md), with \(n\asymp\ell=\log\log X\). Thus \(h\) ranges over a fixed finite set of nonzero even integers, \((d,B_*)=1\) imposes oddness and coprimality with every h, and
\[
 F_{h,i}(d)=\frac1{b_iM_h(d)}
   \#\{p\in\mathcal P_i,\ q\ {\rm prime}:\ X<dpq\le2X,\ dpq+h\ {\rm prime}\},
 \quad M_h(d)=\frac{H G_h(d)}{dW_d},\quad W_d=\log_X(X/d).
\]
Here \(G_h(d)=\prod_{p>2,\ p\mid dh}(p-1)/(p-2)\) and \(b_i=\sum_{p\in\mathcal P_i}1/p\). Fix \(0<\lambda<\rho<1,\ C>0\). Use either

* an interval \(X^\lambda\le D_1<d\le D_2\le X^\rho\), \(J=\log(D_2/D_1)\ge nL^\beta\), or
* \(1\le d\le D_2\), \(X^\lambda\le D_2\le X^\rho\).

For \(1\le k\le C\ell\) use the d in that range with \((d,B_*)=1\) and \(\Omega(d)=k\), counting with multiplicity. Denote this set by \(\mathcal D_k\) and its reciprocal mass by \(V_k\). Then uniformly
\[
      \frac1{n V_k}\sum_{d\in\mathcal D_k}\frac1d
            \sum_{i=1}^n |F_{h,i}(d)-1|^2\ll k^{-1/2}.                \tag{1}
\]
The constant may depend on all fixed parameters. Choose the Hughes saving A sufficiently large in terms of C and \(B_*\) **before** fixing its K; the bands can be those of R41b because the start still lies in the admitted range.

In particular, along **any** \(k\to\infty,\ k\le C\ell\), for \(1-o(1)\) of the logarithmic weight on this exact layer, on all but \(o(n)\) bands and simultaneously for all h we have \(F_{h,i}(d)=1+o(1)\). Each input \(dpq\) has exactly \(k+2\) prime factors counted with multiplicity. Its quotient by d is an actual semiprime with distinct factors. The different h need not use the same p or q. The proof does not require k below the repeated-smallest-prime transition. For fixed k the error in (1) is not asserted to tend to zero.

## 2. Uniform mass bounds including the repeated smallest prime

Let \(p_0\) be the smallest prime not dividing \(B_*\), and write
\[
 A_m=\sum_{j=0}^m p_0^{-(m-j)}\frac{\ell^j}{j!},\qquad A_{-1}=0.
\]
For \(0\le m\le C\ell+1\) we have
\[
 V_m\asymp
 \begin{cases}
   (J/L) A_{m-1} &\text{on the interval, }m\ge1,\\
   A_m &\text{on the initial segment}.
 \end{cases}                                                       \tag{2}
\]
On the interval \(V_0=0\). These comparisons hold also for the upper mass on replacing the endpoints by
\(D_1\exp(-(k+1)L^\beta),D_2\exp((k+1)L^\beta)\) in the interval case, and enlarging only \(D_2\) in the initial case: the new logarithmic length of the interval is \(O_C(J)\), and its exponents remain bounded away from 0 and 1.

For the upper bound without an interval restriction use the coefficient of \(z^m\) in
\(\prod_{p\le X,\ p\nmid B_*}(1-z/p)^{-1}\).
Separate \(p_0\). By Mertens the remaining first-order sum is at most \(\ell+C_0\), for some fixed \(C_0>0\). Thus the coefficients are dominated termwise by those of
\[
 \frac{\exp(\ell z)}{1-z/p_0}\,
 \exp\left(C_0 z+\sum_{p>p_0}\sum_{j\ge2}\frac{z^j}{j p^j}\right).
\]
The last factor has nonnegative coefficients and finite value at \(p_0\). Since \(A_{m-r}\le p_0^r A_m\) for \(0\le r\le m\), this proves the bound \(O(A_m)\).

For the interval upper bound insert \(\log d\ge\lambda L/2\), writing \(\log d=\sum_{p^j\mid d}\log p\). At \(j=1\) first fix the complement \(d/p\); the sum of \((\log p)/p\) on the corresponding prime interval is \(O(J+1)\) by Mertens. Hence these terms cost \(O(J A_{m-1})\) before dividing by \(\lambda L/2\). At \(j\ge2\) the cost is
\[
 \ll \sum_{j=2}^m A_{m-j}\sum_{p\ge p_0}\frac{\log p}{p^j}
 \ll (1+m)A_{m-1}.
\]
Indeed use \(A_{m-j}\le p_0^{j-1}A_{m-1}\), paying each repeated \(p_0\) term once; all terms with \(p>p_0\) sum geometrically. Since \(m\ll J\), the desired upper bound follows.

For the lower bound choose \(0\le j\le r\) where \(r=m\) on the initial segment and \(r=m-1\) on the interval. Form \(a=p_0^{r-j}p_1\cdots p_j\), with distinct \(P_0<p_i\le X^\delta\); fix \(P_0\) larger than \(p_0\) and all prime divisors of \(B_*\), and \(\delta<\lambda/4\) sufficiently small. Their prime reciprocal sum is \(\ell+O_{P_0,\delta}(1)\). Under j independent reciprocal draws, the chance of a repeat is \(O_C(1/P_0)\), and the expected log product is \(O_C(\delta L)+o(L)\) by Mertens. The \(p_0\) power costs \(O_C(\ell)\) in log. Taking \(P_0\) large and \(\delta\) small, a fixed fraction of the choices have distinct labels and \(a\le X^{\lambda/2}\). After dividing by \(j!\) they supply reciprocal mass \(\gg p_0^{j-r}\ell^j/j!\); the constants are uniform since \(j=O_C(\ell)\). The choices for different j are disjoint by the valuation at \(p_0\). In the interval case append a prime in \((D_1/a,D_2/a]\), the unique largest; its available reciprocal mass is \(\gg J/L\) uniformly by PNT, since \(D_1/a\ge X^{\lambda/2}\) and \(J\to\infty\). This proves (2).

In particular, with a tilde indicating the enlarged interval,
\[
 \widetilde V_k+\widetilde V_{k-1}\ll V_k,\qquad
 \widetilde V_{k+1}\ll(1+\ell/k)V_k .                               \tag{3}
\]
Indeed \(A_j=p_0^{-1}A_{j-1}+\ell^j/j!\), so \(A_j/A_{j-1}\le1/p_0+\ell/j\). Also \(V_k\gg L^{-1-C\log p_0}\) by the \(j=0\) term.

## 3. Applying the lifting argument on the exact layer

Here are the changes to [R41b §§2–4](../../round41/repository/ordinary-deletion.md). Take
\(A>100+10C(1+\log p_0)\) in Hughes 36. In the terminal comparison the coefficients are still bounded since \(W_a\ge1-\rho-o(1)\). The large prime q now satisfies \(q>X^{(1-\rho)/2}\); although it need not be uniquely recovered from the free cofactor t, there are \(O_\rho(1)\) possible prime divisors above that cutoff. After choosing q, the window factors and e are recovered as before. The absolute free-cofactor estimate therefore costs only a fixed constant more. Prime BV and the upper sieve still apply on the q interval of fixed positive power scale. The same change alone extends the unconditioned [R41b (1)](../../round41/repository/ordinary-deletion.md) to every \(\rho<1\).

Use the label lift with the exact condition
\(\Omega(e)+|\mathbf m|=k+1\)
on terminal vectors. The parent has k factors and \(|\mathbf m|\le k\) before adding the selected prime. Here e is window-free and belongs to the enlarged lower range \(e\ge D_1\exp(-k L^\beta)\) in the interval case, or \(e\ge1\) in the initial case, always \(e\le D_2\). Keep \((e,B_*)=1\). There is no need for a high-count discard. Parents with repeated window primes have reciprocal mass \(O((1+L)/\exp(L^\alpha))\), negligible even after division by \(V_k\). The numerator of (1) is thus bounded, apart from negligible errors from [R41b (3)](../../round41/repository/ordinary-deletion.md), by the right side of [R41b (5)](../../round41/repository/ordinary-deletion.md) with the displayed exact condition. This condition concerns e and a fixed vector only; it does not depend on the labels averaged in Hughes.

In detail, write \(\Sigma\) for summation over the permitted terminal e and \(\mathbf m\) with weights \(w(\mathbf m)/e\), \(w(\mathbf m)=\prod_i b_i^{m_i}/m_i!\). Uniqueness of the window decomposition and the coefficient bound \(1/\prod_p v_p!\le1\) give
\[
 \Sigma 1\le\widetilde V_{k+1},\qquad
 \Sigma\sum_i m_i^2\le\sum_i (b_i\widetilde V_k+b_i^2\widetilde V_{k-1}).
\]
Indeed cancel one or two ordered labels in a specified band by factorials and reapply the same coefficient bound to the remaining count vector. Consequently
\[
 \Sigma\max_i m_i
 \le \left(\widetilde V_{k+1}\sum_i
                 (b_i\widetilde V_k+b_i^2\widetilde V_{k-1})\right)^{1/2}
 \ll V_k\sqrt{n(1+\ell/k)} .                                       \tag{4}
\]

For completeness the low-degree bound corresponding to [R41b (6)](../../round41/repository/ordinary-deletion.md) is \(O(V_k L^{-1/4})\). The positive model and logarithm errors cost
\(O((k+1)^K\widetilde V_{k+1}(L^{-1}+(k+1)L^{\beta-1}+(k+1)e^{-L^\alpha}))\)
before using (3). The absolute main comparison per vector and selected K positions is
\(O_\rho((XL^{-A}+X^{1/2+o(1)})/(HL))\)
by the recovered-cofactor argument, with multiplicities of permutations cancelled by the factorials. There are at most \(2^{n+k+1}\) vectors and \((k+1)^K\) choices per vector. Our choice of A and the lower bound on \(V_k\) cover these losses. Thus the components missing labels in at least K different bands contribute \(O((k+1)V_k L^{-1/4})\) to the numerator. The remainder costs at most \(O_K(\Sigma\max_i m_i)\) by orthogonality. Dividing (4) by \(nV_k\) gives \(O(\sqrt{1/n+\ell/(kn)})=O_C(k^{-1/2})\). This proves (1).

## 4. Genuine large-prime progressions, including for large multipliers

For each d, band i and h with \(F_{h,i}(d)>.9\), there is a subset of p in that band with \(\sum 1/p\gg_{\rho}1\) on which the following holds. Put \(Z=X/(dp)\). For every fixed \(s\ge3\) there are
\[
                   \gg_{s,h,\rho} G_h(d)^s\, Z^2/L^{2s}              \tag{5}
\]
increasing s-term progressions of primes \(Z<q_j\le2Z\) for which all \(dpq_j+h\) are prime. Each output list is itself a prime progression. The p chosen can depend on h.

Indeed by the upper sieve, the normalized prime-quotient count \(\Pi_h(dp)\le4/W_{dp}+o(1)\ll_\rho1\), and its \(1/(b_i p)\) mean differs from \(F_{h,i}(d)\) by \(o(1)\). Thus a fixed positive mass has \(\Pi_h(dp)>.5\). At such p there are \(\gg_\rho G_h(d)Z/\log^2 Z\) suitable q, since \(\log Z\asymp_\rho L\). Apply [R40 common-progression §1](../../round40/repository/common-progression.md) with x and \(dp x+h\). Its proof for \(h=\pm2\) applies here for fixed nonzero even h: at the finitely many extra odd primes dividing h the two roots coincide, at primes dividing \(dp\) there is one root since \((dp,h)=1\), and the remaining odd primes have two roots. Thus the exceptional local product changes only by a bounded factor depending on h, or one may include the divisors of h in the product G throughout. The slope \(dp\le Z^{O_\rho(1)}\) is permitted. This proves (5).

The progression conclusion explicitly leaves the small p fixed and varies q. It neither gives \(dp=1\) nor requires one q progression working for both signs.
