RIGOROUS_PARTIAL_RESULT

# Independent audit of the radial logarithmic budget

12 December 2026. Reviewer model_review. Author ratios. The SHA-256 values of [log-test.md](ratios/log-test.md), [signed-flat-kernel.md](ratios/signed-flat-kernel.md) and [adaptive-budget.md](ratios/adaptive-budget.md) match audit-12.json. The reviewed log-test hash is B425B16E70F00BAFBABCD8C0FF6314AE9E5ABF366C9B105D334A24FA721862FA.

**PASS for (1)–(3) under primitive Dirichlet GRH including RH.** The coefficient can be any fixed number strictly below $7/\pi$. The proof supplies no endpoint estimate and no sufficiently small upper bound for the actual budget. One sign in the prose of line 85 needs clarification. With this Mellin convention the inverse integrand for $-\mathcal D E_N$ is **$-h_N(z)/(1+z)^2$**. The absolute-value inequality is unchanged. The multiplier here is $-z$, with neither a dilation difference nor the varying filter.

## 1. Strip and right boundary

Write $X=Ny$ and use $\mathcal M A(z)=\int A(y)y^{-z}\,dy/y$. Orthogonality gives
$$
B_N-I_N=\frac1N\sum_{\psi\bmod N,\ \psi\ne\psi_0}\psi(-1)
\left|X^{-1/2}\sum_n\Lambda(n)\psi(n)W(n/X)\right|^2 .
$$
For $X\ge1$, shifting the primitive nonprincipal transform to $-1/8$ is allowed by the $x^{1/4}$ behavior at zero. The critical zero contribution is $O_W(L)$ after normalization by the local zero count and decay of $W^*$. The possible trivial zero at 0 costs $O_W(X^{-1/2})$. The shifted line is bounded by the functional equation on the reflected line $9/8$. Omitted prime powers cost $O_W(L/\sqrt X)$ by the two power bounds. This also works through three logarithmic derivatives, which only insert fixed polynomials on the contour.

Writing $a_k=a_1\sum_{d\mid k}b_d$ as in line 54, the Euler factors give $a_1\sum b_d/d=1$. The bound $\sum_{d\le r}b_d\ll\log(2r)$ pays both rounding and the reciprocal tail. Partial summation against $(-v\partial_v)^jF(v)$ gives the same leading $yw^2$ for $0\le j\le3$ since the integral of each such weight is $w^2$. The remainder is $O_W(\log(2y))$ for $y\ge1$. Thus the cutoff leaves $E_N$ and these derivatives $O_W(L^2+\log(2y))$ at infinity. At zero, for each fixed $N$, the corresponding estimates are $O_N(y^{2p-1})$ for $B_N$ and $O_W(y^p)$ for $M_N$. This proves holomorphy for $0<\Re z<p$, including across 1.

To obtain the uniform right boundary, put $X'=kN$ and $r=m/X'$. Substitution $v=k/y$ gives exactly the factor $k^{-b}\varphi(N)/(NX')$ in line 59. For $r\le1/2$ the integral is bounded by $C r^{-\delta}\int W(u)u^{b-p}du$ with $\delta=1+b-p\in(0,1)$. Below $(X')^{3/4}$ the resulting count costs $O((X')^{1-(1-\delta)/4}\log^2 X')$. On a remaining dyadic interval of scale $M$, the [two-root upper sieve](audit-dilation.md) has the same local factors at $X'$ and rounding $O(M^{1/2})$ with cutoff $M^{1/12}$. After log weighting, small prime exceptions and proper powers, the bound is $O(MX'/\varphi(X'))$. The geometric sum with $(X'/M)^\delta$ costs $O_b((X')^2/\varphi(X'))$. Multiplying by the prefactor gives a summable majorant $O_{W,b}(k^{-b}k/\varphi(k))$. The same derivative estimates follow from $|\mathcal D^j W|\ll_W W$. For the remaining pieces use scaling for $M_N$ and Chebyshev for the cutoff terms. Since $h_N=\mathcal M[(\mathcal D+2\mathcal D^2+\mathcal D^3)E_N]$, this proves the first half of (3) and boundedness on the closed substrip for each $N$.

## 2. Main term and left boundary

Splitting the transform of $M_N$ at 1 gives the continued principal term $w^2/(z-1)$, which on $0<\Re z<1$ equals the small-$y$ subtraction of $yw^2$. Hence the transform of $M_N-yw^2$ is the continuation of
$$
\widetilde F(z)\sum_{k\ge1}a_k k^{-z}
=\frac{N^z}N\,\widetilde F(z)\sum_{q\mid N}\varphi^*(q)q^{-z}D_q(z).
$$
This is [GWX Proposition 2.1](https://arxiv.org/html/2611.18825v1#S2.SS2) applied first at $\Re z>1$. The [gamma identity and Mellin–Barnes formula (3.11), (3.13)](https://arxiv.org/html/2611.18825v1#S3.SS3) apply on the left since $2/L<1/2+1/L<1$. The primitive parity difference has coefficient $\varphi^*(q)/2$ on the difference of gamma products. The remaining imbalance coefficients are bounded by 2. Their sum and the conductor-one model term cost $N^{-1+o(1)}$ after weighting, using rapid decay and the Euler products on $\Re z=2/L$. There is no extra principal residue on the left.

For the actual terms the two minus signs from the Mellin transforms of the prime sums cancel. The slice measure is $dx/(2\pi)$ and the scaling is $N^z/N$. The cutoff correction $(1-\chi)(I_N-yw^2)$ and its first three derivatives have bounds $O_W((\sqrt X L+L^2)/N)$ for $1\le X\le2N$ and $O_W(X/N)$ below 1. They cost $o(1)$ in the left-line weighted integral. Applying the polynomial in $\mathcal D$ before splitting the estimates gives uniformity in the height.

* Above $\sqrt N$ the induced-to-primitive product error $O_W(L^2/\sqrt X)$ integrates to $o(1)$. Below it, primitive orthogonality gives the divisor sum of line 70. Bounding the larger coordinate by the tail of $W$ costs $O_W(X^2L^2/d)$ in the inner sum for $X\ge1$ and $O_W(X^{2p}d^{-p}\log^2(2d))$ for $X<1$. Thus the normalized short-scale terms are $O_W(N^{-1+o(1)}X)$, including derivatives. This is integrable with negligible mass on the specified range.
* The omitted conductor weight is $\le L^{-5+o(1)}$ by Rankin with exponent $(\log\ell)/(2\ell)$, paying $L^4$ for the two logarithmic derivatives. In the first-derivative correction of [the two-point identity (5)](ratios/small-box.md) the slice shift keeps $z$ fixed. Moving $t$ to $1+\eta$ puts $s$ at $\eta>0$. The reciprocal gamma zero at $t=1$ is harmless and $z/\sin(\pi z/2)$ removes the small determinant loss. The progression sum without $m=1$ costs $O(L^2\tau(q))$. The opposite shift handles the other summand. Uniform decay of the two transforms absorbs the gamma factors. The correction is $N^{-1+o(1)}$.
* On the original slice the omitted heights cost $O_W(L^4e^{-0.8e^{-B}e^T})=O_W(L^{-2.4})$, also outside $|u|\le2T$. This uses the combined identity and leaves decay to absorb the polynomial. The analogous full bound gives $|f_N|\ll_W L^4$.

Finally the $2/N$ in (5) and $-z/(8\pi^2)$ in $f_N$ give exactly $h_N(z)=-2\pi(1+z)^2N^zf_N(u)+o(1)$, uniformly on the left. No real part can be taken inside the slice.

## 3. Poisson bound, sign and quantifiers

For $\theta=\pi(\sigma-z_0)/(b-z_0)$ the displayed Poisson kernel has mass $1-\theta/\pi=\lambda$ and peak $\kappa=\cot(\theta/2)/(2(b-z_0))$. The left majorant is $(C_W\epsilon+o(1))e^{g(u)}$ since $|N^z|=e^2$ and $|1+z|^2\ll1+u^2$. Boundedness on the strip allows Poisson comparison for $\log|h_N|$, using regularization at zeros. The right contribution is bounded independently of $\sigma$. Inversion incurs the factor $1/(2(1+\sigma))$ after taking absolute values. The cutoff and its derivative vanish through $y=1$, yielding (1) simultaneously in $0<y\le1$.

At $y=1$, $-\mathcal D B_N$ uses $K$ and $-\mathcal D M_N$ uses $vF'(v)=G(v)$. By [the radial sign (9)](ratios/signed-flat-kernel.md), a miss leaves only nonpositive higher lines and $O_W(N^{-1/2}L^3)$ from proper powers on the first. The model stays above $m_0$. Hence the left side of (1) is at least $m_0-o(1)$. Taking logs gives the limiting coefficient
$$
\lim_{N\to\infty}\lambda/\kappa=2(b-\sigma)\tan(\pi\sigma/(2b)).
$$
It equals $b$ at $\sigma=b/2$ and tends to $4b/\pi$ as $\sigma\uparrow b$. First fix a desired coefficient below $7/\pi$, then fix $1<b<7/4$ and $\sigma<b$ giving a strictly larger limiting coefficient. Next fix $\epsilon$ sufficiently small to pay the additive constants. Only then take $N$ large. The miss lower bound applies to **each** such even $N$ with no representation. An upper budget below it excludes that $N$ as a miss. A conclusion for all sufficiently large even integers would require the upper budget on all corresponding candidates. There is no uniform endpoint or simultaneous $\epsilon(N)\to0$ assertion. Finally the pointwise log cost is $O_{W,\epsilon}(\ell)$ on a set of length at most $4T$, giving both the necessary $\gg_{W,\epsilon}1/\ell$ width and the crude $O_{W,\epsilon}(\ell\log\ell)$ upper bound.

~~~json
{"verdict":"PASS","first_error":null,"critical_errors":[],"gaps":[],"repair_hints":"At line 85 write the minus sign when inverting the negative derivative. The bound uses the modulus.","covered_scope":"Radial filter, displayed (1) through (3), conditional sign and order of limits.","residual_risk":"No estimate proving the required budget, no GRH verification, no Lean run."}
~~~
