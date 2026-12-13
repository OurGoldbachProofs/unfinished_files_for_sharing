# Independent audit of the C3 strip and the local nonvanishing argument

12 December 2026, dioph, audit 29. Paper review only. No Lean execution.

**Verdict.** The [strip note](c3-strip.md) passes these checks under its stated primitive Dirichlet GRH hypothesis including RH. The claimed consequences concern every sufficiently large miss. The right-line estimate alone is unconditional. Section 6 of this review records an additional implication of the proposed sufficient estimates for central representations of fixed multiples. No sufficient estimate on the actual critical sections has been established.

| Input | SHA-256 checked |
|---|---|
| [Strip](c3-strip.md) | 6a1430a681ce50504d31afddfeba32d8b058769b67c8444ee2825ea32a1d154a |
| [Bands](c3-bands.md) | 968f8a53ece9637a186dbce42fc2d3e60f9be47453b281a51e50242acd8a9666 |
| [Direct](c3-direct.md) | 15ae8d09d073775af75fa01d5573d3730eb791e1254259aa8552f9f8e6bf4f38 |
| [Two offsets](c3.md) | e321f28c8086a7202352cea41d90c024cf3380b6e63072fa51b4a86d20a65c5f |

## 1. Time range and uniform section errors

Retain $L=\log N$, $\ell=\log L$, $\alpha=2/L$, $c=\log(4/3)$ and the two choices $B=\ell$ and $B=L/100$. In both, $u$ denotes the sum of the two Mellin heights. The exact parity identity has to be used before taking absolute values. I checked the signed normalization, fixed-sum contour move and cutoff in [the bands review §§1–2](audit-c3-bands-transfer.md).

For the extension to $-L/100\le\tau\le L/2$ use $X_j=Ne^{-\tau}/j$ for $j=1,2$. Then $X_j^{1/L}\le e^{1.01}$ and $e^{\alpha\tau}\le e$. In particular the negative endpoint costs no power here. Passing from primitive to induced characters on each product costs $N^{-1/4+o(1)}$ after summation and division by $N$. The principal normalized transform has leading term $\sqrt{X_j}$ and polynomial-in-$L$ error under RH. After squaring and dividing by $N$ its error is at most $N^{-0.495+o(1)}$. The actual principal subtraction and the model pole subtraction are both $e^{(\alpha-1)\tau}/2$, even though each may now be large. The conductor-one shifted error is at most $N^{-3/4+0.01/4+o(1)}$. The full one-derivative correction is at most $N^{-1+\pi/100+o(1)}$ in either case. These errors all fit $N^{-1/5}$.

For case (i) set $b_0=(\log\ell)/(2\ell)$. Rankin's bound for the discarded conductor mass is
\[
 \sum_{\substack{r\mid N\\r>R}}\frac1r
 \le R^{-b_0}\prod_{p\mid N}(1-p^{-1+b_0})^{-1}
 \le L^{-5}\exp(O(\sqrt\ell\log\ell))=L^{-5+o(1)}.
\]
Indeed $L^{b_0}=\sqrt\ell$, and there are at most $L/\ell$ prime divisors above $L$. The moving-line unit interval bound on a logarithmic derivative, obtained by integrating each near-zero pole at distance $1/L$, costs $O((L+\log(3+|x|))\ell)$ per unit interval. Summing against the height envelope of width $O(\ell)$ gives $L^{1+o(1)}$ per transform. Each product costs $L^{2+o(1)}$, including the explicit model on the original contours by the same Euler product bounds as in [the moving review](audit-c3-moving.md). The factor $e^{(\alpha-z)\tau}$ has modulus one there. This verifies the additional $L^{-3+o(1)}$ in (6). In case (ii) no conductors have been discarded.

The later-time errors on $[L/2,L^2]$ cost at most $L^{-1+o(1)}$ in integral for case (i), using the original lines on the omitted model terms and the rightward shift on the actual terms. In case (ii) all corresponding integrals save an $N$ power by the bands argument. The upper tail costs at most $L^{O(1)}e^{\pi B-2L}$ for the transform and decays exponentially in $\tau$ for the spatial terms. On the omitted frequency box, $e^{-50B}$ after extraction leaves a gamma cost $e^{\pi B}$, and for case (i) the original-line losses are at most $L^{4+o(1)}$. Consequently, with $d_0=L/100$ and $G=N^{\alpha+iu}f^\infty$,
\[
 \left\|g-e^{\alpha\tau}(\mathscr D-\mathscr P)\right\|_{L^1([-d_0,\infty))}
   +\left\|G-N^{\alpha+iu}f_N\right\|_\infty
 \ll
 \begin{cases}
 L^{-1+o(1)} &(i),\\
 N^{-1/8} &(ii).
 \end{cases}
\]
Both are $o(B^{-3})$. The first norm alone does not estimate the discarded negative half-line.

## 2. First strip and the floor

On $[-c,\infty)$ the [bands review §3](audit-c3-bands-transfer.md) uses only $B\to\infty$, $B\le L$, the upper sieve and the preceding transfer. In particular $\int W(v)dv/v=2$ controls the small-coordinate integral, and the term with $j=k=1$ gives $P(u)$ with factor $-a_1/(2\pi)$. The full-line $L^1$ approximation after retaining the tail $J$ has error $O(B^{-1/4})$ for both choices. With the sign convention in the note, negative time in the inverse transform is damped by $e^{y\tau}$ at $u-iy$.

For the right-line input, on each interval of length $1/B$ the normalized positive measure of [direct §2](c3-direct.md) is $O(a_k/B)$ by the interval Selberg square, including the remainder $O((kN)^{-1/2}\log^3(kN))$. It is harmless at both choices of $B$. The same notation $\nu_k$ from the direct note includes a factor $1/k$ relative to the unsigned arithmetic measure of the bands review. Thus for $\sigma$ in any compact subinterval of $(1,1.04)$,
\[
 \int_{\mathbb R}e^{\sigma\tau}|\mathscr D-\mathscr P|\,d\tau
 \le (1+2^{-\sigma})\sum_k k^{-\sigma}
 \int_0^\infty v^\sigma\int W(vr)W(v(1-r))\,d|\nu_k|(r)\,dv\ll1.
\]
The integrals in $v$ cost $O(a_k)$ by direct (5), using $v^{\sigma-2.04}$ at infinity. The series is bounded since $a_k\ll k/\varphi(k)$. Combining at $\sigma=1.01$ with (6) and the $L^2$ tail bound $O(L^D e^{-1.01d_0})$ on earlier times proves (7). In particular $Y$ in §3 can be fixed as a function of $\delta$ alone.

The midpoint strip argument is normalized correctly. The map $\exp(\pi(z-u_0)/(2Y))$ sends $u_0-iY$ to $-i$. Its two boundary densities are each $1/(4Y\cosh(\pi(u-u_0)/(2Y)))$. Since $J$ is lower half-plane $H^2$ with bounded boundary values, its Poisson extension is bounded for fixed $N$. The disk Jensen inequality follows by radial approximation and Fatou applied to the logarithmic loss from a constant upper bound. A positive center modulus and the upper bound 2 on the bottom then give $\int K_Y\log|Q|\ge-3\log2$. The Lipschitz estimate for $P$ across zero and at both edge points is $O(1/B)$. Dividing by $|P(u_0)|\gg\delta^2$ and integrating $\log(1+|u-u_0|)$ proves (1).

In case (ii), $\log L=\log B+O(1)$, so the fraction of kernel mass forced above $B^{-\epsilon}$ is bounded below uniformly. Its conversion to length on a fixed interval is valid. For both cases the upper bound $D'\log L$ on $m$ costs at most one outside radius $C_\delta\log\log L$ by exponential decay. On the restricted interval the kernel has mass at least $1/2$ for centers trimmed by this radius, so normalization preserves a constant lower bound on its logarithmic mean. Jensen for $\exp(pm)$ then works for every fixed $p>0$. Integrating over the trimmed centers costs at least half the original length, while the integrated kernel is at most one. The bound $(s+t)^p\le 2^{\max(p-1,0)}(s^p+t^p)$ removes the floor with an $O_p(B^{-p/4})$ loss in the mean. This proves (2). For (i), $\log\log L=\log B$ and the interval fits inside the band for large $N$. The proposed $o(1)$ mean-square criterion permits a different interior interval for each $N$ with uniform fixed $\delta$ and sufficiently large length constant.

## 3. Second strip and the accurate boundary value

The transform $V$ is obtained by splicing in time. At the real boundary the unchanged negative tail cancels in $V-G$. The bound of §1 multiplied by $1/(2\pi)$ for the inversion error and the separate hard-cutoff error prove (8). For fixed $N$ the very negative integral has a continuous boundary representative. One direct justification is to shift both full lines left to real part $1/2+1/(2L)$ in the parity identity. This gives $O_N(e^{\tau/L})$ for $g(\tau)$ on negative time. GRH keeps poles outside, and $\Re(s+t-1)>0$ throughout. The fixed-$N$ estimate is used only for boundary regularity. At the other end $\mathscr D-\mathscr P=O_N(e^{-1.04\tau})$ as $\tau\to+\infty$. These facts give the stated strip holomorphy and boundedness on $0\le y\le1.02-\alpha$ for each $N$.

Let $1<s_0\le\sigma\le s_1<1.04$ and $1<\beta'<s_0$. At depth $\sigma-\alpha$ the unchanged tail is $O(L^D e^{-(s_0-\alpha)d_0})$ by Cauchy. The removed tail in the direct integral is $O(e^{-(s_0-\beta')d_0})$ by the absolute bound at $\beta'$. Both errors are $O(N^{-\eta})$ for some fixed $\eta>0$. Substituting $v=jk e^\tau$ in the full direct integral gives exactly the factor $(1-2^{-z})/(2\pi)$, followed by $k^{-z}$ and the radial power $v^z\,dv$. This proves (9) without crossing any pole in the original arithmetic contours. The upper bound at bottom depth $1.02-\alpha$ is absolute.

## 4. Nonzero limits and integrable logarithmic singularities

Take a sequence of missed integers and centers $u_N$ in $D_\delta$. Write $P_v(r)=W(vr)W(v(1-r))$. For compact subsets of $1<\Re z<1.04$ we have
\[
 \left|\int_0^\infty (v^z-v^{1.01})v^{iu_N}
                 \int P_v(r)d\nu_k(r)\,dv\right|
 \ll_{\rm compact} a_k \frac{\log B}{B}.
\]
Indeed the difference costs a constant times $|\log v|\max(v^{\Re z},v^{1.01})$ by integrating the exponent along a segment. On $[1/4,2]$ the bound in direct (5) gives the first absolute moment of $B/(1+B^2(v-1)^2)$, namely $O(\log B/B)$. Above 2 the logarithmic integral converges uniformly at the specified distance below $1.04$, with factor $1/B$. Below $1/4$ the cost is $O(B^{-2})$.

The quantities $u_N/B$, $a_1$, $\xi_N=2^{-iu_N}$ and the marked coefficients
\[
 b_{k,N}=k^{-iu_N}\int_0^\infty v^{1.01+iu_N}\int P_v(r)\,d\nu_k(r)\,dv
\]
therefore have a common convergent subsequence for all fixed $k$ by diagonal extraction. The coefficient bounds $|b_{k,N}|\ll k/\varphi(k)$ are uniform. On a miss the proper powers contribute $O(BN^{-1/2}L^3)$ to $b_{1,N}$ since the absolute radial integral at any $r$ is $O(B)$. For this latter estimate use $\|W\|_\infty\ll B$ on one coordinate and integrate the other on the bounded range where $v\asymp1$, taking the coordinate with $r$ or $1-r$ at least $1/2$. At infinity use $W(v/2)$'s tail envelope on the larger coordinate and $O(B)$ on the other. The exponent $1.01-2.04<-1$ suffices. The model contribution is
\[
 -a_1\int v^{1.01+iu_N-1}F(v)\,dv
 =-a_1\left((1-|u_N|/(2B))^2+O(B^{-1/8})\right)
\]
by direct (7). This is a real-window estimate valid for either $B$, obtained by integrating the convolution approximation on $|B(v-1)|\le B^{1/4}$ and its inverse-square envelope off that range. Hence $|b_1|\gg\delta^2$.

For complex $z=s+it$ the argument $u_N-i(z-\alpha)$ has real part $u_N+t$ and depth $s-\alpha$. Thus (9) supplies $D_N(z+iu_N)$, and the difference bound just proved gives locally uniform convergence
\[
 V(u_N-i(z-\alpha))\longrightarrow
 \frac{1-\xi 2^{-z}}{2\pi}\sum_{k\ge1} b_k k^{-z}.
\]
The majorant for the series is summable on every compact subset of $\Re z>1$. Only the **limit** series needs to continue arbitrarily far right. Its limit at positive real infinity is $b_1/(2\pi)$, hence it cannot vanish identically on the original strip.

There are at most finitely many limiting zeros on the compact segment $1.01+i[-1/2,1/2]$. Choose disjoint closed disks inside the strip around these zeros, with zero-free boundaries, allowing centers at the segment endpoints. Rouché fixes the total number inside each disk, counted with multiplicity. Divide each approximant by the product of the corresponding linear factors. The boundary modulus of the quotient is bounded below by a positive constant by uniform convergence there and the diameter bound for each factor. Minimum modulus gives the same bound in the disk. A single zero at $s'+it'$ contributes at most
\[
 \int_{-1/2}^{1/2}\log^-|t-t'|\,dt\le
 \int_{-1}^{1}-\log|t|\,dt=2
\]
to the negative log integral, including if $s'=1.01$. The remaining compact segment has a uniform positive minimum modulus. This proves (10) by contradiction with any proposed unbounded sequence of losses. The argument is qualitative in $\delta$.

## 5. Origin of the coefficient and the two sufficient tests

Let $b=1.02-\alpha$, $r=(1.01-\alpha)/b$. The exponential map sends the center at depth $rb$ to $\cos(\pi r)-i\sin(\pi r)$. Pulling back the lower-half-plane Poisson density on the positive ray gives the stated top density. Its mass is $1-r=0.01/b$, bounded away from zero uniformly. After normalization, $K$ has unit mass and uniformly bounded first moment with tails $O(e^{-c_0|x|})$ for some $c_0>0$. Jensen at the center, the upper bound on the bottom and (10) give the claimed integrated lower bound on the top log. At isolated center zeros the pointwise inequality is vacuous, but (10) controls their logarithmic loss. For Fubini one may first use the nonnegative loss from the fixed-$N$ upper bound and Tonelli.

Set $w_\theta(u)=(1+u^2)/B^\theta$. For $|u|\le3B$ we have $w_\theta B^{-3}=O(B^{-1})$ since $\theta\ge0$. Thus (8) implies
\[
 w_\theta |V|\le e^2 w_\theta |f_N|+O(B^{-1})\le C e^{h_\theta}.
\]
The $B^{-1/4}$ floor in (1) could not justify this step throughout $0\le\theta<2$. Outside $3B$ the positive discrepancy in the logarithmic inequality is bounded by $O(\log L+\log(1+u^2))$. Since $\log L=O(B)$ and the centers are at distance at least $B$ from this region, its integral against $K$ is uniformly $o(1)$. The function $\log(1+u^2)$ has derivative bounded by one. Moving it through $K$ costs $O(1)$ per center.

Tile $D_\delta$ by unit intervals up to total uncovered length at most one. The integral of $K(u-u_0)$ over the covered centers is at most one. Because $h_\theta$ is nonnegative the left side after summation is at most $\int h_\theta$. For $a=2-\delta$ the lower bound on the right is
\[
 \begin{aligned}
 \int_{-aB}^{aB}\big(\log(1+u^2)-\theta\log B\big)\,du-O_\delta(B)
 &=2a(2-\theta)B\log B
   +B\int_{-a}^{a}\log(t^2+B^{-2})\,dt-O_\delta(B)\\
 &=2a(2-\theta)B\log B-O_\delta(B)
 \end{aligned}
\]
as a lower estimate, since $\log(t^2)$ is integrable at zero. Missing the last interval costs only $O(\log B)$. First take the liminf at fixed $\delta$, then send $\delta$ down to zero. This yields $8-4\theta$. It requires no uniform control of the normal family as the center approaches the moving endpoints.

In case (i) the [original estimate (1)](c3.md) has precisely $N^\alpha=e^2$ and $T=B+\log(100B)$. It bounds the weighted absolute integral by $L^{2+o(1)}$. For $m=|E|$ Jensen gives $m\log(1+L^{2+o(1)}/(mB^\theta))$ as an upper bound on the logarithmic integral. The expression is increasing in $m$ since $\log(1+t)>t/(1+t)$ for $t>0$. At $m=(4-2\theta-\epsilon)\log B$ with positive coefficient this is $(8-4\theta-2\epsilon+o(1))B\log B$, using $\log L=B$. Thus (4) follows. The estimate is a necessary width, with no positive-fraction conclusion for case (i). A smaller upper leading coefficient for the budget, or one permitted interval with mean square tending to zero for each large even $N$, would contradict the corresponding bound along any unbounded sequence of misses.

## 6. Additional implication for the strength of the tests

The strip proof gives an extension of [direct §6](c3-direct.md) to the critical sections. For either choice of $B$, along any sequence of even $N$ satisfying one of the following conditions,

* $\int h_\theta\le(8-4\theta-\epsilon)B\log B$ for fixed $\epsilon>0$ and $0\le\theta<2$, or
* for fixed $\delta>0$ there are intervals in $D_\delta$ of length at least a sufficiently large fixed multiple of $\log\log L$ on which the mean square of $f_N$ tends to zero,

every fixed integer $k\ge1$ has, eventually on the sequence, at least
\[
 c_k\frac{(kN)^2}{B\varphi(kN)\log^2(kN)}
\]
ordered prime representations of $kN$ with $|p-kN/2|\le C_k kN/B$. Constants may depend on the fixed test parameters. This deduction retains GRH for the critical-section transfer.

To verify it, in the first case choose small fixed $\delta$ so $(4-2\delta)(2-\theta)>8-4\theta-\epsilon$. In the second use the prescribed $\delta$. Suppose the central count for some fixed $k$ is below the displayed bound infinitely often, with $C_k$ large and $c_k$ small to be chosen. The part of the absolute radial integral against $\mu_k$ with $|r-1/2|>C_k/B$ is $O(a_k/C_k+a_k/B)$. Indeed on $1/4\le v\le2$ the larger coordinate distance from $1/2$ is at least both $|v-1|/2$ and $C_k/(4B)$. The inverse-square estimate on this coordinate and the interval sieve on the other give $O(a_k B/(1+C_k^2+B^2(v-1)^2))$ before integration in $v$. The remaining ranges follow from direct (5). Inside the central region the full radial integral is $O(B)$ per unit mass. The count bound, $\Lambda\le\log(kN)$ and $\varphi(N)/(kN^2)$ in $\mu_k$ thus give $O(c_k a_k)$ there, plus negligible proper powers. Choose the constants in that order so that the arithmetic coefficient has modulus below half the lower bound for the model coefficient on $D_\delta$. Then every subsequential limit in §4 has $|b_k|\gg_\delta a_k$ in the sense of a uniform positive lower bound at this fixed $k$.

The limit series is still nonzero. Factor out the least index with a nonzero limiting coefficient and let the real part tend to positive infinity. Therefore (10) and the integrated top-log bound of §5 hold along this subsequence without a miss assumption. The first condition is contradicted by the same tiling. For the second, tile the given interval after trimming $d=C\log\log L$ at either end, with $C$ large enough for the tails of the normalized kernel in §5. Each retained unit interval of centers gives a lower bound $-O_{\delta,k}(1)$ for the integral against $K$ of $\log(|f_N|+B^{-3})$ over the given interval, by (8) and the upper bound $O(\log L)$ on the omitted positive logarithm. The joint kernel measure over those centers and the original interval has mass at least $1/2$. Normalizing and applying Jensen with exponent 2 gives a constant lower bound for the corresponding integral of $(|f_N|+B^{-3})^2$. Summing over the retained units as in §2 contradicts vanishing mean square. This proves the extension. A finite list of fixed multiples can use the maximum radius and minimum positive constant. There is no uniform assertion for $k$ increasing with $N$.
