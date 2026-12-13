# Upper tails of the actual number of prime slopes in one row

12 December 2026. Paper estimate for the [positive pair test](../round2/ford-variance.md). The first bound uses the classical character large sieve and linear sieve. The second uses [Karalis–Cleveland, Proposition 5.3, p. 12](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=12), abbreviated K5, at the evidence level of [the five-factor upper bound](k5-window.md). The paper states this proposition unconditionally. The second result here is conditional on its correctness. Neither result reaches the threshold that would exclude an exceptional even integer.

## 1. Result

Use $x=N/2,L=\log x,\Pi=x/(2L)$ and the definitions of $W$, $\mathscr R,\mathscr P_r,m_r,F_r,V,Q$ in [the positive pair test §1](../round2/ford-variance.md), with $0<\eta<\zeta/2,\ \zeta\le .1663,\ \kappa=\eta/2$. In particular
\[
  \mathscr R=[x^{1-\zeta},x^{1-\eta}/2]\cap\mathbf Z,\qquad
  m_r=\#\{p\text{ prime}:x/(2r)<p\le x/r\},\qquad
  F_r=\sum_{p\in\mathscr P_r}\frac{1_{N-pr\ {\rm prime}}\log(N-pr)}{S(N)}.
\]
Set $y=\exp(L^{1/10})$. For every fixed $A>0$ we get
\[
 \sum_{r\in\mathscr R,\ P^-(r)\ge y}(F_r-Km_r)_+\ll_{A,\eta,\zeta,K} x L^{-A}
 \quad
 \begin{cases}
          K>4 &\text{by the classical argument},\\
          K=3.443 &\text{using K5}.
 \end{cases}                                                           \tag{1}
\]
Consequently
\[
     1-o(1)\ \le\ Q/V\ \le\
       \begin{cases}4+o(1)&\text{classically},\\
                     3.443+o(1)&\text{using K5}.
       \end{cases}                                                      \tag{2}
\]
The upper bounds hold at each fixed $\eta,\zeta$, without a second limit in $\eta$. In both formulas the weights count genuine primes at the original even target. The selection of high rows below is a deterministic application of uniformity to an arbitrary subset.

## 2. The one-sided estimate for a rectangle

Take $r$ in an arbitrary subset $\mathcal E$ of the $y$-rough integers of an interval $[M,2M]$, and $p$ in the primes of an interval $J\subset[P,2P]$. Here $X=PM\asymp x$, $x^\eta/2\le P\le2x^\zeta$, and all $pr$ lie between $.4x$ and $1.1x$. Write $C=|\mathcal E|\#\{p\in J\}$. For every fixed $A'>0$ the estimate
\[
   \sum_{r\in\mathcal E}\sum_{p\in J}\frac{1_{N-pr\ {\rm prime}}\log(N-pr)}{S(N)}
                    \le K' C+O_{A',K',\eta,\zeta}(xL^{-A'})             \tag{3}
\]
holds with every fixed $K'>4$ classically, or with every fixed $K'>K_0$ under K5, where $K_0<3.443$ is the unrounded coefficient in [the earlier calculation §2.3](k5-window.md). In sums over $p$ it is understood that $p$ is prime. All constants are uniform in $\mathcal E$ and $J$. If $C\le x^{.21}$ this follows trivially.

For the initial linear sieve, apply [the large-sieve proof for products §2.1](mu-window.md) to the first array $1_{p\in J}$ and second array $1_{r\in\mathcal E}$. Both lengths are between $x^{\eta/2}$ and $x^{1-\eta/2}$ for large $x$, so at level $x^{1/2-\delta}$ for any fixed $0<\delta<1/10$ the three power-saving terms there are absorbed. The small-conductor estimate uses only the prime interval in the first array. The principal correction now costs $O(xL^2/y)$, because every prime divisor of $pr$ is at least $y$ and there are at most $O(L)$ such divisors. This proves any logarithmic saving for the initial remainders. A single upper linear sieve at the square root of that level gives the limiting coefficient $2/(1/2-\delta)$ on $C$, yielding the classical part of (3) on choosing $\delta$ sufficiently small.

For the stronger bound repeat [the Buchstab subtraction §2.2](k5-window.md) for the multiset $\{N-pr\}$. Use the initial upper level $x^{.49}$, and the lower sieve at each prescribed prime interval starting at $Q$ with level $X^{1/2-\delta}Q^{-1/2}$. In K5 Proposition 5.3 take the prescribed residue $N$, its $R=Q$, the first array above and the second array $1_{r\in\mathcal E}$. The chosen $\delta$ is smaller than $\eta/4$ and half the fixed starting exponent of the subtraction. Thus $X^\delta\le P\le X^{1/3}$ and $N\le X(\log X)^{A_0}$ for $A_0$ large. No distribution of the indicator of $\mathcal E$ is needed. The local main terms and dimension bound for the sieve are the same as in the earlier calculation. With the extra prescribed prime, replacing the coprime numerator by $C$ costs $O(xL^3/y)$ per interval, still negligible.

For arbitrary logarithmic accuracy in (3), make the prescribed prime intervals have ratio $1+L^{-B}$ with a fixed integer $B>A'+10$. The possible over-subtraction when the sieve threshold in one interval is lowered to its left endpoint costs
\[
    O_{\eta,\sigma}\big(xL^{-B-1}+x^{50/128}\big)
\]
before the prime log weight, where $\sigma>0$ is the starting prime exponent. Indeed, there are $O(L^{B+1})$ intervals, the harmonic weight of each is $O_\sigma(L^{-B-1})$ by Brun–Titchmarsh, and a given integer $pr$ has $O_\eta(1)$ possible prime divisors $p$ of this size. This last fact replaces the bounded multiplicity of the five-prime rectangles. Increase the saving exponent in Proposition 5.3 to absorb all prescribed prime intervals. The main-term limits at fixed parameters are uniform on $X\asymp x$, and are independent of $\mathcal E$. Choosing the starting exponent $\sigma$ small, then choosing the level losses and sieve accuracy small at fixed $\sigma$, gives an upper coefficient strictly below $K'$ for large $x$. This proves (3).

## 3. Row selection and the second moment

Partition $\mathscr R$ into $O(L^4)$ intervals $[a,b]$ with $b/a\le1+L^{-3}$, assigning shared endpoints just once. Over each interval take $\mathcal E$ to consist of $y$-rough $r$ with $F_r>K m_r$. Enlarge the prime interval to $(x/(2b),x/a]$ for every such row. The prime number theorem gives a prime count $(1+o_\eta(1))m_r$ uniformly for all these rows, since the original and enlarged intervals have comparable length and relative change $O(L^{-3})$. Split the enlarged interval into at most two disjoint intervals of endpoint ratio at most 2. The ranges in §2 are satisfied. Take $K'<K$ from the valid range of (3). The two estimates (3) now bound $\sum_{r\in\mathcal E} F_r$ by $K\sum_{r\in\mathcal E}m_r+O(xL^{-A'})$ for large $x$. With $A'>A+5$ summation proves (1).

By [the first moment and deletion calculation](../round2/audit-pair-upper.md) and [its underlying variance paper](../round2/ford-variance.md), we have
\[
 \sum_r W(r)F_r=V+o(\Pi),\quad
 V\asymp_{\eta,\zeta}\Pi,\quad
 \sum_{P^-(r)<y}W(r)m_r\ll_\eta\Pi\log y/L+o(\Pi L^{-1/2}).
\]
The last error comes from $O(x^\zeta y x^{2\kappa})$. Uniformly $F_r/m_r\ll_\eta\log L$ by [the ordinary two-root upper sieve](../round2/pair-upper.md) including the case $(r,N)>1$ where $F_r=0$. Thus rows with $P^-(r)<y$ contribute $o(\Pi)$ to $\sum W F_r^2/m_r$. For the other rows, $W(r)\le\tau(r)^2$ from its divisor expansion. Consequently
\[
  \sum_r W(r)^2 m_r\ll x\sum_{r\le x}\tau(r)^4/r
          \ll x L^{16}.
\]
Here $\tau(r)^4\le\tau_{16}(r)$ gives this bound. On applying Cauchy with $E_r=(F_r-Km_r)_+$ to the $y$-rough rows,
\[
 \sum W(r)E_r\le
   \left(\sum W^2m_r\right)^{1/2}
   \left(\sum E_r^2/m_r\right)^{1/2}
   \ll (xL^{16}\cdot xL^{-A}\log L)^{1/2}.
\]
Take $A>24$. Then $F_r^2/m_r\le K F_r+(F_r/m_r)E_r$ and the bound above show
\[
             Q\le\sum_r W(r)F_r^2/m_r \le K V+o(\Pi).
\]
For the classical case take the infimum over fixed $K>4$. The lower bound of (2) follows from the existing variance identity. The proof gives more generally, for each fixed integer $j\ge2$,
\[
  \sum_r W(r)m_r(F_r/m_r)^j \le (K^{j-1}+o(1))V
\]
by factoring the positive difference $s^{j-1}-K^{j-1}$ when $K<s\ll_\eta\log L$. The desired variance bound is still much closer to one than either coefficient in (2).
