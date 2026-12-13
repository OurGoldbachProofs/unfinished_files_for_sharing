# A prime-free comparison at exponent 3/20

Batch 26, paper construction. The model and the fourfold allowance come from the [signed window](../scout/ford-window.md) and [its Möbius variant](../scout/mu-window.md). The price of three- and four-edge stars is related to [the triple deformation](triple-deformation.md). See also the abstract sieve question of [Ford–Maynard](https://arxiv.org/abs/2407.14368). This is a limitation of stated data, not a counterexample to Goldbach and not a priority claim.

## 1. Data which can coexist

For each sufficiently large even $N$, set $x=N/2$, $L=\log x$, $\Pi=x/(2L)$, $y=\exp(L^{1/10})$, $\nu=3/20$. On $x/2<n\le x$ put
\[
 b_n=\frac{1_{(N-n,\prod_{\ell<y}\ell)=1}}{S(N)}
         \prod_{\ell<y}(1-1/\ell)^{-1}
\]
with the usual singular series and prime indices. There exist nonnegative weights $a_n^\star$ such that

* $a_p^\star=0$ for every prime $p$;
* $a_n^\star\le 3.98\,b_n$ everywhere;
* $\sum_{d\mid n}(a_n^\star-b_n)=0$ for every integer $1\le d\le\sqrt x$ (here and below this means summing **over $n$** in the interval with the displayed restriction);
* $a_n^\star=b_n$ whenever $n$ has any prime divisor $\le x^{3/20}$.

In particular **every** homogeneous bilinear comparison with $2\le m\le x^{3/20}$ and $n=mr$ holds identically, without bounds on the coefficients. The same is true on all products carrying a prescribed band prime of subpower size. The first conclusion is compatible even with the fourfold cap on every fixed rough factor region, since the second holds before summation. Thus no choice of divisor weights through the square root, combined just with these inputs, can force a prime in the sequence. All the sums concern the given even $N$. The weights need not arise from a common sequence as $N$ varies.

There is also a version with the maximal Type I estimates and prime-sized entries, §6. The pointwise cap in that version is replaced by the cap on fixed regions. No identity for an arbitrary residue of $n$ or an arbitrary translation of its factorization is asserted.

## 2. Exact cancellation of the first two marginals

The construction works on the whole interval or separately in every cell of a partition into $\lceil L^B\rceil$ equal intervals of length $H$, for fixed $B\ge0$, open left and closed right. In a cell write $M(E)=\sum_{n\in E} b_n$. Use the following disjoint classes, with all factors distinct primes strictly above $x^\nu$:

1. $\mathcal P$ consists of primes.
2. $\mathcal C$ consists of products of three primes, each $<\sqrt{x}/2$.
3. $\mathcal F$ consists of products of five primes, every pair having product $<\sqrt{x}/2$.

All pairs in $\mathcal C$ and all triples in $\mathcal F$ have product $>\sqrt x$. Write $M_d(E)$ for the mass of multiples of $d$ in $E$. For every singleton or pair divisor $d$ of elements of $\mathcal F$, and each singleton from $\mathcal C$, let $\mathcal U_d$ be the products $d q$ in the cell with $q$ prime $>\sqrt x$. All these classes are disjoint from the first three and from one another: the unique prime above the square root identifies $d$. Also $d<\sqrt x/2$ ensures the lower bound on $q$ automatically.

Start with $b$, and add the following signed changes, each distributed proportionally to $b$ within its class. Put
\[
 t=\frac{M(\mathcal P)-2M(\mathcal C)}{6M(\mathcal F)}.
\]

| class | total change in that class |
|---|---:|
| $\mathcal P$ | $-M(\mathcal P)$ |
| $\mathcal C$ | $-M(\mathcal C)$ |
| $\mathcal F$ | $t M(\mathcal F)$ |
| $\mathcal U_{pq}$, each unordered pair from $\mathcal F$ | $-t M_{pq}(\mathcal F)$ |
| $\mathcal U_p$, each singleton | $M_p(\mathcal C)+3t M_p(\mathcal F)$ |

The estimates below guarantee denominators, signs and caps, uniformly in each cell. Each pair marginal cancels directly. Each singleton lying in a five-fold product occurs in four pair marginals. Its net coefficient there is $1-4+3=0$; its triple-class contribution cancels separately. For $d=1$ the total change is
\[
 -M(\mathcal P)+(-1+3)M(\mathcal C)+(1-10+15)tM(\mathcal F)=0.
\]
There are no other divisors through $\sqrt x$ on the changed support: for $dq\in\mathcal U_d$ they all divide $d$. There is no change at any integer with a small prime factor.

## 3. Uniform mass estimates at fixed divisors

Measure masses in units $H/L$. For fixed $k$ the limiting measure for $k$ unordered prime factors of log sizes $v_i\ge\nu$ summing to one is
\[
 dV_k=\frac{dv_1\cdots dv_{k-1}}{k!\prod v_i}.
\]
This applies in each cell to the three classes, with inequalities limiting to $\max v_i<1/2$ or $\max_{i<j}(v_i+v_j)<1/2$. A factor two in a cutoff moves that boundary by $O(1/L)$. For a prescribed product $d$ as above write $s=\log(x/d)/L$. For residual products of $j$ primes above $x^\nu$ we need only the upper estimate, except for one prime:
\[
 M(\mathcal U_d)=(1+o(1))\frac{H}{dL s},\qquad
 M_d(\text{class with }j\text{ residual factors})
 \le\frac{H}{dL}\left(\frac{F_j(s)}{j!}+o(1)\right),                 \tag{1}
\]
where $F_1(s)=1_{s\ge\nu}/s$ and $F_j$ is its $j$-fold additive convolution. The second assertion is used for $j\ge2$ after forgetting all upper constraints.

Here is a uniform justification, including short cells. For fixed $d$ and all but the last residual prime, denote their combined product by $m$. Every factor exceeds $x^\nu>y$; hence $m$ is a unit at sieve primes. With $X=x/m\ge x^\nu$ the last variable is a prime in an interval in $(X/2,X]$ of length $H/m$, possibly cut by the inequalities. The inclusion-exclusion brackets and maximal prime-counting Bombieri–Vinogradov argument of [window §3](../scout/ford-window.md) apply with error $O_A(X L^{-A})$ for any fixed $A$, uniformly in $m$ and both endpoints. Indeed the moduli are $x^{o(1)}$, and the reduced classes may vary with $m$. The multiplier after normalization is $1+o(1)$ uniformly, including primes of $N$ beyond $y$. A power $A>B+3$ suffices for this use since the sum of reciprocal products of a fixed number of primes above $x^\nu$ up to $x$ is bounded. The ordinary integral on an interval of length $H/m$ is $(1+O(1/L))H/(m\log X)$, with the same expression an upper bound for a truncated interval.

The remaining prime harmonic sums converge to the log-coordinate integrals by Mertens. Uniformity in the moving boundary $s$ follows by a fixed finite mesh: the densities are bounded on $[\nu,1]$, projected hyperplane boundary strips have volume $O(\text{mesh})$ uniformly in their translates, and the denominator for the final coordinate is bounded away from zero. First let $x$ tend to infinity, then shrink the mesh. This also proves the full-class limits by upper and lower sandwiches for all included inequalities. Ordered sums divided by $j!$ count distinct unordered residual products, with repetitions safely allowed for upper bounds. For the full-class limits the square-divisor error is $O(x^{1-\nu}L^{O(1)})=o(H/L)$.

## 4. Bounds for the compensating densities

Set
\[
 B_3=1-2V_3(\max v_i<1/2),\quad
 U_5=V_5(\max(v_i+v_j)<1/2).
\]
Then $t=B_3/(6U_5)+o(1)$. The [integer enclosure](prime-free-certificate.py) in §5 gives $0<t<2.98$ for all large $x$.

For each pair $d=pq$ one has $s\le .70$. The fraction removed from $\mathcal U_d$ is at most
\[
 t\,s F_3(s)/6+o(1)\le .70 F_3(.70)/2+o(1)<.95.
\]
For a singleton one has $s\le.85$. The fraction added to $\mathcal U_p$ is at most
\[
 s\left(F_2(s)/2+9F_4(s)/24\right)+o(1)
 \le .85\left(F_2(.85)/2+9F_4(.85)/24\right)+o(1)<2 .
\]
In both cases $sF_j(s)$ is nondecreasing since $sF_j(s)=j\int_0^{s-\nu} F_{j-1}(v)\,dv$. The resulting weights therefore lie in $[0,3.98b_n]$.

## 5. Certificate for the five-fold class

Use $I_5=F_5(1)/120$, $J=2\int R\,dV_5$ where $R$ counts pairs above half. The edges have no disjoint pair and no triangle since the two unused coordinates in a triangle would sum to less than $1/4$. For $j\ge2$ each choice of $j$ edges therefore has a unique common center. Put $T_j=\int\binom Rj\,dV_5$. Then
\[
 U_5=I_5-J/2+T_2-T_3+T_4 .
\]
The [star bounds](triple-deformation.md) apply. With center $c$, $b=\max(\nu,1/2-c)$, $d_j=(1-c-jb-(4-j)\nu)_+$, the extra lower bound is
\[
 T_2\ge\int_{1/4}^{1-4\nu}
       \frac{d_2^3}{24c((1-c)/4)^4}\,dc
\]
by AM–GM on the four leaves and $5\binom42/(6\cdot5!)=1/24$. For two large edges adding their inequalities gives $c>2\nu>1/4$. Terms of zero volume or boundary equality have no effect. Apply the same upper bound for $T_3$ and lower bound for $T_4$ as in the deformation. The integer code uses 600,000 cells and scale $10^{15}$. The relevant outward comparisons (not equality assertions) are

| quantity | rigorous comparison |
|---|---:|
| $B_3$ | $(.06339235,.06344487)$ |
| $U_5$ | $>.00358369$ |
| $B_3/(6U_5)$ | $<2.951$ |
| $.70 F_3(.70)/2$ | $<.947$ |
| $.85(F_2(.85)/2+9F_4(.85)/24)$ | $<1.990$ |

At an interior mesh node use the bound from the cell on the right by continuity of $F_j$ for $j\ge2$. The constants have strict room for the vanishing uniform errors in §3.

## 6. Maximal sums and exact log-height sparsification

For each fixed desired power $A$ take $B>A+5$. For an arbitrary subinterval, full cells cancel for every $d\le\sqrt x$ and at most two boundary cells remain. The discrepancy summed over all $d$ is
\[
 \ll L \sum_{d\le\sqrt x}(xL^{-B}/d+1)\ll xL^{2-B}+L\sqrt x .
\]
A slow diagonal choice of the integer $B$ tending to infinity therefore gives all fixed log savings simultaneously, with exact identities on the full interval. For example choose increasing thresholds after which the uniform estimates for each fixed $B$ hold and also $L^B\le x^{1/10}$.

For a separate log-height version, independently replace $a_n^\star$ by $P_n^\star=\log(N-n)/S$ with probability $a_n^\star/P_n^\star$ and by zero otherwise. This probability is at most one for large $x$ since the model prefactor before division by $S$ is $O(\log y)$. These simulated data remain zero at every prime and on the small-prime obstructions to $N-n$. They need not be real primes. Hoeffding and a union bound over $d$ and all integer endpoints give, with probability tending to one, centered interval errors $O(L^2\sqrt{x/d})$ simultaneously. Their sum over $d\le\sqrt{x}$ is $O(x^{3/4}L^2)$. On each fixed rough polytope the centered total is $o(\Pi)$ with high probability. Simultaneous convergence follows by taking the countably many rational boxes for all fixed dimensions and exponent floors, then squeezing arbitrary fixed polytopes by finite unions; the unrounded masses have a bounded-density majorant on each such region by the model estimate and the cap.

For every fixed $0<\sigma<\nu$, intervals and signs, consider
\[
 \sum_{x^\sigma\le m\le x^\nu,\ x/2<mr\le x}
      \xi_m\gamma_r\,(\text{rounded weight at }mr-b_{mr}),
 \qquad |\xi_m|\le\tau(m),\quad|\gamma_r|\le\tau(r).
\]
This is centered since $a^\star_{mr}=b_{mr}$. For real weights the supremum is attained at the endpoints of each coefficient interval, and complex weights cost at most four real tests. Group by the integer $n=mr$: each independent summand is bounded by $x^{o(1)}$ including all representations, by the divisor bound. At threshold $x^{1-\sigma/4}$ the failure probability for one test is at most $2\exp(-x^{1-\sigma/2-o(1)})$. The number of tests including interval endpoints is at most $\exp(O(x^\nu+x^{1-\sigma}+\log x))$, so all pass with probability tending to one. Impose success on increasing finite lists of rational boxes and exponents by a diagonal choice, using smaller rational $\sigma$ for intermediate cutoffs. This proves compatibility with arbitrary fixed logarithmic savings in the indicated Type II tests. This probabilistic step does not preserve pointwise domination by $3.98b_n$ or exact Type I equality; those properties belong to the original nonnegative version.

The obstruction leaves a short gap between the purely input-based exponent $0.15$ and the [positive test at $0.1511$](triple-deformation.md). It does not assert a universal limit on exponent ranges for the actual primes. A method able to distinguish this comparison may use genuine extra arithmetic structure.
