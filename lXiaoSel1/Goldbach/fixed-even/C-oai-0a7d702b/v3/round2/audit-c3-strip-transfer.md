# Independent transfer review for the two fixed-depth strips

12 December 2026. Astra (lean_check), non-author. Paper review for audit 29 without exchanging views with the other reviewer. I checked the four frozen hashes of [the strip argument](c3-strip.md), [the longer box](c3-bands.md), [the direct spectrum](c3-direct.md) and [the initial C3 estimate](c3.md). The strip argument has SHA-256 6a1430a681ce50504d31afddfeba32d8b058769b67c8444ee2825ea32a1d154a.

**Decision.** The uniform strip estimates and the three consequences follow under the stated primitive Dirichlet GRH input including RH. The local upper sieve, the real window bounds and the direct absolute estimate need no GRH. Passage to the actual projected sections still uses GRH. In particular, the short-window conclusion (4) is on the scale $\log B$, while the long-window positive proportion uses the stronger relation $\log L=O(\log B)$ there. The arithmetic upper estimates required to rule out misses are open. Section 7 below records a further consequence at lower thresholds.

Use $L=\log N$, $\alpha=2/L$, $\Delta=L/100$, $c=\log(4/3)$ and $\mathcal A(\tau)=\mathscr D(\tau)-\mathscr P(\tau)$. In (i) $B=\log L$ with $R=\exp(10B^2/\log B)$. In (ii) $B=L/100$ with all primitive conductors $q>1$ dividing $N$. In both cases $T=B+\log(100B)$ and the center is exactly $1/2$.

## 1. Boundary and time-domain error budgets

I used [the two-derivative identity (5)](../ratios/small-box.md) and [the physical definitions](../ratios/adaptive-budget.md). For $G(u)=N^{\alpha+iu}f^\infty(u)$ and $g(\tau)=\int G(u)e^{-iu\tau}du$, the bounds needed here are as follows. Each entry is an upper bound.

| Quantity | Case (i) | Case (ii) |
| --- | --- | --- |
| $\|f^\infty-f_N\|_1+\|f^\infty-f_N\|_\infty$ | $L^{-50+4+\pi+o(1)}$ | $N^{-(50-\pi)/100+o(1)}$ |
| Full one-derivative correction in both norms | $N^{-1+o(1)}$ | $N^{-1+\pi/100+o(1)}$ |
| $\sup_{[-\Delta,L/2]}\lvert g-e^{\alpha\tau}\mathcal A\rvert$ | $L^{-3+o(1)}+O(N^{-1/5})$ | $O(N^{-1/5})$ |
| $\int_{-\Delta}^\infty \lvert g-e^{\alpha\tau}\mathcal A\rvert\,d\tau$ | $L^{-1+o(1)}$ | $O(N^{-1/8})$ |

For the first two rows, the Mellin bound is $\ll\exp(-.8 e^{|x|-B})$ uniformly in the stated real-part strip. At fixed $u$, shift the variable carrying the single logarithmic derivative to $1+1/L$, the other to $1/L$. The even reciprocal gamma zero at 1 is regular, the determinant has no zero at $\Re z=\alpha$ and no primitive principal term is present. After the shift, orthogonality gives $\ll L^2\tau_0(q)$ with $\tau_0$ the divisor function. The two gamma envelopes cost at most $e^{\pi B}$ times a polynomial in $L$, in both norms, and the prefactor is $4/N$. On the omitted part of the original square one can extract $e^{-.5 e^{T-B}}=e^{-50B}$ and still keep positive double exponential decay. In (i), the original non-Mellin bound is $L^4$ times height polynomials and the gamma envelope. In (ii) any fixed power of $L$ is $N^{o(1)}$. See also the detailed moves in [the short-window review §§3–5](audit-c3-moving.md) and [the longer-window review §1](audit-c3-bands-local.md). The full correction is shifted before removing the tails. These bounds and the original actual and model estimates imply $\|G\|_1+\|G\|_2+\|G\|_\infty+\|f_N\|_\infty\ll L^D$ for some fixed $D$.

For the third row, the most sensitive point is the negative endpoint. Put $X=Ne^{-\tau}$, so
\[
 N^ze^{-iu\tau}(1-2^{-z})=e^{\alpha\tau}\big(X^z-(X/2)^z\big),
 \qquad z=\alpha+iu .
\]
On $[-\Delta,L/2]$, both scales are between $\sqrt N/2$ and $N^{1.01}$, and $X^{1/L}\le e^{1.01}$. The normalized nonprincipal transforms are $\ll L^{1+o(1)}$ in (i) by integrating each logarithmic derivative over unit intervals with the Mellin envelope. They are polynomial in $L$ in (ii). Restoring imprimitive Euler factors costs $O(L^{O(1)}/\sqrt X)$ per transform by summing powers of primes dividing $N$ and using the decaying tail above $X$. The product error costs at most $N^{-1/4+o(1)}$ after normalized character summation. In (i), using the exponent $\log B/(2B)$ for the divisor tail gives $R^{-\log B/(2B)}=L^{-5}$ and the remaining Euler product is $L^{o(1)}$. The discarded true products and discarded model each cost at most $L^{-3+o(1)}$. The latter estimate is on the original line where $e^{-iu\tau}$ is unimodular.

Adding the principal gives the complete congruence count and requires subtracting
\[
 e^{\alpha\tau}\frac{X-X/2}{N}=\tfrac12 e^{(\alpha-1)\tau}.
\]
Indeed the principal normalized transform is $\sqrt X+O(L^{O(1)})$ by RH and $W^*(1)=1$. The product error divided by $N$ is $\ll N^{-.495+o(1)}$ even at $X=N^{1.01}$. The model completion subtracts the identical residue since $\widetilde F(1)=1$ for $F=W*W$. The shifted conductor-one integral is $\ll N^{-3/4+o(1)}e^{(\alpha-1/4)\tau}\ll N^{-.7475+o(1)}$. The two residues can each have order $N^{.01}$ at the new negative endpoint. They cancel exactly in the signed difference. This checks (6) with ample margin.

For $L/2\le\tau\le L^2$ the signed primitive actual products at $1.005$ on both lines cost at most $N^{-1+o(1)}e^{\alpha\tau}X^{1.01}\le N^{-.495+o(1)}$ by the two-variable orthogonality estimate. The omission in (i) from the model is still bounded on the original contours. The length $O(L^2)$ turns $L^{-3+o(1)}$ into $L^{-1+o(1)}$. Beyond $L^2$ moving both original lines to $1/2+2/L$ costs $L^{O(1)}e^{\pi B-2\tau/L}$, integrable there with integral $\ll N^{-1}$. The arithmetic tails are exponentially small. This proves the last row of the table.

On $[-c,\infty)$ the arithmetic miss argument in [the band test §3](c3-bands.md) applies to both windows. For every dilated or higher multiple the larger argument is at least $3/4$, while the other integrates in log scale to at most $W^*(0)=2$. Their integrated cost is $O(B^{-1})$. On the undilated target a full miss leaves proper powers of total cost $O(B^2L^3/\sqrt N)$ through $\log2$, with the same large-argument bound later. The rescaled convolution error is $O(B^{-1/4})$ in $L^1$, uniform in growing $B$, by the change $s=B(e^\tau-1)$ and $(1+s/B)^{\alpha-1}\le4/3$. Fourier inversion with the first and last rows gives (5) in either case. The unknown negative-time tail defines an $H^2$ boundary function by Plancherel. Subtracting the known bounded terms gives the required essential supremum.

## 2. Uniformity of the direct upper bound over all multiples

Let $X=kN$, $a_k=\varphi(N)\mathfrak S(X)/N$ and $\mu_k,\nu_k,\lambda_k$ be the measures in [direct §2](c3-direct.md). The normalization of $\mu_k$ is $\varphi(N)/(NX)$. For any interval $I\subset(0,1)$, including a moving or very short one, the two-root upper sieve on $m\in XI$ gives
\[
 \#\{m:m,X-m\ {\rm prime},\ m/X\in I\}
 \ll X|I|\frac{X}{\varphi(X)\log^2 X}+X^{1/2}.
\]
The square supported through $Z=X^{1/12}$ has remainder $O(Z^6)$ from the CRT root count and the bound $|\lambda_d^{\rm sv}|\le d$. The main denominator is $\gg(\varphi(X)/X)\log^2 X$ by the truncated Euler product argument. The $O(Z)$ small-coordinate exceptions are absorbed. The interval changes only the length of the main term and the bounded rounding errors per residue. Multiplying by $\log^2 X$, adding proper powers and normalizing gives
\[
 \lambda_k(I)\ll a_k |I|+X^{-1/2}\log^3 X\ll a_k(|I|+B^{-1}).
\]
Here $a_k\gg1$ and $a_k\ll k/\varphi(k)$ uniformly. For $X\ge N$ sufficiently large the error decreases in $X$ and is at most $N^{-1/2}L^3=o(1/L)$. This is simultaneous for **all** $k\ge1$ and both choices of $B$. No threshold depending on $k$ occurs.

Write $P_v(r)=W(vr)W(v(1-r))$. For $v\ge1/4$, splitting $B(vr-1/2)$ into unit intervals gives $\int W(vr)d\lambda_k\ll a_k$ because each interval in $r$ has length at most $4/B$. Use the same bound on the other coordinate. The farther coordinate has distance at least $|v-1|/2$ from the center. Thus the middle range costs $O(a_k B/(1+B^2(v-1)^2))$. For $v>2$ use the large coordinate to get $O(a_k B^{-1}v^{-2.04})$, and below $1/4$ both are small, giving $O(a_k B^{-2}v^{2.08})$. Consequently, for every compact $K\subset(1,1.04)$, uniformly in $\sigma\in K$,
\[
 \begin{aligned}
 \int v^\sigma\!\int P_v\,d\lambda_k\,dv&\ll_K a_k,\\
 \int v^\sigma |\log v|\!\int P_v\,d\lambda_k\,dv&\ll_K a_k\log B/B .
 \end{aligned}
\]
The first bound summed with $k^{-\sigma}$ proves $\int_{\mathbb R}e^{\sigma\tau}|\mathcal A(\tau)|d\tau\ll_K1$ by the physical change of variables $v=jk e^\tau$, $j=1,2$. The second will control freezing a complex exponent. The two endpoint restrictions on $\sigma$ are needed separately for summation over $k$ and integration at large $v$.

## 3. Fixed-depth suppression and the first strip

At $\beta=1.01$ use (6) on $[-\Delta,-c]$ with $e^{\alpha\tau}\le1$ and the absolute bound of §2. On $(-\infty,-\Delta)$ Cauchy costs $\|g\|_2 e^{-\beta\Delta}/\sqrt{2\beta}\ll L^D N^{-\beta/100}$. This proves (7), including the sign of the damping since $|e^{i(x-iy)\tau}|=e^{y\tau}$. For $y\ge\beta$ the extra factor is at most $e^{-c(y-\beta)}$ on the missing tail.

The negative support also makes $J(x-iy)$ the Poisson extension of its boundary, hence bounded for each $N$. For $u_0\in D_\delta$ one has $|P(u_0)|\ge a_1\delta^2/(8\pi)$ with $a_1\asymp1$. Choose $Y>\beta$ once using (7). Then $Q(z)=1+J(z)/P(u_0)$ has modulus at least $1/2$ at $u_0-iY$ and at most 2 on the lower boundary of the strip of height $2Y$. The exponential map in the note yields density $1/(4Y\cosh(\pi x/(2Y)))$ on **each** edge. Its mass is $1/2$. Jensen for the bounded analytic disk pullback gives the upper-edge integral with normalized density $K_Y$ at least $-3\log 2$. The nonzero center and boundedness justify passage to the boundary even in the presence of zeros, for example by Fatou on a constant minus the log modulus. The global Lipschitz constant of $P$ is at most $a_1/(2\pi B)$. Hence
\[
 |Q(u)|\ll_\delta (|f_N(u)|+B^{-1/4})(1+|u-u_0|).
\]
The logarithm of the last factor has bounded integral under $K_Y$, proving (1).

In (ii) the upper bound on $m=\log(|f_N|+B^{-1/4})$ is $D''\log B$. Off the displayed large-value event it is at most $-\rho\log B$, $\rho=\min(\epsilon,1/4)/2$. The kernel mass of the event is therefore at least $\rho/(2(D''+\rho))$ eventually. Choose a fixed radius so that the exterior kernel mass is below half this, then use $K_Y\le1/(2Y)$. This gives the stated fixed-length fraction in (ii).

For (2) in either case, $m\le D'\log L$. Choose $d=C_\delta\log\log L$ with $\pi C_\delta/(2Y)>1$. The upper contribution from the exterior of $I$ is at most 1 at centers at distance at least $d$ from its ends. The restricted mass $w$ lies between $1/2$ and 1 for large $N$. Jensen on the normalized restriction gives
\[
 \int_I K_Y(u-u_0)(|f_N(u)|+B^{-1/4})^pdu
 \ge w\exp(-p(C+1)/w)\ge \tfrac12 e^{-2p(C+1)} .
\]
Integrate over the interior centers, of length at least $|I|/2$ for $|I|\ge4d$. The unit mass of $K_Y$ bounds the result above by the ordinary integral over $I$. Using $(x+y)^p\le\max(1,2^{p-1})(x^p+y^p)$ and absorbing $O_p(|I|B^{-p/4})$ proves (2) for each fixed $p>0$, including $p<1$.

## 4. Continuation after replacing the known portion of time

The function $V$ retains the unknown $g$ below $-\Delta$ and replaces the rest by $e^{\alpha\tau}\mathcal A$. For $\Im w=-y<0$, the first part is absolutely convergent by Cauchy. Its boundary equals $G$ minus the inverse transform of $g1_{\tau\ge-\Delta}$. The latter time restriction is in $L^1$ for each $N$ by §1 and the spatial estimates. The boundary is bounded and continuous, and the negative support gives a bounded Poisson extension. The second part is over a finite negative interval and a positive tail $O_N(e^{-1.04\tau})$ before the multiplier. Thus $V$ is holomorphic on $0<y<1.04-\alpha$ and bounded for each $N$ on the closed strip through $1.02-\alpha$.

More precisely,
\[
 \|V(\cdot)-N^{\alpha+i\cdot}f_N\|_\infty
 \le (2\pi)^{-1}\int_{-\Delta}^\infty |g-e^{\alpha\tau}\mathcal A|\,d\tau
      +e^2\|f^\infty-f_N\|_\infty
 \ll\begin{cases} L^{-1+o(1)}&\text{(i)},\\N^{-1/8}&\text{(ii)}.\end{cases}
\]
This implies (8) with $B^{-3}$ in both windows. It does not require the boundary error to be relative to $f_N$ near its zeros.

Let $K=[\sigma_0,\sigma_1]\subset(1,1.04)$ and choose $1<\beta_0<\sigma_0$. At depth $\sigma-\alpha$, $\sigma\in K$, the retained unknown term has size $O(L^D e^{-(\sigma_0-\alpha)\Delta})$ by Plancherel and Cauchy. The omitted arithmetic tail costs $O_K(e^{-(\sigma_0-\beta_0)\Delta})$ by §2. These are power savings in $N$ uniformly in the real frequency. In the complete arithmetic integral $v=jk e^\tau$ gives exactly $(1-2^{-z})k^{-z}$ and the remaining integral in (9) with $v^z$. This proves (9) and a uniform bottom bound at $\sigma=1.02$. The operation compares two integrals in their absolute convergence range. It never shifts the original arithmetic series through its pole at 1.

## 5. Unit segments of the interior line

For a hypothetical failing sequence with centers $u_N$, set $V_N^*(z)=V(u_N-i(z-\alpha))$. Then (9) compares this to $D_N(z+iu_N)$, since the real boundary argument is $u_N+\Im z$ and the depth is $\Re z-\alpha$. The logarithmic moment in §2 bounds the cost of replacing $v^{z+iu_N}$ by $v^{1.01+iu_N}$ by $O_K(a_k\log B/B)$ on each compact subset of the complex strip, by integration along the segment between exponents. Absolute summability of $k^{-\Re z}a_k$ permits passing to the diagonal subsequence.

For clarity, nonvanishing of the first coefficient only requires convergence. At a miss $\mu_1$ has mass $O(N^{-1/2}L^3)$. Uniformly in $r$, the integral of $v^{1.01}P_v(r)$ is $O(B)$ by bounding one window by $O(B)$ and integrating the larger-coordinate window with $W^*(2.01)\ll1$. This last bound also follows directly from the $v^{-2.04}$ tail and $\int W=1$. The model integral after $s=B(v-1)$ has amplitude $(1+s/B)^{.01}(w_B*w_B)(s)$ and phase $e^{iu_N\log(1+s/B)}$. If $u_N/B\to t_0$, the common majorant $C(1+|s|)^{.01}/(1+s^2)$ permits dominated convergence to $(1-|t_0|/2)^2$. This is at least $\delta^2/4$. Hence along $a_1\to a_*>0$ the limit $b_1=-a_*(1-|t_0|/2)^2$ is nonzero.

The limiting Dirichlet series with factor $(1-\xi2^{-z})/(2\pi)$ extends to $\Re z>1$ and tends to $b_1/(2\pi)$ on the positive real axis. Thus its restriction to the smaller strip is not identically zero. This reasoning continues the **limit**, with frozen coefficients. On the segment of (10) local uniform convergence away from finitely many limiting zeros gives a lower modulus bound. Around each such zero choose a disk with nonvanishing boundary. Rouché fixes the number of zeros inside. Dividing by their linear factors leaves a function bounded below on the boundary and hence inside by the minimum modulus principle. Each linear factor has uniformly bounded integrated $\log^-$ on the segment by projection onto the line and $\int_0^1-\log t\,dt=1$. This also handles zeros at the endpoints. It proves (10) uniformly by contradiction.

## 6. Second strip, the leading constant and the measure monotonicity

For $b=1.02-\alpha$ and $r=(1.01-\alpha)/b$, the upper density in §6 of the source has mass $1-r=.01/(1.02-\alpha)$ bounded away from zero. Its normalized kernel $K$ has uniform exponential tails, unit mass and bounded first absolute moment. The bottom log is bounded above by a constant by (9). Applying the strip Jensen inequality and integrating centers through (10) gives
\[
 \int_{J_0}\int_{\mathbb R}K(u-u_0)\log|V(u)|\,du\,du_0\ge-C_\delta .
\]
The upper bound on $\log^+|V|$ is finite for each $N$. The nonzero interior values almost everywhere on $J_0$, with integrable negative logs from (10), justify the integrated inequality by applying Tonelli to the negative parts after bounding the positive parts.

For $|u|\le3B$, the absolute error $B^{-3}$ times $(1+u^2)/B^\theta$ is bounded, since $\theta\ge0$. It follows that
\[
 \log|V(u)|\le h_\theta(u)-\log(1+u^2)+\theta\log B+O(1)
\]
also at zeros of $f_N$. For $|u|>3B$, the centers are at distance at least $B$ and $\log^+|V|\ll\log L=O(B)$ in both cases. The extension error against $K$ is $o(1)$ uniformly. The derivative of $\log(1+u^2)$ has modulus at most 1. Replacing its convolution by its center value thus costs $O(1)$. Tile $D_\delta$ by disjoint unit intervals and a final remainder of length below one. Since $h_\theta\ge0$ and $\int K=1$, the integrated convolution is at most $\int h_\theta$. Direct integration of $\log(1+u_0^2)$ over the band gives
\[
 \int h_\theta\ge(4-2\delta)(2-\theta)B\log B-O_\delta(B).
\]
Take the liminf at every fixed $\delta$ first, then let $\delta\downarrow0$. This is (3).

For case (i), [C3 (1)](c3.md) uses exactly the original height and includes $N^\alpha=e^2$, so $\int (1+u^2)|f_N|\le L^{2+o(1)}$. Put $A=L^{2+o(1)}/B^\theta$ and $m=|E|$. The case $m=0$ contradicts (3) for large misses. Jensen on $E$ bounds the log integral by $m\log(1+A/m)$. Its derivative in $m$ is $\log(1+x)-x/(1+x)>0$ for $x=A/m>0$, since the derivative of this expression in $x$ is $x/(1+x)^2$. At $m=t\log B$ for fixed $t>0$ the upper bound is $(2t+o(1))B\log B$ because $B=\log L$. Any $t<4-2\theta$ therefore contradicts (3) on a subsequence with $m\le t\log B$. This proves (4) without assuming bounded measure a priori.

## 7. Additional consequences at lower thresholds

These follow from the actual errors before relaxing (8) to $B^{-3}$. For any center $u_0\in D_\delta$, integrate the second strip estimate over the unit interval about $u_0$, using $D_{\delta/2}$ to accommodate endpoints for large $N$. The resulting convolution kernel is $\overline K_N=K*1_{[-1/2,1/2]}$. It has unit mass, uniformly exponential tails, a uniform upper bound and a positive uniform lower bound on $[-1/2,1/2]$. Thus
\[
 \int \overline K_N(u-u_0)\log|V(u)|\,du\ge-C_\delta .
\]

* In (i), off the event $|f_N|>L^{-\epsilon}$, the boundary error gives $\log|V|\le-\rho\log L$ for some fixed $\rho>0$ depending on $\epsilon$, since $L^{-1+o(1)}\le L^{-1/2}$ eventually. Everywhere $\log^+|V|\ll\log L$. Hence a fixed positive kernel mass belongs to the event. Cutting at a sufficiently large fixed radius gives a positive proportion in every interior interval of a suitable fixed length. This threshold is lower than $B^{-\epsilon}$ in the short window.
* In (ii), where $|f_N|\le N^{-\epsilon}$ the boundary error gives $\log|V|\le-\rho\log N$ for some fixed $\rho>0$, since the error is $O(N^{-1/8})$. Everywhere $\log^+|V|\ll\log B$. Thus the kernel mass of this small-value set is $O_{\delta,\epsilon}(\log B/B)$. The lower bound on the kernel in the central unit interval gives the same upper bound for the proportion of that interval occupied by the set. This applies to every unit interval in the prescribed interior band.

All conclusions concern the original sections with their two specified conductor cutoffs. No estimate here produces an upper bound on the large-value event for actual candidate misses.

Signed by Astra, independent reviewer. No Lean execution or external submission.
