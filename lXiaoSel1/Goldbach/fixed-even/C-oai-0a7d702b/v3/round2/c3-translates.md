# A missed integer forces unbounded bad-frequency measure in the original moving test

12 December 2026. Batch 14. Paper proof, relying on the very same primitive Dirichlet GRH input (all conductors, including RH) as [the moving test](c3-moving.md) and its [independent audit](audit-c3-moving.md). No additional ratios conjecture or prime-pair asymptotic. We do not prove the needed upper bound.

## 1. Result

Take **exactly** $f_N$ of [the moving test §1](c3-moving.md) with $L=\log N$, $\ell=B=\log L$, center $1/2$, $\alpha=2/L$, $T=B+\log(100\ell)$, the same conductor cutoff and multiplier $1-2^{-z}$. For any sequence of even integers $N\to\infty$ having no representation as a sum of two primes,
\[
 \boxed{\quad B^{-1}\int h_N\longrightarrow+\infty,\qquad
 |E_N|\longrightarrow+\infty\quad}                                      \tag{1}
\]
where $h_N(u)=\log^+((1+u^2)|f_N(u)|)$, set to zero at zeros, and $E_N=\{h_N>0\}$. The same proof works for $h_N=\log^+((1+u^2)|f_N(u)|/\epsilon_N)$ when $1\le\epsilon_N=o(B)$. The sets need not contain an interval of growing length. The box itself has length $4T\to\infty$, so (1) does not contradict the support condition. A bounded measure on every sufficiently large candidate miss would now suffice.

## 2. The fixed half-line profile

Let $g_N$ be the transform of $N^{\alpha+iu} f_N^\infty(u)$ with kernel $e^{-iu\tau}$ as in the moving test §3. Put $a_1=\varphi(N)\mathfrak S(N)/N\asymp1$, and let $H_0$ be defined by
\[
 \widehat H_0(\xi)=(1-|\xi|/2)_+^2,\qquad
 H_0(t)=\frac1{2\pi}\int \widehat H_0(\xi)e^{i\xi t}d\xi .
\]
On a sequence of misses, put $v_N(t)=-g_N(t/B)/(a_1B)$ for $t\ge0$. Then
\[
             v_N(t)\to H_0(t)\ \text{for every fixed }t\ge0,
 \qquad      \|v_N-H_0\|_{L^2(0,\infty)}\to0 .                            \tag{2}
\]
Indeed, by §§2–3 there the main term in $v_N$ is
$e^{\alpha t/B}F(e^{t/B})/B$, with $F=W*W$. The profile limit follows at $s=B(e^{t/B}-1)\to t$ by the dominated convolution argument there, also valid for convergent $s$. Alternatively the rescaled windows converge in full-line $L^2$ by their uniform $C/(1+s^2)$ bound. Their self-convolutions thus converge uniformly. The scaled arithmetic alias $O(e^{-.9t/B}/B)$ has $L^2$ norm $O(B^{-1/2})$. Proper powers, finite-time transfer errors and the $t>BL^2$ tail tend to zero by the quoted estimates. The main term has limiting squared norm $1/(5\pi)=\int_0^\infty H_0^2$ by (2) of the moving test. Pointwise convergence on compact sets with the local bounds and convergence of norms gives the asserted strong convergence.

## 3. An unbounded evaluation on the linear span of right translates

For every $M>0$ there exist finitely many fixed $s_j\ge0$ and complex $c_j$ such that $V(t)=\sum_j c_jH_0(t+s_j)$ satisfies
\[
                    |V(0)|> M\|V\|_{L^2(0,\infty)}.                    \tag{3}
\]
A continuous finite sum zero in the norm is zero at the origin, so evaluation is well defined. Suppose it were bounded. By extension and the Hilbert space representation theorem there would be $k\in L^2(0,\infty)$ with
\[
 H_0(s)=\int_0^\infty H_0(t+s)\overline{k(t)}\,dt\quad(s\ge0).
\]
Extend $k$ by zero to negative times with Fourier convention $\widehat k(\xi)=\int k(t)e^{-i\xi t}dt$ in $L^2$. Plancherel gives
\[
 \int_{-2}^2 e^{i\xi s}\widehat H_0(\xi)
                    (1-\overline{\widehat k(\xi)})\,d\xi=0\quad(s\ge0).
\]
The left side is entire in $s$ by compact support and integrability. Uniqueness of analytic continuation and of the Fourier transform gives $\widehat k=1$ almost everywhere in $(-2,2)$.

Here is an elementary justification of the last impossibility. Let $l$ be the difference of $k$ and its right delay by one unit, with Fourier transform $(1-e^{-i\xi})\widehat k(\xi)$. Let $K(t)=\int_0^t l(r)dr$ on positive times, zero otherwise. This is the convolution of $k$ with $1_{[0,1]}$ and is in $L^2$. The causal function $b=K-1_{[0,1]}$ has an $L^2$ Fourier transform zero on $(-2,2)$. Such a function vanishes. Indeed the integral $\int_{\mathbb R}\widehat b(\xi)(\xi-z)^{-1}d\xi$ is absolutely convergent for $\Im z\ne0$ by Cauchy–Schwarz. It extends holomorphically through the gap since the integrand there vanishes almost everywhere. In the upper half-plane it is zero and in the lower half-plane it equals $-2\pi i\int_0^\infty b(t)e^{-izt}dt$. This follows first by Fourier transform of the Cauchy kernel (close below for $t>0$), then by $L^2$ continuity. Connectedness through the gap forces the damped Fourier transform of $b$ to vanish identically. Thus $\widehat k=1$ almost everywhere on the real line, since the Fourier transform of $1_{[0,1]}$ has only isolated zeros. This contradicts Plancherel. This proves (3).

## 4. Apply the old budget repeatedly without changing the observed set

For a fixed combination in (3) let $P_N(u)=\sum_j c_j e^{-ius_j/B}$. Apply [the one-sided inequality](../tasks/01-单边频率估计.zh.md) with dampener **$h_N$ as defined in §1**, and with input $P_N(u)N^{\alpha+iu}f_N^\infty(u)$. Since $\|P_N\|_\infty\le\sum_j|c_j|$, the damped integral is at most $e^2(\pi\epsilon_N+o(1))\sum_j|c_j|$ by the full-to-box $L^1$ truncation. The undamped value at zero is $-a_1 B\sum_j c_j v_N(s_j)$. Its positive-time norm is
\[
 a_1\sqrt B\left\|\sum_jc_jv_N(\cdot+s_j)\right\|_{L^2(0,\infty)} .
\]
Only positive-time information is used because $s_j\ge0$. Divide by $a_1B$ and let $N$ tend to infinity along a subsequence realizing a finite lower limit of $(\int h_N)/B$. By (2), translations are contractions on this half-line and every fixed point value converges. One obtains
\[
             |V(0)|\le \|V\|_2 \sqrt{\liminf_N B^{-1}\int h_N/\pi}.
\]
This contradicts (3) because $M$ is arbitrary. Every combination is fixed **before** the large-$N$ limit. There is no uniform bound on its coefficients, and no such bound is needed. Finally the pointwise bound in moving-test (4) gives $h_N\le(3+o(1))B$, proving the second assertion in (1). One can alternatively use the audited Jensen inequality. There is no effective growth rate in this argument.

The transferable input is unbounded point evaluation for a band-limited profile restricted to the positive half-line. The remaining unknown is a genuinely arithmetic upper estimate on the same frequency set at the original offset. Neither the almost-all offset change nor modulation to a different observable supplies it.
