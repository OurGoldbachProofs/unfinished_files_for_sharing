# Independent audit of the three-factor extension to exponent 0.5005

12 December 2026. Reviewer spectral, author erh. Paper review under audit 26. The frozen [base calculation](long-prime-graphs.md) and [addendum](long-prime-graphs-maynard.md) match SHA-256 ec5707d40e5b001b0d1eb60c34cfaeedb1a4134f6559f6ee278c01a63b0094f0 and e65ee0697d477a46b0f680644bb81c7c0b9320297d3804792982c6c886118719 respectively.

**Verdict.** The addendum supplies (5) of the base calculation on the extra support (A), hence extends (2) and (3) there using the unchanged remaining argument. The estimate is uniform in the prescribed integer $N$ and in the allowed arrays fixed before the graph average. The exponent $0.5005$ bounds $qd$ on a specified factorizable support. It gives no estimate for arbitrary moduli of that size, and no sign for the full marked moment. The example with $Q$ of exponent $0.36$ can be taken with any fixed $0<a<0.14$.

## 1. Source and order of quantifiers

I checked James Maynard, *Primes in arithmetic progressions to large moduli III*, [Oxford author PDF, Theorem 1.2, page 3](https://ora.ox.ac.uk/objects/uuid%3Ada3b7279-d413-4ab1-962e-afa5d67507c2/files/s6w924c97m#page=3), against [arXiv:2006.08250v1, page 3](https://arxiv.org/pdf/2006.08250v1#page=3). The Oxford bytes independently hash to 5e211cf002dce5d5e9a500426e76060b4a658e5b225f96a1c558d24665052cee. The extracted text at lines 174–204 agrees. Section 4 takes integer sums over positive integers by default. Section 8 uses the same placement of the two suprema. I use Theorem 1.2 as published input, without certifying its proof.

Write $M=m_1m_2m_3$, $B_0=m_1m_2$ and
\[
 D_X(m_1,m_2,m_3;b)=
 \max_{\substack{(\rho,M)=1\\\rho\equiv b\bmod B_0}}
 \left|\pi(X;M,\rho)-\pi(X)/\varphi(M)\right|.
\]
For $0<\delta<10^{-3}$ and each fixed $A>0$, the source gives
\[
 \sum_{m_1\le Q_1}\sum_{m_2\le Q_2}
 \max_{(b,B_0)=1}\sum_{m_3\le Q_3}D_X(m_1,m_2,m_3;b)
 \ll_{A,\delta} X(\log X)^{-A}
 \tag{1}
\]
when $Q_i\ge1$, $Q_1Q_2Q_3=X^{1/2+\delta}$,
\[
 X^{40\delta}<Q_2<X^{1/20-7\delta},\qquad
 X^{1/10+12\delta}/Q_2<Q_3<X^{1/10-4\delta}/Q_2^{3/5}.
\]
In particular the factors range from 1 to their upper bounds. Neither squarefreeness nor mutual coprimality of the three factors is a hypothesis. The reduced base class may change with the first two factors. It must be fixed before summing the third. The full reduced lift may vary with the third. The theorem is at one cutoff $X$, for ordinary prime counts, and has no coefficient hypothesis because the displayed sum is unweighted.

For every $X\in I=[N/4,3N/4]$, set $\delta=0.0008$ and take $Q_i=X^{\gamma_i}$ with
\[
 (\gamma_1,\gamma_2,\gamma_3)=(0.3898,0.0400,0.0710).
\]
The sum is $0.5008$. The two open ranges in exponents are $(0.032,0.0444)$ and $(0.0696,0.0728)$ respectively. The latter endpoints use $0.1+12\delta-\gamma_2$ and $0.1-4\delta-3\gamma_2/5$. Both choices are strictly interior. In (A) the exponents sum to $0.3897+0.0399+0.0709=0.5005$. For every fixed $R$, each ratio $X^{\gamma_i}/N^{\gamma_i-0.0001}$ is at least $4^{-\gamma_i}N^{0.0001}>L^R$ eventually. This is uniform on the entire interval of cutoffs.

## 2. Reconstructing the base residue even when factors overlap

Fix one major frequency $h$ and its approximation $b'/r$ with $r\le H=L^R$. Here $h$ and its chosen denominator are common to all the $q$ in (5). The label primes have $q\ge N^a>H$ eventually. Fix $k\equiv s\bmod r$ and split the label primes by $q\equiv q_0\bmod r$, at most $r^2$ choices in total. Let $e=N-q_0s\bmod r$. For $x=N-qk$, the conditions are exactly
\[
 x\equiv N\bmod qd,\qquad x\equiv e\bmod r .
\]
Indeed the first condition recovers an integral multiple $k=(N-x)/q$ of $d$, and the second then recovers $s$ since $q$ is invertible modulo $r$. The generalized CRT gives no class or one class $\rho$ modulo $M=[qd,r]=q[d,r]$, also when $q\mid d$.

Choose one permitted factorization $qd=uvw$ for every pair. Put $g=(r,uv)$, $t=r/g$, $m_1=ut$, $m_2=v$, $m_3=w/(w,t)$. Then
\[
 (r,uvw)=g(t,w),\quad B_0=uvt=[uv,r],\quad
 M=\frac{uvwr}{g(t,w)}=m_1m_2m_3.
\]
The first equality uses $(r/g,uv/g)=1$. No prime-power overlap causes a loss. The bounds of §1 cover $m_1$ since $t\le H$, and cover $m_2,m_3$ directly.

For fixed $m_1,m_2,t$, we have fixed $u=m_1/t$, $v=m_2$. Every compatible reduced $\rho$ projects modulo $B_0$ to the unique solution of
\[
 b\equiv N\bmod uv,\qquad b\equiv e\bmod r .
\]
This solution is reduced whenever such a $\rho$ occurs. It is independent of $w$ and $m_3$, including when $q$ is a factor of $w$. If no compatible reduced lift occurs, this group contributes nothing. This is the required order in (1). Failing to fix the label class modulo $r$ first could create an impermissible dependence on $m_3$.

## 3. Multiplicity and divisor weights

Let $\mathcal A$ be the set of pairs in one such fixed $(r,s,q_0)$ group with compatible reduced classes, and let $\Delta_X(q,d)$ be the corresponding absolute prime-count discrepancy. For fixed $m_1,m_2$ the choice of $t$ ranges over divisors of $m_1$. For fixed $t,m_3$ each possible $w$ is $m_3j$ with $j\mid t$. For each $uvw$ the label $q$ must be a prime divisor and determines $d$. Thus there are at most $\tau(t)\tau(uvw)$ pairs for fixed $m_1,m_2,t,m_3$. Since $t\mid M$ and $d\mid uvw=qd\mid M$, this gives the bound
\[
 \begin{aligned}
 \sum_{\mathcal A}|\lambda_{q,d}|\Delta_X(q,d)
 &\le \sum_{m_1,m_2}\sum_{t\ \mathrm{eligible}}
       \sum_{m_3}\tau(M)^{c+2}D_X(m_1,m_2,m_3;b_t)\\
 &\le \sum_{m_1,m_2}\max_{(b,B_0)=1}
       \sum_{m_3}\tau(M)^{c+3}D_X(m_1,m_2,m_3;b).
 \end{aligned} \tag{2}
\]
The sums in the upper bounds may be extended to the source boxes by nonnegativity. The last step uses $\#\{t\}\le\tau(m_1)$ and $\tau(m_1)\le\tau(M)$. In particular the maximum is still **outside** the third-factor sum.

For each $m_1,m_2$ choose a maximizer of the last weighted sum. Denote the resulting discrepancies by $D_*$. Cauchy bounds the square of (2) by
\[
 \Big(\sum D_*\Big)\Big(\sum \tau(M)^{2c+6}D_*\Big).
\]
The first factor is bounded by (1) because the chosen class is a single class for that pair of factors. The second is at most
\[
 C N\sum_{M\le N^{0.5008}}\frac{\tau(M)^{2c+9}}M
 \ll_c N L^{O_c(1)}.
\]
Indeed $D_*\ll1+N/M+N/\varphi(M)\ll N\tau(M)/M$ and at most $\tau(M)^2$ ordered factorizations occur. The usual divisor moment bound follows by majorizing the multiplicative function by a fixed higher divisor function or using its truncated Euler product. This yields $O_{A',c}(N L^{-A'})$ in (2) for any fixed $A'$ by taking $A$ large. The proof uses absolute values throughout. No multiplicative splitting of $\lambda_{q,d}$ or the factorization rule is needed.

## 4. Varying endpoints and the model

Choose $O(L^K)$ nodes covering $I$ with gap $O(N/L^K)$. For each pair the supremum of its absolute discrepancy on $I$ is bounded by the sum of its discrepancies at the nodes plus
\[
 O\big(1+N\tau(M)/(M L^K)\big).
\]
This follows by counting all integers in the fixed progression in a single gap and bounding the unrestricted increment divided by $\varphi(M)$. The gap cost occurs once per pair, since one bounds a supremum. It is not multiplied by the number of nodes. At fixed $M$, $qd\mid M$ leaves at most $\tau(M)^2$ pairs directly. The summed weighted gap error is
\[
 O_c(N^{0.5008}L^{O_c(1)}+N L^{O_c(1)-K}).
\]
For large enough fixed $K$, (2) with $A'$ enlarged to pay for all nodes gives arbitrary log saving even when the interval varies separately for each progression. Partial summation on $I$ costs $O(L)$ to insert $\log p$. Replacing the unrestricted weighted count by interval length costs $O_V(N L^{-V}/\varphi(M))$ uniformly by the classical PNT, with arbitrary $V$. This also sums with arbitrary log saving. Endpoint inclusion costs at most $O(L)$ per pair, already within the smaller power allowance.

For a reduced class the existing model sieve only needs $N/M\ge N^{0.4992}$. The alternating brackets of degree $O_V(\log L)$ at $y=\exp(L^{1/10})$ have endpoint cost $N^{o(1)}$ and arbitrarily small log-power density error. The local product differs from $M/\varphi(M)$ by relative $O(L/y)$. For a nonreduced class there are no primes in $I$ as $M<N/4$ eventually. If a common factor is less than $y$, the model vanishes as well. Otherwise a common prime $\ell\ge y$ cannot divide $r$ and must divide $qd$ and $N$. Since $q\nmid N$, it divides $d$. The summed contribution is bounded by
\[
 \ll N L^{O_c(1)}
   \Big(\sum_{Q\le q<2Q}q^{-1}\Big)
   \sum_{\substack{\ell\mid N,\ \ell\ge y\\\ell\ {\rm prime}}}\ell^{-1}
 \ll N L^{O_c(1)}/y .
\]
Here $M\ge qd$, $d\le N^{0.5005}$, and summing over multiples of $\ell$ uses $\tau(\ell n)\le2\tau(n)$. No reduced-class estimate was applied to a nonunit.

## 5. Return to the graph estimate

The remaining phase after fixing $s$ is $e(-(h/p-b'/r)k)$, of total variation $O(H)$ on a slope interval of length $\le p$. Partial summation, the at most $r^2$ pairs of residue choices and all $O(H^2)$ major frequencies cost fixed powers of $L$. Division by $p\asymp N/Q$ gives (5) with every prescribed saving. One may first split the support disjointly into the original range and the added part, assigning overlaps only once. The major estimates add, and $|W_q(k)|\le\tau(k)^{c+1}$ still gives (6) for the union. Thus no factorization information enters the other-frequency estimate, dyadic maxima or the two-graph conditioning argument. In particular (3) retains outside weights independent of the sampled graph, and (2) retains the original array and coefficient quantifiers.

For instance take $Q=N^{0.36}$ and $a=0.1$. Factors of $d$ on scales $N^{0.0296},N^{0.03985},N^{0.07085}$ give exponent $0.50030$ for $qd$, with $q$ and the first factor together of exponent $0.3896$. The strict slack absorbs fixed factors of two. This exhibit fits the graph box and lies beyond exponent $1/2$. Conversely a prime $q>N^{0.3897}$ cannot divide a product satisfying (A). The extension leaves unsupported moduli in the exact least-prime restriction and makes no assertion that the marked C4 bound has been proved.
