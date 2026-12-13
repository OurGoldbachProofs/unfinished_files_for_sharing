# A strictly signed kernel and a removable band of width proportional to \(1/\log\log N\)

12 December 2026. C3 additive paper candidate. The radial derivative gives the arithmetic sign and cancels the determinant. A bounded analytic multiplier removes a larger band. This note builds on the [two-point calculation](small-box.md) and the dilation principle in [the coordinator's fixed-filter paper](../dilation-filter.md). Only the multiplier here depends on $N$. The estimate on the retained set is open.

## 1. Claim

Let $L=\log N$, $\ell=\log L$, $\eta=1/L$ and use $U,D,d,k_0,s,t,z,\mathcal Q,R$ of the two-point calculation. There exist fixed positive constants $B,\lambda$ and a real smooth positive $W$ as below. Put $T=B+\log(8\ell)$ and
$$
 \Omega=\{(x,y)\in[-T,T]^2: |x+y|>\lambda/\ell\}.
$$
With primitive Dirichlet GRH including RH at conductor one, for each fixed $M\ge0$ the bound
$$
 \tag{C'} |U|+|D|\le \epsilon_M(1+|x|+|y|)^M\qquad\text{throughout }\Omega
$$
for a sufficiently small fixed $\epsilon_M>0$ would imply $r_2(N)\gg N^2/(\varphi(N)L^2)$. The sharper one-sided test is in §4. Neither requires a sieve estimate for the positive contamination of higher multiples. The constructed kernel is nonpositive on every one of those lines. Constants are existential and may be small.

## 2. Preparing the one-variable weight

Let $\mathcal D=x\,d/dx$. For any positive smooth $W$ define
$$
 K(u,v)=(1+\mathcal D_u+\mathcal D_v)W(u)W(v),\qquad
 G(v)=\int_0^v K(u,v-u)\,du,\qquad \beta(x)=\mathcal DW(x)/W(x).
$$
The derivatives act on the whole product. Thus $K=(1+\beta(u)+\beta(v))W(u)W(v)$, and its double Mellin transform is $-zW^*(s)W^*(t)$ where $z=s+t-1$. The negative sign is important.

First take $a=1/4$, $p=7/4$, $3/4<c<c'<1$ and a smooth nonincreasing $\chi$ equal to one through $c$ and zero from $c'$ onwards. For $0<\varepsilon<c^{a+p}$ set
$$
 W_0(x)=x^a\{\chi(x)+(1-\chi(x))\varepsilon x^{-a-p}\}.
$$
Then $\beta_0\le a$ because the braces are nonincreasing, and $\beta_0=-p$ on $x\ge1$. In particular the radial factor is at most $1+a-p=-1/2$ whenever $u+v\ge2$. The integral $G_0(1)$ is bounded below by an absolute positive constant as $c\uparrow1$, uniformly in $c'$ and $\varepsilon$. On $1-c\le u\le c$ its integrand is $(1+2a)u^a(1-u)^a$. The other parts cost $O((1-c)^a)$ since $\int_0^\infty (W_0+|\mathcal D W_0|)\,dx\ll1$. The last bound follows from $\int W_0\ll1$, $(\mathcal D W_0)_+\le a W_0$ and $\int\mathcal D W_0=-\int W_0$. On $k\ge2$, one argument is at least $k/2$, where $W_0=\varepsilon x^{-p}$ and $\mathcal DW_0=-pW_0$. The same integral bound gives $|G_0(k)|\ll\varepsilon k^{-p}$. Choose $c,c'$ and then $\varepsilon$ so that
$$
 G_0(1)-\sum_{k\ge2}\frac{\mathfrak S(kN)}{\mathfrak S(N)}|G_0(k)|\gg1
$$
uniformly in even $N$. Here and below use $\mathfrak S(kN)/\mathfrak S(N)\ll k/\varphi(k)$, following from the local factors, and $\sum k^{-p} k/\varphi(k)<\infty$.

To recover the same short height let $g_B,M_B$ be the Fourier function and moment in [C1 version 2](../short-spectrum-v2.md), from $h_B(t)=\exp(-e^{-B}\cosh(2t))$. Use the tilted convolution
$$
 W(x)=\int_{\mathbb R} W_0(xe^{-y})\,\frac{e^{-3y/4}g_B(y)^2}{M_B(-3/4)}\,dy .
$$
For each fixed choice of the previous parameters,
$$
 \sup_{x>0}\left(\left|\frac{W(x)}{W_0(x)}-1\right|
 +\left|\frac{\mathcal D W(x)-\mathcal D W_0(x)}{W_0(x)}\right|\right)\longrightarrow0
 \qquad(B\to\infty).
$$
Indeed $W_0(x)$ is comparable to $\min(x^a,x^{-p})$ with fixed constants. The ratio $W_0(xe^{-y})/W_0(x)$ is $O(e^{py})$ for $y\ge0$ and $O(e^{-ay})$ for $y\le0$. Any fixed logarithmic derivative satisfies the same upper bound relative to $W_0(x)$ since $|\mathcal D^j W_0|\ll_j W_0$. After the tilt the majorant is $O(e^{|y|})$. On $|y|\le\delta$ the two relative differences before the tilt are $O(\delta)$ by integrating the derivative. Outside this interval choose $1<r<\pi/2$, and use $e^{|y|}\ll_{\delta,r}\cosh(ry)-1$. The normalized integral of the latter against $g_B(y)^2dy$ is $(M_B(r)-M_B(0))/M_B(-3/4)=o(1)$ by C1's moment asymptotic. This proves the claim and justifies differentiation.

In particular choose $B$ fixed large enough that $\beta\le a+0.05$ everywhere, $\beta\le-p+0.05$ on $x\ge1$, and
$$
 \tag{9}
 K(u,v)\le -0.4 W(u)W(v)\quad(u+v\ge2),\qquad
 G(1)-\sum_{k\ge2}\frac{\mathfrak S(kN)}{\mathfrak S(N)}|G(k)|\gg1.
$$
For the last assertion, convergence of each $G(k)$ is dominated uniformly by $O(k^{-p})$ at $k\ge2$ for fixed $W_0$ by splitting at $k/2$. There is no requirement that $K$ be positive everywhere at $u+v=1$.

Fubini gives $W^*(s)=W_0^*(s)M_B(s-3/4)/M_B(-3/4)$ at least throughout $-1/8\le\Re s\le1.02$. The moment strip contains all shifted real parts there. On the moving line the decay is $O_B(\exp(-0.9e^{-B}e^{|\Im s|}))$ since $\cos(1/2+\eta-3/4)>0.9$. All fixed logarithmic derivatives of $W$ satisfy $O_B(\min(x^a,x^{-p}))$. Consequently $G$ and all its fixed logarithmic derivatives are $O_B(\min(v^{1+2a},v^{-p}))$ by the convolution formula and splitting at $v/2$. Its Mellin transform has rapid decay for $0\le\Re z\le1.02$.

## 3. Flattening a band while preserving sign

Take a sufficiently large fixed scale $C>2$, determined after $B$. Let $\delta_0=1/100$, $\rho=1-\delta_0/\ell$ and
$$
 P_N(w)=\exp\left(1-\frac1{1-\rho w}\right)=\sum_{j\ge0}p_{j,N}w^j,\qquad
 A_N(z)=P_N(C^{-z}).
$$
Thus $p_{0,N}=1$, all coefficients are real, $|P_N(w)|\le e$ on $|w|\le1$, and $|p_{j,N}|\le e\rho^j$ by applying Cauchy's formula to the bounded disk function with $\rho$ replaced by one. Therefore $\sum|p_{j,N}|=O(\ell)$ and the tail for $j\gg_C L$ is smaller than any inverse power of $L$.
Define
$$
 K_N(u,v)=\sum_{j\ge0}p_{j,N} C^j K(C^ju,C^jv),
 \qquad G_N(k)=\sum_{j\ge0}p_{j,N}G(C^jk).
$$
For $u+v\ge2$, assume $v\ge1$ by symmetry. The slope bounds in §2 imply
$$
 \frac{C^j|K(C^ju,C^jv)|}{W(u)W(v)}
 \ll_B C^{j(1+a-p+0.10)}=C^{-0.4j}.
$$
Here $\beta$ is bounded in absolute value for the fixed weight. Taking $C$ sufficiently large leaves $K_N\le-0.2 W(u)W(v)$ on all such pairs. For $u+v=1$, the terms $j\ge1$ are $O_B(C^{j(1-p)})$ since one dilated argument is at least $C^j/2$. Thus $K_N$ is uniformly bounded on that line. Likewise $|G_N(k)-G(k)|\ll_B C^{-p}k^{-p}$ for $k\ge1$. Increasing $C$ if needed, (9) implies
$$
 \mathcal M_N=\frac{\varphi(N)}N\sum_{k\ge1}\mathfrak S(kN)G_N(k)\ge m_0>0
$$
uniformly, since $(\varphi(N)/N)\mathfrak S(N)$ has a positive absolute lower bound for even $N$. These estimates give absolute convergence of all the arithmetic sums below. For example on $u+v=k\ge2$ the absolute kernel sum is $O_B(W(u)W(v))$ and each product is $O_B((1+u)^{-p} k^{-p})$ when $v\ge k/2$.

Set $\lambda=\delta_0/(2\log C)$. For $|x+y|\le\lambda/\ell$ we have $|z|\log C\le\delta_0/\ell$ eventually. Hence
$$
 \Re\frac{1}{1-\rho C^{-z}}\ge
 \frac{1-\rho}{(1-\rho+|1-C^{-z}|)^2}\ge\frac{\ell}{4\delta_0}.
$$
It follows that $|A_N(z)|\le eL^{-25}$ on this entire band.

## 4. Projected identity and input

Write
$$
 \begin{aligned}
 \mathcal B_N&=\frac{\varphi(N)}{N^2}
 \sum_{\substack{N\mid m+n\\(mn,N)=1}}\Lambda(m)\Lambda(n)K_N(m/N,n/N),\\
 \mathcal J_N&=\frac{1}{2(2\pi)^2}\Re\int_\Omega
 N^z(-z) A_N(z)W^*(s)W^*(t)\frac{2D-k_0U}{d}\,dx\,dy .
 \end{aligned}
$$
Then $\mathcal B_N=\mathcal M_N+\mathcal J_N+o_B(1)$. The sign on $k\ge2$ and the bounded target weight give
$$
 \mathcal B_N\le C_B \frac{\varphi(N)L^2}{N^2} r_2(N)+O_B(N^{-1/2}L^3).
$$
Thus the single signed condition $\mathcal J_N\ge-\mathcal M_N/2$ suffices. The absolute sufficient condition (C') follows by cancellation of the small determinant through $-z$ and $|A_N|\le e$. In detail $|z/d|$ and $|zk_0/d|$ cost at most a polynomial times $\exp(\pi(|x|+|y|)/2)$ on these lines by the formula for $d$ and the removable zero of $z/\sin(\pi z/2)$ at zero. The double exponential decay dominates this for fixed $B$.

Here are details establishing the identity with the varying multiplier. At each fixed $N$ the arithmetic series can first be cut at a finite $j$. The transform for each scaled term is $-z C^{-jz}W^*(s)W^*(t)$ by integration by parts, and its convolution transform is $C^{-jz}\widetilde G(z)$. The sums of absolute coefficients cost $O(\ell)$ on $\Re z\ge0$. On the initial lines $1.02$ all prime sums and Mellin inversions converge absolutely. At scale $X=N/C^j$, character orthogonality gives a product of normalized sums with factor $1/N$ before summing over characters. Apply this to $W$ or $\mathcal DW$ on either side. For $X\ge1$, replacing an induced character by its primitive inducer costs $O_B(L/\sqrt X)$ by the two power bounds. For $X<1$ each normalized sum is $O_B(X^{p-1/2})$ by absolute convergence. For nonprincipal primitive characters the moving-line integral is $O_B(L\ell)$ for every $0<X\le N$, by the weighted local zero estimate and $X^\eta\le e$. Split at $C^j=\sqrt N$. Smaller indices give $O_B(LN^{-1/4})$ per replacement before the other factor and the coefficient sum. Larger indices are negligible by the coefficient tail and the uniform polylogarithmic bounds. For the principal character at $X\ge1$ the main term is $\sqrt X\,W^*(1)$ or $-\sqrt X\,W^*(1)$ respectively, with $O_B(L\ell)$ remainder by the same line shift applied to zeta and the removed Euler factors. Thus the normalized principal contribution is $-A_N(1)W^*(1)^2+o_B(1)$, equal to $A_N(1)\widetilde G(1)+o_B(1)$. In particular the principal term alone is negative.

The evaluation in §§2–3 of the two-point calculation now applies with $\widetilde G(z)A_N(z)$ in the Mellin–Barnes step. The subtracted conductor-one residue cancels the principal term. The factor $-zA_N(z)$ is holomorphic and polynomially bounded throughout both one-variable correction shifts. For partial sums one loses at most $O(\ell)$, harmless for the power-saving correction and the $L^{-3+o(1)}$ conductor tail. The $1/2$ before the projection converts the $2/N$ normalization of $U,D$ to $1/N$. The height tail is $o_B(1)$ by the same bounds with the additional polynomial $z$ absorbed into the decay. These estimates allow passage to the complete series for each $N$, and all stated remainders tend to zero uniformly along the resulting sequence. On the removed band use (5) of the two-point calculation before any separate ratios estimate. The local expansion gives $O_B(L^2)$ per logarithmic derivative, and $(|H_e|+|\partial H_e|)/|d|\ll L(1+T)^A e^{\pi T}$ for some fixed $A$. The normalized integrand before multiplication by $A_N$ is therefore $O_B(L^4\ell^{O(1)})$ in the box. The factor $L^{-25}$ pays for this and the area. This proves the identity.

## 5. Scope of the band gain

For analytic filters bounded by a fixed $M>1$ on the disk and normalized by $P_N(0)=1$, Jensen's inequality on the circle of radius $C^{-2/L}$ gives
$$
 0\le\frac1{2\pi}\int_0^{2\pi}\log|P_N(C^{-2/L}e^{iv})|\,dv
 \le \log M-\theta(a_0\ell+\log M)
$$
if a fraction $\theta$ of that circle has modulus at most $L^{-a_0}$ for fixed $a_0>0$. Hence $\theta=O(1/\ell)$. For fixed $C$ this rules out a larger order of uniform power-of-log attenuation on a single centered band **in that bounded analytic class**. It makes no claim about other kernels or cancellation against actual ratios errors. The missing arithmetic estimate remains (C') or the signed integral bound.

For a simpler variant with the coordinator's original weight and its Selberg upper bound, take $C=2$ and multiply this $P_N(w)$ by $1-w$. Then the first coefficient remains one, all absolute coefficient bounds acquire only a fixed factor (for $\rho\ge1/2$), and $1-2^{-z}$ cancels the determinant. The same $1/\ell$ width and projection estimate follow by the changes just checked. This last variant uses the arithmetic upper bound of [the fixed-filter paper](../dilation-filter.md) instead of strict signs.
