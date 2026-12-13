# Independent paper audit of the two-sign moment

**Pass for the stated statistic and constants.** One sentence proving the row corollary needs a harmless qualification for negative thresholds, supplied below. I used the four inputs with SHA-256 matching audit 32, including the [draft](signed-moment.md) at 5ca1eb91bd0f848db0a7dfa104ed977aa40947f47203297f702d690d63e14459. I also checked the [rational certificate](../../../C-complete-split-check.zh.md) at 5bac912999d362aa4372e75cd82a48905df6a38214498fb6aa3d209b7e8c5d57. This is a paper review with a numerical replay. It leaves the fixed-even prime problem open.

## 1. Keep the labels and the two exponents

Use [joint §1](../slopes/joint.md) throughout. In particular $N$ is any sufficiently large even integer, $I=[N/4,3N/4]$, $H=N/2$, $L=\log N$, $T=H/L$ and $G$ counts ordered prime representations in $I$ in units of $SH/L^2$. All errors with a star mean first the absolute limsup over even $N$ at fixed $a$, then $a\downarrow0$. The positive parameter $\lambda$ is fixed. No estimate here takes an arbitrary varying cutoff $a(N)$.

Each label $q$ is prime with $N^a<q\le N^{1/2-a}$ and $q\nmid N$. The full slope set consists of $(k,N)=1$ and $x=N-qk\in I$, so $k\asymp K_q=H/q$ is always greater than 1. Only the profile requires $qk$ squarefree with least prime $q$. The centering term acts on **all** these unit slopes, including those off profile support. An integer or a pair can reappear under different labels there. All squares sum over the original labels, with ordered $k\ne j$ inside each label. For $Y$ the reflected integers are composite by definition and both complements are composite by size. No distinctness of the prime factors of $k$ and $j$ across the two slopes is imposed.

The unreflected profile uses $\rho_w=1/4-a/2$, $55$ mark intervals $[u,v)$ of width $.001$ in $[.185,.240)$, $d_v=(1/2-v-a)/2$ and $\gamma=1/100$. Sum the contributions of **all** eligible marks before taking the positive and negative parts. The reflected weight $U$ keeps $\rho_U=1/4-a$, giving $e\le R_U^2\le N^{1/2-2a}$ when it is expanded. In particular the extra cuts do not consume this modulus budget.

## 2. Single-sided mass, including the prime subtraction

For $n=N-x$ the two complete measures before division by $T$ are $X(x)=1_{\mathbb P}(x)\log x/S$ and $D(n)1_{(n,N)=1}$. The [whole identities (3)–(6)](../../../C-complete-whole.zh.md) and [signed split §§2–4](../../../C-complete-split.zh.md) give mass $1/\rho_w+o_a(1)$ to $W$ and $t_a+o_a(1)$ to $\gamma V$ after normalization, in each measure. Indeed a mark prime exceeds $N^{d_v}$ and contributes $1/(p-1)$ before the sum over its bin, giving $\gamma\log(v/u)/d_v$ in the limit. A prime complement has $W=1,V=0$. Its two costs are $G+o_a(1)$ and $1+o_a(1)$ respectively. In the former, nonnegativity of $W$ first gives $G=O(1)$, so replacing $\log x/L$ with 1 costs $O(1/L)$. Any excluded prime dividing $N$ costs negligibly. This redoes the subtraction for unrestricted $G$, without requiring a low-count hypothesis.

For removal of a small prime the exponent budgets are $2\rho_w+a=1/2$ and $v+2d_v+a=1/2$, retaining the logarithmic denominator of the radii. The folded loss is $O(a)+o_a(1)$ for each nonnegative term in both measures. Larger prime squares occupy $O(N^{1-a})$ integers of weight $N^{o(1)}$. With least prime $>N^{1/2-a}$, only two large factors are possible and the profile is 1 without a mark. The two-root upper bound on the remaining prime and $N-qr$ costs $O(K_q/L)$ per such $q$ in the first measure, as does the prime upper bound in the model. Their prime reciprocal sum is $O(a)+o_a(1)$. On the surviving support $D(qk)/D(k)=1+O(N^{-a})$ and each $n$ has one least-prime label.

At fixed $a$ the rough support has mass $O_a(T)$ before the profile, by fixing all factors except the largest and summing the two-root bound or the model prime bound. Away from the mark ends the switch from $\log n$ to $L$ changes the bounded Lipschitz shapes by $O_a(1/L)$. A mark moved by that switch lies in a strip of width $O(1/L)$ in logarithmic coordinates. Fix that factor and free another prime, using the same upper bounds and a harmonic sum $O_a(1/L)$ in the strip. The separation strips of the split integral can be chosen with loss $O(a)$ as in the signed split. Thus $g_a$ can be used with the original definition even though the row sum itself has no spacing restriction.

Writing $m=\min(w,\gamma v)$ pointwise gives $w^+=w-m$, $w^-=\gamma v-m$. The integer model therefore gives $1/\rho_w-1-g_a$ and $t_a-g_a$ up to $o_*(1)$, including the loss of the strips. Each regularizer contributes $\sum K_q/(T L^2)=O_a(1/L)$. Since $1/\rho_w=4+O(a)$, this recovers
\[
 \mu_+=3-g_a+o_*(1),\quad \mu_-=t_a-g_a+o_*(1),\quad
 T^{-1}\sum_{q,k}(w^+_{qk}-w^-_{qk})X(x)=4-t_a-G+o_*(1).
\]
Only the difference in the last expression is evaluated.

## 3. Boxes and weighted convergence

I read the general profile statement with a uniform bound on the number of one-coordinate cuts and the within-piece Lipschitz constants for each fixed $a$. This holds for both profiles. Positive parts are 1-Lipschitz and the internal positive-part kinks require no boxes to be removed. Arbitrary complexity growing with $N$ would require an additional estimate.

In [joint (7)](../slopes/joint.md) let $\eta=L^{-F}$. If a coordinate cut at prime scale $P$ is touched, there are $O(P\eta+1)$ integer choices and $O(N/P)$ remaining products for each, using ordered unique factorization on the support. Here $P\gg N^a$ whenever the band is nonempty. This costs $O_a(N\eta+N^{1-a})$ per fixed cut. The product endpoints cost $O_a(N\eta+1)$ and close neighbors cost at most
\[
 \sum_{N^a\ll h\le N}(h\eta+1)N/h^2\ll N L\eta +N^{1-a}.
\]
These support counts also control the number of distinct reflected arguments under the least-prime labeling. For $M$ discarded points Cauchy gives at most $O_a(\sqrt{MN}L^{O(1)})$ with the $U$ weight, by the eighth moment of $\tau$. The freezing error is $O_a(\eta)$ pointwise on retained boxes. One can first choose $F$ for any target log saving and then pay the polynomial in $L$ number of boxes with stronger savings on each.

After dualization the phase remains on $q$. Take a prime $r$ in $k$ as the free factor, including when $k=r$. The remaining product has a unique decomposition in disjoint ordered intervals. Both lengths $X_1,X_2$ are $\gg N^a$ with product $\asymp N$. A common prime divisor of the product and $e$ costs at most $O(N/\ell)$ products for each $\ell\ge N^a$ and the principal-character coefficient summed over its multiples costs $L^{O(1)}/\ell$. For nonprincipal conductor $t$, write $e=tu$. The $u$-coprimality conditions separate, with coefficient bounded by $1/(\varphi(t)\varphi(u))$. The small conductors use Siegel–Walfisz on $r$ after deleting primes dividing $Nu$. For $t\asymp W$ above a high logarithmic power, the multiplicative large sieve and Cauchy give, apart from $L^{O(1)}/\varphi(u)$,
\[
 N/W+N/\sqrt{X_1}+N/\sqrt{X_2}+W\sqrt N.
\]
The last term is at most $N^{1-2a}$ and $\sum_u1/\varphi(u)\ll L$. For the additional $\tau(e)^4$, Cauchy uses the unweighted saving and the pointwise discrepancy $O(N/\varphi(e))$ from unique factorization. Hence (7) transfers independently to both signs. This step supplies absolute first moments over $q$, without a pointwise estimate at every $q$.

Suppress the sign, put $h=A/B_q$ with $A=A_q$, $b=B_q/T$, $D_0=X+Y=U\log x/S$, and use the unnormalized norm $\|f\|_b^2=\sum_q b_q|f_q|^2$. The following checks avoid any division by the smaller sign's total mass.
\[
 \|1-h\|_b^2\le \sum_q K_q/(T L^2)=o_a(1),\qquad
 \sum_q b_q\left|h_q\left(\frac{\sum_k X(x)}{V_q}-1\right)\right|
 =\frac1T\sum_q\frac{A_q}{V_q}\left|\sum_k X(x)-V_q\right|.
\]
Here $A_q/V_q$ is bounded and [joint (5)](../slopes/joint.md) gives any log saving. A uniform $O_a(L)$ bound on the row error upgrades this to norm convergence. For $U$, (7) similarly bounds the weighted first moment of the error of $(L/S)\sum wU/B_q$ from $C_N h_q$, $C_N=LQ/S$. The regularizer and the divisor expansion give a uniform polynomial in $L$ bound. For the full comparator [joint (8)](../slopes/joint.md) gives $(L/S) h_q\sum U/V_q=C_N h_q+o_a(1)$ uniformly, since the CRT error $O(N^{1/2-2a+o(1)})$ is below $K_q/L$ and the local density correction is $1/S$. Positivity permits replacing $L$ by $\log x$ at relative cost $O(1/L)$ in both nonnegative rows.

Thus $z(X)=r-1+o_{L^2(b)}(1)$ and $z(Y)=-z(X)+o_{L^2(b)}(1)$. Also $0\le r\le\sum wD_0/B_q$ and $C_N=4+O(a)+o_a(1)$, so the distance of $z(X)$ from $[-1,3]$ has norm $o_*(1)$. The masses and second moments are bounded in the iterated limit. Cauchy therefore permits projection in the first and second moments. Finally $|c|\ll_a1$, $D_0\le N^{o(1)}$ and $B_q\ge K_q/L^2$ give the diagonal loss per sign
\[
 \sum_q\frac{\sum_k c_{qk}^2D_0(x)^2}{T B_q}
 \ll_a N^{1/2-a+o(1)}/T=o_a(1).
\]

## 4. The two coefficients and the threshold

The signed linear sum $M=\sum b_q^+z_q^+-\sum b_q^-z_q^-$ equals $4-t_a-G-(\mu_+-\mu_-)+o_*(1)=1-G+o_*(1)$. The off-diagonal sum is $D_\lambda\sum b_q^\sigma(z_q^\sigma)^2/s_\sigma+o_*(1)$ by the preceding norm estimates. Applying Cauchy with factors $\sqrt{s_\sigma b_q^\sigma}$ and $\pm z_q^\sigma\sqrt{b_q^\sigma/s_\sigma}$ gives the lower bound $M^2-o_*(1)$. No cross-color quadratic term is present. On $[-1,3]$ the chord bound is $z^2\le2z+3$. For the reversed sign the maximum of $z^2/\lambda+2z$ is $9/\lambda+6$, attained at 3. This gives precisely
\[
 (1-G)^2-o_*(1)\le\mathcal J_\lambda(Y)
 \le D_\lambda[3\mu_++(6+9/\lambda)\mu_-+2(1-G)]+o_*(1).
\]

For the row corollary let $E_d$ count the $b^\sigma$ mass of labels with signed value $z^+>d$ or $-z^->d$ in the corresponding sign. For $d<3$ the estimate valid for **all real** such $d$ is
\[
 M\le dD_1+(3-d)E_d+o_*(1).
\]
Indeed the signed value is at most $d$ on the complement and at most 3 up to the integrable excess on $E_d$. The draft's $3+d$ is a relaxation for $d\ge0$. Negative thresholds also follow from the case $d=0$ by monotonicity. A fixed positive gap on a central miss forces positive mass of the union of the signed labels. The conclusion allows different primes or a single sign.

## 5. Rational calculation and comparison

I reran the original certificate with Python's standard library and obtained **PASS 513274 18161549**. The truncated overlap uses the number of all marks as the divisor of the available $w$ mass, so the integral is a lower bound even for multiply marked products. I used only the weaker original interval $.016\le t_0\le .0182$ and $\liminf g_a\ge .75t_0+.000513$. No convergence of $g_a$ is needed. In every limiting pair $0\le g\le t$ by nonnegativity of the second mass. For $G=0,\lambda=3/2$ the two factors are positive and decreasing in $g$. After substitution their product is
\[
 P(t)=(3-.375t-.0012825)(11+.75t-.007695).
\]
The derivative at $.016$ is $-1.88207625$ and $P''=-.5625$. Exact rational endpoint calculations give

| $t$ | $g$ at the envelope | $P(t)$ | $3+t-2g$ |
|---|---|---|---|
| $.016$ | $.012513$ | $32.9327761488375$ | $2.990974$ |
| $.0182$ | $.014163$ | $32.9286342198375$ | $2.989874$ |

The slack below $32.933$ is at least $.0002238511625$ in the limiting upper bound. Also $.33433\cdot2.990974=.99997233742$. Hence for every sufficiently small fixed $a$ and all sufficiently large even $N$ depending on $a$, a central miss implies the asserted upper bound and the positive-mass test at $.33433$. The lower bound is $1-o_*(1)$. The numerical margin on the row test is separate from the margin on the quadratic test.

The original [one-color statistic](../slopes/joint.md) has denominator $B B_q$ and bounds $1/9-o_*(1)$ and $11/3+o_*(1)$ on a miss. If the positive profile is set equal to that original profile and the negative profile to zero, the negative centered coefficients vanish and the new statistic is exactly $D_\lambda(B/T)J(Y)$, with $D_\lambda=B/T+\lambda\sum K_q/(T L^2)$. Its factor tends to 9 in the iterated limit. The actual signed construction changes the profile as well as this normalization. The comparison of 33 with 32.933 concerns the ratio of the respective moment bounds. It does not improve the old bound on $J(Y)$. The [split paper's](../../../C-complete-split.zh.md) $J(B,C)$ instead counts two factorized integers summing to $N$. Its full-box alternatives and the earlier single-sided $1.33356$ and $1.334$ or $.4$ thresholds retain their own labels and quantifiers. No exclusion of all misses follows here.
