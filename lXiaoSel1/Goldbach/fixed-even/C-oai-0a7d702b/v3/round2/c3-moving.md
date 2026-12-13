# A missed even integer forces a macroscopic set of bad Mellin frequencies

Paper derivation. Uses the [audited adaptive inequality](../audit-adaptive.md) and its stated primitive Dirichlet GRH input. The test and the height change with $N$. The conclusion is a necessary condition for a miss and a sufficient test, **not** an upper estimate on the true errors. Here $L=\log N$ and $\ell=\log L$. All limits on misses apply along any sequence of even integers tending to infinity having no two-prime representation.

## 1. Statement

Use $B=\ell$, $b=e^{-B}=1/L$, $a=1/2$ **exactly** and $T=B+\log(100\ell)$. Keep $R=\exp(10\ell^2/\log\ell)$, $\alpha=2/L$, $z=\alpha+iu$, and $s,t,U,D,d,k_0$ from [the adaptive test](../ratios/adaptive-budget.md). Define $g_B$ as the inverse Fourier transform of $\exp(-b\cosh(2t))$ with factor $1/(2\pi)$, $M_B(c)=\int e^{cy}g_B(y)^2dy$, and
\[
 W(v)=\frac{(v/a)^{-1/2}g_B(\log(v/a))^2}{aM_B(1/2)}.
\]
Thus $\int W=1$. Its first moment need not be $1/2$. No $(1-v)W$ factor occurs. Use the short-box function
\[
 f_N(u)=\frac{1-2^{-z}}{8\pi^2}\int_{|x|,|u-x|\le T}
 W^*(s)W^*(t)\frac{2D-k_0U}{d}\,dx .
\]
Let $E_N=\{u:(1+u^2)|f_N(u)|>1\}$. Then on misses,
\[
 \liminf\frac1{\ell}\int\log^+((1+u^2)|f_N(u)|)\,du\ \ge\ \frac{20}{9},
 \qquad \liminf |E_N|\ \ge\ \frac{20}{27}.                         \tag{1}
\]
No interval of that length or fixed location is asserted. The test is different from both the fixed-$B$ result and [the radial test](../ratios/log-test.md). A uniform strict saving below either constant for this test on all sufficiently large even candidates would suffice for Goldbach. Neither saving is known.

## 2. The signal in positive time

Write $F=W*W$ for additive convolution after extension by zero, $H(v,w)=W(v)W(w)-2W(2v)W(2w)$. Set $a_k=(\varphi(N)/N)\mathfrak S(kN)$, so $1\gg a_1\gg1$, $a_k\ll k/\varphi(k)$. Use the arithmetic expression $\mathscr D(\tau)$ and the model $\mathscr P(\tau)=\sum a_k(F(e^\tau k)-F(2e^\tau k))$ from the adaptive note.

The bounds in [the concentrated-window argument, §3](../short-spectrum-v2.md) with the new choice of $a$ give, uniformly for large $B$,
\[
 W(v)\ll B,\quad W(v)\ll B^{-1}v^{-2.04}\ (v\ge1),\qquad
 B^{-1}W(1/2+t/B)\to f(t)=\pi^{-1}(\sin t/t)^2.
\]
Indeed the defining Fourier function differs in $L^1$ by $O(1)$ from the indicator of $[-B/2,B/2]$, and $M_B(1/2)=(B+O(1))/(2\pi)$. The rescaled window on the left is bounded by $C/(1+t^2)$ over the real line. For $v$ in a fixed neighborhood of $1/2$ this follows by one integration by parts with $\|h'_B\|_1\le2$. Outside the neighborhood use the shifted integration-by-parts bounds $O(B^{-1}\min(v^{1.04},v^{-2.04}))$ with constants depending only on the neighborhood. Consequently,
\[
 B^{-1}F(1+t/B)\longrightarrow H_0(t)=(f*f)(t),\qquad
 B^{-1}F(1+t/B)\ll(1+t^2)^{-1}.
\]
With Fourier transform using $e^{-iut}$, $\widehat f(u)=(1-|u|/2)_+$. Inversion and Plancherel give $H_0(0)=2/(3\pi)$ and $\int_0^\infty H_0(t)^2dt=1/(5\pi)$. Substituting $t=B(e^\tau-1)$ and using dominated convergence yields
\[
 F(1)=B(2/(3\pi)+o(1)),\qquad
 \int_0^\infty e^{2\alpha\tau}F(e^\tau)^2d\tau=B(1/(5\pi)+o(1)).       \tag{2}
\]
The Jacobian factor after rescaling is $(1+t/B)^{2\alpha-1}\le1$.

For all $\tau\ge0$, every term with $k\ge2$, and every term with the extra dilation 2 including $k=1$, has one argument at least $e^\tau k/2$ and at least 1. The two bounds on $W$ give a pointwise kernel bound $O(e^{-1.04\tau}k^{-2.04})$ after scaling. The uniform upper sieve as in [the fixed filter](../dilation-filter.md) bounds their total contributions to either expression by $O(e^{-1.04\tau})$, with absolute constants. For the target term on a miss only proper-power contamination remains. It is $O(B^2N^{-1/2}L^3)$ for $\tau\le\log2$ and for larger $\tau$ the same tail bound applies. Hence on misses
\[
 e^{\alpha\tau}(\mathscr D(\tau)-\mathscr P(\tau))
 =-a_1 e^{\alpha\tau} F(e^\tau)+O(e^{-0.9\tau})+
 O(B^2N^{-1/2}L^3)1_{\tau\le\log 2}.                               \tag{3}
\]
This explicit use of the miss avoids any conjectured estimate for short sums of pairs.

## 3. Uniformity of the analytic transfer and a bound on the log cost per unit length

Let $f_N^\infty$ denote the full $x$-section. Set $g(\tau)=\int N^{\alpha+iu}f_N^\infty(u)e^{-iu\tau}du$. We detail why the varying $B$ is allowed here. Separate the exact identity [small-box (5)](../ratios/small-box.md) into the signed two-derivative terms $A_q^- - M_q^-$ and the one-derivative corrections. Use $Y_\chi=L'/L$ for primitive nonprincipal characters. The reciprocal gamma zeros in $H_e$ must be kept when moving contours.

**Mellin bounds.** On $0\le\Re s\le1.02$,
\[
 |W^*(s)|\ll\exp(-c e^{|\Im s|-B})
\]
with any fixed $0<c<\cos(0.52)$, for instance $c=0.8$. Indeed the Fourier convolution of the two shifted copies of $h_B$ has absolute integral bounded by a constant times
$K_0(2b\cos(\Re s-1/2)\cosh(\Im s))$ before division by $M_B(1/2)$. This follows by adding the two cosh arguments in the convolution. The elementary defining integral gives the claimed bound after division by $\asymp B$. On these lines polynomial vertical moments cost at most polynomial factors in $B+1$. For $F$ all fixed logarithmic derivatives obey the previous spatial bounds with at most polynomial losses in $B$, since differentiation in the shifted Fourier integrals only inserts fixed powers of the variable. The convolution has the same property by splitting it at half its argument. In particular on the model contour $\Re z=1/4$ its Mellin transform has arbitrarily fast polynomial decay with constants polynomial in $B+1$.

**Full-section corrections.** For each fixed $u$, in the term containing $B_{q,e}(t)$ move $t$ to $1+1/L$ keeping $z$ fixed. Then $\Re s=1/L$. The strip traversed has $\Re s>0$, $d=-4(2\pi)^{-z-1}\Gamma(s)\Gamma(t)\sin(\pi z/2)$ has no zero, and the possible $t=1$ singularity of the reciprocal gamma in $H_0$ is a zero. The differentiated gamma products are regular there. For the opposite term interchange $s,t$. On the shifted line primitive orthogonality in [the one-derivative correction](../ratios/small-box.md) gives $|B_{q,e}(t)|\ll L^2\tau_0(q)$ with $\tau_0$ the divisor count, by summing $m^{-1-1/L}\log m$ on the two classes $\pm1$ and excluding $m=1$. Stirling and the pole bounds within distance $1/L$ of the real endpoints cost $L^{O(1)}\exp(\pi(|x|+|u-x|)/2)$ including polynomial factors in the heights, absorbed by the Mellin bounds. Thus the full correction section is $N^{-1+o(1)}$ both in supremum and in $L^1(du)$. This estimate on the original transform suffices over $0\le\tau\le L^2$.

**Truncation.** On the original lines the unit zero count and the local logarithmic derivative expansion give a supremum $O(L(L+\log(3+|x|)))$ and a unit-interval integral $O((L+\log(3+|x|))\ell)$ with adjusted endpoints. The model bounds in small-box §2 have at most $L^{2+o(1)}$ loss times fixed polynomial height growth. The one-derivative correction on the original lines is bounded by the same gamma envelope as above times at most $L^4$ and a fixed polynomial in the heights. More precisely its non-Mellin factors cost $O(L^4(1+|x|+|u-x|)^C e^{\pi(|x|+|u-x|)/2})$ by the cutoff estimate of small-box §3. Outside the box extract $\exp(-0.5e^{T-B})=L^{-50}$ from one Mellin factor. The remaining decays integrate against this gamma envelope with cost $L^{\pi+o(1)}$ in addition to the explicit $L^4$, by translating each positive height by $B=\ell$. The same holds for the supremum in $u$ after the inner integration alone. Hence
\[
 \|f_N^\infty-f_N\|_1+\|f_N^\infty-f_N\|_\infty=o(1).
\]
For the two-derivative section in the box bound one logarithmic derivative by its supremum $O(L^2)$ and integrate the other over $O(T+1)$ unit intervals. Sum the character counts with factor $1/N$. Together with the full correction estimate and truncation this yields
\[
       \sup_u(1+u^2)|f_N(u)|\le L^{3+o(1)}.                          \tag{4}
\]

**Positive-time identity.** On $0\le\tau\le L^2$, use the proof of (3) in [the adaptive note](../ratios/adaptive-budget.md). The discarded conductor bound, normalized full character sums at scale $X\le N$, and explicit Mellin contours now cost at most additional polynomial factors in $1+B$ by the above bounds. The tail $\sum_{r\mid N,r>R}1/r\le L^{-5+o(1)}$ absorbs these. On $\tau\le L/2$ one obtains the same two principal terms $-e^{(\alpha-1)\tau}/2$, since $\int W=1$. For $\tau\ge L/2$ the actual signed section can be shifted in both variables to 1.005 at cost $N^{-0.495+o(1)}$, and the arithmetic expression there is exponentially small by (3) and the tail of $F$. On the whole finite interval,
\[
 g(\tau)=e^{\alpha\tau}(\mathscr D(\tau)-\mathscr P(\tau))+O(L^{-3+o(1)}).
\]
For $\tau>L^2$ move both original lines to $1/2+2/L$ as in the same proof. Even the factor $\exp(\pi(|x|+|u-x|)/2)$ now costs only $L^{O(1)}$ after integration. The resulting $O(L^{O(1)}e^{-2\tau/L})$ suffices in squared norm.

## 4. Exclusion threshold

By (2) and (3), on misses
\[
 |g(0)|=(2/(3\pi)+o(1))a_1B,\qquad
 \int_0^\infty |g(\tau)|^2d\tau=(1/(5\pi)+o(1))a_1^2 B .
\]
Let $h(u)=\log^+((1+u^2)|f_N(u)|)$, with value zero at $f_N=0$. Apply [the half-line multiplier inequality](../tasks/01-单边频率估计.zh.md) to $N^{\alpha+iu}f^\infty_N(u)$. The damped integral is bounded by $e^2\pi+o(1)$ using the absolute truncation error. Therefore
\[
 \int h\ge\pi\,\frac{(|g(0)|-e^2\pi-o(1))_+^2}{\int_0^\infty |g(\tau)|^2d\tau}
 \ \ge\ (20/9-o(1))B.
\]
Now (4) bounds $h$ by $(3+o(1))\ell$, proving (1). The box has length $4T$, so the positive absolute width need not be a fixed fraction of it. There is no asserted rate of convergence for the liminf. This proof changes the observable to resolve a narrower region near $N/2$. It does not improve the bound on the exceptional set of even integers.
