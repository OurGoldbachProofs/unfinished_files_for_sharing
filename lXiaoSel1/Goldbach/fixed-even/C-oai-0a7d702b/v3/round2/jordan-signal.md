# A single positive damping with a signed bias of fixed size

Batch 46. This deduction uses the same two choices of input as [the finite witness](frequency-witness.md). It gives a real experiment **for every sufficiently large fixed damping parameter** rather than some nonzero linear combination of experiments. It does not prove the needed upper bound for actual primes.

## 1. Fixed set of primes, one real test

Use the notation of [the finite witness §1](frequency-witness.md). Take either $\nu=.1663,\ \sigma=.00102$ via [the compact proof](ford-compact.md), or $\nu=.14970,\ \sigma=.00145$ via [the full layer](full-layer.md) with its additional analytic inputs. In each case fix a valid sufficiently small $\varepsilon>0$. Put
\[
 R(n)=\sum_{h\mid n_+}g(h)-C_n,\qquad
 J_s(n)=\prod_{\ell\mid n}(1-e^{-s t(\ell)}),\qquad t(d)=\log_x d,\qquad s\ge1 .
\]
Here and below $\ell$ runs over distinct primes. In particular $J_s$ is nonnegative, uses all prime factors, and equals $\sum_{d\mid n}\mu(d)d^{-s/L}$ for $L=\log x$. Since $\zeta>1/7$, $|R|\le 2\cdot2^6+\tfrac32\binom63=158$. The rough contribution of the marker in the input is exactly $R$.

On any unbounded sequence of misses the following holds for every sufficiently large fixed $s$:
\[
 \liminf \ \Pi^{-1}\!\!\sum_{n\in I,\ P^-(n)<z}
                w_n R(n)J_s(n)\ \ge\ \sigma-10^{-6}.               \tag{1}
\]
The order is to fix the cutoffs and $s$, then take $x\to\infty$. No varying-$s$ uniform prime theorem is used.

## 2. Damping inside an available divisor level

The signed sum over **all** $n\in I$ of the original marker equals $o(\Pi)$ by its original distribution estimate. Its restricted signal has lower limit at least $\sigma$ in units of $\Pi$ on misses by [the finite witness §2](frequency-witness.md). Equivalently,
\[
 \limsup\ \Pi^{-1}\sum_{P^-(n)\ge z} w_nR(n)\le-\sigma .            \tag{2}
\]
All sums over $n$ here are restricted to $I$. Their rough support has total $(a+b)$ mass $O_\varepsilon(\Pi)$ by the two-root sieve of the compact proof.

Take $0<\rho<\min(\varepsilon/3,.01)$, and $\chi$ smooth and compactly supported, equal to one on $[0,\rho]$, zero on $[2\rho,\infty)$, with $0\le\chi\le1$. For $U_n(s)$ of the finite witness, replace it by
\[
 U_n^{\rm cut}(s)=\sum_{d\mid n_-}\mu(d)e^{-s t(d)}\chi(t(d)).
\]
Then $\sum w_n R(n)U_n^{\rm cut}(s)=o_s(\Pi)$. For the $g$ part the moduli are $hd\le x^{1/2-2\varepsilon+2\rho}$, the decomposition is unique by the disjoint prime ranges, and coefficients are bounded. For the marked part use [full-layer (3)](full-layer.md) since $2\rho<.027$ and $d$ is automatically on primes below $z$. There is no restriction on the other prime factors of $n$ in either calculation.

For the error use a smooth function $F_s$ equal to $(1-\chi(v))e^{-sv}$ on $[0,1]$, zero for $v\le0$ and smoothly cut off past 1 and by 2. Every derivative of order $k$ has supremum $O_{k,\chi}((1+s)^k e^{-\rho s})$. On Fourier inversion, the sum over $d\mid n_-$ contributes the product $U_n(-i\xi)$. The proof of [frequency bound (3)](frequency-witness.md) gives a mass bound $O(\Pi(1+|\xi|)^{16})$ with this product in absolute value, also on adjoining the rough set where the product is one. Integrating by parts 20 times at $|\xi|\ge1$ shows
\[
 \limsup\ \Pi^{-1}\sum (a_n+b_n)|U_n(s)-U_n^{\rm cut}(s)|
       \ll_\chi (1+s)^{20} e^{-\rho s}.                              \tag{3}
\]
Replacing $U_n(s)$ by $J_s(n)$ in the original uncut sum costs $\ll e^{-\zeta s}(1+s)^{16}\Pi$, since the at most six large-prime factors modify the product by at most $6e^{-\zeta s}$ times $U_n(s)$. On rough integers the cost is even $O_\varepsilon(e^{-\zeta s}\Pi)$. Subtract (2) from the all-integer bound. This proves (1).

## 3. No least-factor selection in the row coefficient

Use the prime rows $X_r=x/r,\ u=\log_x X_r,\ \mathcal P_r,\ m_r,\ F_r$ of [scale-pairs](scale-pairs.md). For $0<u<\zeta$ set
\[
 \alpha_s(u)=1-e^{-su},\qquad
 A_s(r)=\alpha_s(u)J_s(r),\qquad
 D(r)=\frac{R(r)}{1+\omega(r_-)}.
\]
For the moment retain $\eta<u<\zeta$ with $\eta=s^{-24}$. The statistic uses **all integer cofactors** in this interval, omitting rows of zero size. For every sufficiently large fixed $s$, along misses,
\[
 \liminf\ \Pi^{-1}\sum_{\eta<u<\zeta}
           A_s(r)D(r)(F_r-m_r)\ \ge\ \sigma-2\cdot10^{-6}.          \tag{4}
\]

To prove this, give each distinct prime $p<z$ dividing $n$ an equal share of the summand in (1). Discard the shares with $p<x^\eta$. Their absolute sum in units of $\Pi$ is $O(\eta(1+s)^{17})$ by the small-support part of the frequency bound, since $0\le J_s\le U_n(s)$. This tends to zero as $s\to\infty$. The terms with $p\ge x^\eta$ and $p^2\mid n$ cost $o_s(\Pi)$ by the elementary multiple count and the $O(L)$ pointwise bound. The same estimate permits inserting such terms back in the row sum. For the remaining terms $n=pr$, $R(n)=R(r)$ and $\omega(n_-)=1+\omega(r_-)$. Moreover $J_s(n)=J_s(r)\alpha_s(t(p))$ exactly.

The mass of $a+b$ times $J_s(r)$ over $p,r$ at these scales is $O_s(\Pi)$. Indeed $J_s(n)\ge(1-e^{-s\eta/2})J_s(r)$ for $p\ge x^{\eta}/2$, there are $O_\eta(1)$ possible primes per $n$, and the mass bound of §2 applies. Thus replacing $t(p)$ by $u$ costs $o_s(\Pi)$. Only prime slopes within a factor two of $x^\eta$ or $z$ can cause a boundary discrepancy. For each such $p$, summing $(a_{pr}+b_{pr})J_s(r)$ costs $O_s(x/(pL))$: use the randomized sieve of [the compact proof (5)](ford-compact.md) at $e=p$ with omission probabilities $1-e^{-s t(\ell)}$ for $\ell\le x^{1/(100(1+s))}$ and drop all remaining factors of $J_s(r)$. The prime $p$ is excluded from the random constraints. This is an upper bound even for repeated divisors. The boundary reciprocal sum is $O_s(1/L)$.

For the model substitution, [the uniform estimate for a fixed row](ford-variance.md) applies on $P^-(r)\ge y$. For clarity we give the needed mass estimates here. Uniformly at $T\ge x^{.7}$, $T\le x$,
\[
 \sum_{r\le T}J_s(r)=T/\zeta_{\rm Riemann}(1+s/L)+O_{s,A}(T L^{-A}).
\]
Expand the divisor sum and replace floors up to $\sqrt T$ with error $O(\sqrt T)$. On the remaining terms sum over the complementary factor $\le\sqrt T$ first and apply the classical prime number theorem bound for summatory Möbius, with partial summation, to each interval above $\sqrt T$. The tail of the reciprocal main coefficient is bounded in the same way. Hence the left side is $(s+o_s(1))T/L$. This proves $\sum J_s(r)m_r=O_s(\Pi)$ on the fixed range, by summing over $p$. Rows with a prime $\ell<y=\exp(L^{1/10})$ dividing $r$ have total such mass $O_s(\Pi\log y/L)$. To see this write $r=\ell^j r'$ with $j\ge1$ exact. Each has the additional factor $1-e^{-s t(\ell)}\le s t(\ell)$. Apply the mean bound to $r'$ up to $x/(p\ell^j)$ when $\ell^j\le x^{.1}$ and drop coprimality as an upper bound. For $\ell^j>x^{.1}$ sum the trivial geometric tails over $\ell<y$. Finally $\sum_{\ell<y}\log\ell/(\ell-1)=O(\log y)$. Even multiplying by $O(\log y)$ for the pointwise model leaves $o_s(\Pi)$. This completes (4).

## 4. Cost of the squared signed row coefficient

In units of $\Pi$, the limiting upper mass of $\sum_{\eta<u<\zeta} A_s(r)m_rD(r)^2$ is at most $158^2s$. To see this reverse the allocation of §3 without $a$ or $b$, bounding boundary terms and repeated primes as there by the $J_s$ mean or the trivial square-divisor estimate. Replacing $u$ by $t(p)$ now costs $O_s(\Pi/L)$. Each $n$ with $k=\omega(n_-)\ge1$ occurs at most $k$ times and each copy costs at most $158^2 J_s(n)/k^2$. Finally $\sum_{n\in I}J_s(n)\sim s\Pi$. In particular (4) and Cauchy give
\[
 \liminf\frac1\Pi\sum_{\eta<u<\zeta}
                A_s(r)\frac{(F_r-m_r)^2}{m_r}
    \ \ge\ \frac{(\sigma-2\cdot10^{-6})^2}{158^2s}.                 \tag{5}
\]
The factor $1/k$ in the allocation prevents an extra logarithm in this cost. All real powers $s$ here are fixed before taking the lower limit. The next issue is controlling the unperturbed first moment with error smaller than $1/s$ and removing the diagonal only at fixed slope exponents.
