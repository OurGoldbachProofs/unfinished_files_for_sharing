# A positive pair test without an auxiliary lower exponent or a smooth cutoff in the test

12 December 2026. Batch 44. This uses [the earlier variance identity](ford-variance.md) and the Fourier idea in [its review §6.2](audit-ford-variance.md). The former kept one Selberg radius determined by a small lower exponent and the corresponding main term diverged as that exponent decreased. Here the radius changes with the actual prime scale. The pair statistic and its finite main term take only the upper floor as parameter. The required upper bound on that statistic is **open**.

## 1. One experiment

Fix $\nu=.1663$ using [the ordinary compact criterion](ford-compact.md), or $\nu=.14970$ or $.14956$ using [the full layer](full-layer.md) with its stated inputs. The first option does not require the mixed-cusp result or the K5 preprint. For even $N=2x$ let $L=\log x$, $\Pi=x/(2L)$, $S$ the singular series and $a_n=1_{\mathbb P}(N-n)\log(N-n)/S$. Take all positive integers $r$ with $X_r=x/r$, $0<u=\log_x X_r\le \nu$, and let
\[
 \mathcal P_r=\{p\ {\rm prime}: X_r/2<p\le X_r\},\quad
 m_r=|\mathcal P_r|,\quad F_r=\sum_{p\in\mathcal P_r}a_{pr}.
\]
Omit rows with $m_r=0$. Put $b_j=\nu/2^{j+1}$ for $j=0,1,\ldots$ and use the unique band $b_j<u\le2b_j$. With $R_j=x^{b_j/2}$ use the nonnegative square
\[
 W_j(r)=\left(\frac{\sum_{d\le R_j}\mu(d)c_d(r)/\varphi(d)}
                        {\sum_{d\le R_j}\mu^2(d)/\varphi(d)}\right)^2,
 \qquad c_d(r)=\sum_{e\mid(d,r)} e\mu(d/e).
\]
The two sums over all indicated rows are
\[
 V_N=\sum_r b_j^{3/2} W_j(r)m_r,\qquad
 Q_N=\sum_r\frac{b_j^{3/2}W_j(r)}{m_r}
       \sum_{p\ne q\in\mathcal P_r}a_{pr}a_{qr},
\]
where the inner sum is over ordered distinct primes. The following constant is independent of any smooth cutoff or lower exponent:
\[
                 V(\nu)=2\log 2\,\frac{\sqrt\nu}{\sqrt2-1}.
\]
Then $V_N/\Pi\to V(\nu)$. Along any sequence of missed even integers,
\[
           \liminf Q_N/\Pi\ \ge\ V(\nu)+\delta_\nu,
                   \qquad \delta_\nu>0.                              \tag{1}
\]
Consequently the sole estimate $\limsup_{N\ {\rm even}}Q_N/\Pi\le V(\nu)$ at one such $\nu$ is sufficient for all sufficiently large even integers. The statistic does not require selecting a factorization of $r$, a corrected PNT model, a least-prime threshold, or the smooth weights used to prove (1). The positive increment is an existence constant, not an effective numerical gap.

## 2. Finite bands and the tail

On any fixed finite set of bands use [the free-variable proof §§2–3](ford-variance.md) separately on each row range. For band $j$ its unweighted mass is $(2\log 2/b_j+o(1))\Pi$. The two uses of the maximal divisor theorem need moduli only up to $x^{3b_j}\le x^{.24945}$. The square has a power-size radius on this finite set, and the squarefree support of the compact test will have $W_j(r)=1$. The diagonal in the pair count is negligible on these fixed bands. Write $Q_{<J},V_{<J}$ for $j<J$. Then
\[
 \sum_{j<J}\sum_{r\ {\rm in}\ j}
       b_j^{3/2} W_j(r)(F_r-m_r)^2/m_r\le Q_{<J}-V_{<J}+o_J(\Pi).
                                                                       \tag{2}
\]
In particular this step takes no growing number of simultaneous distribution estimates.

For convergence of $V_N$ itself note that a nonempty band has $2b_jL\ge\log2$. On it $m_r\ll x/(r b_jL)$ by the elementary upper bound for primes. Write $G(R)=\sum_{d\le R}\mu^2(d)/\varphi(d)\gg1+\log R$. By the interval mean of $W_j$ with error $O(R_j^2)$ and partial summation,
\[
 \sum_{x^{1-2b_j}\le r<x^{1-b_j}} W_j(r)/r
       \ll (1+b_jL)/G(R_j)+R_j^2 x^{2b_j-1}\ll 1.
\]
Thus the weighted tail of $V_N/\Pi$ is $O(\sum_{j\ge J}\sqrt{b_j})$ uniformly. Summing the fixed-band limits proves the formula for $V(\nu)$. We will only use $Q_N\ge Q_{<J}$, with no uniform diagonal deletion on the tail.

## 3. The signed signal on complete rows

For the first choice of floor take the ordinary coefficient of [the compact test](ford-compact.md), and for the other two take (4) of [the marked test](full-layer.md). Fix admissible $\varepsilon$ and the corresponding smooth cutoffs. Put $\zeta=\nu-2\varepsilon>1/7$. Each test is a sum of at most two expressions
\[
 \sum_{d\mid n}\mu(d_-)\,g_i(d_+)\,\Phi_i(t(d_-)+s_i(d_+)),\qquad
 |g_i|\le2,\quad s_i(d_+)\in\{0,t(d_+)\},
\]
where $t(d)=\log_x d$ and $d_+$ retains the primes at least $x^\zeta$. The coefficients $g_i$ can include restrictions on the large part. All that is needed about the smooth functions is that they are fixed and smooth with compact support. The signed test, summed against $w=a-b$ on squarefree $n\in(x/2,x]$ with $x^\eta\le P^-(n)<x^\zeta$, is at least $c\Pi$ on every sufficiently large miss, for all sufficiently small fixed $\eta$, where the respective choices of $c$ are $.00102,.00145,.000081$. The letter $b$ in $w$ means the prime-model sequence of the cited proofs, distinct from the exponents $b_j$.

Choose $\eta=b_{J-1}$ with $J$ sufficiently large and fixed. Retain exactly the squarefree $r$ with $\eta<u<\zeta$ and $P^-(r)>X_r$. For these rows pair the divisors of $r$ with their multiples by the least prime $p$. Define $A(r)$ by summing the resulting differences with $t(p)$ replaced by $u$. In each summand this replaces $\Phi_i(v)$ by $\Phi_i(v)-\Phi_i(v+u)$ for $v=t(d_-)+s_i(d_+)$. Outside these rows set $A=0$.

This gives
\[
                  \sum_r A(r)(F_r-m_r)\ge(c-o_J(1))\Pi.             \tag{3}
\]
In detail, $|u-t(p)|\le\log2/L$, with bounded coefficient count for fixed $J$. The mass of $a+b$ on this retained rough support is $O_J(\Pi)$ by the two-root sieve in [the compact proof](ford-compact.md). Deleting prime ranges straddling $x^\eta,x^\zeta$ costs $o_J(\Pi)$ by summing $1/p$ on fixed-ratio boundary intervals. If the cofactor has another prime between $p$ and $X_r$, that prime is at most $2p$. The same two-root estimate on multiples of their product costs $O_J(\Pi/(pp'))$ since $pp'\le 2x^{2\zeta}$. Here $2\zeta$ can exceed $.30$ but is below $.34$. The proof with all small-prime omissions set to zero works up to $.51$ by [the extended estimate §2](compact-parity.md). Equivalently one may take a smaller fixed sieve level. Summation over $p'\in[p,2p]$ costs $O_J(1/L)$ and the remaining harmonic sum is bounded. Finally the model row equals $(1+o_J(1))m_r$ uniformly on the retained support by [the free-variable proof (3)](ford-variance.md). Its replacement costs $o_J(\Pi)$ because $A$ is bounded for fixed $J$ and the row mass is $O_J(\Pi)$.

## 4. A uniform dual norm after reweighting

The essential estimate is
\[
 \limsup_{x\to\infty}\Pi^{-1}
      \sum_r m_r |A(r)|^2/b_j^{3/2}\le B^2                         \tag{4}
\]
with $B$ independent of $J$. The bound in [the earlier review §6.2](audit-ford-variance.md) without $b_j^{-3/2}$ does not give (4) directly. Use $\widehat\Phi(\xi)=\int\Phi(v)e^{-i\xi v}dv$. For a single Fourier frequency let
\[
 D_\xi(t)=
 \begin{cases}|1-e^{i\xi t}|^2&t<\zeta,\\4&t\ge\zeta,\end{cases}
 \qquad U_\xi=\int_0^1 D_\xi(t)\,dt/t.
\]
The squared frequency multiplier is at most
$4\xi^2 u^2\prod_{\ell\mid r}D_\xi(t(\ell))$
by factoring out the distinct small primes, and bounding the large divisor sum by $2\cdot2^{\omega(r_+)}$. Also $m_r/\Pi=(1+o_J(1))/(ru)$ uniformly. Since $b_j\ge u/2$, the remaining harmonic sum to control is at most $4\cdot2^{3/2}\xi^2$ times
\[
 \sum_r r^{-1} u^{-1/2}\prod_{\ell\mid r}D_\xi(t(\ell)).
\]
For fixed $J$ group by $k=\omega(r)\ge1$ and use Mertens on the fixed exponent interval $[\eta,1]$. The harmonic sum has limiting upper bound
\[
 \sum_{k\ge1}\frac1{k!}
   \int_{\eta\le u=1-\sum_i t_i\le\zeta}
         u^{-1/2}\prod_{i=1}^k D_\xi(t_i)\frac{dt_i}{t_i},
             \qquad t_i\in[\eta,1].
\]
Here we dropped $t_i>u$ only after the frequency bound. The factorial accounts for ordering distinct factors. At fixed $J$ this has only finitely many nonempty terms and the boundaries have zero measure. Some largest coordinate is at least $(1-\nu)/k$. Charge any such index, overcounting by at most $k$. Replace its differential by $du$ in absolute value and its density by $4k/(1-\nu)$. Integrate $u^{-1/2}$ to obtain $2\sqrt\nu$. Dropping the remaining constraints gives the uniform upper bound
\[
             \frac{8\sqrt\nu}{1-\nu}
                   \sum_{k\ge1}\frac{k^2 U_\xi^{k-1}}{k!}
       =\frac{8\sqrt\nu}{1-\nu}(1+U_\xi)e^{U_\xi}.
\]
The sum for $k=1$ is included. Since $U_\xi\le 1/2+4\log^+|\xi|+4\log(1/\zeta)$, one can take
\[
 B=1+\frac1{2\pi}\sum_i\int_\mathbb R |\widehat\Phi_i(\xi)|\,|\xi|
   \sqrt{\frac{32\cdot2^{3/2}\sqrt\nu}{1-\nu}
                       (1+U_\xi)e^{U_\xi}}\,d\xi .
\]
This follows by the norm triangle inequality before the integral. Passage to an upper limit under that integral is legitimate at each fixed $J$ by $D_\xi\le4$, $u\ge\eta$, a bounded number of prime factors and the harmonic measure on $[\eta,1]$. The final bound is finite and independent of $J$.

## 5. Contradiction threshold

Whenever $A(r)\ne0$, $r$ has no prime below $R_j$ and $W_j(r)=1$. Apply weighted Cauchy to (3) and use (2) and (4). On any sequence of misses, for every sufficiently large fixed $J$ the lower limit of $(Q_{<J}-V_{<J})/\Pi$ is at least $c^2/B^2$. Let $J$ increase **after** taking the lower limit. The nonnegative omitted pair counts and convergence of the main terms prove (1) with $\delta_\nu=c^2/B^2$.

The remaining upper bound is for simultaneous primality of $N-pr$ and $N-qr$ for a common free integer $r$. Ordinary divisor data on $N-v$ alone do not supply this bound.
