# An explicit fixed-parameter reduction by the classical route

Local paper note, batch 51. The rational check reuses the original integer enclosure. This is a sufficient condition. It gives **no upper estimate** of the required strength for the true pair sum.

## 1. Exact claim

Use [the definitions of the common-cofactor statistic](jordan-rigidity.md) with $b=\nu=.1663$, $N=2x$, $I=(x/2,x]$, $L=\log x$, $\Pi=x/(2L)$ and $u=\log_x(x/r)$. In particular $m_r$ counts primes $p$ in $(x/(2r),x/r]$ and $F_r=\sum_p a_{pr}$, where $a_n=\log(N-n)1_{N-n\ {\rm prime}}/S(N)$ and $S(N)$ is the [binary singular series](../scout/ford-window.md). Empty rows contribute zero. Write $t(v)=\log_x v$, $J_s(v)=\prod_{\ell\mid v}(1-e^{-s t(\ell)})$ over different prime factors, and $A_s=(1-e^{-su})J_s(r)$. Sum over $0<u\le\nu$ with these weights:
\[
 (Q_s,T_s,V_s)=\sum_r A_s(r)\left(\frac1{m_r}\sum_{p\ne q} a_{pr}a_{qr},\, F_r,\,m_r\right),
 \qquad M_s=s\int_0^\nu(1-e^{-su})\,du/u.
\]
The pair is ordered. Set $s_0=8\,000\,000$. On any unbounded sequence of even $N$ for which $a_n=0$ for all prime $n\in I$,
\[
 \begin{split}
 \liminf_N\frac{Q_{s_0}-2T_{s_0}+V_{s_0}}{\Pi}
      &\ge 8.978\cdot10^{-17},\\
 \liminf_N\left(\frac{Q_s}{\Pi}-M_s\right)&> 8\cdot10^{-17}
                 \qquad\text{for each fixed }s\ge s_0.                 \tag{1}
 \end{split}
\]
The first bound already holds on the subcollection $r$ squarefree with $1\le\omega(r)\le57$ (same restriction on all three sums). Thus an upper bound on just that centered linear combination with a strictly smaller constant would suffice. No limiting lower bound on an exceptional set is asserted to produce a miss. The exceptional sequence is the hypothesis of the implication. No change of order of the $N$ and $s$ limits occurs.

## 2. A uniform simplex comparison after the limit in scale

Use $b_n$ and $w_n=a_n-b_n$ from [the signed window](../scout/ford-window.md), with $y=\exp(L^{1/10})$. For each fixed $\eta>0$ and integer $k\ge2$, on the log-simplex $\sum v_i=1,\ v_i\ge\eta$ of squarefree products of $k$ primes, $v_i=\log p_i/\log n$, the normalized model mass has limit $d\mu_k=dv_1\cdots dv_{k-1}/(k!\prod v_i)$. The upper limiting prime mass is bounded by $4d\mu_k$ on every symmetric polytope. This is precisely [the fourfold argument §2](../scout/mu-window.md) with the following changes. Replace .15 by $\eta$ and .14 by $\eta/2$. All retained factors exceed $x^{\eta/2}$, the two lengths in the large sieve are between $x^{\eta/2}$ and $O(x^{1-\eta/2})$, and the principal-character loss is $O_k(XLx^{-\eta/2})$ for tuple count $X$. The other power losses are $O(x^{1-\eta/4}+x^{1-\delta})$ before powers of $L$, with level $x^{1/2-\delta}$. The small-conductor Siegel–Walfisz estimate on the first prime and the model bracket still save arbitrary powers of $L$ at fixed $\eta,k$. Sieve at that level and then let $\delta\downarrow0$. Repeated factors cost $o_\eta(\Pi)$ after the lower cutoff. For $k=1$ the model mass tends to 1 and on the indicated sequence the actual mass is zero.

Consequently the absolute value of **the signed sum** against a fixed step function on this simplex costs at most 3 times the integral of its absolute value, while positive majorization by $a+b$ costs at most 5. Extend to bounded Riemann integrable functions with polytope discontinuities by upper/lower steps and symmetry. For fixed $\eta$, $t(p_i)$ may replace $v_i$ by shrinking boundary strips. This does not bound the total variation of the signed measure by 3.

Here is the estimate used below. For a nonnegative one-factor majorant $D$ bounded by $K$ with $H=\int_0^1D(v)\,dv/v<\infty$,
\[
  \int\prod_{i=1}^{k}D(v_i)\,d\mu_k
     \le K H^{k-1}/(k-1)!.                                             \tag{2}
\]
Insert $\sum v_i=1$, use symmetry and integrate out the coordinate whose denominator cancels. All subsequent applications take $N\to\infty$ before $\eta\downarrow0$. To justify deleting products involving smaller primes, use the bound $O(\eta(1+B)^{17}\Pi)$ from [the compact estimate §2](ford-compact.md) for the weights dominated by $\prod_{\ell\mid n}\min(2,Bt(\ell))$, $B\ge1$, allowing omission of the factors with $\ell\ge x^\nu$ at an absolute cost in that proof. Indeed one still has the same bound for the primes $\ell\le x^{.01}$ and all larger factors together cost at most $2^{100}$. The all-integer estimate with no least-factor restriction is $O((1+B)^{16}\Pi)$. This handles primes of repeated multiplicity too. With a missing selected prime $p$ having $t(p)\ge d/2$, use at most $2/d$ choices and a further factor $2/d$ to restore the omitted majorant. These polynomial bounds are only for domination. All numerical constants below use (2) **after** passage to the scale limit.

## 3. The rough part with fixed slack

Set $h=10^{-5}$, $z=x^\nu$, $Y=x^{1/2-h}$, $Z=x^{(1-\nu)/2}$, and let $R(n)=\sum_{q\mid n_+}g(q)$, where $n_+$ is supported on primes $\ge z$ and $g$ is as in [the signed window §1](../scout/ford-window.md) with these exact cutoffs. There are at most six large factors counted with multiplicity. Hence $1-6-20\le R\le 1+15$. At the ideal cutoff $1/2$ the marker on rough composites is nonpositive off the null boundaries by [§4 there](../scout/ford-window.md). Including the prime, the integral is at least .001060188 by the integer enclosure there. Thus the signed rough mass for the ideal marker is at most $-.001060188$ in the upper limit, since the prime mass is zero and $a\ge0$.

Only the bands $t_A\in[1/2-h,1/2]$ of subsets of sizes 1, 2 or 3 now matter. The complementary size is also at most 3. For $F_i$ as in [§5 of the same proof](../scout/ford-window.md), the incidence integral is at most
\[
 \int_{1/2-h}^{1/2}\left(\sum_{i=1}^3 F_i(t)/i!\right)
                 \left(\sum_{j=1}^3F_j(1-t)/j!\right)\,dt\le12h .
\]
Indeed $F_1=1/t$, $F_2=2t^{-1}\log((t-\nu)/\nu)$ and $F_3\le(t-3\nu)_+^2/(2\nu^3)$ by simplex area. The square of the sum is below 12 on the enclosing interval by the script. The factorials count all choices of subset in the unordered measure. Use the signed estimate of §2 separately for each incidence. Therefore
\[
 \limsup_N\Pi^{-1}\sum_{P^-(n)\ge z} w_n R(n)
               \le -.001060188+36h.                                  \tag{3}
\]

## 4. Explicit smoothing inside the distribution level

For $\Delta>1/s$ put $a=\Delta-1/s$. Let $U$ be the sum of 4 independent uniforms on $[0,1/(8s)]$ and 16 on $[0,1/(32s)]$. Use
$F(v)=e^{-sv}\Pr(U\le v-a)$ on the whole line. The retained part $e^{-sv}-F(v)$ on $v\ge0$ is zero for $v\ge\Delta$. With $\widehat F(\xi)=\int F(v)e^{-i\xi v}dv$, integration over the uniforms gives
\[
 |\widehat F(\xi)|\le
  \frac{e^{1-\Delta s}}{|s+i\xi|}
 \min(1,16s/|s+i\xi|)^4\min(1,64s/|s+i\xi|)^{16}.
\]
For $s\ge1$ the integral of $|\widehat F|\max(1,|\xi|)^2$ divided by $2\pi$ is at most
\[
      \mathcal E_s(\Delta)=16^4s^2e^{1-\Delta s}/3,                    \tag{4}
\]
using the first four factors and $\int_{\mathbb R}(s^2+\xi^2)^{-3/2}d\xi=2/s^2$. All 20 powers ensure integrability against the crude polynomial bound in §2, so reverse Fatou with an integrable majorant applies to the upper limits of the absolute errors.

First take $s=s_0$, $\Delta=9\cdot10^{-6}$. Expand $J_s(n_-)=\sum_{d\mid n_-}\mu(d)e^{-st(d)}$. With $R(n)$ the retained moduli have size at most $x^{.499999}$, unique small/large splitting and bounded coefficients. Thus the retained signed sum over $I$ is $o_s(\Pi)$ by [the maximal distribution bound](../scout/ford-window.md). In the Fourier remainder the product over primes below $z$ has majorant $D(v)=\min(2,|\xi|v)$ for $v<\nu$ and 1 elsewhere. Here $K=2$ and $\exp H\le (e/\nu)\max(1,|\xi|)^2\le200\max(1,|\xi|)^2$. Equations (2) and (4) give the normalized error bound $25\cdot5\cdot2\cdot200\mathcal E_s(\Delta)$.

Subtract (3) and replace $J_s(n_-)$ by $J_s(n)$ on the nonrough part. This costs at most $25\cdot6e^{-\nu s}\cdot5\cdot200s$, by (2) with $\min(1,sv)$ below $\nu$, 1 elsewhere. Together these two errors are $<10^{-6}$. We may also discard $\omega(n)>58$. Indeed with $D(v)=\min(1,sv)$, $H=1+\log s<17$, this costs at most
\[
       125\sum_{j\ge58}17^j/j!<18\cdot10^{-6}.
\]
The contribution of nonsquarefree $n$ is negligible by §2. Combining the bounds gives
\[
 \liminf_N\Pi^{-1}\!\!\!\sum_{\substack{P^-(n)<z\\n\ {\rm squarefree},\,\omega(n)\le58}}
               w_n R(n)J_{s_0}(n)>.00067 .                            \tag{5}
\]

## 5. Allocating a fixed signal

Divide each summand of (5) equally among the prime divisors $p<z$. Keep $t(p)>d$, $0<d<\nu$ fixed. The omitted part is $O_{s_0}(d)$ in the normalized upper limit as $d\downarrow0$ by §2. For $r=n/p$, the row coefficient is
$D_r=R(r)/(1+\omega(r_-))$, with $r$ squarefree, $1\le\omega(r)\le57$. Replace $t(p)$ in the damping and endpoints by $u$. Their difference is bounded by $\log 2/L$ and the fixed endpoint strips are negligible, by §2 first away from tiny factors and then on removing that auxiliary cutoff. Reinserting $p\mid r$ for $u>d$ costs $o_{s_0,d}(\Pi)$ by the square-divisor bound. Model substitution $\sum_p b_{pr}\mapsto m_r$ holds by [the uniform row argument §3](jordan-signal.md), since all the added restrictions and $D_r$ depend on $r$ alone and are bounded. Thus (5) lower bounds
\[
 \liminf_{d\downarrow0}\liminf_N \Pi^{-1}
       \sum_{d<u\le\nu}^{*} A_{s_0}D_r(F_r-m_r),
\]
in the sense that this last expression exceeds .00067. The star denotes the displayed restriction on $r$. The dual mass divided by $\Pi$ is at most $625s_0+o(1)$ for fixed $d$, by [the reverse allocation §4](jordan-signal.md) and $\sum_{n\in I}J_{s_0}(n)\sim s_0\Pi$. Cauchy therefore gives a lower limit at least $.00067^2/(625s_0)=8.978\cdot10^{-17}$ for the weighted variance when taking $N$ first and $d\downarrow0$ second. Remove the diagonal on $u>d$ only and bound the distinct positive tails by [the Jordan tail bounds](jordan-tail.md). This proves the first claim also with the star, by [the centering identity (4)](jordan-rigidity.md), valid for arbitrary subcollections. Monotonicity gives the unrestricted centered lower bound for every fixed $s\ge s_0$.

## 6. Uncentering with a numerical error

Fix $s\ge s_0$. For $d<u\le\nu$ use §4 with $\Delta=.20$ in the expansion of $J_s(r)$. The retained part of $\sum A_s\sum_p w_{pr}$ is negligible as in [the first moment §2](jordan-first-pairs.md), now with $p d'$ of size at most $x^{.3663}$ where $d'\mid r$ is the divisor in the expansion. The frequency-wise cost after taking the upper limit in $N$ is bounded by
\[
   5s\exp\left(\int_0^1\min(2,|\xi|v)\,dv/v\right)
       \le 15s\max(1,|\xi|)^2 .
\]
Indeed choose the distinguished component in the simplex integral, use $1-e^{-su}\le s t(p)+o(1)$ there and integrate it out. The remaining $(k-1)!$ and the other factors give the exponential series. Multiplicities and the small-factor deletion before this passage are covered by §2 at fixed $d$. Model substitution holds as in §5. Removing the lower endpoint after the scale limit uses the positive tail estimate separately for $T_s,V_s$. It follows that
\[
  \limsup_N |T_s-V_s|/\Pi\le 15s\mathcal E_s(.20)<10^{-20}.
\]
Here $s^3 e^{-s/5}$ decreases beyond $s_0$. Finally $V_s/\Pi\to M_s$ by [the Jordan mean](jordan-tail.md), so the second part of (1) follows. The uncentered estimate here is for all rows only.

An additive error of order $10^{-17}$ in units of $\Pi$ at this parameter is very small. This construction makes an existential margin explicit. It does not supply the required estimate for two simultaneous prime tests or a practical small-$N$ bound.
