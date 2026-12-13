# The damped tuple deficit on one fixed subset of the primes

12 December 2026. Batch 52, assignment 4. All eight fixed inputs matched. Local paper argument. The models below test information available to a proof. They do not give counterexamples to Goldbach or to an assertion about the complete set of primes.

## 1. Observable and conclusions

Let $N=2x$ be even, $I=(x/2,x]$, $L=\log x$, $\Pi=x/(2L)$,
\[
 S(N)=2C_2\prod_{p\mid N,\ p>2}(1+1/(p-2)),\qquad
 C_2=\prod_{p>2}(1-1/(p-1)^2),\quad t(p)=\log p/L.
\]
Fix $b=.44$, $s=400$ and a fixed integer $K\ge3$. Write
\[
 m_b(n)=\#\{p\mid n:p<x^b\},\quad
 J_s(n)=\prod_{p\mid n}(1-e^{-s t(p)}),\quad
 W_N(n)=1_{\mu^2(n)=1,\ 3\le\omega(n)\le K}(m_b(n)-1)J_s(n).
\]
Here all $p$ are ordinary primes. On the indicated support at most two factors are $\ge x^b$, so $W_N\ge0$. For a fixed nonnegative multiplier $c$ on the ordinary primes define
\[
 \theta_c(p)=1_{\mathbb P}(p)c(p)\log p,\qquad
 a^c_N(n)=\theta_c(N-n)/S(N),\qquad
 D_K(N;c)=\Pi^{-1}\sum_{n\in I}(1-a^c_N(n))W_N(n).                    \tag{1}
\]
Set $\theta_c=0$ off primes. The original question uses $c=1$. In all reflected Möbius, Liouville and tuple weights the factors of $n$ remain ordinary prime factors, even if some have multiplier zero.

* One fixed subset with $c$ equal to $1+O(1/\log p)$ on its support can miss infinitely many $12\mid N_j$ even against the entire ordinary prime set, with $\liminf_j D_K(N_j;c)>.28$. The same construction works for every fixed $K\ge3$ by fixing a sufficiently small roughness cutoff for the desired $K$. It preserves the weighted short-window mean square U3, reflected signed bounds and any prescribed finite batch of fixed-modulus estimates in the sense of [the same-set construction](../../../C-same-set.zh.md). This example alone need not preserve a moving Type I estimate.
* The explicit parity model has limiting deficit $>.337$ for $K\ge15$, $>.726$ for $K\ge17$ and $>.756$ for $K\ge19$. The obstruction occurs on the **same positive observable**, including the semiprime boundary loss in its evaluation. A positive coefficient formula also gives an upper bound $.541751$ for the entire omitted integer tail after $K=16$.
* A stronger comparison in §5 realizes a large parity deficit along a subsequence on **one fixed weighted subset of true primes**, with the same U3 and reflected controls and with arbitrarily accurate **summed divisor tests of the change** on the chosen windows. It allows weight 2 on some surviving points. This price is explicit. It does not transfer arbitrary estimates proved using exact prime weights.

U3 and the signed estimates here are inheritance statements. They assume the corresponding inputs on actual primes and keep all their dependencies. For the signed estimates use [the Blue slack proof](../../../C-blue-slack.zh.md) and [its review](../../../C-blue-slack-review.zh.md), including the indicated internal GRH source in the latter. No formal check of those inputs is asserted.

## 2. Integer simplex and an elementary same-set obstruction

For fixed $k$ use
\[
  d\mu_k=\frac{dv_1\cdots dv_{k-1}}{k!\prod_{i=1}^k v_i},
   \qquad v_i>0,\quad \sum_i v_i=1,\qquad
  h_s(t)=\frac{1-e^{-st}}t .
\]
Use the atom at 1 for $k=1$. Define $F_k=\int\prod_i(1-e^{-sv_i})\,d\mu_k$ and $I_k=\int(\#\{i:v_i<b\}-1)\prod_i(1-e^{-sv_i})\,d\mu_k$. On each fixed $k$ layer the integer sums of the corresponding weights, divided by $\Pi$, tend to $F_k,I_k$. At a fixed lower exponent $\eta>0$, this follows by selecting the last prime by the prime number theorem and using Mertens on the others. In detail, for a product $r$ of the first $k-1$ primes the last interval $(x/(2r),x/r]$ contributes $(1+o_\eta(1))x/(2r\log(x/r))$ away from the boundary strips. The last exponent differs from $1-\sum_{i<k}t(p_i)$ by $O(1/L)$. Shrinking the strips at $b,\eta$ handles strict endpoints, repeated primes cost $o_\eta(\Pi)$ and division by $k!$ removes ordering. This is the integer analogue of [jordan-explicit §2](jordan-explicit.md).

Here is a uniform domination for passing to all $k$. Insert $1\le\sum_{p\mid n}\log p/\log(x/2)$ on squarefree $n\in I$, and use $\sum_{p\le x/r}\log p\ll x/r$ on the selected prime. This gives
\[
 \Pi^{-1}\sum_{\substack{n\in I,\ \mu^2(n)=1\\\omega(n)=k}}J_s(n)
 \ll \frac{H_x^{\,k-1}}{(k-1)!},\qquad
 H_x=\sum_{p\le x}\frac{1-e^{-st(p)}}p\ll_s1 .
\]
The last estimate uses $1-e^{-u}\le u$. Multiplying by $k$ still gives a summable bound uniform in $x$. For fixed $k$, terms with a factor below $x^\eta$ have cost $O_{k,s}(\eta+L^{-1})$ in these units. For instance select the largest prime, of exponent at least $1/(2k)$, use the prime upper bound on it, and sum the remaining reciprocal weights with one marked prime, using $\sum_{p\le x^\eta}s\log p/(Lp)\ll s(\eta+L^{-1})$. The same estimate with a fixed enlarged interval of scale $x$ follows identically.

A lower bound independent of $K\ge3$ comes from just three factors. Put the smallest exponent in $(.05,.10)$, the second in $(.15,.23)$ and the last equal to the remainder. The factors are ordered and distinct, so the permutations cancel the factorial. The multiplier $m_b-1$ equals 1 and $1/v_3\ge1$. Hence
\[
 \lim_{N\to\infty}\Pi^{-1}\sum_{n\in I}W_N(n)=\sum_{k=3}^K I_k
 \ge (1-e^{-20})^3\log2\log(23/15)>.29 .                             \tag{2}
\]

For a first example choose the $N_j$ as in [same-set §2](../../../C-same-set.zh.md), with bounded $S(N_j)$, all prime representations having both endpoints larger than $10N_{j-1}$, and widely spaced $N_j$. Remove all prime endpoints of representations of $N_j$ and also remove every prime $p\in [x_j,3x_j/2)$ with $P^-(N_j-p)>x_j^\eta$, where $x_j=N_j/2$ and $\eta>0$ is fixed and small. Every interval of length $h\ge3$ in $[U,4U]$ meets at most one block. For the added deletions one has $h\ll x_j$ when it meets the new range. Sieve $p$ and $N_j-p$ to $z=h^{\min(.01,\eta/2)}$, treating $p\le z$ separately. For primes $\ell\ge5$ the two roots are distinct except at $\ell\mid N_j$. The dimension-two Selberg upper square at radius $z$ with roots through $z^{1/12}$ gives
\[
 \#\{\text{deleted primes in the interval}\}
        \ll_\eta h/\log^2 h.                                         \tag{3}
\]
Indeed the diagonal Euler mass has mean log divisor at most $(1/6+o(1))\log z$, so truncating at $z$ retains a fixed proportion. The local coincidence cost is bounded by $S(N_j)/(2C_2)$, the rounding cost is $O(z^6)$ and the ordinary endpoint deletion obeys the same bound, treating either small endpoint separately. All implied constants may absorb bounded $h$.

Consequently the U3, fixed-modulus compensation and Blue arguments of [same-set §§3–4](../../../C-same-set.zh.md) apply with exactly the same deletion rate. The compensating weight on survivors is at least 1 and at most $1+O_\eta(1/\log p)$, hence eventually at most 2. The true side of (1) now sees only $P^-(n)\le x_j^\eta$. By [the compact small-factor bound](ford-compact.md) as applied in [jordan-explicit §2](jordan-explicit.md), the cost with true log weight is $\ll_{K,s}\eta\Pi$. Indeed the weight is dominated by $K\prod_{\ell\mid n}\min(2,s t(\ell))$, and the root-sieve bound there is uniform in small fixed $\eta$. The compensating factor at most 2 is independent of the choice of $\eta$ once the initial scale is taken sufficiently large. Choose $\eta$ so the upper limit is below $.01\Pi$ in these units. Equation (2) proves the first conclusion. This comparison uses no assumption that the actual Goldbach count vanishes.

## 3. Exact parity deficit

In the notation of [jordan-parity-pressure §2](jordan-parity-pressure.md), take the original model $a^*(n)=b_n(1+F(n))$ with
\[
 b_n=C_y\,1_{P^-(N-n)\ge y}/S(N),\quad
 C_y=\prod_{\ell<y}(1-1/\ell)^{-1},\quad y=\exp(L^{.1}),\quad
 F(n)=(-1)^{\Omega(n)}1_{P^-(n)>\exp(L^\beta)},\quad .1<\beta<1 .
\]
The model is nonnegative and vanishes at prime indices in $I$. It has the divisor-test property of [the unconditional comparison (C)](../scout/audit-unconditional-rough-parity.md) but does not require $N-n$ prime. On a fixed simplex away from zero, $F=(-1)^k$, and the model mass of $b_n$ has the same simplex law as the integer mass by [mu-window §2](../scout/mu-window.md) with the fixed lower exponent as in [jordan-explicit §2](jordan-explicit.md). The compact estimate used above applies to $b_n$ as well, and $a^*\le2b_n$. Thus the limit of (1) with the model substituted for $a^c_N$ is
\[
                         D_K^*=\sum_{k=3}^K (-1)^{k+1}I_k .           \tag{4}
\]

On the positive half-line $F_k=h_s^{*k}(1)/k!$. Write $h_{<b}=1_{(0,b)}h_s$. For $k\ge1$ the part marked by $m_b$ has density $h_{<b}*h_s^{*(k-1)}/(k-1)!$ at 1. The Laplace transform of $h_s$ at $p>0$ is $\log(1+s/p)$, by integrating $\int_0^s e^{-ut}\,du$. Hence
\[
 \sum_{k\ge0}\frac{(-1)^k}{k!}h_s^{*k}=\delta_0-se^{-st}\,dt .
\]
The convolutions are locally absolutely summable since $0\le h_s\le s$. The density at 1 is unambiguous, including the single jump at $b<1$ of the first marked term. In particular
\[
 \begin{aligned}
 \sum_{k\ge1}(-1)^k I_k
    &=s e^{-s}\left(1+\int_0^b\frac{e^{st}-1}{t}\,dt\right),\\
 D_\infty^*
    &=1-e^{-s}-\tfrac12\int_b^{1-b}h_s(t)h_s(1-t)\,dt
       -s e^{-s}\left(1+\int_0^b\frac{e^{st}-1}{t}\,dt\right).        \tag{5}
 \end{aligned}
\]
In fact $I_1=-(1-e^{-s})$ and the only nonzero semiprime region is the central strip, where $m_b=0$. This accounts for its negative sign. The half-integral is at most $\log((1-b)/b)=\log(14/11)<.2412$. The last term is at most $s e^{-s(1-b)}$ because $(e^{st}-1)/t\le s e^{st}$. Thus $D_\infty^*>.75879$.

A quick one-sided tail is available by inserting $\sum v_i=1$ and then $e^4\prod_i e^{-4v_i}=1$ in $F_k$. Integrating out the selected coordinate gives $F_k\le e^4\log(101)^{k-1}/(k-1)!$. Only odd $k>K$ can lower $D_K^*$ relative to (5). For $K\ge17$ this costs at most
\[
 \sum_{j\ge18,\ j\ {\rm even}} j F_{j+1}
 \le \frac{55(4.62)^{18}}{17!}\frac1{1-(4.62)^2/(18\cdot19)}<.152.
\]
The next section sharpens this and gives a usable all-integer tail for the true one-sided experiment.

## 4. A positive integer certificate for the omitted layers

For any real $s>0$ the generating function is
\[
 \boxed{\displaystyle
  \sum_{k\ge1}F_k z^k
      =e^{-s}\sum_{j\ge1}\frac{s^j}{j!}\,j\,P_j(z),
  \qquad P_j(z)=\frac{z(z+1)\cdots(z+j-1)}{j!}.}                       \tag{6}
\]
To prove this, work first at variable convolution time $t>0$. Including $\delta_0$ the Laplace transform is $(1+s/p)^z$. Expand it as $(1-s/(p+s))^{-z}=\sum_{j\ge0}P_j(z)(s/(p+s))^j$. For $j\ge1$ the inverse density is $P_j(z)s^j e^{-st} t^{j-1}/(j-1)!$. The series converge locally absolutely in $t$ and $z$, and the transform argument is valid for bounded positive $z$ by positivity and uniqueness. Evaluate at $t=1$ and compare coefficients. These are probability polynomials, with $P_0(z)=1$ and $P_j(z)=P_{j-1}(z)(z+j-1)/j$. In particular this calculation involves no cancellation in the high-$k$ tail.

For $k\ge3$ we have $0\le I_k\le(k-1)F_k$. At $s=400$ the following entries are strict upper bounds on the indicated sums of $(k-1)F_k$ over $k>K$, in units of $10^{-6}$.

| $K$ | Odd | Even | All |
|---:|---:|---:|---:|
|15|421633|1371272|1792905|
|16|421633|120118|541751|
|17|31828|120118|151946|
|18|31828|7872|39699|
|19|1823|7872|9694|
|20|1823|397|2219|
|21|82|397|478|

In (4)–(5) subtract only the odd column to obtain the bounds in §1. The **all** column applies also outside the model. Indeed for every nonnegative $a_N$ the cost of discarding $k>K$ in a lower bound for (1) is at most the omitted integer mass, by $(1-a_N)W_N\le W_N$. The domination in §2 justifies passing the infinite integer tail to the limit. For example any separately proved lower bound $>.741751$ for the all-depth true deficit would imply $>.2$ after truncation at 16. The parity value in (5) cannot itself provide that premise for true primes.

Here is the complete local Python check using integers and rational arithmetic. For $j\le J$ use $w_j=J!s^j/j!$ and bound the normalizing denominator from below by $\sum_{j\le J}w_j$. Each iterative probability coefficient is rounded upwards at scale $Z$. For $j>J$ the total weighted coefficient is bounded using $j(j-1)$ in place of $j(k-1)$, and the ratio after the first term is at most $s/J$. The resulting geometric upper bound is the variable named tail. The two counters start at $k=23,24$ and add $k=22,\ldots,16$ one by one. The run through standard input with local Python, assertions enabled and bytecode writing disabled, exited 0 and returned the table above.

~~~python
from math import factorial
from fractions import Fraction as Q
s,J,Z=400,1000,10**24
w=factorial(J)
mass=w
P=[Z]+[0]*J
S={K:[0,0,0] for K in range(15,22)}
for j in range(1,J+1):
 w=w*s//j
 mass+=w
 for k in range(j,0,-1):
  P[k]=((j-1)*P[k]+P[k-1]+j-1)//j
 P[0]=0
 a=[sum((k-1)*P[k] for k in range(23+t,j+1,2)) for t in (0,1)]
 for K in range(21,14,-1):
  a[(K+2)%2]+=K*P[K+1]
  for t,z in enumerate((a[0],a[1],sum(a))): S[K][t]+=j*w*z
tail=Q(s*J*J*w,(J-s)*mass)
assert tail<Q(1,10**100)
for K in S:
 b=[Q(h,Z*mass)+tail for h in S[K]]
 print(K,*[1+(10**6*q.numerator)//q.denominator for q in b])
~~~

## 5. Stronger example with accurate divisor tests at the missed integers

Fix $K\ge15$ and a finite set of moduli, with least common multiple $Q$. There exists **one** function $0\le c(p)\le2$ on ordinary primes, taking nonzero values in $[1,2]$, and a sequence $12\mid N_j\to\infty$ with the following properties. Put $\mathcal A=\{p:c(p)>0\}$.

1. $N_j\notin\mathcal A+\mathbb P$, and $D_K(N_j;c)>.33$. The threshold here can be $.72$ for $K\ge17$ or $.75$ for $K\ge19$.
2. The weighted forms of U3, the reflected estimates and the indicated fixed-modulus approximations are retained as detailed in §6. The full prime set is still used for local factors, ordinary arithmetic functions and membership of factors in the tuple weight.
3. On the very same $N_j$, for every fixed $\epsilon>0$, $A,C>0$, with $x=N_j/2$,
\[
 \sum_{d\le x^{1-\epsilon}}\tau(d)^C
     \max_{I'\subseteq I}
     \left|\sum_{n\in I',\ d\mid n}(a_N^c(n)-a_N^1(n))\right|
           \ll_{\epsilon,A,C} x L^{-A}.                              \tag{7}
\]
The maximum is over intervals. This transfers any available summed divisor estimate of the true sequence on these windows. It does not give a true-prime level of distribution above $1/2$. In particular the estimate concerns the **change**, and it holds along the selected sequence. It makes no assertion uniform in the target shift after $c$ is fixed.

### 5.1. Selection by the average of this one observable

For a large dyadic $T$, take $12\mid N$ in $[2.2T,2.3T]$, a set denoted $\mathcal N_T$. Write $L_T=\log T$, $B_T=\exp(L_T^{3/4})$ and
\[
 F_T(n)=(-1)^{\Omega(n)}1_{P^-(n)>B_T}.
\]
For a candidate $N$ on the prospective prime block $[N/2,3N/4)$ assign $c_N(p)=1+F_T(N-p)$. This is a temporary prescription used only in the selection. In (1) no other values are needed. For fixed $K$,
\[
 \frac{\sum_{N\in\mathcal N_T} S(N)\Pi_N D_K(N;c_N)}
      {\sum_{N\in\mathcal N_T} S(N)\Pi_N}
                 \ \longrightarrow\ D_K^*.                           \tag{8}
\]

To see this, the mean of $S(N)$ on this progression tends to 3, and the second moment is bounded. Expand the product over $\ell>3$ on squarefree divisors $d$ using the coefficients $\prod_{\ell\mid d}1/(\ell-2)$. The fraction divisible by $d$ is $O(1/d)$ uniformly for $d\le2.3T$ and tends to $1/d$ for fixed $d$. The resulting series converges absolutely, including with the squared Euler factors for the second moment. The mean is
\[
        4C_2\prod_{\ell>3}(1+1/(\ell(\ell-2)))=3 .
\]
Partial summation or the same expansion with weights $\Pi_N$ gives $\sum S(N)\Pi_N\sim3\sum\Pi_N$. By §2 this handles the integer term in (8).

On $P^-(n)>x^\eta$ for fixed small $\eta>0$, $F_T(n)=(-1)^k$ and $n$ is coprime to 12. For each fixed $n$ in the enlarged range $T/2<n\le2T$ the weight $W_N(n)1_{n\in I_N,\ P^-(n)>x^\eta}$ as a function of $N$ has bounded variation $O_{s,K}(1)$. The factors of $J_s$ are decreasing in $N$, the count $m_b$ changes monotonically at most $K$ times and the other restrictions are intervals. For such an $n$ the prime sum over $p=N-n$ is in the fixed reduced class $-n\bmod12$. The fixed-modulus prime number theorem therefore replaces $\theta_1(N-n)$, summed against this weight, by 3 per candidate $N$, with error $O_{A,s,K}(T L_T^{-A})$ per $n$. Indeed the ordinary log mass per unit length in that class is $1/\varphi(12)=1/4$ whereas the grid has density $1/12$. Summing the errors over $n$ is harmless. The removed small-factor region costs $O_{s,K}((\eta+L_T^{-1})T^2/L_T)$ in absolute mass, since $\sum_{N\in\mathcal N_T} \theta_1(N-n)\ll T$ for each $n$ and the uniform integer estimate of §2 applies on the enlarged scale with weights majorized using $\log p/L_T$. Let $\eta\downarrow0$ after $T\to\infty$. This proves (8).

By positivity $D_K(N;c_N)\le \sum W_N/\Pi_N=O_{s,K}(1)$. Its lower bound is unnecessary. For any fixed threshold strictly below $D_K^*$, (8) therefore gives a positive proportion of the $S(N)\Pi_N$ mass above the threshold. The bounded second moment permits excluding $S(N)$ above a sufficiently large constant while retaining positive mass. Thus a positive proportion of the candidate **integers** have both properties.

### 5.2. Small added divisor discrepancies on the same candidates

Write $\theta(p)=1_{\mathbb P}(p)\log p$. For any $d\le(2T)^{1-\epsilon}$ the rough multiplicative sequence satisfies
\[
 \sup_{\alpha\in\mathbb R}
 \left|\sum_{n\le2T,\ d\mid n}F_T(n)e(\alpha n)\right|
                   \ll_{\epsilon,H}\frac{T}{d}L_T^{-H}
                   \quad(H>0),\qquad e(u)=\exp(2\pi i u).              \tag{9}
\]
This uses exactly [the rough Davenport argument §2.2](../scout/audit-unconditional-rough-parity.md), which records the classical uniform Möbius estimate and its local source checks. In detail, $F_T(dm)=F_T(d)F_T(m)$. At $U=2T/d\ge (2T)^\epsilon$, replacing rough Liouville by rough Möbius costs $O(U/B_T)$ from large prime squares. Rough Möbius is the convolution $\mu*1_{P^+\le B_T}$. For the smooth divisor $h\le\sqrt U$, Davenport at frequency $hd\alpha$ gives any prescribed log saving after summing $1/h$. For $h>\sqrt U$ the harmonic tail is
\[
 \ll U^{-1/(2\log B_T)}
       \prod_{\ell\le B_T}(1-\ell^{-1+1/\log B_T})^{-1}
       \ll_\epsilon e^{-c_\epsilon L_T^{1/4}} L_T^{O(1)}
\]
by Rankin and Mertens. This proves (9).

Set $\theta$ to zero outside $1\le p\le3T$ in the next calculation. For arbitrary real $\xi$ put
\[
 G_{d,\xi}(N)=\sum_{n\le2T,\ d\mid n}F_T(n)e(\xi n)\theta(N-n).
\]
Parseval for convolution and (9) give
\[
 \|G_{d,\xi}\|_{\ell^2_N}
      \ll_{\epsilon,H}(T/d)L_T^{-H}\sqrt{T L_T}.
\]
For intervals $J\subset[1,2T]$ the maximum of the modulus of the corresponding restricted sum is bounded by
\[
 \int_0^1\min(2T,\|\alpha\|^{-1})|G_{d,\xi+\alpha}(N)|\,d\alpha
\]
using the Fourier series of the interval indicator. The $L^1$ cost is $O(L_T)$. By Cauchy over $N$ the **average of the maximum** on $\mathcal N_T$ is therefore $\ll (T/d)L_T^{-H+3/2}$. As $\sum_{d\le2T}\tau(d)^C/d\ll_C L_T^{O_C(1)}$, summing with $H$ sufficiently large proves that (7) holds outside $o(T)$ candidates for any fixed accuracy, after dividing by $S(N)\gg1$. The same reasoning at $d=1$ and $\xi=h/Q$, $0\le h<Q$, gives arbitrary fixed log savings for the change on every subinterval of the prospective prime block in every class modulo $Q$. Use $p=N-n$ and finite Fourier inversion. No maximization over a polynomial number of unrelated frequencies is used.

### 5.3. One fixed support and compensation

Choose $N_j$ successively from the positive-proportion set in §5.1 after removing the exceptions of §5.2. At stage $j\ge2$ require (7) with $\epsilon=1/j$, $C=A=j$ and a bound $T L_T^{-j}$ on the aggregate at the enlarged cutoff $(2T)^{1-1/j}$, as well as the residue bounds at that accuracy. Each stage has fixed parameters before $T$ is taken large, so the diagonal choice gives every fixed accuracy eventually. Also require all ordinary representations of $N_j$ to have both prime endpoints $>10N_{j-1}$. The earlier endpoints form a fixed finite list and rule out only $O_{N_{j-1}}(T/\log T)$ candidates by prime counting. Take $T$ large enough to separate the blocks by more than the factor ten. This uses no hypothesis about representations at the selected integers.

On $[N_j/2,3N_j/4)$ keep the prescribed $1+F_T(N_j-p)$. At any prime endpoint there $N_j-p$ is prime of size $\asymp T$, so the multiplier vanishes. Outside these prospective blocks delete all remaining endpoints of representations of $N_j$. Earlier and later choices cannot change any point of the prospective block. On the rest of the line, excluding these deletions and the prospective blocks, use the compensation of [same-set §4](../../../C-same-set.zh.md). Here is one way to avoid short boundary pieces.

Cut each dyad $[Y,2Y)$ at the prospective boundaries inside it. Both are in the single dyad $Y=T$ with $x_j/T\in[1.1,1.15]$ and $3x_j/(2T)\in[1.65,1.725]$. Each exterior piece has length $\gg Y$. Divide such pieces, and ordinary uncut dyads, into $\lceil\log^4Y\rceil$ equal intervals. In each reduced class modulo $Q$ multiply every surviving prime in the interval by the ratio of original to surviving log mass. The exterior deletion bound (3) for ordinary endpoints and the fixed-modulus prime number theorem show this is $1+O_Q(1/\log Y)$ and at least 1. All affected scales start sufficiently large. This construction fixes $c$ once, with zero on the deleted support and weights in $[1,2]$ on the retained support. Compensation never enters (7) or changes the deficit in (8).

## 6. Which inherited observations really survive?

### 6.1. A common support at all scales

For the stronger example put $\beta=3/4$. In every interval of length $h\ge3$ in $[U,4U]$, the number of primes changed by deletion or by multiplication by 2 is
\[
                       \ll h/(\log h)^{1+\beta}.                       \tag{10}
\]
Exterior endpoints already obey (3). A prime in the new exceptional set inside the prospective block satisfies $P^-(N_j-p)>B_T$. If the interval meets this block, $U\asymp T$. At sieve radius $z=h^{.01}$ use the primality root up to $z^{1/12}$ and the root from $N_j-p$ up to $V=\min(z^{1/12},B_T)$. Treat $p\le z$ directly. The diagonal and rounding estimates of §2 apply, and the product gives
\[
       \ll h S(N_j)/(\log z\,\log V)+O(z+z^6).
\]
Here $\log V\gg(\log h)^\beta$, even for $h$ much smaller than $T$. This proves (10) by the spacing of the blocks. It does not include the small exterior compensations, which are bounded pointwise by $O_Q(1/\log p)$.

For [U3](../../../C-half-gap.zh.md) write $H=\lfloor X^{11/20}\rfloor$ and $X\le M\le2X$. Among the triples $d,m-d,m+d$ with $H<d\le2H$, $M<m\le M+H$, $6\mid m$, the number meeting the exceptional set is
\[
             \ll H^2/(\log X)^{3+\beta}.
\]
For fixed exceptional $d$, sieve the two remaining prime endpoints in $m$. For a fixed exceptional endpoint $p$, sieve $d$ and $p\pm2d$. In both counts the only possible extra coincident odd root is the fixed prime itself, above the sieve limit. Thus there are $O(H/\log^2 X)$ choices per exceptional prime. The exceptional primes lie in intervals of length $O(H)$ as required in (10). Each changed row entry costs $O((\log X)^3)$. The pointwise row bound in [same-set §3](../../../C-same-set.zh.md) is $O(H(\log\log X)^C)$, obtained by the three-root upper sieve at fixed $m$ and bounding the local loss at $\ell\mid m$. The new row is at most eight times the original. Hence the squared difference summed over $m$ from the sparse changes is $O(H^3(\log\log X)^C/(\log X)^\beta)=o(H^3)$ uniformly in $M$. The small compensations change each row by $O(R_X(m)/\log X)$ and also give $o(H^3)$. Thus the weighted U3 assertion follows from its ordinary input with exactly the same local main term. At every chosen center $2m=N_j$ all representations by the retained support are nevertheless absent.

The exterior compensation changes no complete small-interval log sum in a reduced class of $Q$. In a partial interval of length at most $O(Y/\log^4Y)$, the total log discrepancy is $O_Q(Y/\log^5Y)$ by (3), the fixed-modulus prime number theorem on the full cell and the compensating multiplier. For the deletion part one can bound by the whole cell even for very short prefixes. Inside prospective blocks use the maximal residue estimates of §5.2. Summation over dyads gives $O_Q(X/\log^5X)$ change in log mass at every prefix and every class of a divisor of $Q$. The finitely many primes dividing $Q$ can be left unchanged, and prime powers if included contribute at most $O(\sqrt X\log^2 X)$. These are weighted identities and bounds, without an Euler product for $\theta_c$.

### 6.2. Reflected Möbius and Liouville estimates

In the notation of [the reflected interface](../../../C-red-blue-review.zh.md), test primes $p<N$ in any one interval, with $p\equiv r\bmod q$ and $d^2\mid N-p$. Write $m=(N-p)/d^2$ and take either $\mu(m)t^{\Omega(m)}$ or $(-t)^{\Omega(m)}$, $0\le t\le1$. Both are bounded by one. The perturbation in an unlogged sum at **every** target $N$ satisfies
\[
    \left|\sum_{p\ \mathrm{selected}}(c(p)-1)\,\mathcal B(m)\right|
       \le\sum_{p<N}|c(p)-1|
       \ll \frac{N}{(\log N)^{1+\beta}}.                              \tag{11}
\]
This follows from (10) on dyads and the smaller compensation mass. Equation (3) gives the bound with $\beta=1$ for the first example. The change remains negligible compared with $\pi(<N)/(\log\log(N+16))^{3/2}$, uniformly even without a bound on $q,d$. Thus a true bound at that strength as in [the Blue review](../../../C-blue-slack-review.zh.md) survives at the same order, and a uniform little-$o$ at the final Blue scale survives as well. Merely knowing the terminal inequality at constant 1 would allow a $1+o(1)$ comparison unless the stronger slack is invoked. Replacing the prime-count denominator by the weighted count is harmless at these scales.

One can also check raw signed moments on the logarithmic saving scale. With an extra factor $\Omega(m)^h$ for any fixed nonnegative integer $h$, Hölder gives a change
\[
 \ll_h N(\log N)^{-3(1+\beta)/4}(\log\log(N+16))^h .                 \tag{12}
\]
Indeed $\Omega(m)\le\Omega(N-p)$ and $\sum_{v\le N}\Omega(v)^{4h}\ll_h N(1+\log\log N)^{4h}$. Expand $\Omega(v)=\sum_{\ell^i\mid v,\ i\ge1}1$ and group equal primes. For a fixed set of positions with the same prime the reciprocal contribution summed over powers is $\ll_h1/\ell$ by using the largest exponent. Distinct primes then give the stated Mertens bound. Apply Hölder with exponents $4/3,4$ to the measure $|c-1|$, using (11) and $|c-1|\le1$. For $\beta=3/4$ the saving relative to $\pi(<N)$ is a power $5/16$ of the logarithm before the iterated-log loss. This is sufficient for absolute perturbations at the global $1/640$ saving scale, also after any fixed power of $\log\log N$. This does **not** claim preservation of the underlying character sums, accuracy relative to an arbitrarily small individual progression mass, or the proof of GRH for a modified prime system.

For comparison, on $k\le K$ the undamped Möbius sign is already known, whereas the Jordan factors depend on every individual $\log p_i/\log x$. Neither a single $t^{\Omega}$ nor the first two raw moments specify this product. More importantly, even a uniformly bounded kernel testing one compact positive-mass simplex can change by order $N/\log^2 N$ in prime counts. This is order $\Pi$ after the prime log weight when $S(N)$ is bounded. The Blue allowance in (11) is much too large to prevent that change.

## 7. What separates the remaining proof from this comparison

The [frozen community inventory](../resume2232/community-map.zh.md) records 79 results marked proved among 80 current entries. The status labels distinguish finite identities and conditional implications. They do not create the analytic hypotheses of those implications. The following checks address the interfaces for the present multiplier.

* Item 35 gives the exact Jordan product with $F(0)=0$ and $F(d)=d^{-s/L}$ on positive $d$. Item 57 gives a first-crossing expansion. Neither estimates the signed crossing remainder. Item 56 allows extraction on ordinary factors, with the whole $J_s$ in the outer weight. Moving it into a function required to be unchanged by an extra prime would fail its premise. On this squarefree support ordered extractions have exact multiplicity $m_b$, with no repeated-prime debit.
* The positive region of §2 is a separated three-factor rectangle, so item 61 gives the actual convolution grouping. The missing lower mass is explicit. On the chosen $N_j$, take $p_1\in(x^{.05},x^{.10})$, $p_2\in(x^{.15},x^{.23})$, $p_3\in(x^{.665},x^{.81})$ and $p_1p_2p_3\in I$. The last restriction on $p_3$ is automatic for large $x$ given the others and the product window. In the stronger comparison every such product has odd parity and all factors exceed $B_T$. Hence its reflected weight is zero. With $\alpha_p$ the first prime interval and $\kappa_r$ the indicator of a product from the other two disjoint intervals, both coefficients are 1-bounded and
\[
  \sum_{pr\in I}\alpha_p\kappa_r(a^c_N(pr)-b_{pr})
                   \le -(.29+o(1))\Pi .
\]
Here $b_{pr}$ is the rough model of §3 with the ordinary local factors, using the fixed-simplex law. This is one explicit Type II direction absent from (7), within the range of [mu-window (3)](../scout/mu-window.md) for small fixed $\varepsilon$. A proof of that Type II cancellation for the complete primes uses information which distinguishes the comparison.
* The local small-factor mechanism in 36 needs two-root upper estimates. These remain available for the new weights with a factor at most 2. Item 41 groups existing progression errors, and (7) even retains summed errors for linear divisor combinations with fixed divisor-power coefficients. For example expanding $m_b\sum_{d\mid n,\ d\le x^\delta}\mu(d)d^{-s/L}$ gives moduli $[p,d]\le x^{b+\delta}$ with at most $\tau([p,d])^2$ choices at each modulus. For every fixed $b+\delta<1$ the change in its full-window sum is negligible by (7). Intersecting afterward with $\omega(n)\in[3,K]$ or with a prime cofactor constraint is an extra operation. It cannot be charged at the same divisor level from this argument.
* Items 12, 16 and 42 organize row counts and variance, with explicit diagonal and marginal inputs. Item 73 transfers a bound already available on arbitrary row subsets. They give no lower prime mass for the rectangle just displayed. Items 69–70 are cutoff identities on their specified supports. The Hecke extraction of item 79 requires a Hecke law at an unramified index, and item 80 bounds the resulting merged coefficients. Neither gives the prime estimate remaining after the spectral and combinatorial reductions. The [weighted two-slope estimate](pair-dispersion-weight.md) concerns a centered divisor marker, with the first product opened, and cannot be applied with both resulting terms replaced by prime indicators.
* The comparison does not inherit a theorem whose premise or conclusion explicitly uses the **entire** prime set without a stability argument. In particular the red implication for that complete set, exact von Mangoldt identities, arbitrary large-modulus distribution over all shifts, and uniform estimates on selected prime-cofactor sets do not follow from the inherited observations. A new use of those properties could distinguish the genuine sequence. Merely inserting the desired tuple lower mass as the premise of a transfer argument would be circular.

The stage-$j$ selection uses an average in $N$ to construct a single countermodel to a proposed information transfer. It makes no prediction about exceptional even integers for actual primes. Searches over the fixed inventory and over these reflected observations are bounded by their stated support and accuracy. No global impossibility or priority claim is made.

### Local evidence

* Batch 52 SHA-256 86935d0acf08901e06738b534a3e074413b00d560c2dd099b2a13f6fd7ebe919.
* [Same-set construction](../../../C-same-set.zh.md) 72f08190f6cf6396a7b1d569a185e60331c110b7c553faec4e598dad2d50407a.
* [Blue slack](../../../C-blue-slack.zh.md) 820a39fd8989d71b6b39edab1c7f582658dff1989f81ac15425293c4bc6c4882 and [its review](../../../C-blue-slack-review.zh.md) 280e3d98d41b193539492036e9c2c099b5fd9fcbf054a2bcd1ac4c8fb43ee253.
* [Rough parity audit](../scout/audit-unconditional-rough-parity.md) 5d8028265019fb948dbb6926ce3f2fce3a0f797b99716faa8669b92af2577d20.
* Community inventory d9e99ca7ff6ba19e2c646a40d1577062d54aa0d35474a2d8004e5a90814ed9f4.
