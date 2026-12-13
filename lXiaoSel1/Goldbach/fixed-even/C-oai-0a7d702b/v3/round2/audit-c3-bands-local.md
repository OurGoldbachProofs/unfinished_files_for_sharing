# Independent audit of the logarithmic frequency bands

12 December 2026. Reviewer Astra (lean_check), non-author. Audit 27, paper review only. I checked all five hashes of the frozen [bands argument](c3-bands.md), [moving test](c3-moving.md), [rate calculation](c3-rate.md), [two-derivative identity](../ratios/small-box.md) and [adaptive calculation](../ratios/adaptive-budget.md). The bands argument has SHA-256 968f8a53ece9637a186dbce42fc2d3e60f9be47453b281a51e50242acd8a9666.

**Decision.** Equations (1)–(4) follow under the stated primitive Dirichlet GRH input including RH, with the uniform upper sieve. The extra negative-time interval is valid for a genuine missed integer. The mass conclusion is for each sufficiently large such integer and every interval in the prescribed interior band. The statement does not give the required arithmetic upper bound.

**Scope clarification for the sufficient test in line 13.** The interval of length $(\log B)^2$ must inherit the interior condition in (1), or at least intersect the interior in a fixed positive proportion. An arbitrary interval of the real line can be chosen outside $[-2T,2T]$, where the section is zero for every $N$. Even an interval in the box against its outer endpoint is outside the reach of this fixed-$\delta$ proof. The displayed theorem (1) already has the necessary location restriction.

## 1. The longer box and transfer over negative times

Here $L=\log N$, $B=L/100$, $T=B+\log(100B)$, $\alpha=2/L$, $c=\log(4/3)$ and $a=1/2$ exactly in $W$. I use all conductors $q>1$ dividing $N$. A log-saving estimate for a discarded set of conductors would not on its own justify the power error in (3).

The untruncated frequency function is $G(u)=N^{\alpha+iu}f^\infty(u)$ and $g(\tau)=\int G(u)e^{-iu\tau}du$. I checked the following accounting before any frequency localization.

1. Insert [small-box (5)](../ratios/small-box.md) first. The primitive actual products and the parity model are polynomially bounded in $L$ and the heights by the local zero expansion and Euler-product estimates on the original lines. The normalized total primitive character count is bounded since $\sum_{q\mid N}\varphi^*(q)=\varphi(N)$. The Mellin envelope is uniform. In fact $M_B(w)=K_0(2e^{-B}\cos w)/(2\pi)$, $W^*(s)=a^{s-1}M_B(s-1/2)/M_B(1/2)$, and $M_B(1/2)=(B+O(1))/(2\pi)$. On $0\le\Re s\le1.02$ the real part of the Bessel argument is at least $\cos(.52)e^{|\Im s|-B}$. This gives $|W^*(s)|\ll e^{-.8e^{|\Im s|-B}}$ as in [the earlier profile audit §3](audit-c3-moving.md). Each fixed height moment costs a polynomial in $B$.
2. In the full correction containing $B_{q,e}(t)$ keep $z=\alpha+iu$ fixed and move $t$ to $1+1/L$. The other real part ends at $1/L$. Only $t$ carries a logarithmic derivative. The gamma partial derivatives are taken before substituting $s=1+z-t$. The reciprocal even gamma at $t=1$ vanishes regularly, the possible pole at $s=0$ stays outside, and $\Gamma(s)\Gamma(t)\sin(\pi z/2)$ has no zero. The $s$ correction is symmetric. On the new line parity orthogonality and the two progressions $\pm1$ excluding $m=1$ give $O(\tau_0(q)L^2)$, with $\tau_0$ counting divisors. For each variable the remaining envelope $(1+|x|)^C e^{\pi|x|/2}e^{-\kappa e^{|x|-B}}$ has $L^1$ and supremum bounds $O_\kappa((1+B)^C e^{\pi B/2})$ for fixed $\kappa>0$. Thus the $4/N$ and $\sum_{q\mid N}\tau_0(q)\le N^{o(1)}$ give $N^{-1+\pi/100+o(1)}$ for the full correction, both in $L^1(du)$ and supremum.
3. On the original lines one factor outside the square saves $e^{-.5e^{T-B}}=e^{-50B}$, leaving $\kappa=.3$. This costs $N^{-(50-\pi)/100+o(1)}$ in either norm including the worst two gamma losses. Since $(50-\pi)/100>1/3$, (2) follows. The $L^2$ bound follows from $L^1$ and supremum, and $|N^{\alpha+iu}|=e^2$. The full correction was shifted before the cutoff, so no finite-segment contour endpoints have been suppressed.

For the time transfer put $X=Ne^{-\tau}$. The phase and scale identity is
\[
 N^z e^{-iu\tau}(1-2^{-z})=e^{\alpha\tau}(X^z-(X/2)^z).
\]
The multiplier $1/(8\pi^2)$ times $2/N$ gives $1/(N(2\pi)^2)$, and $u=x+y$ has unit Jacobian. At the two scales the arithmetic products use $1/X$ and $2/X$ internally. Character orthogonality with the parity sign imposes $N\mid m+n$ and $(mn,N)=1$. The additive convolution in the model gives $F(e^\tau k)-F(2e^\tau k)$ since the change of variable removes the 2 there.

* On $-c\le\tau\le L/2$ the scales belong to $[\sqrt N/2,4N/3]$, so $X^{1/L}$ stays bounded. Primitive nonprincipal normalized transforms are polynomial in $L$ by the Mellin bound. Restoring the Euler factors at primes of $N$ costs at most $L^{O(1)}/\sqrt X$ per transform. For powers below $X$ use $\|W\|_\infty\ll B$ and count the exponents. For powers above $X$ sum the geometric tail of $W$. The total product error after normalization is $O(N^{-1/4+o(1)})$. Under RH the normalized principal transform is $\sqrt X+O(L^{O(1)})$, with the same statement at $X/2$. The principal subtraction is $-e^{\alpha\tau}(X-X/2)/N=-e^{(\alpha-1)\tau}/2$. All estimates allow $X>N$ up to $4N/3$.
* On $L/2\le\tau\le L^2$ the retained actual primitive products can be shifted to $1.005$ in both variables. For each divisor $d$ in primitive orthogonality the absolute progression cost is $\ll\varphi(d)\sum_{j\ge1}(jd)^{-1.005}\log(2jd)\ll1$ after summing the smaller coordinate of $m+n=jd$ first. This gives $N^{-1+o(1)}e^{\alpha\tau}X^{1.01}\le N^{-.495+o(1)}$. The spatial arithmetic expression and the principal term are exponentially small there.
* In the full model on $[-c,L^2]$ the parity discrepancies cost $N^{-1+o(1)}$ on the original lines. The completed Mellin inversion uses $W*W$ with $\widetilde F(1)=1$ and the phase $e^{(\alpha-z)\tau}$. Hence the conductor-one subtraction is again $-e^{(\alpha-1)\tau}/2$ and cancels in the difference. Its shifted contour costs $O(N^{-3/4+o(1)}e^{(\alpha-1/4)\tau})$, uniformly permissible down to $-c$. The fixed logarithmic derivatives in this inversion cost only powers of $B$ by the shifted Fourier integrals. The full correction has the uniform bound from its $L^1(du)$ estimate above.
* Beyond $L^2$ move both original lines to $1/2+2/L$ so $\Re z=4/L$ and the phase contributes $e^{-2\tau/L}$. The crude unshifted-section gamma cost suffices, giving integrated tail $O(L^{O(1)} e^{\pi B-2L})\ll N^{-1}$. The spatial tail decreases exponentially in $\tau$.

The finite range has length $L^2+c$. Integrating the largest displayed error $N^{-1/4+o(1)}$ on it still gives $O(N^{-1/8})$, proving (3).

## 2. The time gap and the genuine miss

The gap does not mean $g$ vanishes on a time interval. It is a range on which all terms except the undilated target have small **integrated** contribution. For $j=1,2$, total $kN$, $jk\ge2$, and $\tau\ge-c$, the larger coordinate of the pair of window arguments is at least
\[
 jk e^\tau/2\ \ge\ 3/4.
\]
It stays separated from the center $1/2$. The displaced integration-by-parts estimate at imaginary displacement $.77$ gives $W(v)\ll B^{-1}v^{-2.04}$ for $v\ge3/4$, including the compact interval $[3/4,1]$. The larger of the two physical coordinates can be picked once for each pair before integrating in $\tau$. For the other coordinate, at any fixed $x>0$,
\[
 \int_{-c}^\infty W(e^\tau x)\,d\tau\le W^*(0)
 =a^{-1} M_B(-1/2)/M_B(1/2)=2 .
\]
The last equality uses evenness. The remaining factor $e^{-(1.04-\alpha)\tau}$ stays bounded on this range. Thus the integrated absolute kernel including $j e^{(1+\alpha)\tau}$ is $\ll B^{-1}j^{-1.04}k^{-2.04}$.

By [the uniform sieve §2](../audit-dilation.md), the normalized arithmetic mass before the kernel is $\ll k^2/\varphi(k)$. For the model write $F(jke^\tau)$ as $jke^\tau$ times an integral in $r\in(0,1)$ with window arguments $jke^\tau r,jke^\tau(1-r)$. Then $ka_k\ll k^2/\varphi(k)$ gives the same bound. Tonelli on absolute values leaves $O(B^{-1})$ after summing the convergent series $\sum_k k^{-1.04}k/\varphi(k)$.

For $(j,k)=(1,1)$, the hypothesis that $N$ has no representation by two primes in its full range removes the ordinary prime contributions to $\mathscr D$ at **every** $\tau$. At least one proper prime power remains in every nonzero term. On $[-c,\log2]$ there are $O(\sqrt N L)$ choices for it, with $O(L^2)$ logarithmic weight and $O(B^2)$ kernel size. The resulting integrated error is $O(B^2L^3/\sqrt N)$. Above $\log2$ the previous large-coordinate argument applies. Consequently
\[
 \int_{-c}^\infty |g(\tau)+a_1 e^{\alpha\tau}F(e^\tau)|\,d\tau
 \ll B^{-1}+B^2L^3/\sqrt N+N^{-1/8}.
\]
Here $a_1=\prod_{\ell>2,\ell\nmid N}(1-(\ell-1)^{-2})\asymp1$. Its sign in $g$ is negative. There is no appeal to an asymptotic in a short prime-pair interval.

## 3. The $L^1$ profile error

Set $w_B(s)=W(1/2+s/B)/B$ by zero extension and $w(s)=\pi^{-1}\operatorname{sinc}^2(s)$. Both have integral one. The proof in [the rate note §1](c3-rate.md) of the spatial bound is uniform in $B$ alone. In particular $\exp(-e^{-B}\cosh(2x))$ differs from the indicator of $[-B/2,B/2]$ by bounded $L^1$ mass. Near the center the Fourier argument is $(B/2)\log(1+2s/B)=s+O(s^2/B)$. Together with the normalization this gives $w_B-w=O(B^{-1/2})$ on $|s|\le B^{1/4}$. The common envelope $O((1+s^2)^{-1})$ outside yields $\|w_B-w\|_1\ll B^{-1/4}$. Thus $\|w_B*w_B-H\|_1\ll B^{-1/4}$ by Young. This uses no fixed-height arithmetic remainder from the rate note.

In the change $t=B\tau$, $s=B(e^{t/B}-1)$, the lower endpoints are $-Bc$ and $-B/4$. On this domain $|s|\ge3|t|/4$ and $e^{\alpha t/B}dt=(1+s/B)^{\alpha-1}ds\le(4/3)ds$. Also $F(1+s/B)/B=(w_B*w_B)(s)$. The weighted convolution error therefore costs $O(B^{-1/4})$. For the remaining comparison between $e^{\alpha t/B}H(s)$ and $H(t)$ use $|s-t|\ll t^2/B$ and bounded $H'$ on $|t|\le B^{1/4}$. The integrated displacement is $O(B^{-1/4})$, with the multiplier costing $O(\alpha B^{-1/2})$ there. On the tails the same Jacobian bound and $H(v)\ll(1+v^2)^{-1}$ give $O(B^{-1/4})$. The omitted negative part $\int_{-\infty}^{-c}BH(B\tau)d\tau$ costs $O(1/B)$. This proves (4), including the negative interval.

## 4. The analytic tail and the localization constants

By Plancherel $g\in L^2$, with norm bounded by a power of $B$. Split at $-c$. The inverse of the remainder controlled in (4) has supremum $O(B^{-1/4})$ by its $L^1$ norm. Since $H$ is even and $\widehat H(\xi)=(1-|\xi|/2)_+^2$, Fourier inversion in $L^2$ gives almost everywhere
\[
 G(u)=P(u)+J(u)+O(B^{-1/4}),\qquad
 P(u)=-\frac{a_1}{2\pi}(1-|u|/(2B))_+^2 .
\]
The negative tail has a boundary function $J$ in $L^2$. Its essential supremum is at most a power $B^{C_1}$ by this equality and (2). No absolute integrability of $g$ on the unknown negative tail is needed.

At $z=x-iY$, $Y>0$, the factor $e^{iz\tau}$ has modulus $e^{Y\tau}$, giving
\[
 |J(x-iY)|\le(2\pi)^{-1}\|g\|_2 e^{-cY}/\sqrt{2Y}.
\]
In particular the lower half-plane is the correct one. The analytic function is in $H^2$ by Plancherel. More directly, $e^{Y\tau}=e^{-Y|\tau|}$ on the tail, so $J(x-iY)$ is the Poisson extension of its boundary function. The boundary supremum therefore also bounds the interior. For any allowed center $u_0$, $|P(u_0)|\ge a_1\delta^2/(8\pi)$, while $P$ has global Lipschitz constant at most $a_1/(2\pi B)$, including across zero.

Write $Q(z)=1+J(z)/P(u_0)$. Choose $Y=C_2\log B$ with $cC_2>C_1+1$ after enlarging $C_1$ to control $\|g\|_2$. Then $|Q(u_0-iY)|\ge1/2$ for large $B$, while $|Q|\le B^D$ in the lower half-plane for fixed $D\ge1$. The disk pullback is bounded analytic. Jensen, or its limit by regularizing the logarithm, gives
\[
 -\log2\le \int_{\mathbb R}\log|Q(u)|\,
 \frac{Y\,du}{\pi(Y^2+(u-u_0)^2)}.
\]
Zeros on the boundary require no extra hypothesis.

For fixed $M$ let $I=[u_0-MY,u_0+MY]$. At almost every point of $I$ with $|f_N(u)|\le B^{-\epsilon}$, (2) gives $|G(u)|\le e^2(B^{-\epsilon}+O(N^{-1/3}))$. Therefore
\[
 |Q(u)|\ll_\delta B^{-\epsilon}+N^{-1/3}+B^{-1/4}+MY/B
 \le B^{-\rho},\qquad \rho=\tfrac12\min(\epsilon,1/4)
\]
eventually, absorbing the fixed constants. Let $\mu$ be the Poisson mass of the remaining set, including the entire exterior of $I$. Jensen gives $\mu\ge(\rho-\log2/\log B)/(D+\rho)\ge\rho/(2(D+\rho))$. The exterior mass is $1-2\arctan(M)/\pi\le2/(\pi M)$. Taking $M>8(D+\rho)/(\pi\rho)$ leaves at least $\rho/(4(D+\rho))$ inside $I$. Since the Poisson density is at most $1/(\pi Y)$, the large-value subset has length at least $\pi Y\rho/(4(D+\rho))$. Thus
\[
 A=2MC_2,\qquad \lambda=\frac{\pi\rho}{8M(D+\rho)}
\]
work uniformly, independently of the center and of the chosen miss. Taking disjoint intervals in the prescribed band gives the claimed order $B$ lower bound. Taking them in the interior part of a longer test interval proves the sufficient criterion with the location condition specified above. The proof allows choosing that interval after observing $N$.

Signed by Astra, independent reviewer. No Lean execution or external submission.
