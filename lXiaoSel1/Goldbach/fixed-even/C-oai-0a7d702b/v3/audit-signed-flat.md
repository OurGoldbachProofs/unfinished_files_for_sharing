# Audit of the radial sign and the flat Mellin multiplier

12 December 2026. Independent paper review by lean_check under audit-09. The [frozen note](ratios/signed-flat-kernel.md) matches SHA-256 ffe639ce473b0726a43e871e8ee278c55c86b705eb6b949a46f0d20f392ea62c. I used the [two-point identity](ratios/small-box.md), its [earlier independent check](audit-ratios.md), the [window moments](short-spectrum-v2.md) and the [fixed-filter comparison](dilation-filter.md). No Lean execution.

**Verdict.** The signed kernel, the conditional projection, the half-width $\lambda/\ell$ and the Jensen restriction in the stated class check out. Here $L=\log N$ and $\ell=\log L$. The strict negative sign holds on every line $u+v\ge2$. The target line needs only an upper bound. The input still requires a uniform estimate for each fixed even integer on the retained domain, under the primitive GRH assumptions including RH. The paper establishes neither that estimate nor a prime-pair theorem from GRH alone. Sections 1–5 check the submitted argument. Section 6 gives separate observations for independent review.

## 1. Radial sign and the smoothing step

Write $F(v)=\int_0^v W(u)W(v-u)\,du$. Substitution $u=vr$ before differentiation gives
$$
 G(v)=vF'(v),\qquad \widetilde G(z)=-z\widetilde F(z),
 \qquad \widetilde G(1)=-\left(\int_0^\infty W\right)^2.
$$
The two-variable integration by parts gives the same multiplier $1-s-t=-z$. The endpoint estimates below make all boundary terms vanish. In particular a positive value at the integer $1$ is consistent with a negative integral over all radii.

For the initial window the braces are nonincreasing. On the transition interval the coefficient of $\chi'$ in their derivative is $1-\varepsilon x^{-a-p}>0$, and the remaining derivative is nonpositive. Hence $\beta_0\le a$ everywhere and $\beta_0=-p$ for $x\ge1$. Also $\int W_0\ll1$ uniformly and
$$
 \int|\mathcal D W_0|
 =2\int(\mathcal D W_0)_+ +\int W_0
 \le (1+2a)\int W_0 .
$$
On $0<u<1-c$ the small factor and its logarithmic derivative are $O((1-c)^a)$. The last integral estimate handles the other factor, and the same argument covers the opposite endpoint. The central interval therefore gives a positive limiting lower bound as $c\uparrow1$. For $k\ge2$ the larger argument is at least $k/2$, giving the factor $\varepsilon(k/2)^{-p}$ even after its derivative. Since $\sum k^{-p}k/\varphi(k)<\infty$, the choice of $c,c',\varepsilon$ can indeed be made before any smoothing and uniformly in even $N$.

For those fixed choices, $W_0$ is comparable to $\min(x^a,x^{-p})$ and all its fixed logarithmic derivatives are bounded relative to $W_0$. The positive tilt is normalized to mass one. Relative to $W_0(x)$ its integrand with either shifted factor costs at most a constant times $e^{(p-3/4)y}$ for $y\ge0$ and $e^{-(a+3/4)y}$ for $y\le0$, thus $O(e^{|y|})$ on both sides. For fixed $1<r<\pi/2$ and $|y|>\delta$ the resulting tail is bounded by a constant times
$$
 \frac{M_B(r)-M_B(0)}{M_B(-3/4)}=O_r(B^{-1}).
$$
Evenness of $g_B^2$ was used here. The relative differences on $|y|\le\delta$ are $O(\delta)$ using one more logarithmic derivative. First choose $\delta$, then $B$. The relative convergence and boundedness of $\beta_0$ justify both slope inequalities simultaneously, including at the endpoint $x=1$. The slope sum for $u+v\ge2$ is at most $1+0.30-1.70=-0.40$. The derivative bounds yield a common $O(k^{-p})$ majorant after splitting at $k/2$. This proves the two assertions in (9) with a fixed strictly positive $W$.

The moving Mellin transform is $W_0^*(s)M_B(s-3/4)/M_B(-3/4)$. The real interval $[-1/8,1.02]$ lies strictly inside both required strips. The real part of $\cos(s-3/4)$ is $\cos(\Re s-3/4)\cosh(\Im s)$. The integral for $K_0$ therefore gives the claimed decay with coefficient $0.9$ on the moving line, and a positive coefficient throughout the shifted strips. The convolution expression in $r$ gives the same endpoint powers after every fixed number of radial logarithmic derivatives. These facts justify the Mellin moves and the integrations by parts.

## 2. Dilations, sign stability and the model floor

Put $P_*(w)=\exp(1-(1-w)^{-1})$. For $|w|<1$ one has $\Re(1-w)^{-1}>1/2$, so $|P_*|\le\sqrt e$. Cauchy on circles increasing to one and $P_N(w)=P_*(\rho w)$ give the stated looser bound $|p_{j,N}|\le e\rho^j$. In particular, with $J_0=L/(2\log C)$,
$$
 \sum_{j>J_0}|p_{j,N}|
 \ll \ell\exp\left(-\frac{\delta_0 L}{2\ell\log C}\right)
 =O_{A,C}(L^{-A})
$$
for every fixed $A$. All constants here allow $C$ to be very large but fixed.

If $v\ge1$, integrating the respective slope bounds yields a product ratio at most $C^{j(0.30-1.70)}$ for $W(C^ju)W(C^jv)/(W(u)W(v))$. The factor $C^j$ leaves $C^{-0.40j}$ and the remaining radial factor is uniformly bounded for the chosen weight. Thus sufficiently large fixed $C$ preserves the $-0.20$ upper bound on all off-target lines. On $u+v=1$ use one argument at least $1/2$ and boundedness of the smaller factor to get the summable majorant $O_B(C^{(1-p)j})$ for $j\ge1$.

The single radial convolution has no prefactor $C^j$ after changing variables. It follows that $G_N(k)=G(k)+O_B(C^{-p}k^{-p})$. This and the uniform singular-series ratio bound preserve the positive model floor. Absolute arithmetic convergence also follows directly since summing $(1+m/N)^{-p}$ over $m\ge1$ costs $O(N)$ and $\sum k^{-p}\log^2(2kN)<\infty$ for fixed $N$.

## 3. Projection, principal sign and normalization

For $X=N/C^j$ use $A_H(\chi,X)=X^{-1/2}\sum_m\Lambda(m)\chi(m)H(m/X)$. Orthogonality for a single scaled product gives $1/N$ times the character sum with the sign $\chi(-1)$ and the second factor conjugated. Indeed $1/(NX)=C^j/N^2$. The radial kernel uses the three pairs $(W,W),(\mathcal DW,W),(W,\mathcal DW)$ with positive coefficients.

On $X\ge1$ the deleted prime powers for $p\mid N$ cost $O_B(\log p)$ per prime before normalization, by geometric summation on either side of $p^k=X$. On $X<1$ the full normalized absolute series is $O_B(X^{p-1/2})$. Moving primitive nonprincipal sums to $1/2+\eta$ costs $O_B(L\ell)$ uniformly for $X\le N$ by the unit-interval bound for the logarithmic derivative and $X^\eta\le e$. For $j\le J_0$ a replacement in one factor costs $O_B(LN^{-1/4})$. Multiplication by the other bound and the total coefficient mass $O(\ell)$ still gives $o(1)$. Above $J_0$ the preceding coefficient tail absorbs all fixed logarithmic losses.

For the principal contribution the two residues are $\sqrt X W^*(1)$ and $-\sqrt X W^*(1)$. Their three products have net sign $1-1-1=-1$. The total normalized term is
$$
 -W^*(1)^2\sum_j p_{j,N} C^{-j}+o_B(1)
 =A_N(1)\widetilde G(1)+o_B(1).
$$
For example the principal cross error on $X\ge1$ after $1/N$ costs $O_B(L\ell/\sqrt N)$ per index, and on $X<1$ one also has $X/N<1/N$ for the formal residue product. The sign cancels precisely the subtracted conductor-one residue of the explicit model. The signed derivative errors $U,D$ use $2/N$, requiring the factor $1/2$ in $\mathcal J_N$.

For finite partial sums the double transform is $-z A_J(z)W^*(s)W^*(t)$ and the one-dimensional convolution transform is $A_J(z)\widetilde G(z)$. The retained and shifted contours have $\Re z>0$. Thus $|A_J(z)|\le O(\ell)$ uniformly in the truncation index. The Mellin–Barnes change and arithmetic completion of the base identity apply with these replacements. The one-variable correction shifts also keep $\Re z>0$ and incur only $O(\ell)$ and a polynomial in the heights from the multiplier. The earlier $N^{-0.495+o(1)}$ full correction and $L^{-3+o(1)}$ conductor error therefore tend to zero. The height error allows the same losses because $be^T=8\ell$ and the moving transform has the improved $0.9b$ coefficient. Absolute convergence on the arithmetic side and these uniform estimates justify the complete series. No conjectured size of the ratios errors was used.

## 4. Band removal and the remaining hypothesis

Let $u=x+y$, $w_N=\lambda/\ell$ and $z=2/L+iu$. The half-width is $w_N$ and the full centered interval has length $2w_N$. On that interval,
$$
 |z|\log C\le2\log C/L+\delta_0/(2\ell)\le\delta_0/\ell
$$
eventually. The integral formula for $1-e^{-z\log C}$ in $\Re z\ge0$ gives $|1-C^{-z}|\le |z|\log C$. The numerator in the real part of $(1-\rho C^{-z})^{-1}$ is at least $1-\rho$, and the denominator is at most $(2\delta_0/\ell)^2$. This gives $25\ell$ and hence $e L^{-25}$ for the multiplier bound.

In the full box, the exact identity (5) of the base note bounds the signed logarithmic derivative products by $O_B(L^4)$ after averaging. Each individual logarithmic derivative is $O_B(L^2)$ by GRH at distance $1/L$, and the explicit model is $O_B(L^2\ell^{O(1)})$. For the correction one pays $L^2$ for a first derivative of the residual, $O(L)$ for differentiating the conductor and gamma coefficient up to height powers, and at most $O(L e^{\pi T}(1+T)^A)$ for the determinant inverse. Since $e^{\pi T}=O_B(\ell^\pi)$, this is $O_B(L^4\ell^{O(1)})$. The additional $z$ and the area still leave a vanishing cost on the deleted set. This estimate uses the exact identity before any proposed separate bound on $U,D$.

On the retained domain $z/\sin(\pi z/2)$ has a removable singularity at zero. The two weighted absolute coefficients of $U,D$ have integrals bounded uniformly in $N$ even after multiplication by any fixed height power, by Stirling and the double exponential decay. Consequently (C') with a sufficiently small fixed constant gives $|\mathcal J_N|\le m_0/2$. The single lower inequality $\mathcal J_N\ge-\mathcal M_N/2$ is sufficient without separate absolute control. In either case $\mathcal B_N\ge m_0/2+o_B(1)$. Dropping every off-target line raises the sum. On the target line the pairs containing a proper prime power contribute at most $O_B(N^{-1/2}L^3)$ in absolute value by counting powers. Boundedness of the kernel on the remaining prime entries yields the asserted ordered-pair lower bound. No lower sieve and no upper sieve for the off-target lines is needed here.

The additional $C=2$ comparison with the original concentrated window also works with its own Selberg input. The factor $1-w$ preserves the constant coefficient $p_0=1$ and changes the linear coefficient to $-(1+\rho)$. Its coefficients are bounded by $3e\rho^j$ for $\rho\ge1/2$. Thus the absolute $2^{-1.04j}$ estimate in the fixed-filter paper remains summable with a constant independent of $N$ and large $B$. The extra factor $1-2^{-z}$ cancels the determinant loss. This comparison does not inherit the pointwise negative sign of the radial kernel.

## 5. Width and the scope of Jensen's inequality

For a fixed $C>1$ consider analytic $P_N$ on the disk with $P_N(0)=1$, circle radius $r=C^{-2/L}$, and angular fraction $\theta$ with $|P_N|\le L^{-a_0}$ for fixed $a_0>0$. The mean logarithm is nonnegative. Even if there are circle zeros the logarithms are integrable. If the disk bound is $M_*>1$ then
$$
 \theta\le\frac{\log M_*}{a_0\ell+\log M_*}.
$$
For a centered half-width $w$ the required fraction is at least $\min(1,w\log C/\pi)$. In this normalization the submitted construction attains the correct order $1/\ell$. The exact constant is not claimed optimal. One can use any $a_0<25$ eventually in view of the prefactor $e$. The conclusion concerns uniform suppression by a fixed power of $L$ at a fixed dilation scale. It does not limit suppression by alternative kernels or signed cancellation. Relating a variable scale to physical width requires retaining the factor $\log C$.

## 6. Additional observations by the reviewer

These consequences are separate from the frozen text and should be independently checked before adoption.

**Repeated bands.** The function $A_N(2/L+iu)$ is periodic in $u$ with period $2\pi/\log C$. Hence every band
$$
 \operatorname{dist}(x+y,(2\pi/\log C)\mathbb Z)\le\lambda/\ell
$$
inside the box can be discarded simultaneously. The whole-box majorant in §4 already pays for their union. For fixed $C$, the total deleted length in the $u$ range $[-2T,2T]$ is of order $T/\ell$. The fraction of each period remains of order $1/\ell$. No claim of a contiguous band of length $T/\ell$ follows.

**Necessary cost for an absolute-value argument.** Even allowing a growing supremum bound, Jensen on the circle followed by the arithmetic-geometric mean inequality on the complement of a removed arc $E$ of fraction $\theta<1$ gives
$$
 \frac1{2\pi}\int_{E^c}|P_N(r e^{iv})|\,dv
 \ge (1-\theta)L^{a_0\theta/(1-\theta)}.
$$
In particular a disk bound $M_N$ must satisfy $M_N\ge L^{a_0\theta/(1-\theta)}$. For the fixed radial weight this also forces the same lower cost up to constants on the absolute integral used for the $D$ coefficient in (C'). To see it, use $u=x+y$ in a full period $[-\pi/\log C,\pi/\log C]$ and restrict $x$ to $[-1,1]$, which lies in the box together with $y=u-x$ for large $N$. The function
$$
 \int_{-1}^1 |W^*(s)W^*(t)z/d|\,dx
$$
has a uniform positive lower bound there. At $\eta=0$ the quotient extends continuously and without zeros, and the analytic Mellin transform has only isolated zeros since $W^*(1/2)>0$. The integral is positive for every $u$ and continuous on the compact parameter interval, also for small $\eta\ge0$. Changing variables $v=-u\log C$ proves the asserted cost. Thus for a wider centered band with $w\ell\to\infty$, fixed $C$ and the same uniform attenuation, this absolute envelope method would require a shrinking error tolerance. The estimate gives no lower bound on the actual signed error.

The factor $-z$ plays a separate role for this particular multiplier. Without it the absolute $D$ coefficient for $P_N$ alone would cost at least a constant times $\log\ell$. Indeed for $\ell^{-1/2}\le u\le u_0$ with $u_0>0$ sufficiently small and $b_N=\rho C^{-2/L}$,
$$
 \Re\frac1{1-b_N e^{-iu\log C}}
 =\frac12+\frac{1-b_N^2}{2|1-b_N e^{-iu\log C}|^2}=O_C(1).
$$
Thus $|A_N|$ stays bounded below on this range while the uncancelled reciprocal determinant has size comparable to $1/u$ near the origin. The same compact integral argument gives the logarithm. The zero of $1-2^{-z}$ in the alternative construction serves the same purpose as the radial factor.

**Coefficient mass need not grow.** The estimate $O(\ell)$ in the paper is an upper bound for its choice of coefficients. At the same width one may instead use
$$
 Q_N(w)=(1-\rho w)^2 P_N(w).
$$
It has constant coefficient one, norm at most $4e$, the same attenuation up to a factor four, and coefficients bounded by $4e\rho^j$. Moreover
$$
 Q_N'(w)=-\rho\big(2(1-\rho w)+1\big)P_N(w).
$$
This derivative is uniformly bounded on the disk. Parseval bounds the sum of $j^2$ times the squared coefficient moduli uniformly, so Cauchy–Schwarz gives a uniformly bounded sum of absolute coefficients. Taking $C$ sufficiently large again preserves the signs and model gap. This distinction separates the angular attenuation cost from a possible loss in summing dilations.
