# What a small logarithmic budget would force

C3 reverse test, 12 December 2026. Paper derivation under the project's primitive Dirichlet GRH including RH. Use the positive $W$, the undilated kernel $K$, and the notation of [the signed kernel](signed-flat-kernel.md) with $p=7/4$. No auxiliary multiplier is used. Set $z_0=2/L$, $z=z_0+iu$, $s=1/2+1/L+ix$, $t=1+z-s$, and
$$
 f_N(u)=\frac{-z}{8\pi^2}\int_{\substack{|x|\le T\\|u-x|\le T}}
 W^*(s)W^*(t)\frac{2D-k_0U}{d}\,dx,\qquad
 J_N(\epsilon)=\int_{\mathbb R}\log^+\frac{(1+u^2)|f_N(u)|}{\epsilon}\,du .
$$
There is no real part or $N^z$ inside $f_N$. Use $0<\epsilon<1$ fixed. The estimate proved below imposes a continuum of simultaneous arithmetic constraints on a proposed bound $J_N(\epsilon)\le c$.

## 1. Result

Write $a_k=(\varphi(N)/N)\mathfrak S(kN)$, $F(v)=\int_0^v W(r)W(v-r)\,dr$, $\mathcal D=y\,d/dy$, and
$$
 B_N(y)=\frac{\varphi(N)}{N^2 y}\sum_{\substack{N\mid m+n\\(mn,N)=1}}
 \Lambda(m)\Lambda(n)W(m/(Ny))W(n/(Ny)),\qquad
 M_N(y)=\sum_{k\ge1}a_k F(k/y).
$$
For fixed $1<b<p$ and $0<\sigma<b$, set $h=b-z_0$, $\lambda=(b-\sigma)/h$, $\kappa=(2h)^{-1}\cot(\pi(\sigma-z_0)/(2h))$. Then
$$
 \tag{1}
 \sup_{0<y\le1} y^{-\sigma}|\mathcal D(B_N-M_N)(y)|
 \ \le\ C_{W,b}(\epsilon+o(1))^\lambda \exp(\kappa J_N(\epsilon)).
$$
The constant can be taken independent of fixed $\sigma$. Thus a bounded log budget with small $\epsilon$ forces agreement of the actual and model radial derivatives at **every smaller scale**. For example, $\kappa\le1/(\pi(\sigma-z_0))$. For fixed $c>0$ and $J_N\le c$, choosing $\sigma\asymp\sqrt{c/\log(1/\epsilon)}$ gives an upper bound $\ll_{W,b}\epsilon\exp(O_b(\sqrt{c\log(1/\epsilon)}))$ in the limit, for $\epsilon$ sufficiently small.

If a large even $N$ has no prime pair, then $-\mathcal D B_N(1)\le O_W(N^{-1/2}L^3)$ by the exact negative sign at all $k\ge2$, whereas $-\mathcal D M_N(1)\ge m_0>0$ by (9) of the signed-kernel note. Consequently, taking $\sigma=b/2$ in (1),
$$
 \tag{2} J_N(\epsilon)\ge b\log(1/\epsilon)-O_{W,b}(1)-o_\epsilon(1).
$$
In fact the coefficient $b$ can be replaced by any fixed number below $4p/\pi$: first use $2(b-\sigma)\tan(\pi\sigma/(2b))$, then choose $\sigma$ close to $b$ and $b$ close to $p$. The additive constants may worsen. Pointwise $|f_N|\ll_W L^4$ by (5) of [the two-point note](small-box.md), since $z/d$ has no small-denominator loss. Therefore, for sufficiently small fixed $\epsilon$, any such exception requires
$$
 |\{u:(1+u^2)|f_N(u)|>\epsilon\}|\gg_{W,\epsilon}1/\ell .
$$
Spikes of total width $o(1/\ell)$ alone cannot explain a missing representation. The set need not contain an interval. The immediate GRH upper bound for $J_N$ is only $O_{W,\epsilon}(\ell\log\ell)$ using the box width. No lower bound independent of an arithmetic discrepancy, or sufficiently small upper bound, is established.

## 2. An analytic continuation suitable for the real arithmetic data

Put $w=W^*(1)$ and $I_N(y)=(N^2 y)^{-1}(\sum_{(m,N)=1}\Lambda(m)W(m/(Ny)))^2$. Let $\chi$ be smooth, zero for $y\le1$ and one for $y\ge2$. Define
$$
 E_N(y)=B_N(y)-M_N(y)-\chi(y)(I_N(y)-yw^2),\quad
 H_N(z)=\int_0^\infty E_N(y)y^{-z}\frac{dy}{y},\quad
 h_N(z)=z(1+z)^2 H_N(z).
$$
Cutting off the principal fluctuation only at large $y$ avoids continuing its individual zeta logarithmic derivative across zeta zeros. We claim
$$
 \tag{3}
 \sup_v |h_N(b+iv)|\ll_{W,b}1,\qquad
 h_N(z_0+iu)=-2\pi(1+z)^2 N^z f_N(u)+o(1)
$$
with uniform absolute error on the whole left line.

**Analytic strip and right line.** For $y\ge1$, $B_N-I_N$ and its first three logarithmic derivatives are $O_W(L^2)$ by orthogonality and the smooth GRH explicit formula on the nonprincipal characters, also applied to logarithmic derivatives of $W$. On the primitive sums the line may move to $-1/8$ since $W(x)\ll x^{1/4}$ at zero. The critical zero sums cost $O_W(L)$ per character independently of $Ny\ge1$, and the removed prime powers cost $O_W(L/\sqrt{Ny})$ after normalization. Moreover $\sum_{k\le r}a_k=r+O(\log(2r))$ for $r\ge1$, uniformly. Indeed
$a_k=a_1\sum_{d\mid k,(d,N)=1}\mu^2(d)\prod_{p'\mid d}(p'-2)^{-1}$.
The coefficient sum through $r$ is $O(\log(2r))$ by the Euler product and Mertens, the reciprocal-weighted infinite sum is $1/a_1$, and its tail is $O(\log(2r)/r)$ by dyadic summation. Partial summation gives $M_N-yw^2=O_W(\log(2y))$ also after each of the three derivatives, since the corresponding derivatives of $F$ decay as $v^{-p}$ at infinity and are $O(v^{3/2})$ at zero.

For $1<b<p$ the right-line absolute integral of $B_N$ is uniformly bounded. To see this put $X=kN$, $r=m/X$, and substitute $v=k/y$. A single $k$ contributes at most
$$
 k^{-b}\frac{\varphi(N)}{NX}
 \sum_{m+n=X}\Lambda(m)\Lambda(n)\int_0^\infty W(rv)W((1-r)v)v^b\,dv .
$$
For $r\le1/2$ the inner integral is $\ll_{W,b}r^{-\delta}$, $\delta=1+b-p\in(0,1)$, by bounding the second factor by $O(v^{-p})$ and changing variables in the first. The part $m\le X^{3/4}$ of the weighted prime sum is $O_{W,b}(X^{1-(1-\delta)/4}\log^2 X)$. For $X^{3/4}\le m\le X/2$ on a dyadic interval $m\asymp M$ the unweighted $\Lambda$ convolution costs $O(MX/\varphi(X))$. Use the [upper-sieve proof in the dilation audit, §2](../audit-dilation.md) with interval length $O(M)$ and cutoff $M^{1/12}$. The residue counts still have error $O(\nu(d))$, the local factors still depend on $X$, and $\log M\asymp\log X$. Proper powers cost $O(\sqrt X\log^3 X)$. Summing the geometric weights $(X/M)^\delta$ against these bounds gives $O_{W,b}(X^2/\varphi(X))$ including the symmetric half. Thus the original integral is $\ll_{W,b}\sum k^{-b}k/\varphi(k)<\infty$. The same holds for $M_N$ by absolute Mellin inversion or scaling, and for $\chi I_N,\chi yw^2$ by Chebyshev. The bounds extend to three derivatives since $|\mathcal D^j W|\ll_W W$. These arguments give holomorphy for $0<\Re z<p$ and three integrations by parts prove the right estimate and boundedness on the closed substrip $[z_0,b]$ for each fixed $N$.

**Left line.** For $0<\Re z<1$ the Mellin transform of $M_N-yw^2$ equals $\widetilde F(z)\sum a_k k^{-z}$ with the Dirichlet series continued from $\Re z>1$. This follows by splitting at one and continuing the explicit integral $w^2/(z-1)$. By [GWX Proposition 2.1 and (3.11)–(3.13)](https://arxiv.org/html/2611.18825v1#S3.SS3), this equals the full signed model integral after summing all divisors and multiplying by $N^z/N$, up to the parity-imbalance terms and the added conductor-one term of size $N^{-1+o(1)}$ on the left after multiplication by $z(1+z)^2$. Here the inner measure is $dx/(2\pi)$. For $B_N-I_N$ the same measure and $N^z/N$ apply to the full signed logarithmic derivatives of the nonprincipal **induced** characters. This is Mellin convolution of the two normalized prime sums at scale $X=Ny$. Indeed the transform of $X^{-1/2}\sum_m\Lambda(m)\psi(m) W(m/X)$ at $s-1/2$ is $-W^*(s)Y_\psi(s)$, initially by absolute convergence and then by GRH. The product of transforms integrates along $t=1+z-s$. The difference between $E_N$ and $(B_N-I_N)-(M_N-yw^2)$ is $(1-\chi)(I_N-yw^2)$. Its left-line transform times $z(1+z)^2$ is $o(1)$ uniformly by three integrations by parts. For $1\le X\le2N$ the principal explicit formula bounds the difference and its three derivatives before the cutoff by $O_W((\sqrt X L+L^2)/N)$. For $X<1$ they cost $O_W(X/N)$ by the spatial power bound.

For completeness the following errors in the comparison of the inner integrals are uniform after multiplication by $z(1+z)^2$.

* Replacing all induced characters by primitive inducers costs $o(1)$. For $X\ge\sqrt N$ the normalized product change is $O_W(L^2/\sqrt X)$, including the derivatives, and integrates to $o(1)$ with $(X/N)^{-z_0}dX/X$. At $X\le\sqrt N$ bound the two signed averages separately. Primitive orthogonality majorizes the sum by
$$
 \frac1{NX}\sum_{q\mid N}\sum_{d\mid q}\varphi(d)
 \sum_{d\mid m+n}\Lambda(m)\Lambda(n)W(m/X)W(n/X).
$$
The induced full average uses only $d=N$ and the separate principal term. For $1\le X\le\sqrt N$ the inner sum is $\ll_W X^2L^2/d$. For each $m+n=jd$ the larger argument supplies $(1+jd/X)^{-p}$, the other sums to $O_W(X)$, and one sums $\log^2(2jd)(1+jd/X)^{-p}$ over $j$, splitting at $X/d$ or using the convergent power tail if $d>X$. For $X<1$ use $O_W(X^{2p}d^{-p}\log^2(2d))$ instead. These give $O_W(N^{-1+o(1)}X)$ for the normalized bounds at $X\le\sqrt N$, also for all three derivatives. They integrate to $o(1)$. This short-scale argument is needed because the ordinary absolute Euler-factor error is too large there.
* Removing $N/q>R$ costs $O_W(L^4\sum_{r\mid N,r>R}1/r)=L^{-1+o(1)}$ by the same Rankin bound as in the two-point calculation, using pointwise logarithmic derivatives under the rapidly decaying weights. The correction involving one derivative in (5) there costs $N^{-1+o(1)}$ on each full slice. For the term with $B_{q,e}(t)$ move $t$ to $1+\eta$, so $s$ has real part $\eta$. The determinant's sine is constant in this move, and $z$ absorbs its small value. Neither gamma argument reaches zero. Any near-zero gamma losses are polynomial in $L$, and the double-exponential weights absorb the exponential height factors uniformly. On the new line the progression sum for the single derivative is $O(L^2\tau(q))$ by summing $\log(m)m^{-1-\eta}$ over $m\equiv\pm1$ with $m=1$ absent. The opposite term uses the opposite move.
* Cutting either height at $T$ costs $O_W(L^4\exp(-0.8e^{-B}e^T))=o(1)$ uniformly in $u$, using the exact combined identity (5) before separating the two errors. The gamma exponentials and fixed polynomial losses, including $(1+z)^2$, fit inside the difference between the available $0.9$ and $0.8$ decay coefficients. This also covers $|u|>2T$ where the truncated section is zero.

These comparisons give (3). The factor $-2\pi$ follows from the two factors $2/N$ in the definitions of $U,D$ (a common normalization), the slice measure $dx/(2\pi)$, and the prefactor $-z/(8\pi^2)$ in the question.

## 3. Logarithmic cost

Put $g(u)=\log^+((1+u^2)|f_N(u)|/\epsilon)$. By (3), $|h_N(z_0+iu)|\le(C\epsilon+o(1))e^{g(u)}$. The left Poisson kernel of the strip at $\sigma$ is
$$
 P(v)=\frac{\sin(\pi(\sigma-z_0)/h)}{2h(\cosh(\pi v/h)-\cos(\pi(\sigma-z_0)/h))}.
$$
Its integral is $\lambda$ and maximum $\kappa$. Applying the strip maximum principle to $\log|h_N|$ gives the bound in (1) for $|h_N(\sigma+iv)|$ uniformly in $v$, since $\int g=J_N(\epsilon)$. This includes zeros by subharmonicity. The kernel follows by mapping the strip to a half-plane with the exponential. Mellin inversion of $-\mathcal D E_N$ divides $h_N$ by $(1+z)^2$, whose inverse has absolute integral $\pi/(1+\sigma)$ on that line. For $y\le1$ the cutoff vanishes, proving (1). The real residual in (1) uses the **full arithmetic data**, not an independently chosen spectral model. In particular (2) is a conditional exclusion of sparse errors and does not decide whether there are exceptional $N$.
