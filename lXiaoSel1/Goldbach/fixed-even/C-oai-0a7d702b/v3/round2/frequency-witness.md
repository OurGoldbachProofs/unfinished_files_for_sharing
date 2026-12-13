# A finite real-frequency witness and a finite log-moment criterion

Batch 45. Paper deduction for fixed even integers. The point is to replace a cutoff on the **sum** of the small-factor logarithms by products of elementary factors, retaining the direction and a fixed positive size for a linear combination. The desired cancellation against reflected primes is open.

## 1. The sequence of experiments

Use [the full marker (4)–(5)](full-layer.md) with all its inputs at $\nu=.14970$, or [the compact criterion (1)](ford-compact.md) at $\nu=.1663$ without the preprint or the mixed-cusp argument. Use $I=(x/2,x]$, $N=2x$, $L=\log x$, $\Pi=x/(2L)$ and $a,b,w=a-b$ as in [the original definition](../scout/ford-window.md). Fix sufficiently small $\varepsilon$ and the corresponding real smooth $\Phi$, with values in $[0,1]$, fixed for all $N$. Write $\zeta=\nu-2\varepsilon>1/7$, $z=x^\zeta$, $Y=x^{1/2-2\varepsilon}$, $t(d)=\log_x d$, $d_+$ for the part of $d$ on primes at least $z$, $d_-=d/d_+$. Write
\[
 c=(1/2-5\varepsilon/4)/.027<19,\qquad
 U_n(s)=\prod_{\ell\mid n,\ \ell<z}(1-e^{-s t(\ell)}).
\]
The factors run over **distinct primes**. Take $\psi(t)=\Phi(ct)$ in the full marker. For its three-prime layer $\mathcal Q$ put
\[
 g(h)=\mu(h)1_{h\le Y}(1+1_{\Omega(h)=3}),\quad
 C_n=\tfrac32\#\{q\in\mathcal Q:q\mid n_+\}.
\]
For the compact version use instead $g$ of the original definition and $C_n=0$. For complex $s$ define
\[
 H_n(s)= U_n(s)\sum_{h\mid n_+}g(h)e^{-s t(h)}-C_n U_n(cs),
 \qquad D_N(s)=\Pi^{-1}\sum_{n\in I,\ P^-(n)<z} w_n H_n(s).          \tag{1}
\]
These are entire functions. At $s=0$ the full sum $D_N(0)$ vanishes. The restriction $P^-(n)<z$ matters. The model is tested on exactly the same integers as the primes.

**Conclusion.** Put $\sigma=.00145$ for the marked version or $.00102$ for the other. There exist $K<\infty$ and fixed real weights $A_1,\ldots,A_K$ such that for all sufficiently large misses
\[
             \sum_{j=1}^K A_j D_N(1/j)\ \ge\ \sigma-10^{-5}.        \tag{2}
\]
Each small-prime product here is nonnegative. The coefficients $A_j$ need not be. The same assertion holds with another finite list and $D_N^{(j)}(0)$ instead of $D_N(1/j)$. These lists have existence bounds only. In particular an estimate $D_N(1/j)=o_j(1)$ for every fixed sufficiently large integer $j$, or $D_N^{(j)}(0)=o_j(1)$ for each fixed $j\ge1$, is sufficient. No uniformity in $j$ is required.

## 2. Uniform analytic control

There is an absolute implied constant in
\[
 \Pi^{-1}\sum_{n\in I,\ P^-(n)<z}(a_n+b_n)|H_n(s)|
   \ll (1+19|s|)^{16}\exp(19\max(0,-\Re s)).                        \tag{3}
\]
With $P^-(n)<x^\eta$ instead, $0<\eta<\zeta$, insert an extra factor $\eta(1+19|s|)$. The latter estimate is needed only for fixed $\eta$ and sufficiently large $x$.

Indeed $|1-e^{-st}|\le\min(2,|s|t)e^{t\max(0,-\Re s)}$ for $t\ge0$. Within each summand the total logarithmic argument of all factors including $h$ is at most $19$ since $h$ and $n_-$ are coprime with product dividing $n$. There are boundedly many large divisors. Use [the compact proof §2, (4)–(5)](ford-compact.md) with $R=1+19|s|$. For $U=x^{1/(100R)}\ge2$ its sieve estimate with $e=d$ gives the loss $R^{15}$ from the middle divisor sum and $R$ from $1/\log U$. On the smaller support extract a prime $p<x^\eta$ as there, costing another $O(\eta R)$. For $U<2$, $R\gg L$ and the absolute divisor bound after removing the exponential, normalized by $\Pi$, is $O(L^3)$, sufficient also in the second estimate eventually. This proves (3). In particular the normalizations are uniform in $N$, with no cost depending on its prime factors.

Use $\widehat\Phi(\xi)=\int\Phi(u)e^{-i\xi u}\,du$. Inverting the finite divisor sums gives
\[
 T_N=(2\pi)^{-1}\int_{\mathbb R}\widehat\Phi(\xi)D_N(-i\xi)\,d\xi
     =\Pi^{-1}\sum_{n\in I,\ P^-(n)<z}w_n J(n),                      \tag{4}
\]
where $J$ is the chosen full or compact marker. By (3) the discarded part with $P^-(n)<x^\eta$ is $O_\Phi(\eta)$ and on the rest the nonsquarefree terms are $o_\eta(1)$ as in the cited compact proof. Take the lower limit on any sequence of misses at fixed $\eta$, then send $\eta$ to zero. Thus $\liminf T_N\ge\sigma$. This order of limits is important.

## 3. Finite real probes and log moments

Take $R_0\ge1$ fixed so the integral tail $|\xi|>R_0$ in (4) costs at most $10^{-6}$ by (3). Let $P_N$ interpolate $D_N$ at the $K$ points $s_j=1/j$, or at any $K$ consecutive such points starting at a prescribed index. For $|s|\le R_0$, Cauchy's formula applied with the nodal polynomial on the circle of radius $M=4(R_0+1)$ gives
\[
 |D_N(s)-P_N(s)|
 \le \frac{M}{M-R_0}\sup_{|v|=M}|D_N(v)|
      \left(\frac{R_0+1}{M-1}\right)^K .
\]
The fraction is below $1/2$ and the supremum has a bound independent of $N$. Taking $K$ sufficiently large, the error in the truncated integral is at most $10^{-6}$. Integrate the Lagrange basis at $-i\xi$ against $\widehat\Phi(\xi)/(2\pi)$ on this truncated interval to obtain $A_j$. They are real by conjugation. This proves (2) with room to spare. At $K$ coincident nodes zero, use the Taylor polynomial of degree $K-1$ and the bound with $(R_0/M)^K$. The constant term vanishes. This gives the second assertion, with zero padding if needed.

In particular, the moment test at order $j$ uses no $n$ with more than $j$ distinct prime divisors below $z$. Its exact coefficient for any $n$ is
\[
 H_n^{(j)}(0)=(-1)^j\sum_{d\mid n_-}\mu(d)
   \left(\sum_{h\mid n_+}g(h)(t(d)+t(h))^j-C_n(ct(d))^j\right).
\]
Cancellation follows from the zero of $U_n$ at the origin. For exactly $j$ such primes this simplifies to $j!\prod_{\ell\mid n_-}t(\ell)(\sum_{h\mid n_+}g(h)-c^j C_n)$. Thus after removing repeated prime powers, only factorizations into at most $K+6$ primes occur. The full coefficients still have the restrictions on $h$, even at low order.

## 4. A fixed band with a prescribed sign

Keep the distinct nodes in §3. Put $b_k=\nu/2^{k+1}$ and take $J$ fixed large, $\eta=b_{J-1}$. Use rows of [the scale calculation §3](scale-pairs.md) with $u=\log_x(x/r)$, $r$ squarefree, $\eta<u<\zeta$, $P^-(r)>x/r$. Define
\[
 B_j(r)=(1-e^{-u/j})U_r(1/j)\sum_{h\mid r_+}g(h)e^{-t(h)/j}
               - C_r(1-e^{-cu/j})U_r(c/j).
\]
Take $m_r,F_r$ from that calculation, the number of prime slopes and the weighted count of reflected primes. Put
\[
 E_{jk}=\Pi^{-1}\sum_{b_k<u\le2b_k} B_j(r)(F_r-m_r)
\]
on the indicated retained rows. For each $j$, $D_N(1/j)=\sum_{k<J}E_{jk}+O(\eta)+o_J(1)$, uniformly in the finite list. Indeed (3) deals with the small tail, while the row proof there discards repeated and comparable primes. Replacing $t(p)$ by $u$ costs $O(1/L)$ per retained term by the derivative of the elementary exponential. The model substitution costs $o_J(1)$ on these rows. Choose $J$ after the $A_j$ so that the total weighted tail costs at most $10^{-5}$. For each sufficiently large miss some $j,k$ with $A_j\ne0$ satisfy
\[
       {\rm sgn}(A_j) E_{jk}\ \ge\
              \frac{\sigma-3\cdot10^{-5}}{J\sum_i|A_i|}>0.            \tag{5}
\]
The finite list and directions are independent of $N$. No assertion is made that the same pair works for each miss. The coefficients can be very ill-conditioned. This is a qualitative reduction, not an improved numerical bound on prime pairs or a proof of their existence.
