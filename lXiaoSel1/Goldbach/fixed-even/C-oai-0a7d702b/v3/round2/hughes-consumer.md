# What survives a reflected, moving-shift extension of the Hughes estimate?

Astra, paper analysis for batch 23. The results below concern the consumer. They assume no new large-shift theorem. Two comparison measures are constructed separately. Neither asserts a counterexample concerning the actual primes.

* **Real primes.** Even the entire positive pair count on rows that have a Hughes mark is negligible in units of $\Pi$. Equation (4) gives a bound uniform in the small-factor cutoff. On the compact signed support the intersection is empty.
* **The original factorization.** A positive comparison measure vanishing on all prime indices passes arbitrary-log Type I and the reflected Hughes prime comparison in the original factorization, including the absolute value over cofactors. Yet its *specified* compact signed sum is large. It also respects the fourfold polytope upper bound.
* **All translated factorizations.** A different measure passes the prime comparison even with arbitrary small multiplier weights and translations. It defeats the stronger arbitrary-weight Type II conclusion and the desired positive pair upper bound. This second example leaves the specified signed sum open.

## 1. Consumer and scale

Use $N=2x$, $L=\log x$, $I=(x/2,x]$, $\Pi=x/(2L)$, $y=\exp(L^{1/10})$. Denote by $B_y(t)$ the normalized indicator of no prime factor below $y$, with multiplier $C_y=\prod_{\ell<y}(1-1/\ell)^{-1}$. Write $S$ for the binary singular series in [the window](../scout/ford-window.md), so $S\asymp N/\varphi(N)$,
\[
 a_n=\frac{1_{\mathbb P}(N-n)\log(N-n)}{S},\quad
 b_n=\frac{B_y(N-n)}{S},\quad w_n=a_n-b_n \qquad(n\in I).
\]
The relevant statements are [compact (2)](ford-compact.md), [the Möbius window (1)–(4)](../scout/mu-window.md), and [the positive pair reduction](ford-variance.md). Take $\zeta=.1663-2\varepsilon$ or $.1515-2\varepsilon$, $0<\eta<\zeta/2$ fixed and $\varepsilon$ sufficiently small. For the second choice the compact test below means the same divisor difference with $\lambda(d)=\mu(d)1_{d_+\le Y}$.

[Hughes, Theorem 12](https://arxiv.org/pdf/2612.15815v1#page=5) compares $\Lambda(ah-\nu)$ with its presieved model in a sum of absolute values over $h$, on $x<ah-\nu\le 2x$, with **fixed** nonzero shift. For given $A>0$ the bound is $O(xL^{-A})$. The coefficient on $a$ is a product of unit-disc prime coefficients. By [§2](https://arxiv.org/pdf/2612.15815v1#page=7) the multiplier is a product of one prime in each of a fixed positive number of selected bands
\[
 e^{w_i}<\ell\le e^{cw_i},\qquad
 w_1=L^\kappa,\quad w_{i+1}=8cw_i,\quad cw_i\le L^\vartheta,
 \quad c\ge2,\quad 0<\vartheta<1/2,\quad
 0<\kappa<\min(\vartheta,(1-2\vartheta)/3).
\]
[Theorem 36](https://arxiv.org/pdf/2612.15815v1#page=40) also allows starts down to $C^\flat\log L$ with sufficiently large fixed $C^\flat$. [Remark 44](https://arxiv.org/pdf/2612.15815v1#page=44) expressly leaves growing shifts outside the uniformity. The local text has SHA-256 095a0fc473fa5c1a0b2ffd3def514cf9bdc042d9799fa5a839690ac5941063f0.

Grant hypothetically the reflection to $N-ah$ and the clipped product interval $ah\in I$. Use the model threshold just below $y$ to match the strict convention, allowed by $L^B\le w\le\exp(L^{1-\kappa})$. Discarding prime powers costs $x^{1/2+o(1)}$ since each reflected argument has at most $\tau(ah)$ representations. For $w_n$ the estimate in $\Pi$ units is $O(L^{1-A}/S)$, excellent on its support. Fixed logarithmic losses can be absorbed by first choosing $A$ higher. By contrast, the error from [Theorem 3](https://arxiv.org/pdf/2612.15815v1#page=2), even under a corresponding reflection, would allow $O(L^{1/2+\delta}/S)$ in those units and the cofactor there has a multiplicativity restriction.

Multiplying **all** bands once still gives
\[
 \log a\le \frac{8c}{8c-1}L^\vartheta=o(L).
\]
Thus grouping bands cannot produce the left prime $p\ge x^\eta$. Even repeating complete groups would require $\gg_\eta L^{1-\vartheta}$ groups. The resulting product would be smooth. For $Z=\exp(L^\vartheta)$ and fixed $\epsilon>0$ the entire smooth alternative in the stronger Type II test is already negligible. Indeed
\[
 \sum_{\substack{m\ge x^\epsilon\\P^+(m)\le Z}}\frac{\tau(m)}m
 \le e^{-\epsilon L/\log Z}
 \prod_{\ell\le Z}(1-\ell^{-1+1/\log Z})^{-2}
 \ll (\log Z)^{O(1)}e^{-\epsilon L/\log Z}.
 \tag{1}
\]
The product bound follows by summing $O(1/\ell)$ over primes. Multiplying by $O(xL^2)$ covers $\sum_{r:\,mr\in I}\tau(r)|w_{mr}|$ after the factor $1/m$. This saves every log power, even for adversarial divisor-bounded coefficients. Changing the ambient scale until $L^\vartheta$ is comparable with $\log p\gg_\eta L$ would require $\log X\gg_\eta L^{1/\vartheta}$, whereas the primes being compared have size $\asymp x$. A bound with ambient cost $X(\log X)^{-A}$ would give no useful localization here.

## 2. Switching marks and an actual upper bound for the marked pairs

In compact (2) the variable $n=pr$ has $p\in[x^{u_j},x^{u_{j+1}})$ prime, $\eta=u_0<\cdots<u_h=\zeta$, and squarefree $r$ with $P^-(r)\ge x^{u_{j+1}}$. No positive band product divides $pr$. Switching the mark to a divisor of $r$ or repartitioning the factors preserves this obstruction.

For the smoothed divisor sum $H_\Phi$, [compact §2](ford-compact.md) and [its audit](audit-ford-compact.md) also give, uniformly for $2\le Z\le \exp(L^\vartheta)$,
\[
 \sum_{\substack{n\in I\\P^-(n)\le Z}}(a_n+b_n)|H_\Phi(n)|
 \ll_\Phi \Pi\,\frac{\log(2Z)}{L}.                                      \tag{2}
\]
In that proof take $T=1+|\xi|$, $U=x^{.01/T}$. When $2\le Z\le U$ the additional forced prime costs $\ll\sum_{\ell\le Z}T\log\ell/(\ell L)\ll T\log(2Z)/L$. For $2\le U<Z$ use $1\le100T\log(2Z)/L$. When $U<2$ the crude $O(xL^2)$ is already covered by $T^{17}\Pi\log(2Z)/L$ uniformly. This verifies the moving cutoff directly. No estimate with an onset depending on a moving $\eta$ is invoked. This argument concerns the smooth divisor sum.

The free integer in the pair reduction need not be rough. There is a stronger upper bound here that uses genuine primes and handles the **two** forms at once. Keep
\[
 \mathscr R=[x^{1-\zeta},x^{1-\eta}/2]\cap\mathbb N,\quad
 \mathscr P_r=(x/(2r),x/r]\cap\mathbb P,\quad m_r=|\mathscr P_r|,\quad
 R=x^{\eta/2},\quad G(t)=\sum_{d\le t}\mu^2(d)/\varphi(d),
\]
\[
 W(r)=\left(G(R)^{-1}\sum_{d\le R}\mu(d)c_d(r)/\varphi(d)\right)^2,\quad
 F_r=\sum_{p\in\mathscr P_r}a_{pr}.
\]
Here $c_d$ is the Ramanujan sum. For $\mathcal E\subseteq\mathscr R$ restrict the two sums
\[
 V_{\mathcal E}=\sum_{r\in\mathcal E}W(r)m_r,\quad
 Q_{\mathcal E}=\sum_{r\in\mathcal E}\frac{W(r)}{m_r}
       \sum_{p\ne q\in\mathscr P_r}a_{pr}a_{qr}                          \tag{3}
\]
to the indicated rows, with ordered pairs. Use $V,Q$ for the full versions. For $2\le Z\le R$ let $\mathcal E_Z=\{r\in\mathscr R:P^-(r)\le Z\}$. Then
\[
 \boxed{\displaystyle
 V_{\mathcal E_Z}+Q_{\mathcal E_Z}
   +\sum_{r\in\mathcal E_Z} W(r)(F_r-m_r)^2/m_r
      \ll_\eta \Pi\,\frac{\log(2Z)}{L}.}                                 \tag{4}
\]
At Hughes scale this gives $O_\eta(\Pi L^{\vartheta-1})$, even with absolute values and bounded masks in the pair sum. Since $p,q>x^\eta$, a direct band mark on either $pr$ or $qr$ must lie in $r$.

### Proof of (4)

Use independent uniform residues at each prime for complete means, denoted by $\mathbf E$. The facts $G(t)=\log t+O(1)$ for $t\ge1$ and $W=(\sum_{d\mid r,\ d\le R}\gamma_d)^2$ with $|\gamma_d|\le1$ are verified in [the pair audit §1](audit-ford-variance.md). For prime $\ell\le Z$ and squarefree $(e,\ell)=1$ one has
\[
 \mathbf E[W\mid \ell e\mid r]\ll_\eta
                 \tau(e)^2\log(2\ell)/L^2.                            \tag{5}
\]
Indeed, at $\ell\mid r$ cancellation of indices $j,\ell j$ leaves only $R/\ell<d\le R$, $(d,\ell)=1$. Split $d=uv$ with $u\mid e$, $(v,e\ell)=1$. Then $c_u(r)=\varphi(u)$. Cauchy over $u$ and orthogonality over $v$ bound the mean by
\[
 \frac{\tau(e)}{G(R)^2}\sum_{u\mid e}
 \sum_{R/(\ell u)<v\le R/u}\frac{\mu^2(v)}{\varphi(v)}.
\]
Each inner sum is $O(\log(2\ell))$, including the case when the lower limit is below one. This proves (5). Taking $e=1$, multiplying by $1/\ell$ and summing the interval counts over $p$ gives the required estimate for $V_{\mathcal E_Z}$, with rounding $O(x^\zeta ZR^2)$, as in [the pair audit §2](audit-ford-variance.md).

For $Q_{\mathcal E_Z}$ split $x/r$ into dyadic ranges $[M,2M)$ so $p,q\in[M/2,2M]$, $\log M\asymp_\eta L$, $m_r\gg_\eta M/L$. Fix distinct $p,q$ and $\ell$. The remaining $r$ form an interval of length $O(x/M)$ before enforcing divisibility and primality. Sift $N-pr,N-qr$ with an auxiliary upper square of radius $D=x^{1/20}$ using primes
\[
 5\le s\le D^{1/100},\qquad s\nmid N\ell pq(p-q).
\]
The forbidden roots are distinct and nonzero. For clarity, build the square for independent indicators with probabilities $g_s=2/(s-1)$, rather than $2/s$. Conditional on all indicators $1_{s\mid r}$, the actual forbidden-root indicators under the complete mean are independent, with probabilities $g_s$ when $s\nmid r$ and zero otherwise. Thus the conditional mean of any nonnegative square is at most its independent mean times
\[
             \prod_{s\mid r,\ s\ {\rm used}}(1+2/(s-3)).
\]
This follows by conditioning on zero for all the indicated Bernoulli variables. The weight $W$ depends only on divisibility indicators.

Here are details of the auxiliary square. Set $h_s=g_s/(1-g_s)$, extend $h,g$ multiplicatively on squarefree products of the used primes, and $H=\sum_{d\le D}h(d)$ on that support. With $B_d$ the product of indicators indexed by $d$, take $(\sum_{d\le D}\lambda_d B_d)^2$ where
\[
 \lambda_d=\frac{\mu(d)h(d)}{g(d)H}
           \sum_{\substack{k\le D/d\\(k,d)=1}}h(k).
\]
Thus $\lambda_1=1$, $|\lambda_d|\le\prod_{s\mid d}(1-g_s)^{-1}\le d$. Expanding $g([d,d'])=g(d)g(d')\sum_{k\mid(d,d')}1/h(k)$ and inverting the divisor sums gives the independent mean $1/H$. Equivalently $\sum_{k\mid d,\ d\le D}\lambda_d g(d)=\mu(k)h(k)/H$ with $k$ fixed. Under the full Euler mass the expected log divisor is $\sum_s g_s\log s\le .02\log D+O(1)$, so a fixed fraction lies below $D$. By Mertens, writing $\rho(t)=t/\varphi(t)$,
\[
 1/H\ll\prod_{s\ {\rm used}}(1-g_s)
       \ll \rho(N)^2\rho(|p-q|)^2/L^2 .
\]
Indeed the ratio of $1-g_s$ to $(1-1/s)^2$ is $1+O(s^{-2})$, and omission of $\ell,p,q$ costs only an absolute constant.

Expand the conditional loss product over $e\mid r$. On $\ell\mid r$, (5) and $\prod_{s\ge5}(1+8/(s(s-3)))<\infty$ bound the complete mean of $W$ times this product by $O_\eta(\log(2\ell)/L^2)$. Passing to the unconditional mean adds $1/\ell$. In counting actual $r$, expand the two squares before taking the CRT remainders. There are at most $R^2D^2$ index tuples, auxiliary coefficients of product at most $D^2$, and at most $D^2$ residue classes per tuple. The extra condition $\ell\mid r$ has a single residue. The total rounding after summing over all $\ell,p,q$, dyads and prime log weights is
\[
 \ll x^{2\zeta+3\eta/2+.30+o(1)}=o(x^{.8}).
\]
This uses $1/m_r\le1$ for the rounding. The prime indicator is bounded above by the square since both primes would exceed the sieving range.

Finally
\[
 \sum_{\substack{M/2\le p,q\le 2M\\p\ne q}}\rho(|p-q|)^2
                        \ll_\eta (M/L)^2.
\]
Expand $\rho(n)^2=\sum_{d\mid n}b(d)$ with $b$ multiplicative, supported on squarefrees, $b(s)=(1-1/s)^{-2}-1=O(1/s)$ for primes. For $d>\sqrt M$ the divisor tail per pair is $M^{-1/2+o(1)}$. For $d\le\sqrt M$ and fixed prime $p$, the prime count $q\equiv p\bmod d$ is $\ll M/(\varphi(d)\log M)$ by the one-root upper sieve, since $p>d$. This also follows by applying the preceding square to the progression with radius $(M/d)^{1/10}$, local probability $1/s$ for $s\nmid d$ and sieving limit the hundredth power of the radius. Its rounding is $O((M/d)^{.6})$. Now $\sum b(d)/\varphi(d)<\infty$.

The factors $(L/S)^2$ from prime logs absorb $\rho(N)^2/L^2$. Including $1/m_r\ll L/M$ leaves $O_\eta(x\log(2\ell)/(\ell L^3))$ per dyad and $\ell$. Sum over $O(L)$ dyads and $\ell\le Z$ to get (4) for $Q$. Finally $(F_r-m_r)^2\le F_r^2+m_r^2$, and the diagonal costs $O_\eta(L^3x^{-\eta})V_{\mathcal E_Z}$. This finishes the proof.


## 3. An obstruction for the fixed signed weight at the original alignment

Here the test information consists of the prime-model comparison for the factorization $ah=n$, maximal Type I, pointwise size and positivity, and the fourfold polytope bound. We construct a comparison measure passing all of them, with $a^{(0)}_n=0$ whenever $n$ itself is prime. This addresses a fixed signed weight, even without invoking an adversarial right factor. Section 5 gives the optional thinning to prime log height.

Let $\mathcal D=[x^{.01},x^{.499}]$ and $\mathcal D_P=\mathcal D\cap\mathbb P$. Use $v\in I$ as a continuous size variable. Set
\[
 H_0(v)=\frac{\log v}{6}
   \sum_{\substack{d,e\in\mathcal D_P\\ v/(de)\in\mathcal D}}
          \frac1{de\log(v/(de))},\qquad C(v)=\frac1{2H_0(v)}.
\]
For $d\in\mathcal D_P$ let
\[
 J_d(v)=\frac{C(v)\log(v/d)}2
       \sum_{\substack{e\in\mathcal D_P\\ v/(de)\in\mathcal D}}
                        \frac1{e\log(v/(de))}.
\]
The dependence on $v$ in the logarithms is retained to arbitrary logarithmic accuracy.

Uniformly in $v$,
\[
 H_0(v)=\alpha+o(1),\qquad
 \alpha=\frac16\int_{\substack{.01\le u,t,1-u-t\le .499}}
                    \frac{du\,dt}{ut(1-u-t)},\qquad .77<\alpha<.823 .
\]
Indeed the measures $\sum_{d\in\mathcal D_P}d^{-1}\delta_{\log(d)/L}$ converge by Mertens to $du/u$ there. The moving edges differ by $O(1/L)$ and are controlled by arbitrarily small fixed boundary strips. In the full region $0<u,t,1-u-t<1/2$, integrating in $t$ gives
\[
 \frac13\int_0^{1/2}\frac{-\log(1-2u)}{u(1-u)}du
 =\frac13\left(\frac{\pi^2}6+\frac{\pi^2}{12}\right)
 =\frac{\pi^2}{12}.
\]
The two terms follow by $s=2u$ and $s=1-2u$ after partial fractions and the elementary power series integrals. Removing any of the three coordinates below $.01$ costs in total at most $.02/(.98\cdot .99)$. Removing any above $.499$ costs at most $.001(1-\log(.002))/(.499\cdot .5)$. These bounds give the stated interval. Thus $.60<C(v)<.65$ for large $x$. Uniformly in $d,v$,
\[
                 0\le J_d(v)\le .65\log(49.9)+o(1)<2.6.
\]
To see this, put $s=\log(v/d)/L$. The sum including the logarithmic prefactor and excluding $C$ tends uniformly to the integral of $s/(2t(s-t))$ on $.01\le t,s-t\le .499$. Its endpoints are symmetric about $s/2$, so its value is at most $\log(.499/.01)$. Uniform Mertens and partial summation apply since both variables stay away from zero. The functions $H_0,C,J_d$ have uniformly bounded total variation on $I$. Each indicator in the prime sums has at most two jumps, the log ratios are bounded and monotone on their active interval, the reciprocal prime masses are bounded, and $H_0$ stays away from zero.

Define the following multiplier of $b_n$ on $I$.
\[
 D_0(n)=
 \begin{cases}
 0 & n\text{ prime},\\
 1-C(n)& n\text{ a product of three distinct primes in }\mathcal D_P,\\
 1+J_d(n)& n=d s,\ d\in\mathcal D_P,\ s\text{ prime},\\
 1&\text{otherwise}.
 \end{cases}
 \qquad a^{(0)}_n=D_0(n)b_n,\quad w^{(0)}_n=a^{(0)}_n-b_n.               \tag{6}
\]
In the third line $s\ge x^{.501}/2>\sqrt x$ so $d$ is unique. In the second line every pair of primes has product at least $x^{.501}/2$. Thus the only nontrivial divisors up to $\sqrt x$ on the changed support are individual primes in $\mathcal D_P$.

**Maximal Type I.** For every fixed $A$,
\[
 \sum_{k\le\sqrt x}\sup_{J\subset I}
 \left|\sum_{\substack{n\in J\\k\mid n}} w^{(0)}_n\right|
                         \ll_A xL^{-A},                              \tag{7}
\]
where $J$ ranges over intervals. The elementary input from [the pair audit §3.1](audit-ford-variance.md) is, for $h=1,d,de$ with $d,e\in\mathcal D_P$, on each interval $J'$ of $v\in I$ with $v/h\ge x^{.01}$,
\[
 \sum_{s\in\mathbb P:\,hs\in J'} b_{hs}
       =\int_{J'}\frac{dv}{h\log(v/h)}+O_A((x/h)L^{-A}).               \tag{8}
\]
All primes of $h$ exceed $y$. The same alternating brackets of order $C_A\log L$ use moduli $y^{O_A(\log L)}=x^{o(1)}$, within maximal prime distribution at scale $x/h\ge x^{.01}$. The normalized Euler product differs from one by $O(L/y)$ uniformly, allowing any fixed power saving. Partial summation and the prime number theorem supply the logarithmic integral. Bounded-variation factors can be inserted with the same error order.

For $k=d\in\mathcal D_P$, sum the removed triples through the other two labels $e,s$, counted twice. Equation (8) gives their main density in $dv$ as
\[
 \frac{C(v)}{2d}\sum_{\substack{e\in\mathcal D_P\\ v/(de)\in\mathcal D}}
          \frac1{e\log(v/(de))}=\frac{J_d(v)}{d\log(v/d)}.
\]
This equals the density added on $ds$, by (8) with $h=d$. The sum of the absolute errors over $d$ is $O_A(xL^{-A})$ since $\sum_{d\in\mathcal D_P}1/d=O(1)$. Repeated factors introduced in unrestricted labeled sums have total count $O(x^{.99})$ by summing $x/d^2$ over $d\ge x^{.01}$, and only bounded multiplicity. For $k=1$ the removed triple density through all six orderings is
\[
       C(v)H_0(v)/\log v=1/(2\log v).
\]
The added two-factor density is three times this, by summing the single-prime marginals. The net addition $1/\log v$ cancels the prime line of (6), again by (8). Every other $k\le\sqrt x$ has an empty changed support. This proves (7).

**Hughes and the compact sign.** For any $1<a\le\exp(\sqrt L)$, $w^{(0)}_{ah}=0$ identically on $I$ once $x$ is large. This annihilates the original reflected comparison against $B_y$ with no size restriction on the cofactor mask. Section 5 treats the other presieve cutoffs. Also $0\le a^{(0)}\le 3.6 b$, so [the model formula (4)](../scout/mu-window.md) gives the fourfold upper bound on every stated polytope.

For the prescribed compact coefficients use a fixed mesh smaller than $.00025$ and $\varepsilon<10^{-4}$. On a changed triple with $x^\eta\le p=P^-(n)<x^\zeta$, at most one of its factors is below $x^\zeta$ because $2\zeta+.499<1$. Both remaining primes $r_1,r_2$ lie above $x^\zeta$ and below $Y$. Their log coordinates $t_i=\log r_i/L$ satisfy $\Phi(t_i)=1$, $t_i+u_j\ge 1-.499-.00025-O(1/L)>1/2$ when $x^{u_j}\le p<x^{u_{j+1}}$. The coefficients of $r_i$ equal $-1$ and that of $r_1r_2$ is zero, in both windows. The unit divisor contributes zero. Thus $A_j(r_1r_2)=-2$ on these triples. On any changed pair entering the compact sum, the remaining prime exceeds $\sqrt x$, so $A_j=0$. There are no prime indices in that sum.

In particular take
\[
 \mathcal R_0=\{r_1r_2:\ r_i\in\mathbb P,\quad
              x^{.430}\le r_1<x^{.440}\le r_2<x^{.450}\}.
\]
For all such $r$, $x/r$ has log coordinate in $[.11,.13]$, the whole prime interval $\mathscr P_r$ is eligible, and [the model row estimate](audit-ford-variance.md) gives $\sum_p b_{pr}=(1+o(1))m_r$. By the prime number theorem and Mertens,
\[
 \sum_{r\in\mathcal R_0}m_r=(c_0+o(1))\Pi,\qquad
 c_0=\int_{.430}^{.440}\int_{.440}^{.450}
                   \frac{du\,dt}{ut(1-u-t)}>.0038.                   \tag{9}
\]
Here $m_r=(1+o(1))\Pi/[r(1-\log r/L)]$ uniformly. In fact $c_0\ge .0001/(.44\cdot .45\cdot .13)$. All other changed triples entering the sum have the same sign. Therefore for the left side of [compact (2)](ford-compact.md),
\[
           \mathcal T_{\rm compact}(w^{(0)})
                         \ge(1.2c_0+o(1))\Pi>.0046\Pi.               \tag{10}
\]
The same signs also apply directly to the sharp boundary divisor sum on this changed support. Both remaining primes fall in $(D/p,D]$ since each pair product exceeds $x^{.501}/2$, and their product exceeds $D$. A changed two-factor index contributes zero.

This model falsifies a deduction using only the specified estimates at the original alignment. Additional genuine-prime information may distinguish it. In particular, a shift in the factorization $ah=n+\Delta$ can destroy the exact zero. No all-translation assertion about (6) is used.

## 4. Allowing arbitrary translations and arbitrary weights on the small multipliers

Consider, for any signed sequence $u$ on $I$, the norm
\[
 \mathcal H(u)=\sum_{h\ge1}
  \left|\sum_{\substack{A_0\le a\le A_1\\ \sigma ah-\Delta\in J}}
                  \xi_a u_{\sigma ah-\Delta}\right|,
 \quad A_1=\exp(\sqrt L),\quad 2\le A_0\le A_1,\quad |\xi_a|\le1,
 \quad J\subset I\text{ an interval}.                                 \tag{11}
\]
Here $\sigma=\pm1$, $\Delta$ is an integer, $|\Delta|\le xL$, and $N+\Delta\ne0$. In particular $\sigma=1$ gives the reindexing $ah=n+\Delta$. The choice of arbitrary $\xi_a$ includes the factorized weights in the theorem. The absolute value allows arbitrary unit cofactor weights.

There exist nonnegative $a^{(1)}_n$ of heights $0,\log(N-n)/S$ supported on the $y$-sifted reflected values such that $u=a^{(1)}-b$ satisfies (7) and simultaneously
\[
 \mathcal H(u)\ll xL^2 A_0^{-1/2}+x^{.93},\qquad
 \sup_{|\xi_m|,|\kappa_r|\le1}
  \left|\sum_{\substack{x^\varepsilon\le m<x^{.1515-\varepsilon}\\mr\in I}}
      \xi_m\kappa_r u_{mr}\right|\ge (c_0+o(1))\Pi,\qquad
 Q^{(1)}-V\ge(c_0+o(1))\Pi.                                           \tag{12}
\]
Here $Q^{(1)}$ uses $a^{(1)}$ in (3). The first bound saves every fixed power of $L$ at the standard Hughes start. At a lower start $A_0\ge L^{2A+10}$ suffices for the saving $L^{-A}$. The other two bounds defeat the desired stronger conclusions by a fixed amount in $\Pi$ units.

For $r\in\mathcal R_0$ take independent random signs $\epsilon_r$ of mean zero. Write $E=\{pr:r\in\mathcal R_0,\ p\in\mathscr P_r\}$. Each $n\in E$ has a unique such row $r(n)$ by the factor ranges. Put $D_1(n)=1+\epsilon_{r(n)}$ on $E$ and $D_1(n)=1$ elsewhere. For independent uniform $U_n$ on $[0,1]$, independent also of the signs, set
\[
 a^{(1)}_n=\frac{\log(N-n)}{S}
             1_{\{U_n\le D_1(n)b_n S/\log(N-n)\}}.
\]
The thresholds are probabilities since $C_y\ll L^{1/10}$. Thus
\[
       u_n=1_E(n)b_n\epsilon_{r(n)}+\omega_n,
\]
where the first term is defined to vanish outside $E$, and the errors $\omega_n$ are independent and centered conditional on the signs, of size $O(L)$.

**The translated bound.** At fixed $h$, different $a$ give distinct indices. If two indices share $r$ on $E$, then $r\mid(a-a')h$. Both primes of $r$ exceed $A_1$, so $r\mid h$, hence $r\mid\Delta$. At $\Delta=0$ no index in $E$ can occur because all its primes exceed $A_1$. Otherwise remove the exceptional rows $r\mid\Delta$ from the sign term. There are $x^{o(1)}$ such rows, each with at most $x^{.13}$ labels, each label occurring at most $A_1$ times, so the deterministic cost is $x^{.13+o(1)}$. Within a fixed $h$ all remaining signs are independent. The total number of terms is $O(\sum_a(x/a+1))=O(x\sqrt L)$, and at most $O(xL/A_0)$ positive $h$ occur. Taking second moments within each $h$ for signs and conditional errors, then Cauchy over $h$, gives
\[
 \mathbf E\,\mathcal H(u)\ll L\sqrt{(xL/A_0)x\sqrt L}+x^{.13+o(1)} .
\]
This is for any fixed test in (11).

Changing one $U_n$ changes the norm by $O(LA_1)$, changing one sign by at most $O(LA_1 x^{.13})$. The sum of squared change bounds is at most $x^{1.26+o(1)}$. For independent inputs, a function with individual change bounds $c_i$ exceeds its expectation by $t$ with probability $\le\exp(-2t^2/\sum c_i^2)$. This follows by successively exposing the inputs, since each conditional increment has range length at most $c_i$ and exponential moment bounded by $\exp(\lambda^2 c_i^2/8)$ by convexity. Apply this with $t=x^{.93}$. The failure probability is at most $\exp(-x^{.60-o(1)})$. A mesh of width $x^{-2}$ in each coefficient costs $\exp(O(A_1 L))=\exp(x^{o(1)})$ tests and changes the norm by $O(x^{-1}L^{3/2})$. All shifts, intervals, orientations and lower cutoffs add at most polynomially many choices. This proves the first bound in (12) simultaneously with probability tending to one.

**Distribution and failure of the two stronger conclusions.** For each $k\le\sqrt x$ and interval $J$, the sum in (7) is centered. Its squared change bounds sum to $O(L^2 x^{.13}x/k)$ since each sign affects at most $x^{.13}$ entries and the affected sets are disjoint. A threshold $L^2(x^{1.13}/k)^{1/2}$ works simultaneously for all intervals and moduli with probability tending to one. Summing gives $O(x^{.815}L^2)$ in (7).

Conditional concentration of the $U_n$ gives uniformly for all $r\in\mathcal R_0$
\[
 F_r^{(1)}=\sum_{p\in\mathscr P_r}a^{(1)}_{pr}
                       =(1+\epsilon_r+o(1))m_r.
\]
Indeed $m_r\gg x^{.11}/L$, so the threshold $m_r/L$ has exponentially small failure probability, and the conditional mean uses the uniform model row formula. Choose $\xi_m=1_{\mathbb P}(m)$, $\kappa_r=\epsilon_r1_{\mathcal R_0}(r)$. Their sum is $(c_0+o(1))\Pi$ by (9), since the full prime intervals on these rows lie inside the stated $m$-range. This also works at the larger upper exponent $.1663-\varepsilon$.

Equation (7) transfers the first moment $\sum W(r)F_r^{(1)}=V+o(\Pi)$ by [the pair audit (B)](audit-ford-variance.md). Indeed the moduli $p[d,e]$ are $\le x^{.34}$ with multiplicity at most $\tau^3$, absorbed even by the power saving just obtained. Height $O(L)$ makes the diagonal $o(\Pi)$ as in §2. Hence
\[
 Q^{(1)}-V+o(\Pi)=\sum_r W(r)(F_r^{(1)}-m_r)^2/m_r
                  \ge (c_0+o(1))\Pi
\]
because $W=1$ throughout $\mathcal R_0$. This proves (12). The adversarial cofactor sign is essential in this example. Any preassigned compact weight has bounded coefficients on the unique least-prime decomposition, and the same concentration argument as for $k=1$ gives $o(\Pi)$ against $u$.


## 5. Robustness to the choice of presieve, sparsification and local zeros

The following details clarify the precise scope of the comparison.

**Other presieve levels.** With the notation of (11), for each fixed $A,\kappa>0$ with $0<\kappa<1/2$, take $A_0\ge L^{2A+10}$ and $L^{2A+10}\le z\le\exp(L^{1-\kappa})$. Then uniformly
\[
           \mathcal H\big(B_z(N-\cdot)-B_y(N-\cdot)\big)
                        \ll_{A,\kappa} xL^{-A}.                         \tag{13}
\]
Either endpoint convention is permissible. Consequently (6) at the original alignment and (12) at all the indicated translations give the reflected Hughes prime comparison at all these cutoffs. In passing back to unnormalized heights one can increase $A$ by two to absorb $S\ll L$. The start and cutoff constants in a theorem of this form may be increased. No claim here needs the smallest possible constants of the preprint.

To prove (13), write $T=N+\Delta\ne0$, $Z_*=\min(y,z)/2$. Split $a$ into dyads $[M,2M)$, with at most $O(\sqrt L)$ blocks beginning at $A_0$. Discard the $a$ sharing a prime $\ge Z_*$ with $T$. There are $O(ML/Z_*)$ of them per block by summing $2M/\ell$ over prime divisors of $T$. Their absolute contribution per block is $O(xL^2/Z_*)$. For the remaining $a\ne a'$ consider the two affine forms $T-\sigma ah,T-\sigma a'h$ on the common admissible interval of $h$ of length $O(x/M)$. For each choice of the two cutoffs from $\{z,y\}$ their model product sums to the interval length times the product of normalized local survival probabilities with error
\[
           O_F((x/M)L^{-F}+x^{o(1)})
\]
for arbitrarily large fixed $F$. Indeed a full obstruction at any sieving prime gives identically zero. Otherwise there are at most two forbidden roots per prime. Use the two inclusion-exclusion brackets of consecutive degrees around $C_F\log L$. The sum of local fractions is $O(\log L)$, so the bracket gap after multiplying the normalizers $O(L^2)$ is $O_F(L^{-F})$. Endpoint errors are bounded by $L^2(2\max(y,z))^{O_F(\log L)}=x^{o(1)}$ by CRT.

The four combinations have a common local product below $Z_*$ bounded by $O(L^2)$. If this vanishes they all vanish. Above it a generic prime gives normalized factor $1+O(1/\ell^2)$ when both forms are sifted and one otherwise. The exceptional primes divide $aa'(a-a')T$, so there are $O(L)$ of them. Each costs $1+O(1/\ell)$ since full divisibility was excluded by the discard. Thus subtracting the four products with signs gives a mixed second moment for the difference bounded by
\[
        O_F\big((x/M)(L^3/Z_*+L^{-F})+x^{o(1)}\big)
\]
per distinct pair. For a diagonal term use $O(xL^2/M)$. There are $O(xL/M)$ possible $h$. Cauchy in $h$, expansion over $a,a'$ and summation of dyads give
\[
 O_F\left(xL^{3/2}/\sqrt{A_0}+xL^{5/2}/\sqrt{Z_*}
     +xL^{1-F/2}+x^{1/2+o(1)}+xL^{5/2}/Z_*\right).
\]
Taking $F>2A+4$ proves (13).

**Thinning (6).** Replace $D_1$ by $D_0$ in the random height construction of §4. There is now no random sign term. The independent centered errors obey the very same uniform bound in (11) and the power-saving version of (7). At $\sigma=1,\Delta=0$ the deterministic discrepancy vanishes on all queried entries. The prime line remains zero with probability one. The changes in (10) and in each fixed polytope sum are $o(\Pi)$ by concentration of bounded independent variables. If simultaneous polytope control is desired, apply concentration first to all axis-parallel boxes in each of the fixed dimensions $2\le k\le6$ for the sorted coordinates. There are only polynomially many distinct intersections with the sample points. Approximate fixed polytopes by such finite unions with arbitrarily small boundary volume, using the model formula and positivity. The same argument applies to §4 since $E$ has a factor of log coordinate below $.15$ and is absent on the polytope support there.

**Coprimality.** One may also erase artificial weights where $(n,N)>1$. Below $y$ the model already enforces the local zeros. There are $O(xL/y)$ other indices, by summing over prime divisors of $N$ at least $y$. Their absolute change in the Type I and translated tests is $O(xL^{O(1)}y^{-1/2})$ by Cauchy with $\tau(n)$ or $\tau(|n+\Delta|)$ on the represented nonzero arguments, using $\sum_{j\le t}\tau(j)^2\ll t\log^3(2t)$. The compact sum loses $o(\Pi)$. In §4 the row statement after erasure need only hold in aggregate. The sum of the absolute row changes over $\mathcal R_0$ is $o(\Pi)$ by uniqueness. The adversarial sum persists, and Cauchy against the same signs on $\mathcal R_0$ gives the same lower bound for the variance after erasure.

## 6. Boundary

These are comparisons of the **prime** part of Theorem 12 with two specific consumers. They do not model every identity of the von Mangoldt function or the separate multiplicative-function theorem. At the original alignment the compact support has no marks, the real marked pair mass is controlled by (4), and (6)–(10) show why complement subtraction using maximal Type I and a fourfold upper bound alone cannot repair this. For shifted alignments, (12)–(13) rule out a deduction of the strong arbitrary-weight or variance criteria from those small-multiplier norms and Type I alone. They do **not** rule out a new direct argument for the predetermined compact signed sum using multiple translations. A successful application must supply additional information on power-scale prime multipliers or exploit a further identity tying the genuine primes to that particular signed weight.
