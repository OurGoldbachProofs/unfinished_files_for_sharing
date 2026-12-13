# Independent audit of the quantitative moving-section lower bound

12 December 2026. Reviewer spectral, author /root. Paper review under audit 24. I matched all four frozen hashes. The reviewed [rate argument](c3-rate.md) has SHA-256 0677b17f891f0c57999c274749dddd7b5b09e847864c1a79d879c0aeef61aa2a. The [moving test](c3-moving.md), [its transfer audit](audit-c3-moving.md), and [the qualitative version](c3-translates.md) are unchanged. The [one-sided inequality](../tasks/01-单边频率估计.zh.md) has the hash in the transfer audit.

**Verdict.** The rate and its stated quantifiers pass, conditional on the reviewed moving-section inputs, including primitive Dirichlet GRH with RH. For each fixed $0\le\theta<1$ an even integer with no two-prime representation must satisfy
\[
 \int h\gg_\theta B\log B,\qquad |\{h>0\}|\gg_\theta \log B
\]
once $N$ is sufficiently large. The argument gives no upper bound excluding this case. Below I obtain the same causal approximant directly from the damping kernel, check propagation across zero and give a second justification of the half-plane step by a bounded analytic function. No comparison of reviews or formal computation enters this argument.

## 1. Input and rate on the entire positive half-line

Use $L=\log N$, $B=\log L$, $T=B+\log(100B)$, $\alpha=2/L$, $a=1/2$ exactly, and the conductor cutoff, Mellin factors and section of [the moving test §1](c3-moving.md). Set
\[
 G(u)=N^{\alpha+iu}f_N^\infty(u),\qquad
 g(\tau)=\int G(u)e^{-iu\tau}\,du,\qquad
 v(s)=-g(s/B)/(a_1 B).
\]
Use $a_1=\varphi(N)\mathfrak S(N)/N\asymp 1$. The previously reviewed number-theory inputs used here are $G\in L^1$, $\|f_N^\infty-f_N\|_1=o(1)$, the box bound $\sup(1+u^2)|f_N(u)|\le L^{3+o(1)}$, and, on a full miss,
\[
 \begin{split}
 g(\tau)&=-a_1e^{\alpha\tau}F(e^\tau)
 +O\big(e^{-0.9\tau}+B^2N^{-1/2}L^3 1_{\tau\le\log2}+L^{-3+o(1)}\big)
                  &&(0\le\tau\le L^2),\\
 |g(\tau)|&\ll L^C e^{-2\tau/L} &&(\tau>L^2),
 \end{split}
\]
where $F=W*W$. These use the **full** section in $g$. For example, for the arithmetic aliases the larger argument gives $B^{-1}e^{-2.04\tau}k^{-2.04}$ and the smaller one $O(B)$. The scaling supplies $e^\tau$, and summing with the upper sieve costs $\sum k^{-1.04} k/\varphi(k)<\infty$. On the target row the missing primes leave only proper powers. The transform error is used on the finite interval where it is uniform. In particular the tail statement is pointwise and can control the supremum needed here. This audit uses the stated uniform transfer in [the prior audit §§3–5](audit-c3-moving.md), without a fresh claim about the underlying GRH proof.

Put $w_B(y)=B^{-1}W(1/2+y/B)$ with zero extension, $w(y)=\pi^{-1}\operatorname{sinc}^2 y$ for $\operatorname{sinc} y=\sin y/y$. Then
\[
 B^{-1}F(1+r/B)=(w_B*w_B)(r),\qquad H=w*w,\qquad
 \widehat H(\xi)=(1-|\xi|/2)_+^2 .
\]
Here $\widehat q(\xi)=\int q(t)e^{-i\xi t}\,dt$ and inversion carries $1/(2\pi)$. The convolution identity follows by $x=1/2+y/B$ and $dx=dy/B$. The Fourier pair for $w$ follows by convolving two interval indicators. In particular $H$ has bounded derivative.

Let $A=B^{1/4}$. On $|y|\le A$ put $u=\log(1+2y/B)$. Integrating the difference of $e^{-e^{-B}\cosh(2x)}$ and the interval indicator on $[-B/2,B/2]$ costs $O(1)$ in $L^1$, using $1-e^{-a}\le a$ inside and $e^{-B}\cosh(2x)\ge e^{2|x|-B}/2$ outside. With $M_B(1/2)=(B+O(1))/(2\pi)$ this gives
\[
 w_B(y)=\pi^{-1}(1+2y/B)^{-1/2}\operatorname{sinc}^2(Bu/2)+O(B^{-1}).
\]
The argument error is $O(y^2/B)$ and the prefactor error is $O(|y|/B)$. Thus $\sup_{|y|\le A}|w_B-w|\ll B^{-1/2}$. The global envelope $C/(1+y^2)$ follows from the variation bound at the center and the shifted derivative estimate away from it in [the moving test §2](c3-moving.md). Consequently
\[
 \|w_B-w\|_2^2\ll A/B+A^{-3}\ll B^{-3/4},\qquad
 \|w_B*w_B-H\|_\infty\ll B^{-3/8}
\]
by Cauchy–Schwarz. Both convolutions are bounded by $C/(1+r^2)$ by splitting on the larger absolute argument.

For $0\le s\le A$, put $r=B(e^{s/B}-1)$. Then $r-s=O(B^{-1/2})$ and $e^{\alpha s/B}=1+O(\alpha A/B)$. Replacing $e^{\alpha s/B}(w_B*w_B)(r)$ by $H(s)$ costs $O(B^{-3/8})$ uniformly and $O(B^{-1/4})$ in $L^2$ there. On $s>A$, the integrated square is bounded by a constant times
\[
 \int_A^\infty (1+r^2)^{-2}(1+r/B)^{2\alpha-1}\,dr\ll A^{-3}
\]
since $r\ge s$. The supremum there is $O(A^{-3/2})$ using $\alpha<1/2$. The bounds for $H$ are at least as strong.

Finally the rescaled $e^{-0.9\tau}$ error costs $O(B^{-1/2})$ in norm and $O(B^{-1})$ uniformly, the proper powers $O(B^{3/2}N^{-1/2}L^3)$ in norm, and the transfer term $O(L^{-2+o(1)}/\sqrt B)$ in norm. Their supremum estimates follow by division by $a_1B$. Beyond $BL^2$ the rescaled squared tail of $g$ is $O(B^{-1}L^{2C+1}e^{-4L})$, with supremum of $v$ at most $O(B^{-1}L^C e^{-2L})$. The bound for $H$ controls its tail there. This proves
\[
 \|v-H\|_{L^2(0,\infty)}+\sup_{s\ge0}|v(s)-H(s)|\ll B^{-1/4}. \tag{A}
\]

## 2. One causal function for every right translate

Keep the original dampener $h=\log^+((1+u^2)|f_N(u)|/B^\theta)$, with value zero at zeros. It is bounded and supported on $[-2T,2T]$. Write $b_0=\int h$ and $K^2=b_0/(\pi B)$. The desired budget bound is immediate if $K^2\ge\log B$. Hence take $K^2<\log B$.

I checked the simultaneous-translate step in two ways. Applying the one-sided inequality to $G\sum c_j e^{-ius_j/B}$ gives undamped value $-a_1 B\sum c_j v(s_j)$ and positive-time norm $a_1\sqrt B\,\|\sum c_jv(\cdot+s_j)\|_2$. Division by $a_1B$ gives exactly $K$ multiplying that norm. All right shifts contract this half-line norm, so the error on replacing $v$ by $H$ is at most a constant times
\[
 ((1+K)B^{-1/4}+B^{\theta-1})\sum_j|c_j|.
\]
The second term uses $|N^{\alpha+iu}|=e^2$, the box threshold, $\int(1+u^2)^{-1}\,du=\pi$ and the $L^1$ truncation. This proves (3) for any fixed $0<\eta<\min(1/4,1-\theta)$. The extension argument is valid with the weighted sum norm, quotienting its null space at $K=0$.

There is also a direct construction avoiding any choice of coefficients or extension. For $\delta>0$ use
\[
 P_\delta(u)=\frac1\pi\int\frac{h(v)}{\delta+i(u-v)}\,dv,
 \qquad A_\delta=e^{-P_\delta},\qquad A_\delta-1=\widehat{a_\delta}.
\]
Indeed $P_\delta$ transforms from the causal function $1_{t\ge0}e^{-\delta t}\pi^{-1}\int h(v)e^{ivt}\,dv$, and the convolution power series converges in $L^1$ and $L^2$ by Young's inequality. Thus $a_\delta$ is causal. Closing below gives $\int P_\delta^j=0$ for $j\ge2$, and for each fixed $\delta$ the higher-order sum is dominated by $C_\delta |P_\delta|^2$ with $h$ fixed. Since $\int\Re P_\delta=b_0$ and $|A_\delta|\le1$,
\[
 \|a_\delta\|_2^2=\frac1{2\pi}\int|A_\delta-1|^2
 \le\frac1\pi\int\Re(1-A_\delta)=\frac{b_0}\pi .
\]
Poisson convergence and dominated convergence allow one $\delta$ for each $N$ such that
$\int |G||A_\delta|\le e^2(\pi B^\theta+o(1))$, taking the extra approximation error $\le B^{-1}$. This same bound holds for every modulation of $G$ of unit modulus.

Set $\overline{k(t)}=-a_\delta(t/B)/B$ for $t\ge0$, zero elsewhere. Then $\|k\|_2\le K$. Fubini gives for every $s\ge0$
\[
 -\frac1{a_1B}\int G(u) A_\delta(u)e^{-ius/B}\,du
 =v(s)-\int_0^\infty v(t+s)\overline{k(t)}\,dt.
\]
The sign and the scale $1/B$ in $k$ are forced by changing the variable in the integral over $a_\delta$. By (A), for the **same** $k$ at all $s\ge0$,
\[
 R(s)=H(s)-\int_0^\infty H(t+s)\overline{k(t)}\,dt,\qquad
 \sup_{s\ge0}|R(s)|\le B^{-\eta}. \tag{B}
\]
This construction also works at $K=0$.

## 3. The interval across zero and smoothing

The definition of $R$ makes sense for all real $s$ because $H$ is in $L^2(\mathbb R)$. Plancherel gives the full-line inverse transform of $\widehat H(1-\overline{\widehat k})$. Its $L^1$ norm on the Fourier side is $O(1+K)$ by compact support and $\|\widehat k\|_2\le\sqrt{2\pi}K$. Differentiating under the integral therefore gives
\[
 \|R^{(j)}\|_\infty\le C\,2^j(1+K).
\]
This step uses no information about $g$ at negative times.

Write $S=c_\eta\log B$ with $0<c_\eta<\eta/(80\log(4e))$, and $n=\lceil32S\rceil$. At the $n+1$ equally spaced nodes $jS/n$ on $[0,S]$ use (B). For $s\in[-S,0]$ the $j$-th Lagrange coefficient is bounded by $(2n)^n/(j!(n-j)!)$, since the node distances in its numerator are at most $2S$. Summing gives at most $(4e)^n$. The contribution of the data is bounded by
\[
 (4e)^n e^{-\eta S/c_\eta}\ll e^{-cS}
\]
for some $c>0$. The real and imaginary interpolation remainders together cost at most
\[
 2C(1+K)\frac{(4S)^{n+1}}{(n+1)!}
 \le 2C(1+K)(e/8)^{n+1}.
\]
Here $K=O_\eta(\sqrt S)$, so this error is exponentially small. The derivatives are controlled on the entire real interval needed for the extrapolation. Together with (B), this proves the two-sided bound on $[-S,S]$.

Use the density $\gamma(x)=\sqrt{S/(2\pi)}e^{-Sx^2/2}$ and $Q(\xi)=\widehat H(\xi)(1-\widehat k(\xi))$. The inverse transform of $Q$ is $\overline{R(-s)}$, since $\widehat H$ is real. Consequently
\[
 \|Q*\gamma\|_\infty
 \le\int_{\mathbb R}|R(-s)|e^{-s^2/(2S)}\,ds
 \ll_\eta S e^{-cS}+(1+K)e^{-S/2}.
\]
In particular both signs of time were needed to use this argument. For $x\in I=[1/2,3/2]$ and $P(\xi)=(\xi-2)^2$, the function $P-4\widehat H$ vanishes at $0\le\xi\le2$. Elsewhere its modulus is at most $C(1+|x-\xi|^2)$ and $|x-\xi|\ge1/2$. There
\[
 e^{-S(x-\xi)^2/2}\le e^{-S/16} e^{-S(x-\xi)^2/4}.
\]
Thus the error in replacing $4Q$ by $P(1-\widehat k)$ in the convolution is $\ll (1+KS^{1/4})e^{-S/16}$ by integrating the constant term and using Cauchy–Schwarz for the other. Since $P*\gamma(x)=(x-2)^2+S^{-1}$, this yields
\[
 \sup_{x\in I}\left|(x-2)^2+S^{-1}-((P\widehat k)*\gamma)(x)\right|
 \ll_\eta e^{-c'S} \tag{C}
\]
for some $c'>0$. The argument uses only the polynomial piece of the spectrum inside the positive half of the band. No differentiability through the corner at zero is assumed.

## 4. Hardy norm, boundary direction and Jensen

For $\Im z<0$, the analytic transform $\widehat k(z)=\int_0^\infty k(t)e^{-izt}\,dt$ converges absolutely by Cauchy–Schwarz. For $y>0$,
\[
 \|\widehat k(\cdot-iy)\|_2=\sqrt{2\pi}\|e^{-yt}k(t)\|_2\le\sqrt{2\pi}K,\qquad
 |\widehat k(x-iy)|\le K/\sqrt{2y}.
\]
The horizontal translates tend in $L^2$ to the boundary transform as $y\downarrow0$. This fixes the lower half-plane for the chosen transform convention. In particular $\overline{\widehat k}$ must be removed by the conjugation and time reflection in §3.

Take $D(z)=(z-2-i)^2$ and write the source function as $F_*(z)=1+U(z)$ to distinguish it from the spatial convolution. Then
\[
 U(z)=\frac{2i(z-2)+1+S^{-1}}{D(z)}
  -\int_{\mathbb R}\gamma(t)
    \frac{(z-t-2)^2}{D(z)}\widehat k(z-t)\,dt .
\]
The pole is strictly above the real line. Since $|z-2|\le|z-2-i|$ and $|z-2-i|\ge1$ on the closed lower half-plane, the rational factor in the integral is bounded by $(1+|t|)^2$. The rational summand is $O(|z-2-i|^{-1})$ for $S\ge1$. Integration on any horizontal line and Minkowski give
\[
 \sup_{y>0}\|U(\cdot-iy)\|_2\ll 1+K
\]
with no power of $S$ in the constant, using the bounded second moment of $\gamma$. Compact-subset domination gives holomorphy. Horizontal $L^2$ convergence and the same majorant give the stated boundary values. This verifies the half-plane $H^2$ assertion.

A direct disk check avoids any assumption about pulling general boundary functions through a conformal map. In this application the integral term is bounded throughout the lower half-plane by
\[
 \|\gamma(t)(1+|t|)^2\|_2\sqrt{2\pi}K\ll S^{1/4}K
\]
by Cauchy–Schwarz on each horizontal line. It is continuous up to every finite boundary point. Indeed $L^2$ convergence and translations of $\widehat k$ control the difference of transforms in the integral, and dominated convergence in the weighted Gaussian $L^2$ norm handles the rational factors. Thus for each fixed $N$, $F_*$ is bounded and holomorphic with continuous finite boundary values. The factor $S^{1/4}$ in this auxiliary bound does **not** enter the final Poisson estimate.

By (C) and $|D(x)|\ge1$, $|F_*(x)|\le e^{-c_2S}$ on $I$ for some $c_2>0$ eventually. At $-iY$ the direct point bound gives
\[
 |U(-iY)|\ll Y^{-1}+K/\sqrt Y .
\]
Choosing $Y=C_0(1+K)^2$ with sufficiently large absolute $C_0$ makes this at most $1/2$. To prove the logarithmic inequality, compose $F_*$ with $w\mapsto-iY(1+w)/(1-w)$ and apply the disk mean inequality to $\log\max(|F_*|,\epsilon)$ for $0<\epsilon<1/2$. For fixed $N,\epsilon$ this is bounded, and the finite boundary limits suffice except at one boundary point. Let the radius tend to one, then decrease $\epsilon$ to zero using monotonicity after subtraction from a constant upper bound. The image of normalized angular measure is $P_Y(x)\,dx=Y\,dx/(\pi(x^2+Y^2))$. This proves
\[
 -\log 2\le\log|F_*(-iY)|\le\int P_Y(x)\log|F_*(x)|\,dx .
\]
It permits boundary zeros and does not require a zero-free disk.

For $Y\ge1$ the interval $I$ has Poisson mass $\gg1/Y$. Elsewhere $\log^+|F_*|\le|U|$. Since $\|P_Y\|_2=(2\pi Y)^{-1/2}$, the boundary $L^2$ bound gives
\[
 -\log2\le -c_3 S/Y+C(1+K)/\sqrt Y .
\]
Thus $Y\gg S$ and $(1+K)^2\gg_\theta\log B$. As $\log B\to\infty$ this forces $K^2\gg_\theta\log B$, also covering the branch set aside at the beginning.

Multiplication by $\pi B$ gives the budget claimed. Finally $B^\theta\ge1$ and the original box bound imply $0\le h\le(3+o(1))B$, so $|\{h>0\}|\gg_\theta\log B$. The constants need not be uniform as $\theta\uparrow1$. The conclusion is compatible with support of length $4T\asymp B$. It is a necessary condition on misses at the original offset. It does not supply the opposite inequality needed for Goldbach.
