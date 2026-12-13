# A local frequency obstruction on a logarithmic Mellin box

Batch 16, 12 December 2026. A paper argument using primitive Dirichlet GRH (including conductor one), the uniform upper-bound sieve and the [audited identities](../audit-ratios.md). This changes the height of the [moving test](c3-moving.md). It does not prove the missing arithmetic upper bound.

## 1. Statement

Take $N$ even, $L=\log N$, $\alpha=2/L$, $B=L/100$, $T=B+\log(100 B)$, and $c=\log(4/3)$. Use the exact center $1/2$, the normalized weight $W$, the dilation $1-2^{-z}$, and the projected two-derivative section $f_N$ of [the moving test, §1](c3-moving.md) with these new parameters. Include **every** primitive conductor $q>1$ dividing $N$ in both $U$ and $D$, i.e. set $R=N$. The original contours have real parts $1/2+1/L$.

Fix $0<\delta<2$ and $\epsilon>0$. There exist $A,\lambda>0$ depending at most on these parameters such that, on **every** sufficiently large miss and in **every** interval $I$ of length $A\log B$ in $[-(2-\delta)B,(2-\delta)B]$,
\[
 \left|\{u\in I: |f_N(u)|> B^{-\epsilon}\}\right|\ \ge\ \lambda |I|.       \tag{1}
\]
There is no frequency weight in the threshold. In particular the total length is $\gg_{\delta,\epsilon} B$. One interval of length $(\log B)^2$ with fraction $o(1)$ above this threshold, for each sufficiently large even $N$, would suffice to prove eventual Goldbach. The interval could be chosen after seeing $N$. No such upper estimate is claimed.

The key extra input in the proof is elementary. The first interfering multiple is two. Thus there is a **fixed gap on the negative side of time zero**. One can spend that gap to kill a polynomially bounded Hardy tail, even at a depth much smaller than $B$.

## 2. Transfer with the longer box

Write $f^\infty$ for the untruncated section and
\[
 G(u)=N^{\alpha+iu} f^\infty(u),\qquad
 g(\tau)=\int_{\mathbb R}G(u)e^{-iu\tau}\,du .
\]
In the notation of [the adaptive calculation, §2](../ratios/adaptive-budget.md), the estimates we use are
\[
 \|G\|_\infty+\|G\|_1+\|G\|_2\le B^{C},\qquad
 \|f^\infty-f_N\|_\infty+\|f^\infty-f_N\|_1\ll N^{-1/3},                   \tag{2}
\]
\[
 \int_{-c}^\infty |g(\tau)-e^{\alpha\tau}
                (\mathscr D(\tau)-\mathscr P(\tau))|\,d\tau\ll N^{-1/8}. \tag{3}
\]
Here and below $C$ denotes a fixed sufficiently large constant. We justify the growth and the two changes of range.

* In the exact [parity identity (5)](../ratios/small-box.md), keep the $A_q^- - M_q^-$ terms together as signed logarithmic derivatives minus the parity model. The local zero expansion gives $Y_\chi(s)\ll L(L+\log(3+|\Im s|))$. The model bounds in §2 there are polynomial in $L$ and the heights. The number of inducing characters after summation and division by $N$ is at most one. The [Mellin bound](audit-c3-moving.md) is $|W^*(s)|\ll\exp(-0.8 e^{|\Im s|-B})$ throughout $0\le\Re s\le1.02$. Thus the integrated and sectional bounds for these terms are polynomial in $B$.
* In each one-derivative correction to the full section, move the variable of $B_{q,e}$ to $1+1/L$ at fixed $z$. The other real part becomes $1/L$. There are no poles by [the fixed-sum argument](c3-moving.md#3-uniformity-of-the-analytic-transfer-and-a-bound-on-the-log-cost-per-unit-length), including at $t=1$ or $s=1$. Primitive orthogonality costs $O(\tau_0(q)L^2)$ there. Stirling with the endpoint losses bounded by powers of $L$ contributes at most a polynomial times $\exp(\pi(|x|+|u-x|)/2)$. Against the two Mellin factors this costs $B^{O(1)}e^{\pi B}$ both in sectional supremum and in total. Thus the full correction costs $N^{-1+\pi/100+o(1)}$ in each norm. On the original lines the unshifted character bound suffices outside the short box. Extracting $\exp(-0.5e^{T-B})=e^{-50B}$ from one factor leaves a bound $B^{O(1)}e^{-(50-\pi)B}$ after the two gamma losses. This also covers the first terms and proves (2). These bounds use the parity identity before taking absolute values.
* On $-c\le\tau\le L/2$ the two scales $X=Ne^{-\tau},Ne^{-\tau}/2$ range between $\sqrt N/2$ and $4N/3$. There is no discarded conductor tail. The normalized nonprincipal transforms have polynomial size in $L$ by the same Mellin estimates. Restoring the missing Euler factors costs $O(B L^{O(1)}/\sqrt X)$ per transform by summing the weighted prime powers at $p\mid N$, using $\sum_{p\mid N}\log p\le L$. The principal normalized transform is $\sqrt X+O(L^{O(1)})$ by moving the zeta contour under RH. Thus on adding and removing the principal, the actual contribution is
\[
 e^{\alpha\tau}\mathscr D(\tau)-e^{(\alpha-1)\tau}/2+O(N^{-1/4+o(1)}).
\]
Here the normalization of the principal product is $1/N$, and the dilation uses $X/2$ in the second term. This estimate is uniform including the negative subinterval.
* On $L/2\le\tau\le L^2$, shift both actual lines to $1.005$ as in [the adaptive calculation](../ratios/adaptive-budget.md). The signed primitive sum there is $O(\tau_0(q))$ by the two-variable orthogonality bound. Thus the normalized double integral costs at most $N^{-1+o(1)}e^{\alpha\tau}(N e^{-\tau})^{1.01}\le N^{-0.495+o(1)}$. The arithmetic sum and principal term are exponentially small there by the upper sieve and the spatial tails.
* On $[-c,L^2]$ the explicit terms equal $e^{\alpha\tau}\mathscr P(\tau)-e^{(\alpha-1)\tau}/2+O(N^{-3/4+o(1)})$. Indeed the parity discrepancies cost $N^{-1+o(1)}$. In the [model inversion](../ratios/small-box.md#2-reduction-to-the-signed-logarithmic-derivatives), use $F=W*W$ with multiplier $1-2^{-z}$ and phase $e^{(\alpha-z)\tau}$. The missing conductor-one term has residue $e^{(\alpha-1)\tau}/2$, since $\int F=1$. Its new contour has real part $1/4$ and gives a factor $e^{(\alpha-1/4)\tau}\ll1$. All fixed logarithmic derivatives of the weights cost at most powers of $B$ by [the profile audit](audit-c3-moving.md). The full first-derivative correction is exponentially small throughout this interval by its $L^1(du)$ bound.
* For $\tau>L^2$ shift both original variables to $1/2+2/L$. The determinant is regular in the strip. The same envelope before any fixed-sum shift gives $|g(\tau)|\ll B^{O(1)}e^{\pi B-2\tau/L}$, with integral $\ll N^{-1}$. The arithmetic and model tails here decay exponentially in $\tau$. This proves (3).

## 3. A sign-definite profile before the first alias

Put $a_k=(\varphi(N)/N)\mathfrak S(kN)$ and $H=(\pi^{-1}\operatorname{sinc}^2)*(\pi^{-1}\operatorname{sinc}^2)$, with $\operatorname{sinc}(t)=\sin(t)/t$. We claim that on a miss
\[
 \int_{-c}^{\infty}|g(\tau)+a_1 B H(B\tau)|\,d\tau
       +\int_{-\infty}^{-c}B H(B\tau)\,d\tau\ll B^{-1/4}.              \tag{4}
\]

Indeed, consider the $k$-th sum and dilation $j=1,2$, other than $(k,j)=(1,1)$. For $\tau\ge-c$ the larger argument of $W$ is at least $jk e^\tau/2\ge3/4$. Its factor is $\ll B^{-1}(jk e^\tau)^{-2.04}$, using the shifted bound away from $1/2$ even on $[3/4,1]$. For the other argument use
\[
 \int_{-c}^{\infty} W(e^\tau x)\,d\tau
             \le \int_0^\infty W(v)\frac{dv}v\ll1\quad(x>0).
\]
This order of integration saves a factor $B$ without a short-interval sieve. The factors $j e^{(1+\alpha)\tau}$ leave a bounded exponential on $[-c,\infty)$ after this majorization. The [upper sieve](../audit-dilation.md) bounds the undilated arithmetic mass by $O(k^2/\varphi(k))$, and $ka_k$ satisfies the same bound for the integral model after spatial parameterization by $r\in(0,1)$. Hence the total integrated contribution is $\ll B^{-1}\sum k^{-1.04}k/\varphi(k)\ll B^{-1}$. On the missed target only proper powers remain. For $-c\le\tau\le\log 2$ their cost is $O(B^2L^3/\sqrt N)$, and the later range uses the same large-argument bound.

It remains to approximate $e^{\alpha\tau}F(e^\tau)$ in $L^1(d\tau)$. In $t=B\tau$ use the [rescaled profile estimates, §1](c3-rate.md). The uniform error in $B^{-1}F(1+s/B)-H(s)$ is $O(B^{-3/8})$. On $|t|\le B^{1/8}$ replacing $s=B(e^{t/B}-1)$ by $t$ costs $O(B^{-3/4})$ by the bounded derivative of $H$. The exponential multiplier changes the integral by less than $O(B^{-1/4})$. The uniform error integrated here is $O(B^{-1/4})$. For a sharper tail than the crude cutoff at $B^{1/8}$, use instead the $L^1$ estimate
\[
 \|w_B-w\|_1\ll B^{-1/4},\qquad
 w_B(s)=W(1/2+s/B)/B,\quad w(s)=\pi^{-1}\operatorname{sinc}^2 s.
\]
It follows from $O(B^{-1/2})$ uniform error on $|s|\le B^{1/4}$ and the common $C/(1+s^2)$ envelope outside. The same $L^1$ bound holds after convolution. On $\tau\ge-c$ the Jacobian with weight is $(1+s/B)^{\alpha-1}\ll1$. For $H(s)-H(t)$ alone, integrate over $|t|\le B^{1/4}$ using $|s-t|\ll t^2/B$, for cost $O(B^{-1/4})$. Outside, both tails integrate to $O(B^{-1/4})$ by the Jacobian and decay. The omitted negative $H$ tail costs $O(1/B)$. This proves (4).

## 4. Local obstruction

From (4), Fourier inversion gives, uniformly on the real axis,
\[
 G(u)=P(u)+J(u)+O(B^{-1/4}),\quad
 P(u)=-\frac{a_1}{2\pi}(1-|u|/(2B))_+^2,\quad
 J(z)=\frac{1}{2\pi}\int_{-\infty}^{-c} g(\tau)e^{iz\tau}\,d\tau .
\]
Here $a_1\asymp1$. By (2) and Plancherel, $J$ belongs to lower-half-plane $H^2$, has boundary supremum $\le B^{C_1}$ by subtraction, and
$|J(x-iY)|\ll B^{C_1}e^{-cY}/\sqrt Y$ for $Y>0$ by Cauchy–Schwarz. These statements need only almost-everywhere boundary values.

Fix an interior center $u_0$ as in (1). Let $Q(z)=1+J(z)/P(u_0)$. With $Y=C_2\log B$, $C_2$ sufficiently large and fixed, $|Q(u_0-iY)|\ge1/2$. The boundary upper bound is $|Q|\le B^D$ for some fixed $D\ge1$. The subharmonic Poisson inequality (or the disk argument in [§4 of the quantitative estimate](c3-rate.md)) gives
\[
 -\log 2\le\int_{\mathbb R}\log|Q(u)|\,\frac{Y\,du}{\pi(Y^2+(u-u_0)^2)} .
\]
On $I=[u_0-MY,u_0+MY]$ wherever $|f_N|\le B^{-\epsilon}$,
\[
 |Q(u)|\ll_\delta B^{-\epsilon}+B^{-1/4}+ MY/B\le B^{-\rho},
 \quad \rho=\tfrac12\min(\epsilon,1/4).
\]
We used the Lipschitz bound for $P$ and (2). The Poisson mass of the complementary event on the full line (outside $I$ included) is thus at least $\rho/(2(D+\rho))$ for large $B$. Choose fixed $M$ large enough that the mass outside $I$ is less than half that. The density is bounded by $1/(\pi Y)$, so (1) follows with $A=2MC_2$ and $\lambda=\pi\rho/(8M(D+\rho))$. Partitioning a longer interval into such subintervals and at most one remainder gives the stated sufficient test.

This is a lower bound on anomalous frequencies **assuming the integer is missed**. No upper bound of the requisite kind, transfer from a mean over integers, or finite-range verification follows from this argument.
