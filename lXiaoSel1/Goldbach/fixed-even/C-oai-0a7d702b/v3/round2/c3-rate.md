# Quantitative cost of hiding a missed integer on the original moving section

Batch 15, 12 December 2026. Same hypotheses as [the moving-window calculation](c3-moving.md), including the stated primitive Dirichlet GRH input. Use [the reviewed profile](audit-c3-moving.md) and [the one-sided budget inequality](../tasks/01-单边频率估计.zh.md). This proof also gives [the qualitative result](c3-translates.md) without its half-line uniqueness argument. This is a paper derivation.

For any **fixed** $0\le\theta<1$ put
\[
 h(u)=\log^+\left((1+u^2)|f_N(u)|/B^\theta\right),\quad E=\{h>0\},
 \qquad B=\log\log N .
\]
Take $f_N$ exactly as in the original moving-window test, with $\alpha=2/\log N$, $T=B+\log(100B)$. On all sufficiently large even integers with no prime-pair representation,
\[
             \int h(u)\,du\gg_\theta B\log B,\qquad |E|\gg_\theta\log B .       \tag{1}
\]
The conclusion is still below the available box length $4T$. It is a necessary condition on a hypothetical miss, not an upper bound.

## 1. Rate for the rescaled profile

Use $v(t)=-g_N(t/B)/(a_1B)$ and $H=H_0$ as in [the translate calculation](c3-translates.md). Write $\widehat H(\xi)=(1-|\xi|/2)_+^2$ with the minus-sign Fourier transform. On misses,
\[
 \|v-H\|_{L^2(0,\infty)}+\sup_{t\ge0}|v(t)-H(t)|\ll B^{-1/4}.            \tag{2}
\]
Here are details of the rate. Write $w_B(s)=W(1/2+s/B)/B$ with zero extension, $w(s)=\pi^{-1}(\sin s/s)^2$. For $|s|\le B^{1/4}$ the inverse Fourier transform of $\exp(-e^{-B}\cosh(2x))$ differs from that of $1_{[-B/2,B/2]}$ uniformly by $O(1)$. This is the bounded $L^1$ difference in the original profile computation. The transform of the latter at $\log(1+2s/B)$ is $(B/2\pi)\operatorname{sinc}((B/2)\log(1+2s/B))$. The argument differs from $s$ by $O(s^2/B)$ and sinc has bounded derivative. With the original normalization $M_B(1/2)=(B+O(1))/(2\pi)$ this gives $w_B-w=O(B^{-1/2})$ on the indicated interval. Outside it both are $\ll (1+s^2)^{-1}$. Thus $\|w_B-w\|_2\ll B^{-3/8}$, and
\[
       \|w_B*w_B-H\|_\infty\ll B^{-3/8},\qquad
       |w_B*w_B(s)|+|H(s)|\ll (1+s^2)^{-1}.
\]
On $0\le t\le B^{1/4}$ replacing $s$ by $B(e^{t/B}-1)$ costs $O(B^{-1/2})$ in $H$ by its bounded derivative. The factor $e^{\alpha t/B}$ is harmless here. The $L^2$ cost on this interval is $O(B^{-1/4})$. For larger $t$, put $s=B(e^{t/B}-1)\ge t$. The squared norm of the rescaled convolution tail is at most $C\int_{B^{1/4}}^\infty(1+s^2)^{-2}ds$ since the Jacobian and exponential give $(1+s/B)^{2\alpha-1}\le1$. Its supremum is $O(B^{-1/4})$ or better by $\alpha<1/2$. The $H$ tail is smaller than the requested error. On the original time interval $[0,L^2]$, the aliases in the rescaled variable have size $O(e^{-0.9t/B}/B)$, hence norm $O(B^{-1/2})$, and the transfer error $O(L^{-3+o(1)}/B)$ on an interval of length $BL^2$ suffices. Proper powers and the remaining tail have smaller errors by §§2–3 of the moving test. This proves (2).

## 2. A hypothetical small budget predicts the profile from the future

Put $K^2=(\int h)/(\pi B)$. If $K^2\ge\log B$ there is nothing to prove. Otherwise, for any finite complex coefficients $c_j$ and $s_j\ge0$ apply the one-sided inequality to
\[
  N^{\alpha+iu} f_N^\infty(u)\sum_j c_j e^{-iu s_j/B}
\]
with precisely the displayed $h$. By truncation the damped cost is at most $e^2(\pi B^\theta+o(1))\sum|c_j|$. Divide by $a_1B$ and use (2) and contraction of the right translates. For any $0<\eta<\min(1/4,1-\theta)$ we have eventually
\[
 \left|\sum_j c_j H(s_j)\right|
 \le K\left\|\sum_j c_jH(\cdot+s_j)\right\|_{L^2(0,\infty)}
                  +B^{-\eta}\sum_j |c_j|.                                \tag{3}
\]
The constants in (2) are independent of the number of terms. On the linear span of the vectors $(H(\cdot+s),e_s)$ in $L^2(0,\infty)\oplus\ell^1([0,\infty))$, the prescription $(H(\cdot+s),e_s)\mapsto H(s)$ is bounded by the weighted sum norm on the right of (3). Extend by Hahn–Banach, or use the zero seminorm quotient if $K=0$. Riesz representation on the first coordinate gives one $k\in L^2(0,\infty)$, $\|k\|_2\le K$, with
\[
 R(s)=H(s)-\int_0^\infty H(t+s)\overline{k(t)}\,dt,\qquad
                        \sup_{s\ge0}|R(s)|\le B^{-\eta}.
\]
Extending $k$ by zero, the full real-line formula is
\[
   R(s)=(2\pi)^{-1}\int_{-2}^2 \widehat H(\xi)
                 (1-\overline{\widehat k(\xi)})e^{i\xi s}d\xi .
\]
Its derivatives satisfy $\|R^{(j)}\|_\infty\le C2^j(1+K)$.

## 3. Recover a signed frequency interval at exponentially small cost

Let $T_0=c_\eta\log B$, with $c_\eta>0$ sufficiently small. The derivative bound and polynomial interpolation extend the estimate across zero to
\[
                 \sup_{|s|\le T_0}|R(s)|\le C_\eta e^{-cT_0}.            \tag{4}
\]
In detail, use $n+1$ equally spaced nodes on $[0,T_0]$ with $n=\lceil32T_0\rceil$. On $[-T_0,0]$ the sum of absolute Lagrange coefficients is at most $(2n)^n 2^n/n!\le(4e)^n$. The remainder is at most $2C(1+K)(4T_0)^{n+1}/(n+1)!$ by applying real interpolation to both components. Take $c_\eta<\eta/(80\log(4e))$. Both terms decay exponentially in $T_0$.

Let $\gamma$ be the centered Gaussian density of variance $1/T_0$. Convolving $\widehat H(1-\widehat k)$ with $\gamma$ corresponds, up to conjugation and reflection of the time variable, to multiplying $R$ by $e^{-s^2/(2T_0)}$. By (4) and the bounded zeroth derivative, its supremum is $\ll_\eta e^{-c'T_0}$ for some $c'>0$. On $I=[1/2,3/2]$ the distance to the complement of $[0,2]$ is at least $1/2$. On $[0,2]$, $4\widehat H(\xi)$ equals the polynomial $P(\xi)=(\xi-2)^2$. Cauchy–Schwarz bounds the Gaussian tails against the polynomial times $|\widehat k|$ by $O((1+K)T_0^{O(1)}e^{-c''T_0})$. Reducing $c''>0$ if necessary gives
\[
       |(P*\gamma)(x)-((P\widehat k)*\gamma)(x)|\ll_\eta e^{-c''T_0}
                                     \qquad (x\in I).                      \tag{5}
\]

## 4. Half-plane cost

Write $D(z)=(z-2-i)^2$ and form the boundary function
\[
       F(x)=\frac{(x-2)^2+1/T_0-((P\widehat k)*\gamma)(x)}{D(x)} .
\]
Then $F=1+U$ for a lower-half-plane Hardy function $U$ with $\|U\|_{H^2}\ll 1+K$. Indeed $((x-2)^2+1/T_0)/D(x)-1$ is a bounded linear combination of $(x-2-i)^{-1}$ and $(x-2-i)^{-2}$. For the remaining term integrate
\[
        \gamma(t)\frac{(z-t-2)^2}{(z-2-i)^2}\,\widehat k(z-t)\,dt .
\]
For $\Im z<0$ the rational factor is bounded by $(1+|t|)^2$. The shifted transform is in $H^2$ by the positive-time support, with norm at most $\sqrt{2\pi}K$. Minkowski proves the claim with the prescribed boundary values. The integral is analytic by the same bounds on compact subsets.

By (5), $|F(x)|\le C_\eta e^{-c''T_0}$ on $I$. Evaluate at $-iY$ with $Y=C_0(1+K)^2$ and $C_0$ sufficiently large. The Hardy point estimate gives $|U(-iY)|\le1/2$. The subharmonic Poisson inequality therefore gives
\[
 -\log2\le\log|F(-iY)|\le
       \int_{\mathbb R}\frac{Y\log|F(x)|}{\pi(x^2+Y^2)}\,dx
       \le -c_1T_0/Y + C(1+K)/\sqrt Y .
\]
For the last step use $|I|=1$ and $\log^+|1+U|\le|U|$. For the middle inequality one can map the disk to the lower half-plane with center $-iY$. The pullback of $U$ has a harmonic majorant for its squared modulus given by the pullback of the Poisson extension of $|U|^2$, hence lies in disk $H^2$. Apply Jensen there. This also avoids any boundary nonvanishing assumption.

It follows that $(1+K)^2\gg T_0$, hence $K^2\gg_\theta\log B$ for sufficiently large $B$. This proves the first part of (1). The original bound $h\le(3+o(1))B$ gives the second. No claim of a matching upper estimate or of a fixed positive proportion of the full box follows.
