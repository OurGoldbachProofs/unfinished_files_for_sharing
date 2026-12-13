# Audit of the growing Mellin window and frequency thresholds

Reviewed by **Astra** (lean_check), 12 December 2026. Independent paper review under audit-13. No Lean execution. I verified the three input SHA-256 values at review time.

| Input | SHA-256 |
| --- | --- |
| [Moving-window note](c3-moving.md) | 9a26eb3e26542674c5f9a767b72c4bd4375cabe5aaadf52dcfaca4dd5e668f2c |
| [Adaptive budget](../ratios/adaptive-budget.md) | 5b2581c03cfddf335fea1e644535d921285628994cee4e493161461c3e2ab54a |
| [One-sided Fourier inequality](../tasks/01-单边频率估计.zh.md) | 7a24877b8d0de78286db68156678fb6e6bbdcab713eba8d16e584ba6143fff41 |

**Verdict.** I find the frozen thresholds $20/9$ and $20/27$ correct under the stated primitive GRH input including RH, using the uniform upper sieve. I also checked the coordinator's follow-up deduction in §7. It improves the measure lower bound to $10/9$ for the same observable. The conclusions are necessary conditions along a sequence of even integers without a two-prime representation. No upper bound ruling out such a sequence is established.

Throughout this review $B=\ell=\log L$, $L=\log N$, $b=e^{-B}=1/L$, $a=1/2$, $\eta=1/L$, $\alpha=2/L$ and $T=B+\log(100\ell)$. Implied constants below are independent of $B,N$ unless dependence on a fixed derivative order or a fixed numerical strip is indicated. The earlier [adaptive audit](../audit-adaptive.md) supplies algebraic identities. Its fixed-window constants are not invoked as uniform estimates.

## 1. Exact center and limiting profile

For $h_B(t)=e^{-b\cosh(2t)}$ the integral of $|h_B-1_{[-B/2,B/2]}|$ is bounded independently of $B$. Inside the interval integrate $b\cosh(2t)$. Outside use $b\cosh(2t)\ge e^{2|t|-B}/2$. Hence
$$
 g_B(y)=\frac{\sin(By/2)}{\pi y}+O(1),\qquad
 M_B(1/2)=\frac{B+O(1)}{2\pi}.
$$
The second formula follows from the moment integral in §3 below. Define $w_B(t)=B^{-1}W(1/2+t/B)$ using zero extension. For bounded $t$, $y=\log(1+2t/B)$ gives $By/2=t+O(B^{-1})$. In $W$ the denominator $aM_B(1/2)=(B+O(1))/(4\pi)$ then gives
$$
 w_B(t)\longrightarrow f(t)=\frac1\pi\left(\frac{\sin t}{t}\right)^2.
$$
This uses the exact center. An unspecified $O(1/B)$ change of center could translate the limiting profile by a nonvanishing amount.

Near $v=1/2$ use $|g_B(y)|\ll\min(B,|y|^{-1})$ since $\int |h'_B|\le2$. Away from that neighborhood translate the contour by $0.77$ in the decaying direction and integrate by parts once. The derivative integral there is bounded independently of $B$ because
$$
 \int b\cosh(2t)e^{-b\cos(1.54)\cosh(2t)}dt\ll1
$$
by $r=b\sinh(2t)$. Thus $|g_B(y)|\ll e^{-0.77|y|}/|y|$ there. This gives $W(v)\ll B^{-1}\min(v^{1.04},v^{-2.04})$ away from the center and $\|W\|_\infty\ll B$. In particular $w_B(t)\ll(1+t^2)^{-1}$ globally, including near the left endpoint of its support.

Direct substitution gives $B^{-1}F(1+t/B)=(w_B*w_B)(t)$. The bound by $O((1+t^2)^{-1})$ follows by splitting according to which convolution argument has modulus at least $|t|/2$. Dominated convergence gives the profile $H_0=f*f$. With Fourier phase $e^{-iut}$, $\widehat f(u)=(1-|u|/2)_+$. Consequently
$$
 H_0(0)=\frac{1}{2\pi}\int_{-2}^2(1-|u|/2)^2du=\frac{2}{3\pi},
 \qquad
 \int_0^\infty H_0(t)^2dt
 =\frac{1}{4\pi}\int_{-2}^2(1-|u|/2)^4du=\frac{1}{5\pi}.
$$
The second formula uses evenness and the positive half-line. Substitution $t=B(e^\tau-1)$ gives
$$
 \frac1B\int_0^\infty e^{2\alpha\tau}F(e^\tau)^2d\tau
 =\int_0^\infty (w_B*w_B)(t)^2(1+t/B)^{2\alpha-1}dt .
$$
The last factor is bounded by one for large $N$ and tends to one at each fixed $t$. Both constants in (2) follow.

## 2. Arithmetic size on a miss

For $k\ge2$, or for the extra dilation by two including $k=1$, one scaled coordinate is at least one. The large-coordinate bound contributes $B^{-1}$ and the other coordinate costs at most $O(B)$. After the dilation prefactor the product is $O(e^{-1.04\tau}k^{-2.04})$ with an absolute constant. The [uniform sieve calculation](../audit-dilation.md) gives
$$
 \frac{\varphi(N)}{N^2}\sum_{m+n=kN}\Lambda(m)\Lambda(n)
 \ll k\frac{k}{\varphi(k)} .
$$
For the model the integration length is $k$ before scaling and $a_k\ll k/\varphi(k)$. Both resulting majorants sum absolutely with the same exponential decay. In the remaining undilated target on a miss, at least one entry counted by the von Mangoldt product is a proper power. There are $O(\sqrt N L)$ such choices and the two logarithms cost $O(L^2)$. For $\tau\le\log2$ this costs $O(B^2N^{-1/2}L^3)$. Above $\log2$ the large-coordinate estimate applies there too. Since $\alpha\to0$ the exponent $-0.9$ in (3) is valid eventually. The leading term is negative, $-a_1 e^{\alpha\tau}F(e^\tau)$, where $a_1$ is bounded above and below by positive absolute constants. No first moment of $W$ has been used.

## 3. Uniform Mellin and gamma envelopes

One has
$$
 W^*(s)=a^{s-1}\frac{M_B(s-1/2)}{M_B(1/2)},\qquad
 M_B(c)=\frac1{2\pi}K_0(2b\cos c),\quad |\Re c|<\pi/2 .
$$
The moment formula follows first on the real interval by Fourier convolution of the shifted $h_B$ factors and then by holomorphy. At fixed real $c=1/2$ the integral for $K_0$ differs from $B$ by $O(1)$ before the factor $1/(2\pi)$, by comparison with $1_{[0,B]}$. In particular $W^*(1)=1$. For $s=\sigma+ix$, $0\le\sigma\le1.02$, the real part of the Bessel argument is at least $\cos(0.52)e^{|x|-B}$. For argument real part $r\ge1$ the integral is $O(e^{-r}/\sqrt r)$ by $\cosh t\ge1+t^2/2$. For $0<r<1$ it is $O(1+|\log r|)$ by splitting at $\log(2/r)$. Division by $M_B(1/2)\asymp B$ gives uniformly
$$
 |W^*(\sigma+ix)|\ll e^{-0.8e^{|x|-B}} .
$$
For fixed derivatives of $g_B$ the translated contour inserts only fixed powers of $t\pm0.77i$, with absolute integral $O_j((1+B)^{j+1})$ against the shifted decaying exponential. The bounds for each fixed logarithmic derivative of $W$ therefore have factors polynomial in $1+B$ times $\min(v^{1.04},v^{-2.04})$. Writing the convolution on $[0,1]$ and splitting it at $1/2$ gives $O_j((1+B)^{C_j}\min(v^{3.08},v^{-2.04}))$ for the fixed radial derivatives of $F$. Repeated Mellin integration by parts yields the needed rapid decay on $0\le\Re z\le1.02$ with polynomial losses in $1+B$.

For the gamma estimates it is useful to set
$$
 R_{c,A}(v)=(1+|v|)^A e^{\pi |v|/2} e^{-c e^{|v|-B}}
$$
for fixed $c>0$, $A\ge0$. Translating $|v|$ by $B$ shows
$$
 \|R_{c,A}\|_1+\|R_{c,A}\|_\infty\ll_{c,A}(1+B)^A e^{\pi B/2}=L^{\pi/2+o(1)} .
$$
The residual function of $|v|-B$ is integrable at both ends. A product at $x,u-x$ therefore costs at most $L^{\pi+o(1)}$ after $x$ integration, in either $L^1(du)$ or $L^\infty(du)$ by the convolution inequalities. Without the gamma exponential the corresponding losses are polynomial in $1+B$.

## 4. Correction at fixed frequency and the hard cutoff

First use the exact [two-point identity (5)](../ratios/small-box.md). In the term with $B_{q,e}(t)$ treat the already computed partial derivative $\partial_s H_e$ as a function of $s,t$, then substitute $s=1+z-t$ with fixed $z=2/L+iu$. The integration in $x$ is over the full section. Move the $t$ contour from real part $1/2+1/L$ to $1+1/L$. The real part of $s$ decreases to $1/L$. The logarithmic derivative in this term belongs to $t$ alone, where GRH excludes poles and every primitive character has conductor $q>1$. No logarithmic derivative is carried by $s$ across the critical line in this correction.

For $r=s,t$ the gamma factor is
$$
 X_{1,e}(1-r)=\pi^{1/2-r}\Gamma((r+e)/2)\,\Gamma((1-r+e)/2)^{-1}.
$$
At $t=1$ the even reciprocal gamma has a simple zero. Its derivative is finite, including if the gamma product is differentiated before evaluation. At the other endpoint the possible even pole at $s=0$ stays at distance at least $1/L$. The determinant
$$
 d=-4(2\pi)^{-1-z}\Gamma(s)\Gamma(t)\sin(\pi z/2)
$$
has no zero along the move. Its reciprocal sine costs at most $O(L)$ and the gamma factors and their derivatives are bounded by powers of $L$ and height polynomials apart from the exponential envelope of §3. For each fixed $u$ the horizontal sides vanish by that Mellin decay. The opposite correction is identical after interchanging $s,t$.

On the new $t$ line, primitive orthogonality with parity yields progressions $\pm1\bmod d'$, $d'\mid q$, excluding $m=1$. For each progression the bound after multiplying by $\varphi(d')$ is
$$
 \ll (d')^{-1/L}\big(L\log(2d')+L^2\big)\ll L^2 .
$$
Indeed the $j$th term has size controlled by $(jd')^{-1-1/L}\log(2jd')$ up to a fixed factor, with $d'=1,2$ covered by the same summation starting above one. This proves $|B_{q,e}(t)|\ll L^2\tau_0(q)$. Since $\sum_{q\mid N}\tau_0(q)\le\tau_0(N)^2=N^{o(1)}$, §3 and the normalization $4/N$ give $N^{-1+o(1)}$ for the full correction section in both norms. The multiplier $1-2^{-z}$ is bounded by two.

On the original lines, the unit zero count and local expansion give a pointwise bound $O(L(L+\log(3+|v|)))$ on each logarithmic derivative, and a unit-interval integral $O((L+\log(3+|v|))\ell)$ with adjusted endpoints. The latter follows by integrating each local singularity against $(\eta^2+(v-\gamma)^2)^{-1/2}$ with multiplicity. The normalized model is $O(L^{2+o(1)}(1+|x|+|u-x|)^A)$ by the Euler-product estimates of the two-point calculation, independent of this window. The original-line correction costs at most $L^4$ times a fixed polynomial and $e^{\pi(|x|+|u-x|)/2}$, from one logarithmic derivative, the differentiated conductor or gamma factor, and the inverse determinant. The same envelope bounds the two other parts.

Outside the square, extract $e^{-0.5e^{T-B}}=L^{-50}$ from one of the transforms. With the remaining $c=0.3$ envelope, §3 gives
$$
 \|f_N^\infty-f_N\|_1+\|f_N^\infty-f_N\|_\infty
 \ll L^{-50+4+\pi+o(1)} .
$$
This holds for each of the three parts separately. In particular the short correction is small after integrating the full complex section and subtracting its omitted tail. Moving the cut section as though it were an infinite line would require endpoint integrals.

For the signed actual product in the short box one factor has supremum $O(L^2)$ and the other has integral $\ll (1+T)L\ell$. The normalized character count is at most a fixed constant. The model costs at most $L^{2+o(1)}$ after section integration. The small correction just proved and $1+u^2\le1+4T^2=L^{o(1)}$ on the support give (4) of the frozen note.

## 5. Positive-time transfer with all growing losses accounted for

Use $u=x+y$ with Jacobian one. The factor $1/(8\pi^2)$ in $f_N$ combines with $2/N$ in (5) of the two-point identity to give $1/(N(2\pi)^2)$ for the signed actual and explicit integrals. At $X=Ne^{-\tau}$,
$$
 N^z e^{-iu\tau}(1-2^{-z})=e^{\alpha\tau}\big(X^z-(X/2)^z\big).
$$
In arithmetic variables this means the difference of two products normalized at $X$ and $X/2$, each with outer factor $1/N$. The additive convolution carries $F(e^\tau k)-F(2e^\tau k)$ without an additional factor two. This checks the coefficients of both $\mathscr D$ and $\mathscr P$. The correction over the full section in §4 contributes $N^{-1+o(1)}$ uniformly on the finite time range since $|N^{\alpha+iu}|=e^2$.

* For the conductor cutoff use $\sigma=\log\ell/(2\ell)$. Then $R^{-\sigma}=L^{-5}$ and the logarithm of the remaining Rankin product is $O(\sqrt\ell\log\ell)=o(\ell)$ by splitting at $p=L$. Thus $\sum_{r\mid N,\ r>R}1/r\ll L^{-5+o(1)}$. On the original lines each nonprincipal normalized transform at a scale at most $N$ costs $O(L\ell(1+B)^C)=L^{1+o(1)}$ by the unit-interval estimate and the Mellin envelope without gamma growth. Explicit model factors cost $L^{2+o(1)}$ after integration. The conductor errors are therefore $O(L^{-3+o(1)})$.
* For $0\le\tau\le L/2$, both scales are at least $\sqrt N/2$ and $e^{\alpha\tau}\le e$. Summing deleted prime powers geometrically now costs at most $(1+B)^C L/\sqrt X$ per normalized transform. The principal character at $X$ contributes $\sqrt X+O(L^{1+o(1)})$ by the same line shift for zeta and the deleted factors. Its residue uses precisely $W^*(1)=1$. Thus the retained actual term is $e^{\alpha\tau}\mathscr D(\tau)-e^{(\alpha-1)\tau}/2+O(L^{-3+o(1)})$.
* For $L/2\le\tau\le L^2$ shift the retained actual double derivatives to real parts $1.005$ in both variables. The progression $m+n=jd'$ on that line gives $O((d')^{-0.005}\log(2d'))=O(1)$ after summing $j$ and multiplying by $\varphi(d')$, by splitting at $m=n$. Hence the actual contribution is at most $(1+B)^C N^{-1+o(1)}e^{\alpha\tau}(Ne^{-\tau})^{1.01}\le N^{-0.495+o(1)}$. Here $e^{\alpha\tau}\mathscr D(\tau)$ and the principal term are also exponentially small by the spatial tail since $\tau>\log2$ eventually.
* For the explicit term on the finite range, bound the discarded conductors and the parity discrepancies on the original lines where the phase has modulus one. No factor $e^{\alpha\tau}$ multiplies these errors. In the completed model the multiplier is $(1-2^{-z})e^{(\alpha-z)\tau}$. The conductor-one subtraction has residue $e^{(\alpha-1)\tau}/2$ since $\widetilde F(1)=W^*(1)^2=1$. Its new $1/4$-line costs $(1+B)^C N^{-3/4}e^{-(1/4-\alpha)\tau}$ by §3. The explicit term before subtraction is thus $e^{\alpha\tau}\mathscr P(\tau)-e^{(\alpha-1)\tau}/2+O(L^{-3+o(1)})$. The principal residues cancel.
* For $\tau>L^2$, use the exact identity on both lines moved to real parts $1/2+2/L$. The phase now has modulus $e^{-2\tau/L}$, $|N^z|=e^4$, and $0<\Re z<1$ throughout the move. The full gamma cost in §3 is polynomial in $L$. This proves $|g(\tau)|\ll L^C e^{-2\tau/L}$ and squared tail $O(L^{2C+1}e^{-4L})$.

The resulting uniform $L^{-3+o(1)}$ error on $[0,L^2]$ contributes at most $L^{-2+o(1)}$ to the positive-time norm. No fixed-$B$ remainder is needed.

## 6. Frozen constants

On misses write $g(\tau)=-a_1 e^{\alpha\tau}F(e^\tau)+r(\tau)$ for $\tau\ge0$. The preceding bounds give $r(0)=O(1)$ and $\|r\|_2=O(1)$, since the off-target envelope is exponentially integrable and the proper-power error tends to zero. The cross term in the squared norm is $O(\sqrt B)$. Using §1 and $a_1\gg1$ gives
$$
 |g(0)|=a_1B(2/(3\pi)+o(1)),\qquad
 \|g\|_{L^2(0,\infty)}^2=a_1^2 B(1/(5\pi)+o(1)).
$$
The one-sided Fourier inequality uses $N^{\alpha+iu}f_N^\infty(u)$, which is integrable by §4. The logarithmic damping $h$ is chosen from $f_N$, is bounded for each $N$, and vanishes outside $[-2T,2T]$. The damped integral is at most $e^2(\pi+\|f_N^\infty-f_N\|_1)=e^2\pi+o(1)$. Therefore
$$
 \liminf \frac{\int h}{B}
 \ge \pi\frac{(2/(3\pi))^2}{1/(5\pi)}=\frac{20}{9}.
$$
Since $h\le(3+o(1))\ell$ and $B=\ell$, this yields $\liminf |E_N|\ge20/27$ as written. The measure is in $du$ and refers to both signs of the frequency.

## 7. Additional consequence proposed by the coordinator and checked here

The stronger estimate $\liminf |E_N|\ge10/9$ follows for the same data. First,
$$
 \int_{\mathbb R}(1+u^2)|f_N(u)|\,du\le L^{2+o(1)} .
$$
For the actual two-derivative portion insert the exact parity identity and take absolute values inside the square. The change $u=x+y$ separates the bounds into two unit-interval sums. Each factor costs $O((1+T)L\ell)$, and the squared weight loss is at most $1+4T^2$. Hence this portion is $\ll (1+4T^2)((1+T)L\ell)^2=L^{2+o(1)}$ after normalized summation. The explicit portion has pointwise size $L^{2+o(1)}$ in the square and the area and weight are $L^{o(1)}$. For the correction first perform the full complex $x$ integration at fixed $u$, shift as in §4, and subtract the omitted tails. Its weighted cost is at most
$$
 (1+4T^2)\left(N^{-1+o(1)}+L^{-50+4+\pi+o(1)}\right)=o(1).
$$
Taking absolute values of the original unintegrated correction before the shift would lose this saving.

Let $m=|E_N|$. On misses $m>0$ eventually by §6. Jensen on $E_N$ gives
$$
 \int h\le m\log\left(\frac{\int_{E_N}(1+u^2)|f_N(u)|\,du}{m}\right)
 \le m(2+o(1))\ell-m\log m
 \le m(2+o(1))\ell+1/e.
$$
This last inequality works for arbitrary $m>0$. No boundedness assumption on the sequence of measures is required. Combining with §6 gives
$$
 \boxed{\displaystyle \liminf_{\mathrm{misses}} |E_N|\ge\frac{10}{9}.}
$$
The fixed Fourier normalizations, the factor $e^2$, the singular series coefficient and all powers of $1+T$ leave this constant unchanged. This extra deduction is outside the frozen text. It still requires a separate upper bound to yield an exclusion.

Signed at paper level by **Astra, lean_check**.
