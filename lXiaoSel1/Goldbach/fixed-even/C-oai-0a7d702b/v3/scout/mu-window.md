# A Möbius boundary below exponent 0.1515

12 December 2026. Paper deduction building on [the short divisor window](ford-window.md) and its [independent audit](audit-ford-window.md). The new input is a uniform **upper** estimate on the mass of reflected primes over products of five large primes. The least-prime boundary estimate itself remains open. There is no GRH, Elliott–Halberstam or global parity hypothesis in the reduction.

## 1. Statement

Use
\[
 N\ \text{even},\quad x=N/2,\quad L=\log x,\quad \Pi=x/(2L),\quad
 \nu=0.1515,\quad 0<\varepsilon<10^{-4},\quad
 z=x^{\nu-2\varepsilon},\quad D=x^{1/2-\varepsilon},\quad Y=x^{1/2-2\varepsilon}.
\]
Throughout, $x/2<n\le x$. For an integer $d$, let $d_+$ be the full part with prime factors at least $z$, including multiplicity. Retain $a_n=P(N-n)/S$, $b_n=P^\sharp(N-n)/S$, $w_n=a_n-b_n$ of [the short window, §1](ford-window.md), with $P$ the prime log weight, $P^\sharp$ the Cramér weight of cutoff $\exp(L^{1/10})$ and $S$ the binary singular series. Define
\[
 \lambda(d)=\mu(d)1_{d_+\le Y},\qquad H(n)=\sum_{\substack{d\mid n\\d\le D}}\lambda(d),
\]
and
\[
 \mathcal M_\varepsilon(N)=
 \sum_{\substack{x/2<n\le x\\ p=P^-(n)<z}}
 w_n\sum_{\substack{d\mid n,\ p\nmid d\\ D/p<d\le D\\d_+\le Y}}\mu(d).     \tag{1}
\]
Here $P^-(n)$ is the least prime factor. There are no prime $n$ in (1), only $pd>D$, with $d>x^{0.3485+\varepsilon}$ and $pd<x^{0.6515}$. The estimate is
\[
 \boxed{\displaystyle
 \sum_{x/2<p\le x}a_p
    \ge (C-K\varepsilon-o_\varepsilon(1))\Pi-\mathcal M_\varepsilon(N),
       \qquad 0.001870232\le C\le0.002049217 .}                        \tag{2}
\]
Here $K$ is absolute and the left side sums over primes. In particular a miss forces $\mathcal M_\varepsilon(N)\ge0.0017\Pi$ for every sufficiently small fixed $\varepsilon$ and all sufficiently large $N$ depending on it. An upper bound of $0.0016\Pi$ on every sufficiently large candidate miss for one such fixed $\varepsilon$ would suffice.

A stronger sufficient hypothesis is
\[
 \sup_{|\xi_m|\le\tau(m),\,|\kappa_r|\le\tau(r)}
 \left|\sum_{\substack{x^\varepsilon\le m<x^{0.1515-\varepsilon}\\x/2<mr\le x}}
        \xi_m\kappa_r w_{mr}\right|=o_\varepsilon(x/L^4).                \tag{3}
\]
The proof below also specifies a much smaller collection of separated weights sufficient for this implication. The unproved input is a statement for the actual fixed $N$, with its local model.

The abstract prime-free examples at larger Type II exponents in [Ford–Maynard, Theorem 2.7(c)](https://arxiv.org/pdf/2407.14368v1#page=8) are compatible with (2). Their abstract hypotheses do not include the polytope upper bound proved in §2 for this prime sequence. [Aquila, §7.2](https://hexagonmath.org/pdf/2611.00798v1#page=31) suggests adding a global parity constraint to the vector weights. Instead we pay explicitly for the five-factor region where the uncorrected divisor weight has the wrong sign. No claim of priority is made.

## 2. A fourfold upper bound on each fixed factor region

For squarefree $n=p_1\cdots p_k$ put $t_i=\log p_i/\log n$ with the primes in arbitrary order. Let $U$ be a fixed symmetric finite union of polytopes on $\sum_i t_i=1$ with $t_i\ge0.15$. For fixed $k\ge2$ put
\[
             V(U)=\frac1{k!}\int_U \frac{dt_1\cdots dt_{k-1}}{t_1\cdots t_k}.
\]
We claim
\[
 \sum_{\substack{n\ \rm squarefree,\ \Omega(n)=k\\t\in U}}
    a_n\le (4V(U)+o_U(1))\Pi,\qquad
 \sum_{\substack{n\ \rm squarefree,\ \Omega(n)=k\\t\in U}}
    b_n=(V(U)+o_U(1))\Pi.                                               \tag{4}
\]
These estimates extend to fixed nonnegative step functions on the indicated polytopes by addition. The model formula is [the short window, (6)](ford-window.md) with $0.15$ replacing $0.16$ and the auxiliary lower cutoff $0.14$ replacing $0.15$. The same proof applies since every factor still exceeds $x^{0.14}$. The unweighted count is $(V(U)+o_U(1))\Pi$ as well.

### 2.1. Distribution of the products

For the upper estimate count ordered tuples and allow repetitions. Use a grid of multiplicative intervals of ratio $1+1/L$ for each prime, keeping every product box meeting the requested domain. Each interval is half open, with endpoints chosen consistently to count each tuple once. The number of boxes is $L^{O_k(1)}$. Their union lies in a relative $O_k(1/L)$ enlargement of $(x/2,x]$ and an $O_k(1/L)$ neighborhood of $U$ in log coordinates. If $X$ denotes the number of ordered tuples in this union, then
\[
                         X\le (k! V(U)+o_U(1))\Pi.
\]
Indeed the PNT and harmonic integration proof of [the short window, §3](ford-window.md) bounds the enlarged region from above by first fixing an arbitrarily small enlargement, then shrinking it. Repetitions cost $O(x^{1-0.14} L^{O(1)})$. Every factor in any retained box exceeds $x^{0.14}$.

Write $c_n$ for the nonnegative multiplicity in this union. Fix $0<\delta<1/10$, $D_0=x^{1/2-\delta}$. For each fixed $A>0$,
\[
 \sum_{d\le D_0}\max_{(b,d)=1}
 \left|\sum_{n\equiv b\bmod d}c_n-\frac X{\varphi(d)}\right|
                      \ll_{\delta,A,k} x L^{-A}.                       \tag{5}
\]
Here the $n$ sums use the full enlarged boxes. We include the details to check uniformity in the moving residue and the shape of the support.

In each product box group the first prime and the remaining $k-1$ primes into two coefficient arrays $\alpha_u,\beta_v$ of scales $U_1,U_2$ with $U_1U_2\asymp x$, $x^{0.14}\ll U_i\ll x^{0.86}$. Each coefficient is bounded in terms of $k$, by unique factorization, and the squared norms are $O_k(U_i)$. By character orthogonality, after separating the principal character it suffices to bound
\[
 \sum_{d\le D_0}\frac1{\varphi(d)}
   \sum_{\chi\bmod d,\ \chi\ne\chi_0}
       \left|\sum_u\alpha_u\chi(u)\right|
       \left|\sum_v\beta_v\chi(v)\right| .
\]
Write $d=r h$ with $r>1$ the primitive conductor, and impose $(u,h)=(v,h)=1$ in the two primitive sums. Use $1/\varphi(rh)\le1/(\varphi(r)\varphi(h))$.

For each fixed $h$ and $r\sim R$ with $R\ge L^B$, Cauchy and the multiplicative large sieve for primitive characters bound the sum before the $1/\varphi(h)$ factor by
\[
 \ll_k \frac{\sqrt{U_1U_2}}R
          \sqrt{(U_1+R^2)(U_2+R^2)}
 \ll_k x/R+\sqrt{x U_1}+\sqrt{x U_2}+R\sqrt{x}.
\]
The restriction $r h\le D_0$ can be discarded after Cauchy within each dyad. The primitive large sieve is applied to arrays restricted by $h$ only. Since $R\le D_0$, the last three terms save a fixed power of $x$. The sum of $1/\varphi(h)$ is $O(L)$, and $B$ can be chosen as large as necessary to pay for the dyads and boxes. For $1<r\le L^B$ the Siegel–Walfisz theorem on the first prime, at both endpoints of its interval, saves any prescribed logarithmic power. Excluding primes dividing $h$ costs $O(L)$ terms, negligible relative to $U_1$. Trivial bounds on the other array and the remaining $O(L^B)$ conductor sum suffice.

The principal character gives $\sum_{(n,d)=1} c_n/\varphi(d)$. Replacing its numerator by $X$ costs at most
\[
 \sum_n c_n \sum_{\ell\mid n,\ \ell\ \rm prime}
          \sum_{\substack{d\le D_0\\\ell\mid d}}\frac1{\varphi(d)}
       \ll_k X L x^{-0.14},
\]
using $\varphi(\ell m)\ge(\ell-1)\varphi(m)$. This proves (5).


### 2.2. Sieve the reflected value

Use the dimension-one upper linear sieve on the multiset of $N-n$ with multiplicities $c_n$. Take sieve primes $\ell<D_0$ not dividing $N$, with local fractions $1/(\ell-1)$. The dimension condition follows from Mertens' product formula for odd primes, since removing primes from the product of inverse local survival factors only decreases it. The prime 2 is absent. For squarefree $d<D_0$ composed of sieve primes, the fraction is $1/\varphi(d)$, and the residue $n\equiv N\bmod d$ is reduced. The sum of the absolute remainders is bounded by (5).

In detail, use the upper weights with modulus support $d<D_0$ and absolute value at most one, with sieve parameter $s=\log D_0/\log D_0=1$. The needed forms are Iwaniec, *A new form of the error term in the linear sieve*, (1), (3), Lemmas 2 and 3, printed pp. 308–311, 313. The upper main factor is $F(1)=2e^\gamma$. Every prime $N-n$ counted in the original region survives the sieve. Its unweighted count with ordered multiplicities is at most
\[
 X(2e^\gamma+o(1))\prod_{\substack{\ell<D_0\\\ell\nmid N}}
       \left(1-\frac1{\ell-1}\right)+O_{\delta,k,A}(x L^{-A}).
\]
The product equals $(1+o(1))S e^{-\gamma}/\log D_0$. Indeed its ratio to the Mertens product over all primes below $D_0$ is the truncated Euler product for $S$, and the tail from primes dividing $N$ is $O(L/D_0)$ in the logarithm. Thus multiplying by the upper weight $(L+O(1))/S$ and dividing by $k!$ gives at most
\[
           \left(\frac{2}{1/2-\delta}V(U)+o_{\delta,U}(1)\right)\Pi.
\]
Take the limsup in $x$ first and then $\delta\downarrow0$. This proves (4) uniformly for the even integers $N$ in question. In particular one need not estimate a prime-pair correlation pointwise after freezing all but one of the factors of $n$.

## 3. Which products cost mass

By [the short window, §2, (4)](ford-window.md), $\sum_n w_n H(n)=o_\varepsilon(\Pi)$ since $|\lambda(d)|\le1$. For $p=P^-(n)<z$ and $p\nmid d$ one has $\lambda(pd)=-\lambda(d)$. The terms indexed by $d,pd$ cancel unless $D/p<d\le D$, and terms with $p^2$ vanish. As $H(p)=1$ for prime arguments in the original interval and $\sum_p b_p\sim\Pi$ by [the short window, (6)](ford-window.md), this gives
\[
 \sum_p a_p
  =\Pi-\mathcal M_\varepsilon(N)
     -\sum_{\substack{n\ \mathrm{composite}\\P^-(n)\ge z}}w_n H(n)
     +o_\varepsilon(\Pi).                                             \tag{6}
\]

There are at most six factors, counting multiplicity, on this rough support. Repetitions cost $o(\Pi)$ by the square-divisor estimate and $|H|\le64$. Exclude bands of width $10\varepsilon$ about $t_i=\nu$ and $t_A=1/2$ for every nonempty proper subset $A$ of indices, where $t_A=\sum_{i\in A}t_i$. Their cost is $O(\varepsilon\Pi)+o_\varepsilon(\Pi)$ by (4) and the bounded simplex density on $t_i\ge0.15$, also when filling back the corresponding limiting regions. All rough factors here have $t_i\ge0.15$. Outside those bands the rough cutoff agrees with $t_i\ge\nu$ and the divisor threshold with $t_A<1/2$, since $|\log n-L|\le\log 2$ and $Y<D$. Thus
\[
                       H(n)=\sum_{A\subseteq[k]}(-1)^{|A|}1_{t_A<1/2}.
\]
For $k=2,4,6$ the sum is zero. Exactly one member of each complementary pair contributes, the signs of the two agree, and the sum without the threshold is zero. For $k=3$ it is $-2$ when all components are below $1/2$ and zero otherwise. For $k=5$ let $R$ count pairs whose sum is above $1/2$. All singletons are below $1/2$. The pairs below $1/2$ contribute $10-R$, and the triples below it contribute $-R$, giving
\[
                    H=6-2R,\qquad H_+\le 6-\tfrac32R.                 \tag{7}
\]
Indeed no two of these $R$ pairs are disjoint. If they all meet at one vertex there are at most four. Otherwise two intersecting pairs and a pair avoiding their common vertex form a triangle, and all pairs must belong to the triangle. Hence $R\le4$, proving (7).

Write $dV_k=dt_1\cdots dt_{k-1}/(k!\prod_i t_i)$ on $\sum t_i=1,\ t_i\ge\nu$. Define
\[
 B_3=1-2\int_{\max t_i<1/2}dV_3,\qquad I_5=\int dV_5,\qquad J=2\int R\,dV_5.
\]
In (6) use $-w_n H(n)\ge b_n H(n)-a_n H(n)_+$. The model terms are evaluated by (4), and the upper estimate in (4) on the five-factor region bounds the cost from $a_n$ by $4(6I_5-3J/4)\Pi$ up to the stated band and limiting errors. No three-factor cost from $a_n$ is needed. Thus the constant in (2) is
\[
              C=B_3+6I_5-J-4(6I_5-3J/4)=B_3-18I_5+2J.                \tag{8}
\]

## 4. Arithmetic enclosure

As in [the short window, §5](ford-window.md), let $F_k(t)$ integrate $1/\prod_i t_i$ in projection measure on $\sum_i t_i=t,\ t_i\ge\nu$, with zero value below $k\nu$. Above the threshold $F_1(t)=1/t$ and $F_k(t)=(k/t)\int_0^{t-\nu}F_{k-1}(u)\,du$ for $k\ge2$. Symmetry and the decomposition into a pair and its complement give
\[
 \begin{aligned}
 B_3&=1-F_3(1)/3+\int_{2\nu}^{1/2}F_2(t)F_1(1-t)\,dt,\\
 I_5&=F_5(1)/120,\\
 J&=\tfrac16\int_{1/2}^{1-3\nu}F_2(t)F_3(1-t)\,dt .
 \end{aligned}
\]
The factor $1/6$ is $2\binom52/5!$. In $B_3$ the three ways to have a component above $1/2$ are disjoint.

The [integer interval calculation](mu-interval.py), SHA-256 5F1B4F403B2C9361C4B61A08DA6134DB9D16D753F4C42A7761C335558CE999F4, uses $M=200000$ cells and scale $K_0=10^{14}$, with $a_0=M\nu=30300$. On cell $i\ge a_0$ the initial scaled bounds are $\lfloor K_0 M/(i+1)\rfloor,\lceil K_0M/i\rceil$, with zero below. From bounds $l_j,u_j$ on the preceding layer it computes
\[
 \left\lfloor\frac{k}{i+1}\sum_{j<i-a_0}l_j\right\rfloor,\qquad
 \left\lceil\frac{k}{i}\sum_{j\le i-a_0}u_j\right\rceil .
\]
These follow by using each endpoint of the integration range and the opposite endpoint for $1/t$. At $t=1$ take the full sums through $M-1-a_0$ times $k/(M K_0)$. The cross integrals multiply corresponding bounds on cells $i$ and $M-1-i$ and divide the sum by $M K_0^2$. The rational outputs rounded outwards in units $10^{-9}$ are

| term | lower | upper |
|---|---:|---:|
| $B_3$ | 71750047 | 71903677 |
| $I_5$ | 4109880 | 4111116 |
| $J$ | 2060132 | 2061697 |
| $C$ | 1870232 | 2049217 |

The last row uses the unrounded intervals in (8). This is a paper and integer arithmetic check.

## 5. A short Type II sufficient input

Let $n_-$ be the full part with prime factors below $z$. As in [the short window, §6](ford-window.md), $H(n)=0$ for $1<n_-<x^\varepsilon$, because $Y x^\varepsilon=D$ and the full sum of $\mu$ over divisors of $n_-$ is zero. Thus (1) equals $\sum_{n_-\ge x^\varepsilon}w_n H(n)$. Take the first prefix $m$ of the nondecreasing prime factors of $n$ reaching $x^\varepsilon$, and put $r=n/m$. This is uniquely characterized by
\[
 x^\varepsilon\le m<x^{\nu-\varepsilon},\quad P^+(m)<z,\quad
 m/P^+(m)<x^\varepsilon,\quad P^+(m)\le P^-(r),
\]
where $P^+$ denotes the greatest prime factor and $P^-(1)=\infty$. Then
\[
 H(mr)=\sum_{\substack{d_1\mid m,\ d_2\mid r\\
             P^+(m)<P^-(d_2),\ d_1\le \lfloor D/d_2\rfloor}}
                \mu(d_1)\lambda(d_2).
\]
The only possible shared prime of $m,r$ is $P^+(m)$, and any divisor using it with nonzero coefficient uses it just once, assigned to the $m$ side. All divisors of $m$ have only small primes. This proves the displayed separation including at repeated factors. Use the three Fourier comparisons of [the short window, §6](ford-window.md) for $P^+(m)\le P^-(r)$, $P^+(m)<P^-(d_2)$ and $d_1\le \lfloor D/d_2\rfloor$. Each costs $O(L)$ in the sum of absolute Fourier coefficients, and each resulting left or right weight is bounded by the corresponding divisor function. Hence (1) is bounded in modulus by $O(L^3)$ times the supremum in (3). This proves the sufficient implication. The required cancellation for fixed $N$ remains unproved.
