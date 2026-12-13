# Independent Fourier review of the translated C3 test

12 December 2026. Reviewer dioph, author /root. All four SHA-256 hashes match audit 23. The reviewed [translation note](c3-translates.md) is 5677C0B2B205471CED808DC9F2B58ACADCEE136D4C8FC7FF042B62DCEC89F7F5. Paper review only.

**PASS for the half-line argument, its application to the original moving test and the two divergences in (1)** under the stated [moving-window estimates](c3-moving.md), hence under their global primitive Dirichlet GRH input including RH. No new prime-distribution estimate enters this review. The point of the proof is that a single observed damping function works against every fixed finite combination of translated profiles. There is no uniform bound on the coefficient norms of those combinations.

## 1. Fourier direction and the one-sided inequality

Use $\widehat f(\xi)=\int f(t)e^{-i\xi t}dt$ and inverse normalization $1/(2\pi)$. For $F\in L^1$ set $g(\tau)=\int F(u)e^{-iu\tau}du$. Multiplication of $F$ by $e^{-ius/B}$ gives $g(\tau+s/B)$ exactly. A positive $s$ thus calls only for positive-time information when $\tau\ge0$. This sign is essential, as a reversed shift would call on the uncontrolled negative axis.

I checked the [one-sided inequality](../tasks/01-单边频率估计.zh.md) with these conventions. For bounded, nonnegative and compactly supported $h$ put
\[
 P_\delta(u)=\frac1\pi\int\frac{h(v)}{\delta+i(u-v)}\,dv,\qquad
 A_\delta=e^{-P_\delta}.
\]
Then $P_\delta$ is the Fourier transform of
$1_{t\ge0}e^{-\delta t}\int h(v)e^{ivt}dv/\pi$, in $L^1\cap L^2$ for fixed $\delta>0$. Consequently $A_\delta-1$ is the transform of a function $a_\delta$ supported on nonnegative time. This follows by the convolution series in both norms via Young's inequality. The poles in $u$ are above the real line. Closing below gives $\int P_\delta^j=0$ for each integer $j\ge2$, as the large semicircle costs $O(R^{1-j})$. Summation is justified by the integrable majorant $C_\delta |P_\delta|^2$ for all higher terms together. Integrate only the **real** part of the linear term, obtaining $\int\Re(1-A_\delta)=\int h$ by the Poisson integral. Since $|A_\delta|\le1$, Plancherel gives
\[
 \|a_\delta\|_2^2=(2\pi)^{-1}\|A_\delta-1\|_2^2
 \le \pi^{-1}\int h.
\]
Fubini pairs $F$ with $A_\delta-1$ as $\int_0^\infty a_\delta(t)g(t)dt$. Cauchy and dominated convergence of $|A_\delta|$ then yield
\[
 |g(0)|\le\int |F|e^{-h}+\|g\|_{L^2(0,\infty)}
                                    \sqrt{\int h/\pi}.
\]
The inequality never requires $h$ to be the logarithm of its particular input. This is why it is legitimate to keep the original $h_N$ after inserting the trigonometric polynomial.

## 2. Compact spectrum and uniqueness on the half-line

Write $H=H_0$ and $w=\widehat H=(1-|\xi|/2)_+^2$. On the span of $H(\cdot+s)$ for $s\ge0$, evaluation at zero is well defined since a continuous function vanishing almost everywhere on the positive half-line vanishes also at zero. If bounded with respect to the positive-half-line norm, it would extend to the closure and be represented by a vector $k$ there. Extend $k$ by zero to negative times. Plancherel against $H(\cdot+s)$ gives
\[
 0=2\pi H(s)-2\pi\int_0^\infty H(t+s)\overline{k(t)}dt
   =\int_{-2}^2 e^{i\xi s}w(\xi)(1-\overline{\widehat k(\xi)})\,d\xi
 \qquad(s\ge0).
\]
The positive sign follows by shifting the **time input** in the Fourier transform of $H$. The spectral density on the right is in $L^1\cap L^2$ with compact support. Every derivative in the complex parameter $s$ can therefore be taken under the integral on compact sets. The entire function vanishes identically, and Fourier injectivity forces $\widehat k=1$ almost everywhere in $(-2,2)$ since $w$ is positive there.

Here is a direct check of the boundary uniqueness step without taking boundary limits of a Hardy function. Let $d=1_{[0,1]}$ and $b=k*d-d$. Young gives $b\in L^2$, with support in $[0,\infty)$, and
\[
 \widehat b=(\widehat k-1)\widehat d,\qquad
 \widehat d(\xi)=(1-e^{-i\xi})/(i\xi),\qquad\widehat d(0)=1 .
\]
The convolution agrees with the integral of the delayed difference in the note, even for $0<t<1$. Thus $\widehat b$ vanishes on $(-2,2)$. Define
\[
 C(z)=\int_{|\xi|\ge2}\frac{\widehat b(\xi)}{\xi-z}\,d\xi
 \quad\text{on}\quad
 \mathbb C\setminus((-\infty,-2]\cup[2,\infty)).
\]
The domain is connected. On each compact subset the kernel and its first derivative in $z$ have uniformly bounded $L^2(d\xi)$ norms on $|\xi|\ge2$, with integrable pairings by Cauchy. This proves holomorphy across the gap. For nonreal $z$ the original full-line integral is the same. To check its signs use the identities
\[
 \frac1{\xi-z}=
 \begin{cases}
  -i\int_0^\infty e^{i(\xi-z)t}dt,&\Im z<0,\\
   i\int_{-\infty}^0 e^{i(\xi-z)t}dt,&\Im z>0.
 \end{cases}
\]
The half-line exponentials in $t$ belong to $L^1\cap L^2$ in the stated half-planes. Plancherel in bilinear form pairs $\widehat b(\xi)$ with the transform at $-\xi$ of these exponentials and supplies the factor $2\pi$. No unjustified direct Fubini rearrangement with $\widehat b\in L^2$ is needed. The upper half-plane gives zero by support, while the lower gives
\[
              C(z)=-2\pi i\int_0^\infty b(t)e^{-izt}dt .
\]
By connectedness $C$ vanishes on both half-planes. On the line $z=x-i$ this says the Fourier transform of $e^{-t}b(t)$ on positive times vanishes, so $b=0$. Since $\widehat d$ has only discrete zeros, $\widehat k=1$ almost everywhere on $\mathbb R$, impossible in $L^2$. This proves the unbounded evaluation assertion for finite linear combinations. The vector $k$ itself need never be assumed integrable or to have pointwise Fourier boundary values.

## 3. Which convergence is actually required

Use $B=\log\log N$, $\alpha=2/\log N$ and $a_1\asymp1$. The [moving-window calculation](c3-moving.md) and [its audit](audit-c3-moving.md) give on misses the main term $-a_1 e^{\alpha\tau}F(e^\tau)$ for $g_N(\tau)$ with the stated error envelopes. Rescaling a residual $r(\tau)$ to $r(t/B)/(a_1B)$ changes its half-line norm by the factor $1/(a_1\sqrt B)$. The exponentially decaying alias has original norm $O(1)$. The proper-power term before rescaling is $O(B^2N^{-1/2}L^3)$ on a bounded interval. The uniform $O(L^{-3+o(1)})$ error through $\tau=L^2$ costs $O(L^{-2+o(1)})$ in the original norm. Beyond this point the squared norm of the full transform is $O(L^{O(1)}e^{-4L})$. The main term itself has an exponentially small tail there by the spatial bound. These estimates give both a vanishing rescaled residual in norm and convergence at each fixed $t$, the latter using the pointwise rather than integral estimates.

For the main term let $w_B(t)=W(1/2+t/B)/B$ with zero extension. The original bounds give $w_B\to\pi^{-1}(\sin t/t)^2$ in $L^2(\mathbb R)$ and $|w_B|\le C/(1+t^2)$. Cauchy makes $w_B*w_B$ converge uniformly to $H$. Its envelope is $C'/(1+t^2)$ by splitting the two convolution arguments. Now
\[
 \frac{e^{\alpha t/B}}{B}F(e^{t/B})
   = e^{\alpha t/B}(w_B*w_B)(B(e^{t/B}-1)).
\]
The argument tends to $t$ locally uniformly. For the squared norm, substitution $s=B(e^{t/B}-1)$ gives the multiplier $(1+s/B)^{2\alpha-1}\le1$ in the integral of $|(w_B*w_B)(s)|^2$. The limit is $\|H\|_{L^2(0,\infty)}^2=1/(5\pi)$ by evenness and Plancherel. Local uniform convergence gives weak convergence against compactly supported functions, then against every $L^2$ function by boundedness. Convergence of norms upgrades this to strong convergence. This verifies both branches of (2). Strong convergence alone would not justify evaluation at prescribed points.

## 4. The same damping and the order of limits

Fix a finite combination first, and denote $P_N(u)=\sum c_j e^{-ius_j/B}$, $V_N(t)=\sum c_j v_N(t+s_j)$, $C_*=\sum|c_j|$. For the input $P_N N^{\alpha+iu}f_N^\infty$, the damped absolute integral is bounded by
\[
 e^2 C_*\left(\pi\epsilon_N+\|f_N^\infty-f_N\|_1\right).
\]
This uses the original box damping on $f_N$, including at its zeros. The full transform is $-a_1B V_N(B\tau)$ at $\tau\ge0$, hence its norm there is $a_1\sqrt B\,\|V_N\|_2$. Division of the one-sided estimate by $a_1B$ yields
\[
 |V_N(0)|\le
 \frac{e^2 C_*}{a_1B}\big(\pi\epsilon_N+o(1)\big)
      +\|V_N\|_2\sqrt{\frac{\int h_N}{\pi B}} .
\]
Every shift is a contraction in the positive-time norm since $s_j\ge0$. Thus $V_N\to V$ in norm and $V_N(0)\to V(0)$ separately. The first term tends to zero for each fixed combination whenever $1\le\epsilon_N=o(B)$. If any subsequence of misses had bounded $\int h_N/B$, pass to a further subsequence with finite limit $K$. The inequality would force $|V(0)|\le\sqrt{K/\pi}\|V\|_2$ for every finite combination, contradicting §2. Equivalently, choose just one combination after fixing a putative $K$ and before the limit. No uniformity in the coefficient size is being used.

Finally $h_N\le(3+o(1))B$ from moving (4) since $\epsilon_N\ge1$, so $|E_N|\ge\int h_N/((3+o(1))B)\to\infty$. This concerns the original moving observable and the indicated thresholds. It supplies neither a rate of divergence nor an interval inside that set, and requires an upper bound on the arithmetic bad measure to rule out misses. There is no incompatibility with $|E_N|\le4T$ as $T\to\infty$.
