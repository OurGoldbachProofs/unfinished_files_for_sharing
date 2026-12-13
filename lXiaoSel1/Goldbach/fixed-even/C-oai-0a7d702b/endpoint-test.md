# A single-modulus test for the Goldbach plan

12 December 2026. Working note. Section 1 uses a preprint identity. Sections 2 and 3 are elementary tests of the proposed transfer. They do not prove a new prime-pair estimate.

## 1. How small a gap would suffice?

Use the notation and Dirichlet GRH setting of [T. Z. Liu, v1, pp. 4–7 and 11](https://hexagonmath.org/pdf/2612.01049v1#page=11). Take one fixed nonzero real nonnegative smooth weight $W$ compactly supported in $(1/4,3/4)$ and symmetric about $1/2$. Write $f(t)=\int W(u)u^{-1/2+it}\,du$, $c_W=\int W^2$, $M_W=\int W^2\log u$, and let $K^-_f$ be the odd-character form factor with the paper's $2/\varphi(N)$ normalization. Proposition 2.3 gives

$$
\Delta_W(N):=c_W\log N+M_W-K^-_f(1,N)
=\frac1N\sum_{m+n=N}\Lambda(m)\Lambda(n)W(m/N)W(n/N)+O_{W,\epsilon}(N^{-1/2+\epsilon}).
$$

If, for example, $\Delta_W(N)\ge N^{-0.49}$ for every sufficiently large even $N$, choose $\epsilon=0.005$. At most $O(\sqrt N\log N)$ integers below $N$ are powers of a prime with exponent at least two, by summing $N^{1/j}$ over $2\le j\le \log_2N$. Their normalized total contribution including either order is $O_W(N^{-1/2}\log^3 N)$. The desired inequality then implies $\gg_W N^{0.51}/\log^2 N$ prime representations in the support. The exponent is an illustrative sufficient choice. Any fixed $0<\delta<1/2$ permits the target $N^{-1/2+\delta}$ with smaller $\epsilon$. This trades away a full asymptotic, but is still unproved. Even a lone prime pair need not give such a large gap.

For disjoint reflected real weights $U,V$ with $V(u)=U(1-u)$ and $U$ supported strictly to the left of $1/2$, the difference of the expressions for $U+V$ and $U-V$ cancels the two diagonal terms. With $f_U,f_V$ the associated Mellin weights,

$$
\frac{K^-_{f_U-f_V}(1,N)-K^-_{f_U+f_V}(1,N)}4
=\frac1N\sum_{m+n=N}\Lambda(m)\Lambda(n)U(m/N)V(n/N)+O_{U,\epsilon}(N^{-1/2+\epsilon}).
$$

There is no gain from polarization alone. An estimate for the mixed term from an independent source is required.

## 2. The exact arithmetic comparison with the old rows

For even $N>2$, $(k,N)=1$, and units $u,v$, ordinary character orthogonality gives

$$
\frac2{\varphi(N)}\sum_{\chi\bmod N,\ \chi(-1)=-1}\chi(u)\overline{\chi(v)}
=1_{u\equiv v}-1_{u\equiv -v}.
$$

The [pinned Lean orthogonality input](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/DirichletL/Mellin/LogProfiles.lean#L199-L215) is a source-level match. Apply this with $u=p$, $v=kq$, $0<p,kq<N$, and put the two variables on opposite sides of $N/2$. The equal term vanishes and the second congruence forces $p+kq=N$. Adding the two orientations therefore gives the negative count restricted to units. For primes the only omitted pair can have $p=q=N/(k+1)$, since $p\mid N$ forces $p\mid q$ and conversely. The midpoint case is also nonunit. This is an identity for prime sums. For a general weight the half-window and unit restrictions must remain explicit.

[Exact test](odd_rows_test.py) and [output](odd_rows.json) use all even $4\le N\le160$ and all $1\le k<N$ coprime to $N$. For each of 2,628 rows the code enumerates the odd characters via prime-power groups and reduces the formal polynomial modulo the cyclotomic polynomial of order $\varphi(N)$. The 118 excluded pairs were counted separately. No floating point or zero tables were used. This only checks the projection.

## 3. Test case for deciding which hypotheses can distinguish primes

Use the earlier [parity calculation](../C-complete-parity.zh.md), equations (1) and (2), with its small modulus set to one. Let $L=\log N$, $H=N\exp(-\sqrt L)$, $P(x)=1_{\mathbb P}(x)\log x$ for positive integers, and
$$
b_x=\mathfrak S_N D(N-x)\,1_{(N-x,N)=1}(1+\lambda(N-x)),\quad
D(n)=\prod_{\ell\mid n,\ \ell>2\ {\rm prime}}\frac{\ell-1}{\ell-2},\quad
\lambda(n)=(-1)^{\Omega(n)} .
$$
Here $\mathfrak S_N$ is the [old even singular series](../E-goldbach-tools/public/README.zh.md). The following argument is for each $N$ separately. It is a diagnostic for a specific list of input statistics.

**Construction.** Set $A(x)=P(x)$ for $1\le x\le H$. For $H<x<N$ assign $A(x)=\log x$ with probability $b_x/\log x$, otherwise zero. In each orbit $\{x,N-x\}$ with both elements above $H$, choose at most one of the two, with precisely these marginals. Use independent choices across orbits. The sum of probabilities is at most $O((\log\log(3N))^2/L)=o(1)$ by Mertens' bound, since each $D(n)\ll\log\log(3N)$ for $n\le N$. The midpoint has $b_{N/2}=0$. If only one point is large and its small partner is prime, its marginal vanishes because $\lambda(p)=-1$. Thus identically
$$
A(x)A(N-x)=0,\qquad A(x)^2=(\log x)A(x).
$$

**Simultaneous control.** Fix $0<\delta<1/2$. For every interval $I\subset(0,N)$ and $d\le N^{1-\delta}$, take the sum of $A(x)$ for $x\in I$, $d\mid N-x$. For every $N^\delta\le k\le N^{1-\delta}$ take the sum $\sum_{q\ {\rm prime},\ N-kq\in I}(\log q) A(N-kq)$. These latter sums use the very same sequence on both sides, since $q<N/k\le N^{1-\delta}<H$ for sufficiently large $N$, so $A(q)=P(q)$. For either test let $j=d$ or $k$ and let $b=1$ or $2$ be the number of logarithm factors. Replacing the low end by the true sequence costs at most $O((H/j+1)L^b)$ relative to the $b_x$ expectation. The random contribution involves at most $N/j+1$ independent orbits, each with range at most $2L^b$. Hoeffding's inequality bounds the probability of deviation beyond $10 L^{b+1}\sqrt{N/j+1}$ by $2\exp(-50L^2)$. There are $O(N^3)$ distinct tests, using integer endpoints. Consequently one outcome passes all of them with total discrepancy $O_{B,\delta}(N/(jL^B))$ for every fixed $B>0$ as $N\to\infty$.

In particular, for $(d,N)=1$ the first sum is $|I|/\varphi(d)+O_{B,\delta}(N/(d L^B))$ by the earlier estimate (1). For $(k,N)=1$ the second is
$$
(1-\lambda(k))\mathfrak S_N D(k)|I|/k+O_{B,\delta}(N/(kL^B)).
$$
To check the full range here, $D(kq)/D(k)=1+O(1/q)$ for prime $q>2$. Discarding $q\mid N$ and the $1/q$ correction costs at most a fixed power of $L$ after the local factors. Use the ordinary prime number theorem on the two endpoints below $N/k$, with a trivial estimate below $(N/k)^{1/2}$. This also accounts for $q=2$. The factor $1-\lambda(k)$ is exact before taking the prime sum. For each odd-$\Omega(k)$ slope the logarithmically weighted main term doubles. It would be incorrect to give the raw unweighted count this normalization without conversion.

Finally $d=1$ and partial summation against $W(x/N)^2\log x$ give
$$
\frac1N\sum_{x<N} A(x)^2W(x/N)^2=c_W L+M_W+O_{B,W}(L^{-B})
$$
for any fixed $B$ by using extra logarithmic saving. On this support the nonunit weights vanish. The model can have the full diagonal scale, many large tilted rows and no reflected pair at all. It does not have true prime support on the upper range, a common sequence across different $N$, an Euler product or a prescribed zero process. It does not satisfy any asserted spectral hypothesis by construction. The test is to look for information that rules it out without assuming the desired signed correlation. No impossibility result for other methods follows.
