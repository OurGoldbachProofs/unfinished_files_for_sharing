# R7 addendum. A wider disjoint family by a hybrid mean value

For independent checking. This improves **which frequencies are already paid**, without changing the signed constants of [signed-arcs.md](signed-arcs.md). It gives no extra numerical debit in the same calculation.

## Statement

Keep the small arcs $r\le R_0=L^{8000}$ of radius $L^{1000}/X$. For
$$
 R_0< r\le Q_1=X^{1/6} L^{-200}
$$
take each reduced numerator with radius
$$
 \frac{1}{X}\,\frac{X^{1/4}}{r^{3/2}L^{100}}.\tag{1}
$$
These arcs are disjoint: centers differ by at least $Q_1^{-2}$, and the largest radius is at most $X^{-3/4}$ eventually. They include the earlier arcs up to $X^{1/8}$ since $r^{13/8}L^{100}\le X^{1/4}$ there for large X. The normalized contribution of the whole added family is $o(1)$; equivalently (1) of the companion holds for this wider union. This statement does not claim that the complementary frequencies have small measure.

## 1. Hybrid mean value and the additive kernel

Take a dyad $R<r\le\min(2R,Q_1)$, $R_0\le R<Q_1$, and let $\xi$ be distance with sign from the center. Put $T=\max(1,X|\xi|)$, so $T\le X^{1/4}/(R^{3/2}L^{100})$ on (1). In particular $R^2 T\le X^{1/3}$.

For any array on a dyad $m\asymp M$, and $Y\ge1$, the elementary hybrid large sieve here is
$$
 \sum_{f\le2R}\sum_{\chi\bmod f}^*
 \int_{-Y}^Y \left|\sum_m a_m\chi(m)m^{it}\right|^2dt
 \ll (M+R^2Y L)\sum_m|a_m|^2.\tag{2}
$$
Indeed convolve the discrete mass at $\log m$ with the indicator of $[0,1/Y]$. Its Fourier multiplier has absolute value $\gg1/Y$ for $|t|\le Y$. By Plancherel it suffices to bound $Y^2$ times the integrated squared short sums. For each position the m interval has length $O(1+M/Y)$. Apply [Vaughan p. 14](https://personal.science.psu.edu/rcv4/Bombieri.pdf#page=14), then observe that each $|a_m|^2$ is integrated over length $1/Y$. This proves (2), including $Y>M$.

For two such arrays on $M,N$ with $MN\asymp X$ and both $M,N\gg X^{1/4}$, suppose the squared norms are $O(M L^2)$ and $O(N L^2)$. Insert a common product interval contained in $[X,3X]$ and the phase $e(\xi mn)$. If its endpoints are chosen half-integral the cutoff is exact on integer products. Work in $u=\log(mn/X)$; convolve that log-interval indicator with a smooth bump of mass 1 and radius $1/(20X)$, retaining the exact cutoff. Call the result w. For
$$
 K_\xi(t)=\int w(u)e(\xi X e^u)e^{-itu}\,du,
$$
the second derivative bound on its fixed compact support (or a trivial bound for $T=1$) gives $|K_\xi(t)|\ll T^{-1/2}$. Explicitly, when $T>1$ the region where the phase derivative has size below $\sqrt T$ has length $O(T^{-1/2})$; integrate by parts on either side and use $\|w'\|_1=O(1)$. For $|t|>100T$, use the first derivative to get $O(1/|t|)$. For $|t|>X^3$ two integrations against $e^{-itu}$ give $O((X+T^2)/t^2)$ by $\|w''\|_1=O(X)$.

Insert Fourier inversion, separate $(mn)^{it}$, and sum absolute values over all primitive characters of conductors at most $2R$. By (2) and Cauchy, the two polynomials over $|t|\le Y$ cost at most
$$
 \ll XL^3 \sqrt{(1+R^2Y/M)(1+R^2Y/N)}.
$$
For $Y=100T$ at least one denominator is $\gg\sqrt X$, so after the kernel bound we get
$$
 \ll XL^3 T^{-1/2}(1+R^2T/X^{1/4})^{1/2}.
$$
For $100T<|t|\le X^3$ sum dyads with the $O(1/|t|)$ bound. The function $Y^{-1}\sqrt{(1+cY)(1+dY)}$ is decreasing for $c,d\ge0$, so each dyad is no worse and there are $O(L)$ of them. Beyond $X^3$ trivial summation costs $O(R^2 XL^2 X^{-2})$. This proves the same estimate at $L^4$ loss, uniformly in the common interval.

## 2. Prime products and actual primes

Use exactly $A_f(\xi), B_f(\xi)$ of [the previous proof, §4](signed-arcs.md). We claim
$$
 \sum_{f\le2R}(A_f+B_f)
 \ll XL^{12} T^{-1/2}(1+R^2 T/X^{1/4})^{1/2}.\tag{3}
$$
For products of two or three primes, group one prime against all remaining prime factors. Each dyad pair has both scales $\gg X^{1/4}$ and coefficients bounded by 2; apply §1 to at most $O(L^3)$ boxes. Fourth factors and repetitions were removed globally by Parseval in the companion.

For the prime coordinate put $U=X^{1/4}$ and use the convolution identity
$$
 \Lambda=\mu_{\le U}*\log-\mu_{\le U}*\Lambda_{\le U}*1+
            \Lambda_{\le U}+\mu_{>U}*(\Lambda_{>U}*1).
$$
This follows by $\log=\Lambda*1$ and $\mu*1=1_{\{1\}}$. The third term vanishes here. The last term is a bilinear sum with both scales $\gg U$ and coefficients $\ll L$, so §1 applies. In the first two terms fix the short combined factor $k\le U^2$; the remaining sum on the long factor has at most one logarithmic weight. The short coefficient is bounded by $O(L)$ since $\sum_{d\mid k}\Lambda(d)=\log k$.

* For nonprincipal primitive characters, periodicity and partial summation bound each long sum by $O(RTL)$. Summing over $O(R^2)$ characters and $k\le X^{1/2}$ costs $O(X^{1/2}R^3 T L^2)$, at most $O(XL^2/\sqrt T)$ because $R^2 T\le X^{1/3}$.
* For conductor 1 and $T>1$, the geometric sum on the long variable costs $O(X/(kT))$ before the possible log weight since $|\xi k|\le X^{-1/4}$. At $T=1$ the length bound suffices. Summing costs $O(XL^3/T)$.

These bounds hold on any common partial interval. Partial summation against $1/\log n$ removes the prime weight; do it after summing absolute values at each common endpoint. All nontrivial prime powers cost $O(R^2 X^{1/2}L^2)$ even trivially, which meets (3) by $R^2 T\le X^{1/3}$. This proves (3).

## 3. Fixed nonzero shift pays the remaining denominator sum

The conductor reduction (4) of [signed-arcs.md](signed-arcs.md) continues to hold since $2R<X^{1/4}$, and its numerator sum retains $e(2c/r)$. For each dyadic T slice the $\xi$ length is $O(T/X)$ and the active r may form any subcollection of the dyad. Thus the unnormalized contribution per pair of dyads is
$$
 \ll X L^{26} R^{-1/2}(1+R^2 T/X^{1/4})
 \ll X L^{26}(R^{-1/2}+L^{-100}).
$$
The $O(L^2)$ pairs sum to $o(H)$ since $R\ge L^{8000}$. No saving on the complement is asserted. The basic estimate and this extension cannot be added as distinct numerical improvements: they give the **same** signed main term.
