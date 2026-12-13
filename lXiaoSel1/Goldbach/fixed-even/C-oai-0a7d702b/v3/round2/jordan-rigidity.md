# A centered pair test at one parameter, with an absolute excess at infinity

Batch 50. Local paper result. Use [arithmetic mass and tail](jordan-tail.md) and [their review](audit-jordan-tail.md), [the one-prime approximation](jordan-first-pairs.md) and [its review](audit-jordan-signal.md). The distinction between one fixed parameter and a sequence tending to infinity is essential.

## 1. One unmarked statistic

Let $N=2x$, $L=\log x$, $\Pi=x/(2L)$, and $S$ be the [binary singular series](../scout/ford-window.md). For a fixed $0<b\le .1663$ take every integer $r$ with $0<u=\log_x(x/r)\le b$ and $m_r=\#\mathcal P_r>0$, where $\mathcal P_r$ consists of the primes in $(x/(2r),x/r]$. Write $a_{pr}=1_{\mathbb P}(N-pr)\log(N-pr)/S$, $F_r=\sum_{p\in\mathcal P_r}a_{pr}$ and
\[
 A_s(r)=(1-e^{-su})\prod_{\ell\mid r}(1-\ell^{-s/L})\qquad (s>0).
\]
Products indexed by $\ell$ use the distinct primes. Take the sums $Q_s,T_s,V_s$ of [Jordan tail §1](jordan-tail.md) on these rows, so $Q_s$ uses distinct ordered slopes only. Set
\[
 Z_s(N)=\frac{Q_s-2T_s+V_s}{\Pi},\quad
 Y_s(N)=\frac{Q_s}{\Pi}-M_s,\qquad M_s=s\int_0^b(1-e^{-su})\,\frac{du}{u}.
\]
These definitions contain no moving triple constraint, choice of smoothing kernel, auxiliary lowest prime, or excluded small powers of $x$. In the following all limits in $N$ may be taken on **any** sequence $\mathcal N$ of even integers tending to infinity. Write $Z_s^+$ for the upper limit, $Z_s^-$ for the lower limit, and similarly for $Y_s^\pm$.

1. Both $Z_s^+$ and $Z_s^-$ are finite nonnegative nondecreasing functions of $s>0$. Each is either identically zero or strictly positive at every parameter.
2. The limits of $Y_s^\pm$ as $s\to\infty$ exist, possibly infinite, and
\[
        \lim_{s\to\infty}Y_s^\pm=\sup_{s>0}Z_s^\pm .                 \tag{1}
\]
3. For $b=.1663$ there is an absolute constant $\delta>0$ such that on every unbounded sequence of missed even integers,
\[
              Z_1^-\ge\delta,\qquad
              \lim_{s\to\infty}Y_s^-\ge\delta .                       \tag{2}
\]
This branch uses the classical compact argument. With the additional inputs of [the full layer](full-layer.md) the same holds for $b=.14970$, with its own $\delta$. The constants are existential. The gain in (2) over a bound of order $1/s$ concerns an additive excess, not a relative excess bounded away from zero.

In particular on all even integers the single upper estimate
\[
       Q_1-2T_1+V_1\le o(\Pi)                                        \tag{3}
\]
is sufficient. It is equivalent to $\liminf_{s\to\infty}Y_s^+\le0$. Neither estimate is proved here.

## 2. Why centering works even when the diagonal is not negligible on the shortest slopes

For $0<d<b$ let
\[
 E_s(d,N)=\frac1\Pi\sum_{d<u\le b}A_s(r)\frac{(F_r-m_r)^2}{m_r}.
\]
At fixed $d$, each $m_r\gg_d x^d/L$ and $a_{pr}\ll L$. On this restricted interval the difference between the contribution to $Z_s$ and $E_s(d,N)$ is exactly $-\sum_r(A_s(r)/m_r)\sum_p a_{pr}^2/\Pi=o_{s,d}(1)$. The bound follows from the mass of $V_{\max(1,s)}$ and the stated minimum of $m_r$. On the remainder one bounds the **original** three distinct-pair and one-prime quantities by the positive tail. Thus
\[
   \limsup_{N\in\mathcal N}|Z_s(N)-E_s(d,N)|
                 \ll \max(1,s)^2 d.                                  \tag{4}
\]
This does not interchange a variance limit with a singular endpoint. For $s<1$ use $A_s\le A_1$ on every tail. Boundedness follows from the fixed-parameter upper bounds for $Q,T,V$ at $\max(1,s)$, classical constants alone sufficing. The monotonicity of $E_s$ in $s$ now proves nonnegativity and monotonicity of each $Z_s^\pm$ by sending $d$ to zero.

Here is a uniform comparison on a subsequence as well. For $s\ge t>0$ and $\omega(r)\le k$,
\[
            A_s(r)\le (s/t)^{k+1} A_t(r)
\]
by concavity. On $\omega(r)>k$,
\[
 \frac{A_{2s}(r)}{A_s(r)}
 =(1+e^{-su})\prod_{\ell\mid r}(1+\ell^{-s/L})
 \ge 2^{1+\omega(r)}e^{-s/2}
\]
by the arithmetic-geometric mean inequality and $u+\log_x\operatorname{rad}(r)\le1$. Therefore
\[
 Z_s^+\le (s/t)^{k+1} Z_t^+ + 2^{-k} e^{s/2} Z_{2s}^+,
 \qquad
 Z_s^-\le (s/t)^{k+1} Z_t^- + 2^{-k} e^{s/2} Z_{2s}^+.                 \tag{5}
\]
For the second comparison pass to a subsequence attaining the lower limit at $t$ before applying the upper bound on the last term. First take the respective limits in $N$, then $d\downarrow0$ at fixed $k$ via (4). Sending $k$ to infinity when $Z_t^\pm=0$ proves the dichotomy. No assertion of monotonicity for the individual finite $Z_s(N)$ is needed.

## 3. Uncentering with arbitrary polynomial precision

For $s\ge1$, $V_s/\Pi\to M_s$. For every fixed $D>0$,
\[
 \limsup_{N\in\mathcal N}\left|\frac{T_s-V_s}{\Pi}\right|
          \ll_D s^{-D}\qquad(s\ \text{sufficiently large}).          \tag{6}
\]
To check this uniformly at the level of successive limits, in [the one-prime calculation §2](jordan-first-pairs.md) use $d=s^{-D-4}$ instead of $s^{-24}$. The only $d$ losses after the $N$ limit are the factor $d^{-2}$ in its frequency majorant and the removed tail $O(s^2d)$ of [the arithmetic bound](jordan-tail.md). The former multiplies $(1+s)^{20} e^{-.20s}$ and the latter is $O(s^{-D-2})$. The largest modulus exponent needed is $b+.25\le.4163$, so $b$ itself may be used in place of the slightly smaller endpoint of that note. The row model approximation is invoked for fixed $s,d$ before taking $s$ large. In particular both $Y_s^\pm$ differ from $Z_s^\pm$ by $O_D(s^{-D})$. This proves (1).

## 4. Uniform positive margin and a check against the two previous criteria

Fix the compact criterion at $\nu=b$, then fix its sufficiently small $\varepsilon$ and the finite $J$ in [scale-pairs §3](scale-pairs.md) for which $\eta=b/2^J$ works. With $c=.00102$ classically, or $.00145$ on the indicated marked branch, on misses there is a real row coefficient $B(r)$ supported on
\[
 \eta<u<b-2\varepsilon,\quad r\ {\rm squarefree},\qquad P^-(r)>x/r
\]
such that $\sum B(r)(F_r-m_r)\ge(c-o(1))\Pi$. Its absolute value is at most $C_\eta=8\cdot 2^{\lceil1/\eta\rceil}$ since each difference of the smooth cutoffs is bounded by one, each summand has coefficient bounded by two per branch, and there are at most $2^{\lfloor1/\eta\rfloor}$ divisors. On its support $A_1(r)\ge h_\eta=(1-e^{-\eta})^{1+\lceil1/\eta\rceil}$. Consequently
\[
 \sum_{B(r)\ne0} \frac{m_rB(r)^2}{A_1(r)}
       \le C_\eta^2 h_\eta^{-2} V_1 .
\]
Cauchy on this fixed support and $V_1/\Pi\to M_1$ show that for every $0<d<\eta$, $\liminf E_1(d,N)\ge c^2 h_\eta^2/(C_\eta^2 M_1)$. Now use (4). This proves (2) with an explicit formula in the unknown fixed cutoff. It is not an effective Goldbach threshold.

There is also a comparison not requiring the numerical size of $\eta$. Let $B_*$ be the uniform dual bound in [scale-pairs §4](scale-pairs.md). On the same finite support $A_s(r)\ge(1-e^{-s\eta})^{1+\lceil1/\eta\rceil}$, and $\limsup \sum m_r B(r)^2/\Pi\le (b/2)^{3/2}B_*^2$ since every band parameter is at most $b/2$. Sending $s\to\infty$ **after** $N\to\infty$ gives
\[
                  \lim_{s\to\infty}Y_s^-
           \ge \frac{c^2}{(b/2)^{3/2}B_*^2}.                          \tag{7}
\]
Alternatively one may fix any single sufficiently large $s_0$ from the prior $c'/s$ result with (6) smaller than $c'/(4s_0)$ and then use monotonicity. The support proof avoids that onset condition.

## 5. Scope

All of this is compatible with a tiny fixed biased set of rows. We have not proved that the excess must be unbounded. The separate signed first moment $T_1$ in (3) is essential. Substituting its putative mean at $s=1$ is not licensed by (6). Neither does the relative statement $Q_s/(\Pi M_s)\to 1$ in successive limits imply (3), as $M_s$ grows like $s\log s$.
