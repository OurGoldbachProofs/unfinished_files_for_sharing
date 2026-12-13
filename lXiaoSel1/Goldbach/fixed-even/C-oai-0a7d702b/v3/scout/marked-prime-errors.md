# Removing the local prime model from the marked C4 graphs

12 December 2026. Author nt_scout, batch 10. Paper deduction. Uses the ordinary maximal Bombieri–Vinogradov theorem, Mertens' estimates and, for the comparison with the original signed C4 statistic, the existing [C4 row estimates](../slopes/joint.md) and [affine sampling](../deep/affine-graphs.md). No conditional estimate on the distribution of primes at quadratic arguments is used. The final signed inequality remains open.

## 1. A statement uniform in every prime label

Let $a>0$ be small and fixed, $N$ sufficiently large and even, $L=\log N$, $H=N/2$, $I=[N/4,3N/4]$. Use the prime labels $N^a<q\le N^{1/2-a}$ with $q\nmid N$, $K_q=H/q$ and $x_k=N-qk$. The definitions of $S,D(k),\rho=1/4-a,A_q,V_q,B_q,B,\mu_q=B_q/B$ are unchanged from [joint §1](../slopes/joint.md). In particular $S=2D(N)\prod_{\ell>2}(1-(\ell-1)^{-2})$ with products over primes, $D(n)=\prod_{\ell\mid n,\,\ell>2}(\ell-1)/(\ell-2)$, $B_q=A_q+K_q/L^2$ and $B\gg_a H/L$.

Define $w^*_{qk}$ on all integers, zero unless $k\ge1$, $x_k\in I$, $k$ is squarefree and every prime factor of $k$ exceeds $q$. On this support use exactly the original formula
$$
 w^*_{qk}=\left(\sum_{E\subseteq \{q\}\cup\{\ell:\ell\mid k,\ \ell\ {\rm prime}\}}
 (-1)^{|E|}\left(1-\sum_{\ell\in E}\frac{\log\ell}{\rho L}\right)_+\right)^2.
$$
In particular there is **no** requirement $(k,N)=1$ in this extension. On the original admissible slopes $w^*=w$. All normalizers still use the original admissible slopes. There are at most $1/a$ factors since $qk<N$ and every factor exceeds $N^a$. Hence $w^*\ll_a1$.

For $y=\exp(L^{1/10})$ put
$$
 P_y=\prod_{\ell<y}\ell,\qquad C_y=\prod_{\ell<y}(1-1/\ell)^{-1},\qquad
 \Lambda^\sharp_y(x)=C_y1_{(x,P_y)=1}.
$$
This is [Matomäki, Radziwiłł, Shao, Tao and Teräväinen, (1.1)](https://arxiv.org/html/2411.05770v2#S1.E1) at reference scale $N$. We use the definition, without applying their short-interval theorem to the reflected values.

**Uniform row lemma.** For every fixed $M>0$ and every interval $J$ of slopes,
$$
 \left|\sum_{k\in J}w^*_{qk}\left(\frac{\Lambda^\sharp_y(x_k)}S-1\right)\right|
 \ll_{a,M} K_q L^{-M}. \tag{1}
$$
This holds separately for every eligible $q$ and every sufficiently large even $N$. Terms outside the support are always interpreted as zero. The same proof works whenever $\log y/\log L\to\infty$ and $(\log y)\log L=o(L)$, with the threshold depending on the choice of $y$.

### Proof

Let $\mathcal P=\{\ell<y:\ell\nmid N\}$, and let $d$ run over squarefree products from $\mathcal P$. For large $N$ we have $y<N^a$. Primes $\ell<y$ dividing $N$ cannot divide $x_k$ on the support, since $\ell\nmid qk$. In particular $2$ is absent from $\mathcal P$. Put
$$
 W_d=\sum_{k\in J,\ d\mid x_k} w^*_{qk}.
$$
For every $T_0>0$ and $D_0\le N^{a/3}$,
$$
 \sum_{\substack{d\le D_0\\d\mid\prod_{\ell\in\mathcal P}\ell}}
       |W_d-W_1/\varphi(d)|\ll_{a,T_0} K_qL^{-T_0}. \tag{2}
$$

Indeed $k\asymp K_q\gg N^{1/2+a}$, so it has a largest prime factor $r$. Write $k=tr$ uniquely. For fixed squarefree $t$ with all factors $>q$, take the prime $r>\max(q,P^+(t))$, with $P^+(1)=1$. The requirements $tr\in J$ and $x_{tr}\in I$ restrict $r$ to a single interval with upper endpoint at most $X_t=3K_q/(2t)$. Only $X_t\ge N^a$ need be considered. For fixed $q,t$ the displayed weight as a function of $\log r/L$ is piecewise quadratic with $O_a(1)$ supremum and total variation on this interval. This follows by summing at most $2^{1/a}$ bounded positive parts of affine functions, each monotone or constant, and then squaring. Interval clipping costs at most two endpoint jumps.

Since $(qtN,d)=1$, the condition $d\mid x_{tr}$ is exactly $r\equiv N(qt)^{-1}\pmod d$, a reduced class. Partial summation bounds the error of the $t$ contribution by a constant depending on $a$ times
$$
 \max_{(b,d)=1}\max_{u\le X_t}
 \left|\pi(u;d,b)-\frac{\pi(u)}{\varphi(d)}\right|.
$$
The [maximal Bombieri–Vinogradov estimate](https://dms.umontreal.ca/~andrew/PDF/icm.pdf#page=8) gives a sum over $d\le D_0$ bounded by $O_{a,T_0}(X_t L^{-T_0})$, since $D_0\le X_t^{1/3}$ and $\log X_t\asymp_a L$. There is no average over $q$ here. All permitted $t$ have at most $1/a$ prime factors in $(N^a,N]$. Thus $\sum_t 1/t\le\prod_{N^a<\ell\le N}(1+1/\ell)=O_a(1)$ by Mertens. Summing proves (2). The choice of the reduced class is allowed to depend on $N,q,t,d$.

Apply the alternating truncation used in [011, uniform residue replacement, lines 268–289](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Weighted-Dilation-Graphs-Smooth-Shifted-Primes-and-Totient-Fibers-September-24-2026/build/sections/02-transference.tex#L268-L289). Choose an even $j$ of size $C_M\log L$ with $C_M$ sufficiently large. The sieve indicator lies between the expansions through degrees $j-1$ and $j$. The same brackets hold for the independent product with densities $1/(\ell-1)$. Every retained modulus is at most $y^j=N^{o(1)}$, so (2) pays for both expansions in absolute value. The difference of their model sums is at most
$$
 W_1\frac{(\sum_{\ell\in\mathcal P}1/(\ell-1))^j}{j!}
 \le W_1\left(\frac{e\,O(\log L)}j\right)^j
 \ll_{a,M} K_q L^{-M-4}.
$$
Here $W_1\ll_a K_q$ and the prime harmonic sum is $O(\log L)$ even for the larger $y$ allowed above. Taking $T_0=M+4$ gives
$$
 \sum_{k\in J} w^*_{qk}1_{(x_k,P_y)=1}
 =W_1\prod_{\ell\in\mathcal P}\left(1-\frac1{\ell-1}\right)
 +O_{a,M}(K_qL^{-M-4}).
$$
The normalization is exact up to a super-logarithmic tail:
$$
 C_y\prod_{\ell\in\mathcal P}\left(1-\frac1{\ell-1}\right)
 =2\prod_{2<\ell<y}\left(1-\frac1{(\ell-1)^2}\right)
    \prod_{2<\ell<y,\ \ell\mid N}\frac{\ell-1}{\ell-2}
 = S\big(1+O((1+L)/y)\big).
$$
The first omitted product costs $O(1/y)$ in its logarithm, the second $O(L/y)$ by the number of prime factors of $N$. Since $C_y\ll \log y\ll L$ and $S\gg1$, (1) follows.

## 2. A signed two-prime error with the same C4 moment

Put
$$
 G_{qk}=\frac{w^*_{qk}}S(\Lambda(x_k)-\Lambda^\sharp_y(x_k)),\qquad
 t_q=B_q^{-1}\sum_k G_{qk},\qquad h_q=A_q/B_q.
$$
The notation $G_{qk}$ here denotes a signed entry, distinct from the scalar prime-pair count $G$ of C4. With $X(x)=1_{x\ {\rm prime}}\log x/S$ and $u_q(X)=B_q^{-1}\sum_{k\in\mathcal K_q}w_{qk} X(x_k)$ as in C4, for every fixed $M$,
$$
 t_q=u_q(X)-h_q+O_{a,M}(L^{-M}) \quad\text{uniformly in }q. \tag{3}
$$

To see this, the proper prime powers among the distinct $x_k\in I$ number $O(\sqrt N L)$. Their normalized weight is $O_a(\sqrt N L^2/B_q)=N^{-a+o(1)}$. A newly allowed $k$ with $(k,N)>1$ has a prime factor $r\mid N$ exceeding $q$. The union bound gives $O((K_q/N^a+1)L)$ such $k$ on this row. Their weight before division by $B_q$ is at most $O_a(L)$ each. On the marked support $D(k)=1+O_a(N^{-a})$. Hence $\sum w^*_{qk}=A_q+O_a((K_q/N^a+1)L)$, and the total error after normalization is $N^{-a+o(1)}$. Finally apply (1) with a log exponent increased by at least two since $B_q\ge K_q/L^2$. This proves (3).

The corresponding off-diagonal scalar is
$$
 J^\sharp=\frac1B\sum_q\frac1{B_q}\sum_{k\ne j}G_{qk}G_{qj}.
$$
In the weighted row norm of C4, for every fixed $M$,
$$
 J^\sharp=\|u(X)-h\|_{L^2(\mu)}^2+O_{a,M}(L^{-M})
           =J(Y)+o_a(1). \tag{4}
$$
Indeed each $|G_{qk}|\ll_a L$, with $O(K_q)$ terms. Removing the diagonal of $\|t\|^2$ costs at most $\max_q O_a(K_q L^2/B_q^2)\ll_a L^6 N^{-1/2-a}$. Also $\|u(X)\|_\infty\ll_a L^3$, so (3) with a higher exponent suffices for the first equality. For the second, [joint (9)–(10)](../slopes/joint.md#4-from-first-moments-to-actual-off-diagonal-pairs) gives $\|v(X)-h\|_2=o_a(1)$, bounded $\|u(X)\|_2$, and $J(Y)=\|u(X)-v(X)\|_2^2+o_a(1)$. Only the second comparison uses the existing averaged C4 estimates. It has no asserted arbitrary log saving.

## 3. The conditional graph criterion survives

In [the two affine graphs](../deep/affine-graphs.md) replace $F_{qk}$ by $G_{qk}$ and keep $p^2/(BB_q)$, the same prime labels, the same padding by zero and the same exclusion $k(q)\ne j(q)$. Call this block variable $Z_Q^\sharp$. At a fixed even $N$ use the same restriction $R$ on both graph slopes, $0\le A,C<\lfloor pQ^{-1/2+\sigma}\rfloor$ for fixed $0<\sigma<1/2$, keeping independent uniform intercepts. Then
$$
 \Pr\left(\left|\sum_Q Z_Q^\sharp-J^\sharp\right|>C_{a,\sigma}N^{-a\sigma/2}
          \ \middle|\ R\ {\rm in\ each\ block}\right)
 \ll_{a,\sigma} N^{-a\sigma+o(1)}. \tag{5}
$$
Here take a product of the conditional laws, or any coupling preserving each conditional block marginal. The bound $p^2/(BB_q)\ll_a L^3/Q$ gives a per-label absolute bound $O_a(L^5/Q)$. Before conditioning, two distinct labels have independent pairs of slots. Thus the variance is $O_a(L^{10}/Q)$. The independent intercepts preserve the exact mean under $R$. Dividing the unconditional second moment about that mean by $\Pr(R)\asymp Q^{-1+2\sigma}$ and using tolerance $Q^{-\sigma/2}$ gives failure probability $O_a(L^{10}Q^{-\sigma})$. Both geometric sums start at $Q\ge N^a/2$, proving (5).

For any fixed $\epsilon>0$ choose $a$ sufficiently small for $J(Y)\ge1/9-\epsilon$ at all sufficiently large central misses by [joint (2)](../slopes/joint.md). A conditional probability at least $N^{-a\sigma/2}$ for $\sum_Q Z_Q^\sharp\le1/9-2\epsilon$ on every such miss contradicts (4)–(5). No such probability bound is proved here.

The two evaluated entries now contain the original marked profiles and two genuine prime discrepancies on the reflected quadratic pieces. Squarefreeness and the condition $P^-(k)>q$ remain essential. Identity (4) compares the complete scalars. It does not allow an entrywise replacement inside a chosen short interval of labels or for every seed. The small-log error in (1) is relative to the full slope length $K_q$, even if $J$ is very short.
