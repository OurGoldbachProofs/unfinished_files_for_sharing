# A signed least-prime window below exponent 0.1663

12 December 2026. Paper deduction following the [live source search](live-exploration.md). No GRH or ratios estimate is used. The one-sided bound on the resulting signed sum is **open**.

## 1. Criterion

Let $N$ be sufficiently large and even, $x=N/2$, $L=\log x$, $\Pi=x/(2L)$, $\nu=1663/10000$, and $0<\varepsilon<10^{-3}$ fixed. Put
\[
 z=x^{\nu-2\varepsilon},\qquad D=x^{1/2-\varepsilon},\qquad
 Y=x^{1/2-2\varepsilon},\qquad Z=x^{(1-\nu)/2}.
\]
Throughout the argument $x/2<n\le x$. Write
\[
 S=S(N)=2\prod_{\ell>2}(1-(\ell-1)^{-2})
          \prod_{\ell\mid N,\ \ell>2}\frac{\ell-1}{\ell-2},
\quad P(t)=1_{t\ {\rm prime}}\log t,\quad
 P^\sharp(t)=C_y 1_{(t,\prod_{\ell<y}\ell)=1},
 \quad C_y=\prod_{\ell<y}(1-1/\ell)^{-1},\quad y=\exp(L^{1/10}).
\]
Letters $\ell,p$ denote primes. Define
\[
           a_n=P(N-n)/S,\qquad b_n=P^\sharp(N-n)/S,\qquad w_n=a_n-b_n.
\]
This $w_n$ is a signed prime-model difference, distinct from the C4 Selberg weight. Write $d=d_-d_+$ with prime factors of $d_-$ below $z$ and those of $d_+$ at least $z$, including multiplicity. Define
\[
 g(h)=
 \begin{cases}
 1 & h=1,\\
 -1 & h\le Y,\ \Omega(h)\in\{1,3\},\\
 1 & Z<h\le Y,\ \Omega(h)=2,\\
 0 & \text{otherwise},
 \end{cases}
 \qquad \lambda(d)=\mu(d_-)\,g(d_+),\qquad
 H(n)=\sum_{\substack{d\mid n\\d\le D}}\lambda(d).
\]
The one remaining sum is
\[
 \boxed{\displaystyle
 \mathcal T_\varepsilon(N)=
 \sum_{\substack{x/2<n\le x\\p=P^-(n)<z}}
 w_n
 \sum_{\substack{d\mid n,\ p\nmid d\\D/p<d\le D}}\lambda(d).}              \tag{1}
\]
Its support contains **no prime $n$**. Every inner divisor exceeds $x^{1/2-\nu+\varepsilon}$, and $D<pd\le Dz<x^{0.6663}$. No freely chosen weight or absolute value occurs in (1).

There is an absolute constant $K$ such that
\[
 \frac{1}{S}\sum_{\substack{x/2<p\le x}}P(N-p)
       \ \ge\ \big(C-K\varepsilon-o_\varepsilon(1)\big)\Pi
                     -\mathcal T_\varepsilon(N),\qquad
            0.001060188\le C\le0.001211902 .                            \tag{2}
\]
A miss therefore forces $\mathcal T_\varepsilon(N)\ge0.001\Pi$ for every sufficiently small fixed $\varepsilon$ and all sufficiently large $N$ depending on it. An upper bound $\mathcal T_\varepsilon(N)\le0.0009\Pi$ at one such fixed $\varepsilon$, even only on candidate misses, would suffice. Neither the small divisor window nor the coefficient calculation gives this upper bound.

For a stronger sufficient criterion with familiar coefficients, §6 proves that (1) is $o_\varepsilon(\Pi)$ if
\[
 \sup_{\substack{|\xi_m|\le\tau(m)\\|\kappa_r|\le\tau(r)}}
 \left|\sum_{\substack{x^\varepsilon\le m<x^{\nu-\varepsilon}\\ x/2<mr\le x}}
       \xi_m\kappa_r w_{mr}\right|=o_\varepsilon(x/L^4).                 \tag{3}
\]
In fact it is enough to consider the specific separated coefficients described there. This implication is also conditional.

### Source and changes

The vector coefficients come from [Ford and Maynard, arXiv:2407.14368v1, (8.5), pp. 65–66](https://arxiv.org/pdf/2407.14368v1#page=65), also [the authors' PDF](https://www.ford126.web.illinois.edu/wwwpapers/prime-producing-sieves.pdf#page=65). The original paper treats an abstract sequence and states a bounded-sequence criterion at $\nu=0.1663$ in Theorem 2.7(b). The divisor bound (4.1) for that criterion is unavailable here. In [the proof of Theorem 8.2 p. 63](https://arxiv.org/pdf/2407.14368v1#page=63) the pointwise bound controls a thin residual region. We control all thin **subset-sum** regions by a two-root sieve. Working with the fixed scale $x$ and the cutoffs above leaves a single signed boundary sum, proved directly below. We use neither the abstract Type II transfer nor the manuscript's numerical integration.

## 2. What the distribution theorem pays for

We use the ordinary [maximal Bombieri–Vinogradov theorem, Theorem 1.1 p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3). In particular, for every fixed $A>0$,
\[
                  \sum_{d\le D}\left|\sum_{d\mid n}w_n\right|
                          \ll_{\varepsilon,A} x L^{-A}.                \tag{4}
\]
The inner range here and below is $x/2<n\le x$. For $(N,d)=1$ use the maximal theorem on $N-n\equiv N\bmod d$ and $N-n\in [x,3x/2)$. Prime powers cost $O(\sqrt{x}L^2)$ per modulus. For the model, omit primes dividing $d$ and apply the alternating inclusion-exclusion brackets through degrees $j-1,j$ for even $j\asymp_A\log L$ sufficiently large. Every retained product is at most $y^j=x^{o(1)}$. Endpoint errors cost $x^{o(1)}$ per modulus and the density gap before normalization is at most $(\exp(1)\sum_{\ell<y}1/\ell\,/j)^j$. The normalized density is
$\prod_{\ell\mid d,\ell<y}(1-1/\ell)^{-1}=(d/\varphi(d))(1+O(L/y))$.
Thus both models have main term $(x/2)/\varphi(d)$ before division by $S$. In a nonreduced class $P$ vanishes since $N-n\ge x>d$. The small-prime model also vanishes unless every common prime is at least $y$. The harmonic cost of those moduli is
$\ll L\sum_{\ell\mid N,\ell\ge y}1/\ell\ll L^2/y$,
which suffices. This proves (4), whence $\sum_n w_n H(n)\ll_{\varepsilon,A}xL^{-A}$.

If $p=P^-(n)<z$, only divisors with $p$-adic order zero or one have nonzero coefficients. For $p\nmid d$, $\lambda(pd)=-\lambda(d)$. Pair the terms $d,pd$ for $d\mid n$, $p\nmid d$. They cancel unless $D/p<d\le D$. This proves the exact formula (1) for the contribution of all $n$ having a factor below $z$. For a prime $n$, $H(n)=1$. Thus
\[
 \sum_p a_p=\sum_p b_p-\mathcal T_\varepsilon(N)
          -\sum_{\substack{n\ \mathrm{composite}\\P^-(n)\ge z}}
            w_n H(n)+o_\varepsilon(\Pi).                               \tag{5}
\]

## 3. Rough products at a fixed even integer

The following two facts suffice. For squarefree $n=p_1\cdots p_k$ with every $p_i\ge z$, write $t_i=\log p_i/\log n$ and $t_A=\sum_{i\in A}t_i$. Here $1\le k\le6$. The order of the factors is arbitrary when testing a symmetric function. On $\sum t_i=1$, use projection measure $dt=dt_1\cdots dt_{k-1}$.

**Model.** For any fixed symmetric finite union of polytopes $U$ on this simplex with all $t_i\ge0.16$,
\[
 \sum_{\substack{n\ \mathrm{squarefree},\ \Omega(n)=k\\(t_1,\ldots,t_k)\in U}}
           b_n
    =\frac{\Pi}{k!}\int_U\frac{dt}{t_1\cdots t_k}+o_U(\Pi).               \tag{6}
\]
For $k=1$ the singleton has mass one, giving $\sum_p b_p\sim\Pi$. Here the conditions in (6) specify the prime ranges by $U$, so the formula does not impose a further cutoff at $z$.

To prove (6), first count ordered factors and fix all but the last prime $r$, writing $n=h r$. The conditions on $r$ are a bounded number of intervals, since each linear inequality on the $t_i$ becomes affine in $\log r$ after multiplication by $\log(hr)$. We may first allow repeated primes, costing $O(x^{1-0.15}L^{O(1)})$ overall by the square-divisor bound. All the primes exceed $x^{0.15}$, and only $X=x/h\ge x^{0.15}$ need be considered. At primes $\ell<y$ dividing $N$, $N-hr$ is automatically nonzero modulo $\ell$. At each other prime $\ell<y$ it avoids one residue exactly when $r\not\equiv Nh^{-1}\bmod\ell$. Use the same alternating brackets on these latter primes and maximal Bombieri–Vinogradov for prime counting at scale $X$. Each retained progression is reduced with modulus $\le x^{o(1)}<X^{1/3}$. The error including the model prefactor is $\ll_A X L^{-A}$ with any fixed $A$ by choosing the bracket order sufficiently large. The factor on the unrestricted prime count is
\[
 \frac{C_y}S\prod_{\ell<y,\ell\nmid N}(1-1/(\ell-1))
          =1+o(1)
\]
by the Euler product for $S$, with a tail $O(L/y)$ from the prime factors of $N$. Summing costs $\sum_h1/h\ll1$ by the prime harmonic sum over $[x^{0.15},x]$ with at most five factors. This leaves the ordinary count of ordered products.

For that count take $u_i=\log p_i/L$ for $i<k$. The last prime runs through $(x/(2h),x/h]$ with count
$(1+o(1))\Pi/(h(1-\sum_{i<k}u_i))$
uniformly when $1-\sum_{i<k}u_i\ge0.15$. Its normalized exponent differs from $1-\sum_{i<k}u_i$ by $O(1/L)$ and the others differ from $u_i$ by the same order. Sandwich the polytope by fixed neighborhoods of the interior and closure, then shrink their boundary strips. The measures $\sum_{x^{0.15}\le p\le x}p^{-1}\delta_{\log p/L}$ converge to $du/u$ there by Mertens' formula. Boundaries in the simplex have zero projection measure, and sets of lower dimension contribute $o(\Pi)$ by the upper sandwich. This proves (6) after division by $k!$.

**Thin regions.** For a nonempty proper subset $A$ of $\{1,\ldots,k\}$, any fixed $v$ and fixed $c>0$, the sum of $a_n+b_n$ over such products with every $t_i\ge0.16$ and $|t_A-v|\le c\varepsilon$ is
\[
                      O_c(\varepsilon\Pi)+o_{\varepsilon,c}(\Pi).       \tag{7}
\]
For $b_n$ apply (6) to the symmetrization, whose volume is $O_c(\varepsilon)$. For $a_n$ choose a variable prime $r$ from outside $A$ and write $n=h r$. Fix the other factors. If $(h,N)>1$, no prime $N-hr\ge x>h$ is possible. Otherwise apply the two-root sieve of [the rough-graph note (6)](rough-prime-graphs.md) to $r,N-hr$ in the interval above. The extra Euler factors from $h$ are bounded, so the count is $\ll S x/(hL^2)$. Multiplication by $O(L/S)$ leaves $O(\Pi/h)$. In the harmonic sum over $h$, fix all factors except one in $A$. Its exponent normalized by $L$ lies in an interval of length $2c\varepsilon+O(1/L)$ by replacing $\log n$ with $L$, and is bounded below by $0.15$. Its harmonic weight is $O_c(\varepsilon+1/L)$ by Mertens' estimate. The other factors cost $O(1)$. This proves (7) with constants uniform as $\varepsilon\downarrow0$.

## 4. The sign on rough composites

On $P^-(n)\ge z$, the divisor cutoff in $H(n)$ is redundant because $Y<D$. Repeated factors cost $o_\varepsilon(\Pi)$ even with $|H(n)|\le 2^6$, by the square-divisor estimate. Remove the bands of width $10\varepsilon$ around
\[
                  t_i=\nu,\qquad t_A=1/2,\qquad t_A=(1-\nu)/2
\]
for all nonempty proper subsets $A$. By (7) the cost is $O(\varepsilon\Pi)+o_\varepsilon(\Pi)$. On what remains the roughness cut agrees with $t_i>\nu$, and all divisor tests agree with their limiting inequalities in normalized coordinates. The changes in thresholds are bounded by $2\varepsilon+O(1/L)$, since $|\log n-L|\le\log2$. Thus $H(n)$ there equals
\[
 B_k(t)=1-\sum_i1_{t_i<1/2}
   +\sum_{i<j}1_{(1-\nu)/2<t_i+t_j<1/2}
   -\sum_{i<j<h}1_{t_i+t_j+t_h<1/2}.                                   \tag{8}
\]
We verify $B_k\le0$ off these bands. Put $b=(1-\nu)/2$, and let $N_b$ be the number of pairs of sum below $b$, $N_+$ the number above $1/2$.

* For $k=2$, $B_2=0$.
* For $k=3$, $B_3=-2$ when all components are below $1/2$. Otherwise the two smaller components have sum below $1/2$ and $B_3$ is minus the indicator that their sum is below $b$.
* For $k=4$, the counts of singletons and triples below $1/2$ add to four. Precisely three pairs have sum below $1/2$, giving $B_4=-N_b$.
* For $k=5$ every component is below $1/2$. A triple below $1/2$ complements a pair above it. Therefore $B_5=6-N_b-2N_+$. Order the components increasingly. Either $t_2+t_5\le b$ or $t_3+t_4\le b$, because the sum of the four largest is at most $1-\nu=2b$. The first case gives at least seven pairs below $b$, the second at least six. Hence $B_5\le0$.
* For $k=6$, every pair has sum at most $1-4\nu<b$ and the complementary triples give exactly ten below $1/2$. Thus $B_6=-15$.

Since $a_n\ge0$, equation (5) and the sign show that the contribution of good rough composites to the lower bound is at least $\sum b_n B_k(t)$. Use (6) and (7) to fill back the thin regions in the limiting integral. This proves (2) with
\[
 C=1+\sum_{k=3}^6 I_k,\qquad
 I_k=\frac1{k!}\int_{\substack{t_i\ge\nu\\\sum t_i=1}}
             B_k(t)\frac{dt}{\prod_i t_i}.                              \tag{9}
\]

## 5. Enclosing the constant without a numerical integration assumption

Let $F_k(t)$ be the integral of $1/\prod_i t_i$ on $t_i\ge\nu,\sum t_i=t$, with projection measure and $F_k=0$ below $k\nu$. Then $F_1(t)=1/t$ above $\nu$ and, by multiplying the integrand by $\sum t_i=t$ and using symmetry,
\[
                     F_k(t)=\frac{k}{t}\int_0^{t-\nu} F_{k-1}(u)\,du
                                           \qquad(t\ge k\nu).
\]
Write $J_{ij}(a,b)=\int_a^b F_i(t)F_j(1-t)\,dt$. This is the integral over all ordered components before sorting when a particular group of $i$ components has sum in $[a,b]$. Directly from the counts in §4 and symmetry,
\[
 \begin{aligned}
 I_3&=-F_3(1)/3+J_{21}(2\nu,1/2)-J_{21}(2\nu,b)/2,\\
 I_4&=-J_{22}(2\nu,b)/4,\\
 I_5&=F_5(1)/20-J_{23}(2\nu,b)/12-J_{23}(1/2,1-3\nu)/6,\\
 I_6&=-F_6(1)/48 .
 \end{aligned}
\]
For example $I_3$ starts with $-2/3!$ everywhere, adds $2/3!$ for each of the three possible largest components above $1/2$, and subtracts $1/3!$ for each pair below $b$.

The companion [integer calculation](ford-interval.py), SHA-256 91BEED37DDCCDBD7673F2208AA4F0E1B3AA64F3B7F5FE6D901452078353FCA07, uses mesh size $1/M$ with $M=200000$, $a_0=M\nu$ integral, and fixed scale $K_0=10^{14}$. On cell $i$, between $i/M$ and $(i+1)/M$, the first bounds are the floor of $K_0M/(i+1)$ and the ceiling of $K_0M/i$ above the cutoff, zero below. If $l_j,u_j$ are the previous layer's scaled bounds, the next layer at $i\ge a_0$ has bounds
\[
 \left\lfloor\frac{k}{i+1}\sum_{j<i-a_0}l_j\right\rfloor,\qquad
 \left\lceil\frac{k}{i}\sum_{j\le i-a_0}u_j\right\rceil.
\]
This follows from positivity, evaluating the integral limit at each endpoint and bounding $1/t$ at the opposite endpoint. At $t=1$ sum through $j=M-1-a_0$ and multiply by $k/(MK_0)$. Every cross-integral endpoint is on the mesh, so multiply corresponding lower bounds and upper bounds on cells $i,M-1-i$ and divide the sums by $M K_0^2$. All arithmetic is integer or rational. The output, rounded outwards in units $10^{-9}$, is

| term | lower | upper |
|---|---:|---:|
| $I_3$ | -921375306 | -921243185 |
| $I_4$ | -76776583 | -76761609 |
| $I_5$ | -787924 | -783304 |
| $I_6$ | -1 | 0 |
| $C$ | 1060188 | 1211902 |

The final row is rounded after the exact rational additions. This is a reproducible arithmetic check, without formal verification.

## 6. An explicit bilinear sufficient input

Let $n_-$ be the full product, with multiplicity, of prime factors of $n$ below $z$. If $1<n_-<x^\varepsilon$ then $H(n)=0$, since for every nonzero term in the divisor expansion the large part is at most $Y$ and $n_-Y\le D$. The full small-divisor sum is therefore $\sum_{d\mid n_-}\mu(d)=0$. Hence (1) is exactly $\sum_{n_-\ge x^\varepsilon}w_n H(n)$.

For each such $n$, take its prime factors in nondecreasing order and multiply them until first reaching $x^\varepsilon$. The product is $m$, the remaining factor is $r$, and
\[
 x^\varepsilon\le m<x^\varepsilon z=x^{\nu-\varepsilon},\qquad
 P^+(m)<z,\qquad m/P^+(m)<x^\varepsilon,\qquad P^+(m)\le P^-(r).
\]
Conversely these conditions give exactly the selected pair, including at repeated primes. For $P^-(1)$ use infinity. The only possible common prime of $m,r$ is $P^+(m)$. Assign it exclusively to divisors of $m$ in the following formula:
\[
 H(mr)=\sum_{\substack{d_1\mid m,\ d_2\mid r\\
                P^+(m)<P^-(d_2)\\d_1d_2\le D}}
                           \mu(d_1)\lambda(d_2).                      \tag{10}
\]
Indeed a nonzero divisor coefficient uses the common prime at most once, since it is below $z$. Every prime below $P^+(m)$ lies wholly in $m$, and all larger primes lie in $r$. Thus (10) counts each nonzero divisor once, with the correct sign.

There are just three comparisons between the two sides $(m,d_1)$ and $(r,d_2)$:
\[
 P^+(m)\le P^-(r),\qquad P^+(m)<P^-(d_2),\qquad d_1\le \lfloor D/d_2\rfloor .
\]
Any such integer comparison $s\le t$ is a function of $t-s$ on the cyclic group of order $4x+8$, using indicator of $[0,x+2]$. Replace infinity by $x+1$ and a strict comparison by increasing its left side by one. All differences have modulus at most $x+2$ as integers before reduction. The Fourier coefficients have $\ell^1$ norm $O(L)$ by the geometric sum bound $O(1/\min(j,4x+8-j))$ at nonzero frequency $j$. Expand all three and sum the $d_1,d_2$ separately. Each separated left coefficient is a sum over divisors of $m$ of terms bounded by one with the remaining left restrictions, and similarly on the right. Thus
\[
 |\mathcal T_\varepsilon(N)|\ll L^3
  \sup_{|\xi_m|\le\tau(m),\,|\kappa_r|\le\tau(r)}
        \left|\sum_{x^\varepsilon\le m<x^{\nu-\varepsilon},\ x/2<mr\le x}
                        \xi_m\kappa_r w_{mr}\right|.
\]
This proves the implication from (3). One can retain only the resulting separated coefficients, or test the signed sum (1) directly. The arithmetic challenge is cancellation for these actual prime-model differences when both variables are constrained. The maximal distribution theorem in (4) only treats a free progression variable.
