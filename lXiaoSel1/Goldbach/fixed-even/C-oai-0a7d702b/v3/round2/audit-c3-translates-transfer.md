# Independent review of the translated moving window and its arithmetic transfer

12 December 2026. Reviewer Astra (lean_check), non-author of the [translated-window note](c3-translates.md). I previously reviewed the earlier moving-window calculation. This review checks the passage to the translated estimates independently, including the arithmetic and the functional argument. Paper review only. No exchange of views with the other reviewer.

I verified the four frozen inputs in audit 23.

| Input | SHA-256 |
| --- | --- |
| [Translated note](c3-translates.md) | 5677c0b2b205471ced808dc9f2b58acadcee136d4c8fc7ff042b62dcec89f7f5 |
| [Moving test](c3-moving.md) | 9a26eb3e26542674c5f9a767b72c4bd4375cabe5aaadf52dcfaca4dd5e668f2c |
| [Earlier review](audit-c3-moving.md) | dbfe4bf3aede535dbaf3d792a87faa857e7d45721e3d5b457b3b1995ccdda08d |
| [One-sided inequality](../tasks/01-单边频率估计.zh.md) | 7a24877b8d0de78286db68156678fb6e6bbdcab713eba8d16e584ba6143fff41 |

**Verdict.** The two divergences in (1) hold under the stated primitive Dirichlet GRH input including RH, with the previous elementary upper sieve and the exact projection identity. The same conclusion holds with any $1\le\epsilon_N=o(B)$ on the given sequence, using the corresponding $E_N=\{h_N>0\}$. The argument uses one and the same observed $h_N$ for all finite combinations. The proof supplies no effective growth rate, no lower bound for the fraction of the box covered by $E_N$, and no upper bound for the arithmetic discrepancies.

Throughout let $L=\log N$, $B=\log L$, $\alpha=2/L$, $T=B+\log(100B)$, $R=\exp(10B^2/\log B)$, and $z=\alpha+iu$. In particular $a=1/2$ exactly in the window, and $a_1=(\varphi(N)/N)\mathfrak S(N)$ is a separate arithmetic factor. For even $N$,
\[
 a_1=\prod_{\ell>2,\ \ell\nmid N}\big(1-(\ell-1)^{-2}\big)\asymp1.
\]
It can vary with $N$ and is divided out before any limit.

## 1. Rechecking the analytic input at the moving parameters

Let $g_N(\tau)=\int N^{\alpha+iu}f_N^\infty(u)e^{-iu\tau}\,du$, with the conductor cut unchanged in the full section. The full section is used before introducing translations. The needed conclusions are
\[
 \begin{aligned}
 \|f_N^\infty-f_N\|_1&=o(1),\qquad
 \sup_u(1+u^2)|f_N(u)|\le L^{3+o(1)},\\
 g_N(\tau)&=e^{\alpha\tau}(\mathscr D(\tau)-\mathscr P(\tau))
     +O(L^{-3+o(1)}) &&(0\le\tau\le L^2),\\
 |g_N(\tau)|&\ll L^C e^{-2\tau/L} &&(\tau>L^2).
 \end{aligned}                                                     \tag{A}
\]
I checked the following points against [the exact two-derivative identity (5)](../ratios/small-box.md), [the arithmetic expressions in §2](../ratios/adaptive-budget.md) and [the moving bounds §§3–5](audit-c3-moving.md).

* The window has Mellin transform $W^*(s)=a^{s-1}M_B(s-1/2)/M_B(1/2)$, so $W^*(1)=1$. The Bessel integral gives $M_B(c)=K_0(2e^{-B}\cos c)/(2\pi)$ and $M_B(1/2)=(B+O(1))/(2\pi)$. On $0\le\Re s\le1.02$, the real part of the Bessel argument is at least $\cos(.52)e^{|\Im s|-B}$. The integral bound for small argument is logarithmic and is absorbed by the denominator. Thus $|W^*(s)|\ll\exp(-.8e^{|\Im s|-B})$ uniformly. Fixed logarithmic derivatives in the spatial bounds cost powers of $1+B$ by inserting fixed powers of the Fourier variable on the shifted lines. The convolution $F=W*W$ retains rapid vertical Mellin decay in the required strip with these polynomial losses.
* In the full one-derivative correction containing $B_{q,e}(t)$, keep $u$ fixed and move $t$ to $1+1/L$, so $s=1+z-t$ ends at real part $1/L$. Differentiation of $H_e$ occurs before this substitution. The logarithmic derivative is in $t$ alone and all characters here have conductor $q>1$. The reciprocal gamma at $t=1$ gives a zero for even parity. The determinant $-4(2\pi)^{-1-z}\Gamma(s)\Gamma(t)\sin(\pi z/2)$ has no zero. With parity orthogonality on the absolutely convergent new line the progression sums at $\pm1$ excluding 1 give $|B_{q,e}(t)|\ll L^2\tau_0(q)$, where $\tau_0$ counts divisors. The reflected correction uses the opposite move. The normalization $4/N$ and $\sum_{q\mid N}\tau_0(q)=N^{o(1)}$ absorb fixed powers of $L$. This gives $N^{-1+o(1)}$ in both full-section norms.
* Outside the square in $x,y=u-x$, one can extract $\exp(-.5e^{T-B})=L^{-50}$. For each variable, integrating or taking the supremum of $(1+|x|)^C e^{\pi|x|/2}\exp(-.3e^{|x|-B})$ costs $L^{\pi/2+o(1)}$ by translating $|x|$ by $B$. Thus the original-line bound $L^4$ times the two envelopes leaves $O(L^{-50+4+\pi+o(1)})$ in $L^1$ and supremum for the omitted sections. In particular the correction is shifted on the full line before subtracting tails. A contour shift on the hard-cut segment would have endpoint terms. For the actual logarithmic-derivative pair inside the box use one supremum $O(L^2)$ and one integral $O((1+T)LB)$ by the local zero expansion under GRH. The model and the normalized character count stay within the stated bound. Multiplication by $1+4T^2=L^{o(1)}$ is harmless. This proves the first line of (A) and also $f_N^\infty\in L^1$.
* The coordinate change $(x,u)\mapsto(x,y)$ has absolute Jacobian one. The prefactor $1/(8\pi^2)$ times $2/N$ is $1/(N(2\pi)^2)$. Writing $X=Ne^{-\tau}$ gives
\[
 N^z e^{-iu\tau}(1-2^{-z})=e^{\alpha\tau}\big(X^z-(X/2)^z\big).
\]
The two physical products are normalized at $X$ and $X/2$. They give $e^\tau[W(v)W(w)-2W(2v)W(2w)]$ in $\mathscr D$ with $v=e^\tau m/N$, $w=e^\tau n/N$. The convolution change of variable cancels the 2 in the model, giving $F(e^\tau k)-F(2e^\tau k)$. There is no first moment of $W$ in this computation.
* For $0\le\tau\le L/2$, each scale is at least $\sqrt N/2$. Primitive nonprincipal transforms cost $L^{1+o(1)}$ by unit-interval bounds. The divisor tail with exponent $\log B/(2B)$ costs $L^{-5+o(1)}$, since its Rankin factor is $L^{-5}$ and the log of the remaining product is $O(\sqrt B\log B)=o(B)$. Thus the two-transform error is $O(L^{-3+o(1)})$. Restoring imprimitive factors costs $O((1+B)^C L/\sqrt X)$ per normalized transform. Adding and then removing the principal gives $-e^{(\alpha-1)\tau}/2$ in the actual term from $(X-X/2)/N$. The completed model's conductor-one subtraction gives the identical term by $\widetilde F(1)=1$, with shifted-line cost $O((1+B)^C N^{-3/4}e^{-(1/4-\alpha)\tau})$. The residues cancel in the difference.
* For the model up to $L^2$ the omitted conductors and parity errors are bounded on the original lines where $e^{-iu\tau}$ is unimodular. For the retained actual terms on $[L/2,L^2]$, shifting both lines to $1.005$ and using primitive orthogonality gives $N^{-1+o(1)}e^{\alpha\tau}X^{1.01}\le N^{-.495+o(1)}$. In fact the resulting sum for each divisor $d$ is bounded by $\varphi(d)\sum_{j\ge1}\sum_{m+n=jd}(\log m)(\log n)/(mn)^{1.005}\ll1$ by splitting at $m=n$. The spatial actual and principal contributions are exponentially small here. For $\tau>L^2$ move both original lines to $1/2+2/L$, keeping $0<\Re z<1$ along the move. The factor $e^{-2\tau/L}$ comes from the change in real part of $z$. The remaining factor is polynomial in $L$. This gives the last two lines of (A).

All these estimates are for the original transform. No contour moved here carries an $N$-dependent linear combination of translated test functions.

## 2. Miss, arithmetic remainder and scaling

The uniform upper sieve of [the dilation audit §2](../audit-dilation.md) gives
\[
 \frac{\varphi(N)}{N^2}\sum_{m+n=kN}\Lambda(m)\Lambda(n)
 \ll k\,k/\varphi(k).
\]
For $k\ge2$, or for the dilation by 2 at any $k$, one argument of the product is at least one and at least $e^\tau k/2$. The estimates $W(v)\ll B$ and $W(v)\ll B^{-1}v^{-2.04}$ for $v\ge1$ cancel the growing factor. Both the actual and model errors are bounded by a constant times $e^{-1.04\tau}\sum_{k\ge1}k^{-1.04}k/\varphi(k)$. For the undilated target in $\mathscr D$ on a miss, at least one coordinate is a proper prime power. For $0\le\tau\le\log2$ the $O(\sqrt N L)$ possible values and two logarithmic weights give $O(B^2N^{-1/2}L^3)$ including normalization. Above $\log2$ the large-coordinate argument applies. The sole surviving unbounded term is the **negative** model contribution $-a_1e^{\alpha\tau}F(e^\tau)$.

Write $\Phi_N(t)=e^{\alpha t/B}F(e^{t/B})/B$ and $v_N(t)=-g_N(t/B)/(a_1B)$. On $0\le t\le BL^2$ this gives
\[
 |v_N(t)-\Phi_N(t)|\ll
 \frac{e^{-.9t/B}}{B}
 + BN^{-1/2}L^3 1_{t\le B\log 2}
 +\frac{L^{-3+o(1)}}B.
\]
The three $L^2(dt)$ costs are respectively
\[
 O(B^{-1/2}),\qquad O(B^{3/2}N^{-1/2}L^3),\qquad
 O(B^{-1/2}L^{-2+o(1)}).
\]
On $t>BL^2$, (A) gives $\|v_N\|_2\ll B^{-1/2}L^{C+1/2}e^{-2L}$ there. These estimates also give convergence of the difference at every fixed $t\ge0$, including zero. Extending the constant finite-time error to an infinite interval would be invalid.

## 3. Direct proof of strong half-line convergence

Extend $W$ by zero and let $w_B(s)=B^{-1}W(1/2+s/B)$. Comparing $\exp(-e^{-B}\cosh(2x))$ with the indicator of $[-B/2,B/2]$ in $L^1$ gives an $O(1)$ error independent of $B$. With the exact center this yields
\[
 w_B(s)\to w(s)=\pi^{-1}(\sin s/s)^2 .
\]
The shifted integration by parts at imaginary displacement $.77$ and the unshifted derivative integral at most 2 give $|w_B(s)|\ll(1+s^2)^{-1}$ globally, as in [the earlier review §1](audit-c3-moving.md). Thus $w_B\to w$ in $L^2(\mathbb R)$. Changing variables in the convolution gives $F(1+s/B)/B=(w_B*w_B)(s)$. Its difference from $H_0=w*w$ is uniformly bounded by $\|w_B-w\|_2(\|w_B\|_2+\|w\|_2)$, which tends to zero. Splitting according to which convolution argument is larger also gives the uniform bound $O((1+s^2)^{-1})$.

For $t\ge0$ put $s=B(e^{t/B}-1)\ge t$. It tends to $t$ at each fixed $t$, and
\[
 |\Phi_N(t)|\ll\frac{(1+s/B)^\alpha}{1+s^2}
 \ll (1+t)^{-3/2}
\]
since $B\ge1$ and $\alpha\le1/2$ eventually. The last majorant is square integrable and also pays the missing main tail from §2. Dominated convergence now proves $\Phi_N\to H_0$ strongly on the positive half-line. Together with §2 it proves exactly (2). With transform $e^{-i\xi t}$ the profile has $\widehat H_0=(1-|\xi|/2)_+^2$, $H_0(0)=2/(3\pi)$ and $\|H_0\|_{L^2(0,\infty)}^2=1/(5\pi)$. This check rules out a rescaling by an extra 2 or $2\pi$.

## 4. The translate span

The evaluation functional at zero is well defined on the finite span because every such continuous representative which vanishes almost everywhere on the half-line vanishes at zero. If it were bounded there would be a representing $k\in L^2(0,\infty)$, extended by zero, by continuity on the closure and Hilbert space representation. For $s\ge0$ the transform of the full-line $H_0(\cdot+s)$ is $e^{i\xi s}\widehat H_0(\xi)$. Hence
\[
 0=\int_{-2}^2 e^{i\xi s}\widehat H_0(\xi)
           (1-\overline{\widehat k(\xi)})\,d\xi .
\]
The integrand without the exponential is compactly supported in $L^1$ by Cauchy. Entire continuation in $s$ and Fourier uniqueness imply $\widehat k=1$ almost everywhere on $(-2,2)$.

For an independent endpoint check, write $b=k*1_{[0,1]}-1_{[0,1]}$. This is a causal $L^2$ function by Young's inequality. Its transform vanishes on that interval. The integral of $\widehat b(\xi)/(\xi-z)$ is absolutely convergent off the real axis by Cauchy and extends across the interval by deleting the gap in the integral. With the stated Fourier sign it vanishes for $\Im z>0$ and equals $-2\pi i\int_0^\infty b(t)e^{-izt}dt$ for $\Im z<0$. One can first check this for smooth compactly supported $b$ in $(0,\infty)$ by closing the kernel below, then pass in $L^2$ since both functionals are continuous at each nonreal $z$. Analytic continuation through the gap forces this transform to vanish below. At $z=u-i$ this is the Fourier transform of $b(t)e^{-t}$, hence $b=0$. But on $0<t<1$ this would require $\int_0^t k(r)\,dr=1$ almost everywhere, impossible since its absolute value is at most $\sqrt t\|k\|_2$. This proves (3) without an assumption of uniform bounds on the number or sizes of the coefficients.

## 5. Damping, sign of the translation and order of limits

Choose a finite list $s_j\ge0,c_j\in\mathbb C$ once, put $C_*=\sum_j|c_j|$ and $P_N(u)=\sum_j c_j e^{-ius_j/B}$. The sign matters. The transform of $P_N(u)N^{\alpha+iu}f_N^\infty(u)$ is $\sum_jc_jg_N(\tau+s_j/B)$ on positive times. Thus for $V_N(t)=\sum_j c_jv_N(t+s_j)$ its value at zero is $-a_1 B V_N(0)$ and its positive-time norm is $a_1\sqrt B\|V_N\|_2$. Right shifts of the argument by $s_j\ge0$ are contractions on this half-line. Strong convergence and pointwise convergence at the finitely many offsets give $V_N\to V$ in norm and $V_N(0)\to V(0)$.

The [one-sided inequality](../tasks/01-单边频率估计.zh.md) permits a bounded nonnegative compactly supported measurable $h_N$ chosen from the short section alone. The input is in $L^1$ by (A). The causal inverse multiplier pairs with the **positive** times above because its Fourier phase is also $e^{-iut}$. Plancherel gives the cost $\sqrt{(\int h_N)/\pi}$ in this convention. With $h_N=\log^+((1+u^2)|f_N|/\epsilon_N)$ the damped integral is at most
\[
 e^2 C_*\left(\pi\epsilon_N+\|f_N^\infty-f_N\|_1\right).
\]
The factor $e^2$ is exactly $N^\alpha$. The fixed $C_*$ is outside this bound and does not enter the definition of $h_N$ or $E_N$. Dividing by $a_1B$ gives
\[
 |V_N(0)|\le o(1)+\|V_N\|_2\sqrt{\frac{\int h_N}{\pi B}},
\]
since $\epsilon_N=o(B)$. Accordingly every fixed combination with nonzero norm gives
\[
 \liminf_N \frac{\int h_N}{B}\ge \pi\frac{|V(0)|^2}{\|V\|_2^2}.
\]
A single translate at zero recovers $20/9$. By §4 the right side is unbounded over the finite combinations. For any prescribed bound choose one combination first and only then send $N$ to infinity along the given sequence of misses. There is no exchange between a growing coefficient budget and an arithmetic error estimate.

Finally $\epsilon_N\ge1$ and (A) imply $0\le h_N\le(3+o(1))B$ on $[-2T,2T]$, with zero elsewhere. Consequently $|E_N|\ge(\int h_N)/((3+o(1))B)\to\infty$. The fact that the available support length itself grows like $4B$ is consistent with this conclusion. A bound on the same set for every sufficiently large candidate miss would be an additional arithmetic input.

Signed by Astra, independent reviewer. No Lean execution, unconditional prime-pair assertion or external submission.
