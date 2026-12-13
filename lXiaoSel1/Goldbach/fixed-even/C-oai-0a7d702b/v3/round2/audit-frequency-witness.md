# Audit 87. Finite frequencies, moments and individual bands

Astra, lean_check, 12 December 2026. All three pinned hashes in audit 87 matched. The [reviewed paper](frequency-witness.md) has SHA-256 a14e0f9acc24f325c91b2888e5145d7f3757354e1e4f2bd9b1891c47964d10dc. I use its two signed criteria under their respective inputs. No proof build.

**Verdict.** Equations (1)–(5) pass with the stated order of limits. One can make the denominator of (5) explicitly nonzero at the initial tail choice. The real-frequency small-prime product is nonnegative, but the full row coefficient can have either sign. Section 5 below gives two additional one-sided nonnegative row tests, the second bounded by two pointwise. The upper estimates that would settle either test remain open.

## 1. Checking both supports and the sign

Let $x=N/2$, $L=\log x$, $I=(x/2,x]$, $\Pi=x/(2L)$, $z=x^\zeta$ with $\zeta=\nu-2\varepsilon>1/7$, and $t(d)=\log d/L$. Work on $P^-(n)<z$. With the notation of (1) there is an exact finite expansion
\[
 H_n(s)=\sum_{d\mid n_-}\mu(d)
    \left(\sum_{h\mid n_+}g(h)e^{-s(t(d)+t(h))}
          - C_n e^{-cs t(d)}\right).
\]
The small-prime factors are distinct even when $n$ has repeated factors. The large part can have at most six prime factors counted with multiplicity, so the first absolute coefficient sum over $h$ is at most $2\cdot2^6=128$. The number of distinct marked triples is at most $\binom63=20$, hence $C_n\le30$. Every marked prime exceeds $z$, by its lower exponent $\nu$.

* At $.1663$, use precisely [the original coefficient](../scout/ford-window.md) with the restricted pair interval $Z<h\le Y$. With $C_n=0$ the inversion is [the ordinary compact test](ford-compact.md), with lower margin $.00102$ on misses. This route needs neither (T) nor K5.
* At $.14970$, [the full layer](full-layer.md) uses $\mu(h)$ with the triple multiplier in the first term and the signed divisor $q$ of the selected layer in the second. Each $q$ has $\mu(q)=-1$, giving $-C_n$. Since $c\cdot .027=.5-5\varepsilon/4$ and $\Phi$ vanishes from this endpoint onwards, $\psi(v)=\Phi(cv)$ satisfies the short-cutoff hypotheses including $\psi(0)=1$. The marked route retains the input (T) and the other assumptions of the full-layer criterion. Its lower margin is $.00145$.

For both routes $g$ is an array of the large divisor and external data only. A least prime $p<z$ dividing squarefree $n=pr$ leaves this array unchanged and $C_n=C_r$. These facts justify the later row projection. All cutoffs are fixed independently of $N$ before the lower exponent is chosen.

## 2. Uniform complex estimate

Write $a=(-\Re s)_+$ and $R=1+19|s|$. By the triangle inequality and, separately, integration of the derivative on $[0,t]$,
\[
 |1-e^{-st}|\le e^{at}\min(2,|s|t).
\]
The exponent in the first branch costs at most $a$ because $\operatorname{rad}(n_-)\,h\mid n$, and the second costs at most $ca\le19a$. There is no factor exponential in the number of divisors. In particular
\[
 |H_n(s)|\le 158 e^{19a}
     \prod_{\ell\mid n,\ \ell<z}\min(2,Rt(\ell)).
\]

Put $U=x^{.01/R},V=x^{.01}$. When $U\ge2$, retain the small factors $r_\ell=R\log\ell/L$ for $\ell\le U$. They satisfy $r_\ell\le.01$ and $\sum r_\ell/\ell\ll1$ uniformly because $R\le .01L/\log2$. Primes above $V$ cost at most $2^{100}$. If $m$ distinct primes divide $n$ in $(U,V]$, split them greedily into at most four batches with product $\le x^{.30}$, as a closed batch followed by a new one exceeds $x^{.29}$. Summing $15^{\omega(d)}$ over all subsets of a largest batch gives at least $16^{m/4}=2^m$. Enlarging to all such $d\le x^{.30}$ allows [the compact sieve (A)](audit-ford-compact.md#3-the-fractional-sieve-including-true-prime-weights) on multiples of $d$. With $\kappa_d=d/\varphi(d)$, the sum over $d$ costs at most
\[
 \prod_{U<\ell\le V}(1+15\kappa_\ell^2/\ell)
      \ll(\log V/\log U)^{15}=R^{15}.
\]
The difference between $\kappa_\ell^2/\ell$ and $1/\ell$ is absolutely summable. The sieve factor $x/(\Pi\log U)=200R$ supplies the last power. This proves the right side of (3), uniformly even when $U$ is bounded.

For $P^-(n)<x^\eta\le U$ choose one such prime $p$. Apply the same bound at $pd\le x^{.31}$ and restore $r_p$. Since $(p,d)=1$ and $\kappa_{pd}\le2\kappa_d$, the extra cost is $\ll \sum_{p<x^\eta}r_p/p\ll\eta R$. If $x^\eta>U$, $1<100\eta R$ suffices. When $U<2$, use $|H_n(s)|\le158 e^{19a}\tau(n)$ and $a_n+b_n\ll L$ for a normalized cost $O(e^{19a}L^3)$. Now $R\gg L$. In fact the restricted sum is empty unless $\eta L>\log2$, so on a nonempty support $\eta R\gg1$ in this case as well. These estimates justify both versions of (3). The factors at primes of $N$ are already covered by the normalized two-root sieve.

## 3. Fourier inversion, interpolation and moments

Each $D_N$ is entire and $D_N(0)=0$ since every retained $n$ has a small prime. With $\widehat\Phi(\xi)=\int\Phi(t)e^{-i\xi t}dt$, use $s=-i\xi$ for the two shifts in §1. This proves (4) with its stated signs. The large-frequency tails on the imaginary axis are uniformly integrable by (3) and rapid decay. The omitted smaller support costs $O_\Phi(\eta)$ by the version with exponent 17. On $P^-(n)\ge x^\eta$ the nonsquarefree count is $O(x^{1-\eta})$ and each signed cutoff has bounded divisor multiplicity for fixed $\eta$. Thus on misses the lower limit of $T_N$ at fixed $\eta$ is at least $\sigma-O_\Phi(\eta)$, and $\eta$ can then be sent to zero. This uses no uniform onset for all $\eta$.

Take $R_0$ so that both the tail bound of §3 of the paper and $(2\pi)^{-1}\int_{|\xi|>R_0}|\widehat\Phi(\xi)|\,d\xi<1/2$ hold. For distinct nodes $s_j\in(0,1]$, write $\omega(s)=\prod_j(s-s_j)$. For $|s|\le R_0$, the difference from the Lagrange polynomial is
\[
 \frac{1}{2\pi i}\int_{|v|=M}
        D_N(v)\frac{\omega(s)}{\omega(v)(v-s)}\,dv,\qquad M=4(R_0+1).
\]
The estimates $|\omega(s)|\le(R_0+1)^K$, $|\omega(v)|\ge(M-1)^K$ and (3) at radius $M$ give a uniform geometric bound. This controls the error even if the individual interpolation coefficients are very large. Truncate the Fourier integral **before** interpolating. Integrating the real-coefficient basis at $-i\xi$ gives real weights by conjugation. Their sum equals the truncated inversion at zero and hence exceeds $1/2$ since $\Phi(0)=1$. This ensures a positive denominator in (5) without any premise on the existence of misses. One may start at arbitrarily large prescribed $j_0$ and set the earlier weights to zero.

For Taylor interpolation use $\omega(v)=v^K$. The basis is $(-i\xi)^j/j!$ for $0\le j<K$. The constant term makes zero contribution. The truncation is important here since integrating the polynomial over the **whole** Fourier line would give derivatives of a cutoff flat at zero. With both errors $\le10^{-6}$ the lower limit for either chosen finite sum on misses is $\ge\sigma-2\cdot10^{-6}$, enough for the eventual margin $\sigma-10^{-5}$. No uniform estimate in $j$ on an unbounded set of nodes or derivatives is required.

Differentiating the finite expansion gives exactly the formula of the paper. If $n_-$ has $m$ distinct primes, $U_n(s)=s^m\prod_{\ell\mid n_-}t(\ell)+O_n(s^{m+1})$. At $m=j$ this gives the claimed factor $j!(\sum g-c^j C_n)$ times the log product. If $m>j$ the derivative is zero. To discard repeated prime powers in a fixed moment, Cauchy's derivative bound on $|s|=1$ and the restricted version of (3) give $O_j(\eta)$ on $P^-<x^\eta$. On the remaining support the square count gives $o_{j,\eta}(1)$ after normalization. Take the limits in that order. Thus the effective squarefree support has at most $j+6$ prime factors.

## 4. Single-band extraction

Use $\eta=b_{J-1}$ with $J$ chosen after the finite interpolation list. For every $j\ge1$ the real products are in $[0,1]$. Hence $|H_n(1/j)|\le158$, $|B_j(r)|\le158$. On a retained row the difference from replacing $t(p)$ by $u=\log_x X_r$ is at most $(128+30c)\log2/(jL)$. The retained mass is $O_J(\Pi)$. The fixed-$J$ boundary and comparable-prime argument of [audit 84 §3](audit-scale-pairs.md#3-passing-from-the-least-prime-to-a-whole-row) applies, including a possibly added prime just below $x^\eta$. In detail the discarded second prime satisfies $p\le p'\le2p$ and $pp'\le2x^{2\zeta}<x^{.34}$. The normalized two-root weight on its multiples is $O_J(1/(pp'))$. The inner reciprocal sum is $O_J(1/L)$. The endpoint strips give the same saving with the single-prime version of this estimate. Each retained row has $P^-(r)>X_r>x^\eta$, so the uniform model estimate gives $(1+o_J(1))m_r$ and the accumulated substitution costs $o_J(\Pi)$. Repeated factors away from the tail are again negligible.

It follows that $D_N(1/j)=\sum_{k<J}E_{jk}+O(\eta)+o_J(1)$, with the tail constant independent of $J$ by (3) at the real nodes. Let $A_*=\sum|A_j|$. Choose $J$ large enough to make the weighted tail at most $10^{-5}$, then $N$ sufficiently large for the finitely many weighted $o_J(1)$ errors to cost at most $10^{-5}$. The remaining linear combination is at least $\sigma-3\cdot10^{-5}$. Its upper bound by $J A_*$ times the maximum oriented $E_{jk}$ proves (5). The direction is fixed by $\operatorname{sgn}(A_j)$, while the winning pair may depend on $N$.

The row coefficient is genuinely signed. For instance a single large prime of exponent near $.90$ has $u$ near $.10$ and gives $B_j>0$. Three distinct primes each near exponent $.30$ give the same row scale and no mark, but the large sum equals $1-\sum_{i=1}^3 e^{-t_i/j}<0$ since all pairs exceed the support. Both examples meet the retained support for sufficiently large fixed $J$ in either route. Positivity of the small-prime product does not imply positivity of $B_j$.

## 5. Additional one-sided positive tests

Put $\Delta=(\sigma-3\cdot10^{-5})/(J A_*)$. Extend $B_j$ by zero outside the retained set. Two separate constructions below turn (5) into a positive-weight excess on the whole band. Neither changes the arithmetic function inside $F_r$. These are auxiliary deductions, not assumptions for the paper.

### 5.1. Using the existing square

On band $k$ define
\[
 P_{jk}(r)=W_k(r)+\operatorname{sgn}(A_j)B_j(r)/158 .
\]
By [the square calculation](scale-pairs.md), $W_k=1$ wherever $B_j$ can be nonzero. Thus $0\le P_{jk}\le2W_k$. The fixed-band first moment [checked in audit 84 §2](audit-scale-pairs.md) gives $\sum_{r\ {\rm in}\ k}W_k(r)(F_r-m_r)=o_k(\Pi)$. Consequently on every sufficiently large miss one of these nonnegative weights has
\[
       \sum_{r\ {\rm in}\ k} P_{jk}(r)(F_r-m_r)\ge(\Delta/316)\Pi .
\]
This uses the finite band list. It does not assert $W_k$ is uniformly bounded pointwise.

### 5.2. A version with weights at most two

For each prescribed $\tau>0$ one can choose a fixed $0<\rho<\eta/2$ such that on every one of these finitely many bands
\[
 \left|\sum_{r\ {\rm in}\ k}1_{P^-(r)\ge x^\rho}(F_r-m_r)\right|
                                       \le\tau\Pi
\]
for all sufficiently large $N$. The following proof uses only the maximal prime progression input of [the ordinary window §2](../scout/ford-window.md) and elementary product brackets.

Choose a large integer $K_0$ and $\rho=\min(\eta/4,.2/(4K_0+4))$. At fixed prime $p$ on band $k$ the $r$ interval is $I_p=[x^{1-2b_k},x^{1-b_k})\cap(x/(2p),x/p]$, of length $H_p$. Thus $p>x^\eta/2>x^\rho$ and $p\le x^\nu$. If $p\mid N$ the genuine term is zero and the total count-side loss is $o_J(\Pi)$ by the bounded number of these primes and $H_p\le x/(2p)$. For the other $p$, avoiding small primes in $r$ has local divisibility density $1/\ell$ on the count side and $1_{\ell\nmid N}/(\ell-1)$ on the genuine side. Indeed on $d\mid r$ the reflected prime lies in the class $N\bmod pd$ and an interval of length $pH_p$. The main terms before these local densities are respectively $H_p$ and $pH_p/(S\varphi(p))$. Nonreduced classes are empty because the prime is at least $x$.

To justify these densities in aggregate, split the primes below $x^\rho$ into blocks
$[x^{\rho/2^{i+1}},x^{\rho/2^i})$ for $i\ge0$, omitting empty ones. On the divisibility indicators of each block use adjacent Bonferroni sums $U_i,L_i$ of degrees $k_i=2K_0+2i$ and $k_i-1$. The full indicator is bracketed above by $\prod U_i$ and below by
\[
 \prod U_i-\sum_i(U_i-L_i)\prod_{l\ne i}U_l .
\]
This follows by telescoping against the nonnegative exact block indicators. The divisors used satisfy $\log_x d\le\rho\sum_i k_i 2^{-i}=\rho(4K_0+4)\le.2$. Their absolute coefficients are at most one plus the number of nonempty blocks, $O_{K_0,J}(1+\log L)$. Each modulus $pd$ recovers $p$ uniquely as its only prime larger than $x^\rho$. Thus $pd\le x^{.3663}$ and the maximal Bombieri–Vinogradov estimate on the moving reflected intervals covers the total genuine rounding error to arbitrary inverse log powers, including the prime-power deletion. Count-side endpoint errors sum to $O_{K_0,J}(x^{.3663}(1+\log L))$.

In either density law all fractions are at most $1/2$, and each block's sum of fractions is bounded by an absolute constant $C$ by Mertens, enlarging $C$ at bounded endpoints. Its survival product is at least $e^{-2C}$. The main-term relative bracket errors are therefore $O(E_{K_0})$ with
\[
 E_{K_0}=e^{2C}\sum_{i\ge0}\frac{C^{2K_0+2i}}{(2K_0+2i)!}.
\]
Indeed the difference on one block is its elementary symmetric sum of degree $k_i$. Multiply the relative upper factors and use $\prod(1+e_i)\le e^{\sum e_i}$ for the subtracted sum as well. Here $E_{K_0}$ tends to zero faster than any inverse power of $K_0$. The exact product of genuine survival factors divided by the count product is $S(1+O(L/x^\rho))$ by the Euler factors of the binary singular series. Also $p/\varphi(p)=1+O(x^{-\eta})$. The count product is $O(1/(\rho L))$ and $\sum_p H_p\ll_J x$ by the reciprocal prime sum. The normalized difference on that band is consequently
\[
       O_J(E_{K_0}/\rho)+o_{K_0,J}(1).
\]
Choosing $K_0$ first and then taking the large-$N$ range proves the assertion.

In particular, put $\tau=\Delta/316$ and
\[
       \widetilde P_{jk}(r)=1_{P^-(r)\ge x^\rho}
               +\operatorname{sgn}(A_j)B_j(r)/158.
\]
The roughness indicator equals one on the support of $B_j$. Thus $0\le\widetilde P_{jk}\le2$ on the entire band, and on a sufficiently large miss at least one weighted excess is $\ge(\Delta/316)\Pi$. Its main mass is $O_{J,\rho}(\Pi)$. All thresholds and directions precede the choice of $N$. The weights may still depend on $N$ through the fixed formulas and allowed large-divisor cuts. No concentration estimate for these genuine prime sums follows from the auxiliary first moment alone.
