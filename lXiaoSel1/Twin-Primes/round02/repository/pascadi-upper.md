# R2 paper note: upper sieve on an actual prime-product shell via Pascadi 4.4 and 5.2

For independent checking, not a novelty or formal-verification claim. This is an **upper** bound on composite hits, not the missing two-shell estimate or a lower bound for twin primes. Fixed shift $+2$; the residue in the convolution is $-2$.

## 1. Consumer and budget

Use the [sieve seat's convention](../sieve/r2-bfi.md): $I=(X,2X]$, $a=.156=39/250$, $E_k=\{n\in I:P^-(n)>X^a,\ \Omega(n)=k\}$, $S=2\prod_{p>2}(1-1/(p-1)^2)$, $t=S/\log X$, $M_0=X/\log X$, $H=tM_0$, and $N(E)=\#\{n\in E:n+2\text{ prime}\}$. Changing [R1](../../round01/repository/two-shell.md)'s endpoints changes at most three integers; the same $c_k$ apply. Put $u=\log_X P^-(n)$.

Claim for review: the power-saving placement margins of [Pascadi v2, Prop. 4.4 and Prop. 5.2](https://arxiv.org/html/2505.00653v2#S5.SS1) suffice for the conventional upper linear sieve on these shells. The limiting upper coefficient in $t$-units is $10/3$ on the following rows, with no special-factor assumption.

| Region | Capacity divided by $M_0$ in the limit | Applicability |
| --- | ---: | --- |
| $E_2$, $.156<u\le 1/3$ | $\log((1-a)/a)-\log 2=0.995149306\ldots$ | Yes |
| $E_2$, $1/3<u\le 1/2+o(1)$ | $\log 2=0.69314718\ldots$ | Not by this argument. Do not assign it the same coefficient. |
| $E_3$, all | $\le .797116825$ | Yes, $P^-(n)\le(2X)^{1/3}$ |
| $E_4,E_5,E_6$, all | $\le .114002414$ together | Yes, $P^-(n)\le(2X)^{1/4}$ |

In particular
$$\limsup\frac{N(E_4\cup E_5\cup E_6)}{H}\le (10/3)\cdot.114002414<.380009.$$
Using [R1 outward enclosures](../../round01/repository/constants.json) and the [BFI lower estimate](../sieve/r2-bfi.md) yields eventually
$$N(E_1)>3.047991 H-N(E_2\cup E_3).$$
Hence a **still unproved** bound $N(E_2\cup E_3)\le1.22\,t\,|E_2\cup E_3|$ on an unbounded sequence suffices: $3.428-.380009-1.22(2.486)=.015071$. This raises the earlier permissible coefficient from 1.19 to 1.22, not the achieved bound. Merely inserting $10/3$ on all the compatible $E_2,E_3$ rows already spends about $5.97H$ in an upper budget before touching the high $E_2$ row; it **cannot** be used as the desired $1.22$ estimate. The $E_2$ upper- and lower-coordinate regions are disjoint, and the higher-coordinate estimates of other seats are not summed into this claim.

## 2. Difference from a prime-only level of distribution

Do not apply an AP theorem for plain primes to products as a black box. Use [Pascadi, Definition 4.3 and Proposition 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4) directly. Write one labeled prime product as $nm$; here $n\asymp N$ is a **prime factor**, not the tested shifted integer. The outer-box partition and negligible repeated-factor cost are as in R1 §2. For a labeled box meeting the consumer, designate one coordinate with lower endpoint at most $(2X)^{1/3}$ (for the low $E_2$ row use $X^{1/3}$). Partition ties deterministically by coordinate index, not by the shifted outcome. The remaining prime coordinates give a multiplicity $\le(k-1)!$ on $m\asymp M$, $MN\asymp X$. For the low $E_2$ row retain boxes that meet the extra small-factor condition; possible leakage has width $o(1)$ in exponent and contributes $o(M_0)$ capacity. Each labeled tuple occurs once, and division by $k!$ is legitimate up to $O_k(X^{1-a})$ repetitions.

Both variables can be put in dyadic intervals; normalize bounded multiplicity to 1. The $n$ coefficient is a prime indicator on an interval, supported on $P^-(n)\ge X^a\ge X^{1/(\log\log X)^3}$ eventually. It obeys Definition 4.3 uniformly: removal of primes dividing the auxiliary $d$ costs $O(\tau(d))$, for polylog moduli use Siegel–Walfisz at both endpoints, and for larger moduli use $N/q+1+O(N/\varphi(q))$, taking the polylog cutoff sufficiently high for the desired log saving. This is a bound in $N$, not in the short cell length. Thus (4.15) estimates the error in the sum of these two factors in the fixed class $-2\bmod q_1q_2q_3$, against the coprime mass divided by $\varphi(q_1q_2q_3)$, for three separately 1-bounded modulus coefficients on odd dyadic blocks satisfying
$$Q_1\le NX^{-\epsilon},\qquad N^2 Q_2Q_3^2\le X^{1-15\epsilon},\qquad N^2 Q_2^5Q_3^2\le X^{2-40\epsilon}. \tag{P}$$

## 3. Construct a usable pointwise upper weight

We avoid assuming that mere membership of each modulus in a support automatically factors its coefficient. We also avoid applying a theorem for arbitrary coefficients to a weight depending on the quotient.

Fix $0<\delta<10^{-5}$ and set $\theta=3/5-50\delta$, $D=X^\theta$, $z=D^{1/2}$. Put $D_0=X^{\delta/10}$ and $w=X^\eta$ where $0<\eta<\delta/30$ is fixed, ultimately tending to zero after $X\to\infty$. Here $D_0$ denotes only a sieve level, not a control annulus. The prime 2 is omitted throughout (our integers are odd). For $p$ odd set $g(p)=1/(p-1)$, $V(v)=\prod_{2<p<v}(1-g(p))$. The dimension-one conditions hold by Mertens as in R1; the average weighted-prime discrepancy is bounded because $\sum_p\log p/(p(p-1))$ converges.

* On odd $p<w$ take the standard pointwise upper sieve divisor coefficients $\lambda_0(d_0)$ with $|\lambda_0|\le1$, squarefree $d_0\le D_0$, all primes $<w$. [J. Wu, Lemma 3.1](https://doi.org/10.1017/S144678871800023X) gives mean at most $V(w)(F((\delta/10)/\eta)+o(1))$, with $F(s)\to1$ for $s\to\infty$. The strict cutoff can be achieved by taking the greatest integer below $w$; the ratio of logs changes by $o(1)$.
* On $w\le p<z$ take the **ordinary Rosser upper weight** $\lambda_+(d)=\mu(d)$ restricted to products $p_1>\cdots>p_r$ in this interval satisfying $p_1\cdots p_{j-1}p_j^3<D$ for odd $j\le r$. Allow $d=1$. Its divisor sum is a pointwise upper bound, hence nonnegative. See [Motohashi, Lemma 8, (2.1.12)–(2.1.14), printed p. 44](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=56), with $\nu=1,\beta=2$. Strict inequalities are a subset of [Pascadi's upper support (5.1)](https://arxiv.org/html/2505.00653v2#S5).

Here is the mean bound on the second weight, including the small-prime issue. Let $w_*=\exp(\log D/(\log\log D)^2)$ and let $U_*$ be the same Rosser divisor sum on $[w_*,z)$. In a **finite independent Bernoulli model only for evaluating the divisor main term**, select each odd prime with probability $g(p)$. By [Motohashi (3.1.10), (3.3.5) and the estimate for $K_1$ immediately before Thm 9, printed pp. 60, 75, 78](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=90),
$$ \mathbb E U_*=\frac{V(z)}{V(w_*)}\big(F(2)+o(1)\big).$$
In particular this is **not** an appeal to that proof with $w_*=2$. For large $X$, $w_*<w$. Conditional on no prime in $[w_*,w)$ being selected, the divisor sum is exactly the one on $[w,z)$, and the higher-prime law is unchanged. Nonnegativity elsewhere shows
$$ \sum_d\lambda_+(d)g(d)\le \frac{V(z)}{V(w)}(F(2)+o(1)).$$
The two nonnegative upper sums multiply to a pointwise majorant of surviving all odd primes $<z$. Their coefficients multiply without ambiguity because their prime supports are disjoint. The main term for a box of mass $Z$ is at most
$$Z V(z)(F(2)+o(1))(F((\delta/10)/\eta)+o(1)). \tag{M}$$
No independence of actual integers or shifted primality was used.

## 4. Check the signed remainder, not just the denominator

For each fixed prime-product box the chosen $N$ obeys $X^{2\delta}\le N\le X^{1/3+\delta}$ eventually. The number of large sieve primes is $r\le\theta/\eta$ since $d<D$ (if $r$ is even use the preceding odd constraint). Group them in ordered dyadic cells at cost $(1+\log X)^{O_{\eta}(1)}$. For any cell containing at least one ordered tuple in the support, choose a witness deterministically. [Pascadi Prop. 5.2](https://arxiv.org/html/2505.00653v2#S5.SS1) gives a partition of that witness's prime indices into three sets with products $d_i$ satisfying
$$ d_1\le NX^{-\delta},\qquad N^2 d_2d_3^2\le X^{1-\delta},\qquad N^2d_2^5d_3^2\le X^{2-\delta}.$$
Freeze this assignment for the entire cell, even during separation of the order and cutoff conditions. All products in their respective groups change by factors at most $2^r$. Append the **small-prime** modulus $d_0\le X^{\delta/10}$ to the first group, then dyadically partition the three group products. For any occupied dyad the losses are at most $2^{7r+O(1)}$ in the last two inequalities, $2^{r+O(1)}X^{\delta/10}$ in the first. Hence (P) holds with $\epsilon=\delta/100$ for all sufficiently large $X$. A group equal to 1 can be represented by a fixed bounded dyad containing 1.

We must still separate inequalities crossing these three groups. An elementary exact finite Fourier cutoff does this at logarithmic cost:

1. Keep the strict order within each group as an internal restriction. For cross-group comparisons $p_i>p_{i+1}$ one may use $p_i>p_{i+1}+1/2$. For each odd-prefix condition replace $D$ by $\lceil D\rceil-1/2$; both tests are identical for integer left sides. Comparisons then have a gap in the difference of logs $\gg_\eta X^{-5}$, since each product in a dyadic cell is $\le2^rD$ and the extra squared prime costs at most $X^2$. The half-integer shift excludes equality.
2. Replace each individual logarithm with an integer multiple of $X^{-10}$ by nearest rounding. The error in a comparison is $O_\eta(X^{-10})$ and cannot change its truth for large $X$. On the resulting integer scale a comparison is an interval indicator of a sum of group-local integers in a cyclic group of size $O_\eta(X^{10}\log X)$ chosen large enough to avoid wrap. The normalized discrete Fourier coefficients have $\ell^1$ norm $O_\eta(\log X)$ by the geometric-series bound $\min(1,C/\min(j,J-j))$ for modulus $J$. Each Fourier phase separates over the three groups. There are $O_\eta(1)$ comparisons. The resulting total coefficient norm is $(1+\log X)^{O_\eta(1)}$.
3. For each Fourier term the three modulus coefficients are separately 1-bounded: a group product uniquely determines its strictly ordered prime list, and in the first group the subproduct below $w$ uniquely determines $d_0$. The sign $(-1)^r$ is fixed, and $|\lambda_0|\le1$. A possible common prime **between** groups in the separated expressions causes no problem: Proposition 4.4 is stated for products of three odd moduli without an assumption of pairwise coprimality. Recombination restores the strictly ordered full list.

Proposition 4.4 with arbitrarily large log saving now handles the exact signed convolution discrepancy: for each fixed $\delta,\eta$ the total number of prime-product boxes, modulus cells and group dyads and the Fourier norms are all at most a fixed power of $\log X$. This is not an absolute-error estimate at level $X^{.6}$. The replacement of the coprime mass by $Z$ is made **after** exact recombination. The product coefficient has modulus at most one by disjoint prime supports. With $d_0d\le D_0D$ the total principal correction is $O_k(X^{1-a}\log X)$ per box by the same reciprocal-totient computation as in R1 §2. This remains negligible even summed over all actual prime-product boxes.

## 5. Limits and residual

In (M), $F(2)=e^\gamma$ and $V(z)\sim S e^{-\gamma}/\log z$. Sum the main terms using the actual ordered masses, divide by $k!$ and restore the negligible repeated-factor count. For each fixed pair $\delta,\eta$ the limiting coefficient is at most $(2/\theta)F(\delta/(10\eta))$. First take the limsup in $X$, then send $\eta\downarrow0$, finally $\delta\downarrow0$. This proves the claimed $10/3$ bound if the preceding transfer passes independent audit. For the strict rounded .380009 bound these are sequential limits, not a claim of a uniform error as $\eta,\delta$ vary. The prime residue $+2$ in the separate BFI lower estimate and $-2$ here correspond to sieving $p-2$ and $nm+2$ respectively.

This only reduces the charge for the high-$\Omega$ tail by about $.076H$. The much stronger $1.22$ estimate on $E_2\cup E_3$ remains the bottleneck. No assertion is made here about a true prime main term on the sub-third region; see [the independent source audit](ratliff-audit.md).
