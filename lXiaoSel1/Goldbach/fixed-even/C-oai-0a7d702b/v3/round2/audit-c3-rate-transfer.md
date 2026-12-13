# Independent audit of quantitative transfer for the moving section

12 December 2026, dioph. Paper review for audit 24. No Lean execution.

**Verdict.** I find (1)–(5) of [the rate calculation](c3-rate.md) valid under the [moving test](c3-moving.md) hypotheses, including the primitive Dirichlet GRH input with RH. The same argument gives a uniform extension. Keep the identical box, section and damping observable, replacing $B^\theta$ by any $\epsilon_N$ with $1\le\epsilon_N=o(B)$. Then on misses
\[
 J=\log(B/\epsilon_N),\qquad
 \int h\gg BJ,\qquad |\{h>0\}|\gg J .                                     \tag{A}
\]
Here $B=\log\log N$. One may take absolute constants once $B$ and $J$ clear absolute thresholds. Thus $\epsilon_N=B/\log B$ is included. The extension is a deduction in this review. The original claim takes $J=(1-\theta)\log B$.

| Input | SHA-256 at review |
|---|---|
| [Rate](c3-rate.md) | 0677b17f891f0c57999c274749dddd7b5b09e847864c1a79d879c0aeef61aa2a |
| [Translates](c3-translates.md) | 5677c0b2b205471ced808dc9f2b58acadcee136d4c8fc7ff042b62dcec89f7f5 |
| [Moving review](audit-c3-moving.md) | dbfe4bf3aede535dbaf3d792a87faa857e7d45721e3d5b457b3b1995ccdda08d |
| [Moving test](c3-moving.md) | 9a26eb3e26542674c5f9a767b72c4bd4375cabe5aaadf52dcfaca4dd5e668f2c |

## 1. Quantitative profile from the original window

Use $L=\log N$, $\alpha=2/L$, and $v(t)=-g_N(t/B)/(a_1B)$, where $a_1\asymp1$. The rescaling of any residual gives a supremum factor $1/(a_1B)$ and a half-line $L^2$ factor $1/(a_1\sqrt B)$. Before rescaling, the alias envelope $O(e^{-0.9\tau})$ costs $O(1)$ in both norms. The proper powers cost $O(B^2L^3N^{-1/2})$ on $[0,\log 2]$. The uniform $O(L^{-3+o(1)})$ error up to $\tau=L^2$ costs $O(L^{-2+o(1)})$ in norm. Beyond that interval the full transform is $O(L^C e^{-2\tau/L})$ for fixed $C$, with squared tail $O(L^{2C+1}e^{-4L})$. The main term there is smaller by the spatial envelope. This leaves $e^{\alpha t/B}F(e^{t/B})/B$ with total errors $O(B^{-1/2})$ or smaller in both norms.

Set $A=B^{1/4}$. The inverse Fourier transform of the window before squaring is $B\operatorname{sinc}(By/2)/(2\pi)+O(1)$ uniformly by the bounded integral error of the interval approximation in the moving review. At $y=\log(1+2s/B)$, $|s|\le A$, the argument differs from $s$ by $O(B^{-1/2})$. The prefactor $(1+2s/B)^{-1/2}=1+O(B^{-3/4})$ and the normalization $aM_B(1/2)=(B+O(1))/(4\pi)$ give
\[
 w_B(s)=W(1/2+s/B)/B=w(s)+O(B^{-1/2}),\qquad w(s)=\pi^{-1}\operatorname{sinc}^2(s).
\]
The squared $L^2$ error is $O(A/B+A^{-3})$ using the common envelope $C/(1+s^2)$ outside. By Cauchy, $w_B*w_B-H=O(B^{-3/8})$ uniformly for $H=w*w$. Both convolutions retain the envelope by splitting at half the absolute argument.

The exact identity $F(e^{t/B})/B=(w_B*w_B)(s)$ uses $s=B(e^{t/B}-1)$. For $0\le t\le A$, $s=t+O(B^{-1/2})$ and $e^{\alpha t/B}=1+O(B^{-3/4})$. Since $H'$ is bounded, the local supremum cost is $O(B^{-3/8})$ and the norm cost $O(\sqrt A B^{-3/8})=O(B^{-1/4})$. For $t>A$ we have $s\ge t$, supremum cost $O(A^{-3/2})$ by $(1+s/B)^\alpha\le (1+s)^{1/2}$, and squared norm cost $O(A^{-3})$ by $(1+s/B)^{2\alpha-1}\le1$ after substitution. This verifies (2) globally in both norms.

## 2. Uniformity over translates and continuation

Write $K^2=\int h/(\pi B)$. With the Fourier sign $e^{-iu\tau}$, multiplication by $e^{-ius/B}$ translates to $\tau+s/B$. As in [the Fourier audit](audit-c3-translates-fourier.md), one may keep the same $h$ throughout. The damped integral before division by $a_1B$ costs at most $e^2(\pi\epsilon_N+o(1))\sum|c_j|$ by full-to-box $L^1$ control. A nonnegative translate contracts the half-line norm. Thus for every finite system of $s_j\ge0$
\[
 \left|\sum c_jH(s_j)\right|\le K\left\|\sum c_j H(\cdot+s_j)\right\|_2+
 C\left((1+K)B^{-1/4}+e^{-J}\right)\sum|c_j|.
\]
For fixed $\theta$ and $K^2<\log B$ this gives exactly (3) with each indicated $\eta$. To prove (A), discard the already sufficient case $K^2\ge J$. Now $J\le\log B$, so the error coefficient is at most $\delta=e^{-J/8}$ eventually. It is uniform in the finite system.

The sum norm $K\|f\|_2+\delta\|c\|_1$ on the indicated direct sum bounds the linear prescription. For $K=0$ the single shift zero would imply $H(0)\le\delta$, impossible for large $J$. Extension and Riesz therefore give a single $k$ of norm at most $K$ on positive time, with the stated residual $R$ bounded by $\delta$ for every nonnegative argument. With zero extension of $k$, Plancherel gives
\[
 R=\mathscr F^{-1}\big[m(1-\overline{\widehat k})\big],
 \qquad m(\xi)=(1-|\xi|/2)_+^2 .
\]
The density has $L^1$ norm $O(1+K)$ on $[-2,2]$, giving derivative bounds $C2^j(1+K)$ with a common $C$.

For the extension take $T_0=cJ$ with $0<c<1/(640\log(4e))$ and $n=\lceil32T_0\rceil$. At the equally spaced nodes indexed by $i=0,\ldots,n$, absolute interpolation denominators are $(T_0/n)^n i!(n-i)!$. On $[-T_0,0]$ numerators are at most $(2T_0)^n$. The data cost is at most $\delta(4e)^n$. Real and imaginary interpolation remainders together cost at most
\[
 2C(1+K)(4T_0)^{n+1}/(n+1)!\le 2C(1+K)(e/8)^{n+1}.
\]
Both terms decay exponentially in $T_0$ since $K\le\sqrt J$. This supplies (4).

## 3. Gaussian, polynomial and half-plane

With $\gamma(x)=\sqrt{T_0/(2\pi)}e^{-T_0x^2/2}$ the precise identity is
\[
 [m(1-\widehat k)*\gamma] (x)
   =\overline{\int_{\mathbb R} R(s)e^{-ixs}e^{-s^2/(2T_0)}\,ds}.
\]
This follows directly from Fourier inversion and reality of $m,\gamma$. The interior contribution is $O(T_0 e^{-c_1T_0})$ and the exterior $O((1+K)e^{-T_0/2})$ by the integrated Gaussian tail. To replace $4m$ by $P(\xi)=(\xi-2)^2$ one must control the entire negative axis as well as $\xi>2$. For $x\in[1/2,3/2]$, the difference times $\gamma(x-\xi)$ is supported on $|x-\xi|\ge1/2$, and both its $L^1$ and $L^2$ norms are $O(T_0^{O(1)}e^{-T_0/16})$ by retaining half the Gaussian exponent for integration. Pair with $1$ and $\widehat k$ separately. This proves (5), with the conjugation removed before using positive-time support.

For $d=z-2-i$ the rational part of $U=F-1$ is $2i/d+(1/T_0-1)/d^2$. In the integral the factor $(z-t-2)^2/d^2$ is $(1+(i-t)/d)^2$ and has modulus at most $(1+|t|)^2$ for $\Im z\le0$. Positive time gives the **lower** Hardy half-plane. More explicitly $1/d=i\int_0^\infty e^{-r}e^{-i(z-2)r}dr$. The inverse transforms of $1/d$ and $1/d^2$ are supported on positive time and in $L^1\cap L^2$. The shifted $\widehat k(z-t)$ corresponds to multiplication by $e^{itr}$ in time. Young and integration against $\gamma(t)$ now exhibit $U$ as the transform of a positive-time $L^2$ kernel of norm $O(1+K)$ since the Gaussian has bounded second moment. Its boundary agrees in $L^2$ with the stated expression. This checks analyticity, the side of the pole and the norm simultaneously.

For $P_y(x)=y/(\pi(x^2+y^2))$, damping that kernel by $e^{-yr}$ gives the Poisson extension $U(x-iy)=P_y*U(x)$. Cauchy gives $|U(x-iy)|^2\le P_y*|U|^2(x)$ and $|U(-iY)|\ll(1+K)/\sqrt Y$. Choose $Y=C_0(1+K)^2$ with sufficiently large $C_0$. Pull back by $z=-iY(1+w)/(1-w)$, whose boundary measure at the center is $P_Y(x)dx$. The squared harmonic majorant above gives bounded disk $H^2$ norms for the pullbacks of $U$ and $F=1+U$. In passing Jensen to the boundary, the positive logarithms are uniformly integrable by the squared bound, and Fatou applies to the negative parts. The Poisson extension has the prescribed boundary values almost everywhere. This yields
\[
 -\log2\le \log|F(-iY)|
 \le \int P_Y(x)\log|F(x)|dx
 \le -c_2 T_0/Y+C(1+K)/\sqrt Y .
\]
Indeed $|d|\ge1$ on the real line, $P_Y\gg1/Y$ on the indicated unit interval, and $\log^+|1+U|\le |U|$ with $\|P_Y\|_2=(2\pi Y)^{-1/2}$. Hence $(1+K)^2\gg T_0$, which gives $K^2\gg J$ as $J\to\infty$. Finally $h\le(3+o(1))B$ by the moving bound and $\epsilon_N\ge1$, proving (A).

This is a conditional lower bound for the same observable on a hypothetical miss. Even the largest resulting measure lower bound has order $\log B$ against a box of length $\sim4B$. An arithmetic upper bound capable of excluding misses remains missing.
