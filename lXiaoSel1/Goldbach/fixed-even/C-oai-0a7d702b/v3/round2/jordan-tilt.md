RIGOROUS_PARTIAL_RESULT

# A signed Jordan count test through thirteen prime factors

12 December 2026. Third assignment of batch 52, synthesis_audit. All eight bound hashes matched. The packet has SHA-256 86935d0acf08901e06738b534a3e074413b00d560c2dd099b2a13f6fd7ebe919. The [rational check](jordan-tilt.py) has SHA-256 89f2754d73b7a97f73acdbb5546fb184be7517da73467f6489a5cc11d7a778b7. This is a local classical reduction using the count multiplier proposed by /root. No upper estimate for the remaining signed sum is obtained.

## 1. A sufficient inequality

Let $N=2x$, $L=\log x$, $\Pi=x/(2L)$, $I=(x/2,x]$, $t(d)=\log_x d$. The [binary singular series and normalized prime and model weights](../scout/ford-window.md) are
\[
  a_n=\frac{\log(N-n)1_{\mathbb P}(N-n)}{S(N)},\quad
  b_n=\frac{C_y}{S(N)}1_{P^-(N-n)\ge y},\quad w_n=a_n-b_n,
 \qquad y=\exp(L^{1/10}),\quad C_y=\prod_{\ell<y}(1-1/\ell)^{-1}.
\]
The index $\ell$ ranges over primes. For fixed $1/3<b<1/2$, $s>0$, let
\[
 m_b(n)=\#\{\ell\mid n:t(\ell)<b\},\qquad
 J_z(n)=\prod_{\ell\mid n}(1-e^{-z t(\ell)}),\qquad
 H_{b,s}(n)=(m_b(n)-1)J_s(n).
\]
Count distinct factors in both definitions, and denote the count with multiplicity by $\Omega$. For integer $K\ge3$ define
\[
 D_{b,s,K}(N)=\frac{1}{\Pi}
   \sum_{\substack{n\in I,\ n\ {\rm squarefree}\\3\le\Omega(n)\le K}}
                 (1-a_n) H_{b,s}(n).
\]
On **every** unbounded sequence of even targets with $a_p=0$ at all prime indices $p\in I$,
\[
        \liminf_N D_{b,s,K}(N) > \kappa                              \tag{1}
\]
for each row below.

| $K$ | $b$ | $s$ | $\kappa$ |
|---:|---:|---:|---:|
| 13 | .445 | 102 | .046 |
| 14 | .456 | 138 | .249 |
| 15 | .465 | 180 | .409 |
| 16 | .472 | 240 | .535 |

An upper limit at most the indicated $\kappa$ on all even integers, for any one row, suffices for all sufficiently large even integers. The real factor $H_{b,s}$ is nonnegative on every retained composite. The margins are absolute in units of $\Pi$. The table gives certified parameter choices without an optimality claim.

The two calculations controlling these margins are an angular average on individual ranges of the distinguished prime and an exact high-count mass via unsigned Stirling numbers. All $N$ limits precede removal of an auxiliary minimum exponent or refinement of a distinguished-prime partition.

## 2. Passage from genuine primes to the boundary integrals

We use [the classical simplex comparison](jordan-explicit.md) §2, based on [the product large sieve and the linear upper sieve](../scout/mu-window.md) §2. For fixed $k\ge2$, at exponents $v_i=\log p_i/\log n$ bounded away from zero on $\sum v_i=1$, for squarefree products, both $b_n$ and the unweighted count have limiting normalized measure
\[
 d\mu_k=\frac{dv_1\cdots dv_{k-1}}{k!\prod v_i}.
\]
The upper limiting $a_n$ mass on every fixed symmetric polytope is at most four times that measure. The cited calculation permits every fixed positive minimum exponent by grouping one prime against all the others at a fixed power distance from the endpoints. For $k=1$ use unit mass for $b_n$ and the unweighted count and zero for $a_n$ on the sequence in (1).

A useful centering is
\[
                w_n=b_n+(a_n-2b_n).
\]
For any fixed complex piecewise continuous symmetric test with null boundary sets on this truncated simplex, the upper limit of the modulus of the **signed sum** against $a_n-2b_n$, divided by $\Pi$, is at most twice the integral of the modulus. Indeed each step cell has limiting lower and upper bounds $-2$ and $2$ times its measure. Approximate by step functions using the positive bound for $a_n+2b_n$. This is not a total variation estimate before the limit. Replacing $v_i$ by $t(p_i)$ costs $o(1)$ by shrinking boundary strips, since the difference is $O(1/L)$.

We record the domination for the limiting arguments. For $R\ge1$ write $D_\ell(R)=\min(2,Rt(\ell))$. By [the absolute frequency estimate (A)](audit-jordan-signal.md) and [the compact sieve](audit-ford-compact.md), with all distinct primes included,
\[
 \sum_{n\in I}(a_n+b_n+1)\prod_{\ell\mid n}D_\ell(R)\ll\Pi R^{16},
 \qquad
 \sum_{\substack{n\in I\\P^-(n)<x^\eta}}(a_n+b_n+1)
                  \prod_{\ell\mid n}D_\ell(R)\ll \Pi\eta R^{17}.        \tag{2}
\]
For the added weight 1 the same proof uses only the random exclusions of zero residues, dropping the deterministic reflected-prime sieve and its normalization. In detail the sieve on multiples of $e\le x^{.31}$ with omission probabilities $R t(\ell)$ for $\ell\le U=x^{.01/R}$, $\ell\nmid e$, gives $O(x(e/\varphi(e))^2/(e\log U))$ for $U\ge2$. The expected prime product is bounded by Mertens because $\sum_{\ell\le U}R t(\ell)/\ell\ll1$, and the same $O(x^{.42})$ rounding suffices. The four batches in $(U,x^{.01}]$ give the unchanged $R^{15}$ loss after summing the middle divisors. For $x^\eta\le U$ restore one designated factor at cost $\sum_{\ell<x^\eta}Rt(\ell)/\ell\ll R\eta$. Otherwise $R\eta>.01$ suffices. For $U<2$ use $\sum_{n\le x}\tau(n)\ll xL$, $R\gg L$ and $\eta L>\log 2$ whenever the restricted sum is nonempty.

A factor $1+\omega(n)$ is harmless at any fixed $R$. If $h$ primes satisfy $Rt(\ell)\le1$, then the others number at most $R$ by $t(\operatorname{rad}(n))\le1$. Thus
\[
 (1+\omega(n))\prod_{\ell\mid n}D_\ell(R)
 \le (1+R+h)2^{-h}\prod_{\ell\mid n}D_\ell(2R)
 \le (R+2)\prod_{\ell\mid n}D_\ell(2R).
\]
This permits deleting small factors in the count test. On $P^-(n)\ge x^\eta$ the nonsquarefree indices cost $o_\eta(\Pi)$ by $\sum_{j\ge x^\eta}x/j^2$ and pointwise logarithmic bounds at fixed $\eta$. In particular a sum against $b_n$ of $H_{b,s}$ on any range of factor counts agrees up to $o_s(\Pi)$ with the unweighted sum there. To see this for unbounded counts first fix $\eta$, so the count is bounded, and then let $\eta\downarrow0$ in (2).

## 3. One distinguished prime at a time

Use one bare entire function and, for a fixed interval $B\subset(0,b)$ with lower endpoint $a>0$ and upper endpoint $c$, one marked function. Here the real $s$ in the marked coefficient stays fixed as the complex variable changes:
\[
 F_{0,N}(z)=\Pi^{-1}\sum_{n\in I}w_n J_z(n),\qquad
 F_{B,N}(z)=\Pi^{-1}\sum_{n\in I}w_n
           \sum_{\substack{p\mid n\\t(p)\in B}} (1-e^{-s t(p)})J_z(n/p).
\]
In a fixed finite partition of $[a,b)$, at real $z=s$ the sum of the marked terms accounts for those primes in $m_b J_s$ up to $o_{s,a}(\Pi)$ before normalization. The only discrepancy is at $p^2\mid n$, negligible by square counting for $p\ge x^a$. The remaining $t(p)<a$ part of $m_b J_s$ tends to zero in normalized upper limit as $a\downarrow0$ by (2). Subtract the bare term for the multiplier $m_b-1$.

Here is the analytic support argument in detail. The functions form a locally bounded family as $N\to\infty$ by (2), since
\[
 |1-e^{-zv}|\le e^{\max(0,-\Re z)v}\min(2,|z|v).
\]
For the marked function at most $1/a$ prime choices occur. The missing factor in the positive majorant costs at most $1/a$, and there is no missing factor for $p\mid n/p$. Thus subsequences can be taken to converge locally uniformly to entire functions $F_0,F_B$. For each such limit put $\Delta=1/2$ in the bare case and $\Delta=1/2-c$ in the marked case. For every fixed $0<\epsilon<\Delta$ one has
\[
 |F(z)|\ll_{\epsilon,B} (1+|z|)^{20}
                  e^{-(\Delta-\epsilon)\Re z}\qquad(\Re z\ge0).         \tag{3}
\]
Indeed use the expansion $J_z(r)=\sum_{d\mid r}\mu(d)e^{-z t(d)}$, $r=n$ or $n/p$. Insert a fixed smooth cutoff equal to one through $\Delta-\epsilon$ and zero from $\Delta-\epsilon/2$. The retained divisor sum is negligible on all of $I$ by the [maximal discrepancy proof (C)](audit-jordan-improvement.md). In the marked version $pd\le x^{1/2-\epsilon/2}$ and the number of representations per modulus is at most $\tau(pd)$ even when $p\mid d$. The bare version uses modulus $d$. All scalar coefficients are bounded. For the remainder multiply the complementary cutoff times $e^{-zv}$ by a fixed smooth function equal to one through 1 on the positive axis and zero from 2, extending by zero for $v<0$. Its Fourier transform is bounded by a constant times the right side of (3) times $(1+|\xi|)^{-20}$ by twenty derivatives. Fourier inversion on the divisor sum gives the product over $\ell\mid r$ of $1-e^{i\xi t(\ell)}$. Apply (2) at $R=1+|\xi|$, with the fixed marked loss just explained. This proves (3) pointwise for the limit, with the displayed uniform polynomial.

Let $T>0$ have half-Cauchy density $2/(\pi(1+T^2))$. For any boundary majorant $|F(\pm i sT)|\le M(T)$ and positive $g$ with finite logarithmic mean and $\mathbb E(M/g)<\infty$,
\[
 |F(s)|\le e^{-\Delta s}\exp(\mathbb E\log g(T))\,
                             \mathbb E[M(T)/g(T)].                      \tag{4}
\]
For the proof use the bounded analytic function $F(z)e^{(\Delta-\epsilon)z}/(1+z)^{21}$ in the right half-plane. Map the disk by $z=s(1+w)/(1-w)$, apply the sub-mean inequality for log modulus at zero and take radii to one by reverse Fatou, using boundedness above. The harmonic measure is Cauchy of scale $s$. The mean of $\log|1+i sT|$ is $\log(1+s)$, obtained from the disk averages of $\log|(1+s)+(s-1)w|$ and $\log|1-w|$. Thus the denominator cancels. Apply ordinary Jensen to $\log(M/g)$ and let $\epsilon\downarrow0$. A zero at the evaluation point is harmless.

## 4. Angular average of the absolute convolution

Use $f_z(v)=(1-e^{-zv})/v$ for $v>0$ and define nonnegative functions
\[
       d(v)=2|\sin(v/2)|/v,\qquad
       A(v)=\sum_{k\ge1}\frac{d^{*k}(v)}{k!}
\]
with additive convolution on the positive half-line. For residual total exponent $w>0$ and real $\tau\ne0$ the signed and absolute formulas are
\[
   \sum_{k\ge1} f_{i\tau}^{*k}(w)/k!=i\tau,\qquad
   \sum_{k\ge1}|f_{i\tau}|^{*k}(w)/k!=|\tau| A(|\tau|w).
\]
The first follows by taking Laplace transforms and using $\exp(\log((\lambda+i\tau)/\lambda))-1=i\tau/\lambda$ for $\lambda>0$. The second is a change of scale. The series are absolutely convergent locally by the simplex volume bound and $|f_{i\tau}|\le|\tau|$.

In §2 use the centering $w_n=b_n+(a_n-2b_n)$ before taking absolute values. The first term contributes the signed convolution and the second costs at most twice the absolute one. For a distinguished exponent $v=t(p)$ the other factors have total exponent $w=1-v$, and the sum over choices of $p$ changes $1/k!$ into $1/(k-1)!$. There is at least one remaining factor since $v<b<1/2$. For fixed $\tau$ the truncation at a positive least exponent can be removed by (2) and absolute convergence, using the fixed losses for $B$. Hence a valid upper bound in (4) for $F_B$ is
\[
     M_B(T)=\int_B f_s(v)\,sT[1+2A(sT(1-v))]\,dv.                      \tag{5}
\]
For $F_0$ simply use $sT[1+2A(sT)]$. In this bare formula the prime component is included, using the miss hypothesis in its signed bound.

Write $\alpha=4/\pi$, $q=1+\alpha$ and
\[
  C=\exp\left(2\alpha\sum_{j\ge1}\frac{\log j}{4j^2-1}\right).
\]
For $\lambda>0$, Fourier expansion of $2|\sin(v/2)|$ gives
\[
 \begin{aligned}
 1+\int_0^\infty e^{-\lambda v} A(v)\,dv
 &=\exp\left(\int_0^\infty e^{-\lambda v}d(v)\,dv\right)\\
 &=\exp\left(\alpha\sum_{j\ge1}
                 \frac{\log(1+(j/\lambda)^2)}{4j^2-1}\right)
 \le C(1+\lambda^{-\alpha}).
 \end{aligned}                                                          \tag{6}
\]
Indeed the cosine coefficients give $2|\sin(v/2)|=2\alpha\sum_{j\ge1}(1-\cos(jv))/(4j^2-1)$ by integration over a period, with absolutely summable coefficients. All summands in this representation are nonnegative. The Laplace integral of $(1-\cos(jv))/v$ is $\frac12\log(1+(j/\lambda)^2)$ by differentiating in $j$. Use $1+(j/\lambda)^2\le j^2(1+\lambda^{-2})$, $\sum(4j^2-1)^{-1}=1/2$ and $\alpha/2<1$. Integrating (6) at $\lambda=t/Y$ against $e^{-t}t^{q-1}dt/\Gamma(q)$ yields
\[
 \int_0^\infty\frac{A(v)}{(1+v/Y)^q}dv
       \le \frac{C Y^\alpha}{\Gamma(1+\alpha)}+C-1.                     \tag{7}
\]
This choice of $q$ uses $\Gamma(q-\alpha)=1$.

In (4) take $g(T)=T(1+T)^q/(1+T^2)$. Then
\[
  \mathbb E\log T=0,\quad \mathbb E\log(1+T^2)=2\log 2,\quad
  h=\mathbb E\log(1+T)=\tfrac12\log 2+\frac{2G}{\pi},\qquad
  G=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2}.
\]
For the last identity put $T=\tan\theta$, integrate $\log(\cos\theta+\sin\theta)-\log\cos\theta$ on $(0,\pi/2)$, and use $\int_0^{\pi/4}\log\tan\theta\,d\theta=-G$ by the power series after $\tan\theta=v$. The ordinary log-sine integral follows by the double-angle formula. For one residual total $w$, the factor after (4) apart from $e^{-\Delta s}$ is consequently at most
\[
 \frac{e^{qh}}{2\pi}
 \left[\frac{s}{\alpha}
        +\frac2w\left(\frac{C(sw)^\alpha}{\Gamma(1+\alpha)}+C-1\right)\right].
\]
Here the factor $sT$ in (5) cancels $T$ in $g$ and (7) follows after the substitution $v=sTw$. In the range $s\ge1,\ 0\le t\le b,\ w=1-t$, the preceding quantity is at most
\[
              R(t)=4.5 s^{1.274}(1-.273t)+1.07s+\frac{2.3}{1-b}.        \tag{8}
\]
The rational bounds behind this are in §6. Use $(1-t)^{\alpha-1}\le1-(\alpha-1)t$ by concavity.

We have $|F_0(s)|\le e^{-s/2}R(0)$ and $|F_B(s)|\le e^{-(1/2-c)s}\int_B f_s(t)R(t)\,dt$. The bounds hold for every subsequential limit, hence for the upper limits of the moduli of the original functions along the given sequence. At fixed $a>0$ sum over a fixed partition of $[a,b)$ with edges allocated once. Refine after the upper limit, then let $a\downarrow0$ by §2. This proves
\[
 \limsup_N\left|\Pi^{-1}\sum_{n\in I}w_n H_{b,s}(n)\right|
   \le e^{-s/2}\left[R(0)+\int_0^b\frac{e^{st}-1}{t}R(t)\,dt\right]
   =:\mathcal E(s,b).                                                  \tag{9}
\]

## 5. Deleting the prime, semiprime and high-count layers

By §2, $\Pi^{-1}\sum (1-a_n)H_{b,s}(n)$ has the same absolute upper bound as (9). The prime part tends to $-(1-e^{-s})$. For a squarefree semiprime off null boundaries the only nonzero contribution to this sum is when both exponents exceed $b$. There $m_b=0$, so the upper cost is at most
\[
        3\int_b^{1/2}\frac{dt}{t(1-t)}=3\log((1-b)/b).
\]
Indeed the actual prime density is at most four and the unweighted density is one. We used $J_s\le1$ and the smaller coordinate to remove the factorial. Both factors below the cutoff are impossible eventually since $2b<1$.

At least one factor is below $x^b$ on any $k\ge3$ product because $3b>1$. In particular $0\le H_{b,s}\le(k-1)J_s$ there. Since $a_n\ge0$, the tail $k>K$ of $(1-a_n)H_{b,s}$ costs at most the **unweighted** integral
\[
   \mathcal U_K(s)=\sum_{k>K}(k-1)\frac{f_s^{*k}(1)}{k!}.               \tag{10}
\]
As before, first truncate the least exponent away from zero to use the fixed simplex laws, then use (2). Thus the lower limit in (1) is at least
\[
      1-e^{-s}-3\log((1-b)/b)-\mathcal E(s,b)-\mathcal U_K(s).          \tag{11}
\]

There is an exact positive series for (10). For a formal variable $z$, with $(z)_n=z(z+1)\cdots(z+n-1)$,
\[
 \sum_{k\ge1}\frac{z^k f_s^{*k}(1)}{k!}
       =e^{-s}\sum_{n\ge1}\frac{s^n(z)_n}{n!(n-1)!}.                     \tag{12}
\]
Indeed the Laplace transform of the convolution exponential, including its unit atom, is $((\lambda+s)/\lambda)^z=(1-s/(\lambda+s))^{-z}$. Expand by the binomial series and invert each power of $\lambda+s$. The nonnegative expansion for $z\ge0$ justifies the inversion by equality of Laplace transforms and continuity of the two densities on the positive axis. Local uniform convergence follows from the factorials on the right and the simplex volume bound on the left. In particular the coefficient of $z^k$ divided by $s$ is the probability of $k$ cycles in a uniform permutation of random size $1+\operatorname{Poisson}(s)$. This interpretation is optional. The calculation uses only (12).

## 6. Rational certificate

Run [jordan-tilt.py](jordan-tilt.py) with ordinary Python 3. The comparisons use rational arithmetic exclusively.

* The bounds $1.273<\alpha<1.274$ follow by two successive alternating bounds in the Machin formula. For the sum defining $C$ keep $j\le128=M$. Its remaining log sum before multiplication by $2\alpha$ is at most $(1+1/M^2)(1+\log M)/(4M)$ by the integral test. This gives $C<1.85$. The 11-term upper partial sum for $G$ gives $e^{qh}/(2\pi)<1.35$.
* Under density $t e^{-t}$ on $(0,\infty)$, the expectation of $\log t$ is $1-\gamma$. For example use the densities $(1+1/n)t(1-t/n)^{n-1}$ on $0<t<n$, whose log expectations are $\log n+1-H_{n+1}$ by differentiating the beta integral, and then apply dominated convergence. Hence $\Gamma(1+\alpha)\ge1+(\alpha-1)(1-\gamma)>1.11$ by $e^u\ge1+u$ and $\gamma<H_{256}-8\log2$. Together these inequalities give (8).
* All positive real logs are reduced to $1\le y\le2$ and bounded by the series of $2\operatorname{artanh}((y-1)/(y+1))$ through 20 terms and a geometric tail. The power $s^{1.274}$ is rounded upwards on a grid of $1/1000$ by integer comparison of 500th powers. The integral in (9) uses $\sum_{j\ge1}(sb)^j/(j\,j!)$ for the constant part and $(e^{sb}-1-sb)/s$ for the linear part. For the former use $3s$ terms and a geometric upper tail with ratio $sb/(3s+1)$, and for the latter a lower partial sum because the coefficient is negative. The multiplier $e^{-s/2}$ is bounded above by the reciprocal of a lower partial sum. Rounding $s^{1.274}$ upward is valid since its full integrand contains the positive factor $1-.273t$.
* In (12) compute $c_{n,k}=[z^k]\,(z)_n$ up through $k=K$ by $c_{n,k}=(n-1)c_{n-1,k}+c_{n-1,k-1}$. The weighted total $U_n=\sum_k(k-1)c_{n,k}$ obeys $U_1=0$ and $U_n=nU_{n-1}+(n-1)!$ for $n\ge2$. After subtracting the first $K$ entries use $n\le M'=4s+32$. The remaining sum before multiplication by $e^{-s}$ is bounded by
\[
          \frac{s^{M'+1} M'}{M'!}\frac1{1-s/M'}
\]
since each permutation has at most $n$ cycles. The resulting upper bound uses the lower Taylor partial sum through $M'$ for $e^s$.

Here are the ceilings for the four debits and the floor of the combined lower bound in (11), all in millionths. The final column uses the unrounded rational bounds.

| $K$ | $e^{-s}$ | Semiprimes | Angular error | High counts | Lower |
|---:|---:|---:|---:|---:|---:|
| 13 | 1 | 662682 | 127878 | 163029 | 46412 |
| 14 | 1 | 529370 | 83979 | 137290 | 249362 |
| 15 | 1 | 420689 | 69647 | 100173 | 409492 |
| 16 | 1 | 336352 | 48257 | 80072 | 535319 |

These comparisons prove the stated margins subject to the arithmetic inputs in §2. A possible change of multiplier would subtract a small multiple of $\binom{m_\delta}{2}$ at a lower fixed $\delta$. Such a change would require a new sign and tail analysis and is unused here. No Lean verification, external publication or conclusion proving the remaining upper estimate is part of this note.
