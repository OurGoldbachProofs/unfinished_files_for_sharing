## Verdict

The candidate is not valid as written. Section 8 omits the long-variable counts: its Fourier-tail bound incorrectly has \(M\mathcal S(D)\) rather than an absolute arithmetic bound of size \(x\). Section 9 also incorrectly declares the core’s logarithmic exponents independent of \(C_H\) and \(B_{\rm strip}\); retained twists introduce powers of \(H\), and endpoint smoothing introduces inverse powers of the strip width. The displayed proof of \(d_r^2\le d_{r^2}\) is unnecessary and should be removed.

The following repairs those issues without introducing another long-variable theorem.

## 1. Parameters and chart scale

Put
\[
\theta_*=\frac{599}{1000},\qquad
\Theta_{\rm loc}=\frac{\theta_*+3/5}{2}=\frac{1199}{2000}.
\]
Choose, successively,
\[
0<\zeta<\min\!\left\{\frac{a_*}{100},
\frac{1-\Theta_{\rm loc}}{20},
\frac{1-\frac32\Theta_{\rm loc}}{40}\right\},
\quad \sigma=\frac{\zeta}{2000},
\]
\[
0<\kappa<\min\!\left\{\kappa_*,\frac{\sigma}{200},
\frac1{2K_{\rm mom}}\right\},
\]
and
\[
0<k_0<\min\!\left\{\frac{\kappa}{4(1+\kappa)},
1-\frac{\theta_*}{\Theta_{\rm loc}}\right\}.
\]
Then
\[
\frac{\theta_*}{1-k_0}<\Theta_{\rm loc}<\frac35,\qquad
20\zeta+\Theta_{\rm loc}<1,\qquad
40\zeta+\frac32\Theta_{\rm loc}<1.
\]

After the Heath–Brown and dyadic decompositions there are at most \(6k\) slots. If their lower scales are \(U_i\), then the reconstructed product lies between \(x=\prod U_i\) and \(2^{6k}x\). Since the original product lies in \([X,X^+]\),
\[
2^{-6k}X\le x\le X^+,
\]
which implies the requested weaker bounds
\[
2^{-7k-1}X\le x\le 2^{6k-1}X^+.
\]
Thus
\[
cN^{1-k_0}\le x\le CN,\qquad c_0x\le N\le x^{1+\kappa}.
\]
Consequently \(\log x\asymp\log N\), and
\[
D_*\le N^{\theta_*}\ll x^{\theta_*/(1-k_0)}
       \le x^{\Theta_{\rm loc}}
\]
eventually. No \(x/N\) rescaling of the physical modulus is made.

With
\[
A_0=2^{6k_*+2}X^+,\qquad z=f(A_0),
\]
we have \(A_0\asymp x\), hence
\[
f(x)\le z\le x^{2/(\log\log x)^3}.
\]
In particular \(z<N^{a_*}\) eventually, so the common rough projector is harmless on the original prime variables. If \(L=\log\log x\), then
\[
y=z^{2\lfloor L^2\rfloor+1}\le x^{6/L}.
\]

## 2. Physical coefficients, moments, and pre-HB errors

The physical coefficient satisfies
\[
\sum_{q\le D}|\rho_N(q)|\ll D(\log x)^{C_q},\qquad
\sum_{q\le D}q^{1/2}|\rho_N(q)|\ll D^{3/2}(\log x)^{C_q},
\]
and
\[
\sum_{\substack{q\le D\\(q,N)=1}}\frac{|\rho_N(q)|}{\phi(q)}
\ll(\log x)^{C_q}.
\]
Here the support restriction \((q,N)=1\) is retained. The mean uses exactly one factor \(1/\phi(q)\).

For fixed \(K\ge2\), the elementary shifted-interval estimate is
\[
\sum_{n\in I}d_K(n)
 \ll_K |I|(\log 2U)^{K-1}
       +U^{1-1/K}(\log 2U)^{K-2},
 \qquad I\subset[1,U].
\]
Indeed, in every ordered \(K\)-factorization one factor is at most \(U^{1/K}\); summing over that factor and inducting on \(K\) gives the bound. For \(K=1\) use the interval length.

If \(J\subset[1,Cx]\), \(|a|\le Cx^{1+\kappa}\), and \(b\ne a\), then the shifted values form at most two intervals of length \(O(x)\) and upper endpoint \(O(x^{1+\kappa})\). Since \(\kappa\le1/(2K_{\rm mom})\),
\[
\sum_{n\in I}d_K(n)\ll_K x(\log x)^{K-1}
\qquad(K\le K_{\rm mom}).
\]
Use directly
\[
\tau(n)^m\le d_{2^m}(n)
\]
and Cauchy–Schwarz:
\[
\sum_{\substack{b\in J\\b\ne a}}\tau(b)^R\tau(|b-a|)^S
\le
\left(\sum_{b\in J}d_{2^{2R}}(b)\right)^{1/2}
\left(\sum_{b\in J}d_{2^{2S}}(|b-a|)\right)^{1/2}.
\]
This is
\[
\ll x(1+\log x)^{K_{\rm mom}-1},
\qquad
K_{\rm mom}=2^{2\max(R,S,1)}.
\]
No \(d_r^2\) inequality is required.

For \(b\ne N\),
\[
\sum_{\substack{q\le D_*\\(q,N)=1,\ q\mid b-N}}|\rho_N(q)|
\le(\log N)^B\sum_{q\mid |b-N|}d_{2^J}(q)
=(\log N)^B d_{2^J+1}(|b-N|).
\]
Collapsing any fixed labelled physical or HB chart to its complete product introduces only a fixed divisor power, so the mixed moment bounds its absolute congruence sum by \(x\log^{C_{\rm abs}}x\). The exact-mean side has no shifted divisor and is bounded by
\[
(\log x)^{C_q}\sum_{b\in J}d_C(b)\ll x\log^{C_{\rm abs}}x.
\]

At \(b=N\), handle the point before invoking the moment. The weighted labelled multiplicity is at most \(N^{o(1)}\), while every \(q\) divides \(b-N=0\). Hence its congruence cost is
\[
N^{o(1)}\sum_{q\le D_*}|\rho_N(q)|
\ll D_*N^{o(1)}.
\]
The mean cost is only \(N^{o(1)}\log^{C_q}N\).

The complete-product trim is supported below \(2N^{1-k_0}<N\). Applying the preceding absolute estimate on an interval of length \(O(N^{1-k_0})\), with shift \(N\ll N^{(1-k_0)(1+\kappa)}\), gives
\[
E_{\rm trim}\ll N^{1-k_0+o(1)}
\]
on both sides.

For a proper-power correction, a fixed labelled variable is \(p^r\), \(r\ge2\), \(p^r\ge cN^{a_*}\). Ignoring primality of the remaining variables gives
\[
\sum_{\substack{r\ge2\\p^r\ge cN^{a_*}}}
 \frac{N}{p^r}d_C(p^r)\log^C N
 \ll N^{1-a_*/2+o(1)}.
\]
For \(b\ne N\), the congruence divisor factor is \(N^\varepsilon\); choose \(\varepsilon<a_*/4\). The \(b=N\) contribution is included in the preceding separate estimate. Thus
\[
E_{\rm pre}\ll
N^{1-k_0+o(1)}+N^{1-a_*/2+o(1)}
+D_*N^{o(1)}
\ll N^{1-\eta_{\rm pre}+o(1)}
\]
for a fixed \(\eta_{\rm pre}>0\).

## 3. Exact HB identity and smooth chart

For each original group, with
\[
Z=(2R)^{1/3},\qquad \mu_Z=\mu1_{[1,Z]},
\]
the identity
\[
\Lambda(n)=\sum_{j=1}^3(-1)^{j-1}\binom3j
 \mu_Z^{*j}*1^{*(j-1)}*\log(n)
\]
is exact for \(n\le2R=Z^3\). The common rough parameter \(z\) was fixed before this expansion. Since
\[
Z_i=(2R_i)^{1/3}\le X^{1/3+\zeta/4},
\]
a selected no-forbidden-slot rectangle has every \(\mu_Z\)-slot below \(X^{3\zeta}\); hence all long slots are of the permitted \(1\)- or \(\log\)-type. No primality is imposed on convolution factors.

The factor \(1/\log n\) is retained as a smooth function of the reconstructed product. In logarithmic coordinates it is
\[
\frac1{\log n}=\frac1{\sum_i(\log U_i+u_i)},
\]
which is nonsingular because \(n\ge cN^{a_*}\). The HB \(\log\)-slot, binomial coefficients, dyadic constants and \(1/\log n\) contribute only fixed powers of \(\log x\).

Choose smooth coordinate cutoffs equal to one on the entire slot intervals and supported in fixed enlargements. If \(W_N\) is not already defined outside the physical rectangle, first extend it coordinatewise by a fixed smooth extension; its constants depend only on the dimension and derivative order. Multiplication by the cutoffs gives a compact smooth extension agreeing with the actual weight on the chart, without a sharp coupled boundary. Its norm
\[
D_w=\sum_{S\subseteq[s]}\|\partial_{2S}w\|_1
\]
is \(O(\log^{C_w}x)\), uniformly over charts.

For
\[
\widehat w(\xi)=\int w(u)e^{-2\pi i\xi\cdot u}\,du,
\]
integration by parts in precisely the coordinates with \(|\xi_i|>1\) gives
\[
\|\widehat w\|_1\ll_sD_w,\qquad
\int_{\|\xi\|_\infty>H}|\widehat w(\xi)|\,d\xi
\ll_s\frac{D_w}{H}.
\]
This is an \(L^1\)-Fourier estimate, not a frequency-count estimate.

The short coefficient satisfies
\[
\sum_m|\alpha_m|\ll M\log^{C_\alpha}x:
\]
each truncated Möbius factor has absolute sum at most its interval length, each \(1\)-slot contributes its length, and each \(\log\)-slot contributes its length times \(O(\log x)\). Convolution multiplies these \(\ell^1\)-norms, and the rough projector only decreases them.

For complex twists, a quantitative majorant is available. Since \(w\) is compactly supported,
\[
\|\nabla w\|_\infty\ll_sD_w.
\]
For a nonnegative mollifier \(\rho_\varepsilon\), choose
\(\varepsilon\ll \log^{-A}x/D_w\), and let \(\chi\ge1\) on the support. Then
\[
\psi=\rho_\varepsilon*|w|+\log^{-A}x\,\chi
\]
is smooth, nonnegative, and satisfies \(\psi\ge|w|\). Derivatives may be put on the mollifier:
\[
\|\partial^\alpha(\rho_\varepsilon*|w|)\|_1
\ll_{\alpha,s}\varepsilon^{-|\alpha|}\|w\|_1.
\]
Thus all majorant derivative norms remain polylogarithmic, with explicitly tracked exponents. There is no unquantified mollification error.

## 4. Fourier tail and core application

Fix the desired logarithmic accuracy \(A\). Let \(C_{\rm abs}\) be the absolute arithmetic exponent above. Choose first
\[
H=\log^{C_H}x,\qquad C_H>A+C_w+C_{\rm abs}+1.
\]
The omitted Fourier component is bounded directly, before separating short and long variables, by
\[
\frac{D_w}{H}
\left(x\log^{C_{\rm abs}}x+D_*\log^{C_{\rm abs}}x\right)
\ll x\log^{-A}x.
\]
Here the \(x\)-term covers both the congruence and exact-mean sums for \(b\ne N\), while the \(D_*\)-term is the separate \(b=N\) congruence cost. No core theorem is invoked beyond the retained range \(\|\xi\|_\infty\le H\).

Next choose endpoint strips
\[
\delta_{\rm strip}=\log^{-B_{\rm strip}}x
\]
large enough that their direct arithmetic mass is also \(O(x\log^{-A}x)\). Endpoint transition derivatives cost at worst fixed powers such as \(\delta_{\rm strip}^{-1}\) and \(\delta_{\rm strip}^{-2}\).

For a retained twist, the actual core norms satisfy
\[
\|g_\xi\|_1+\|g_\xi'\|_1
 \ll \log^{C_g}x\,(1+H)\delta_{\rm strip}^{-1},
\]
and
\[
\|g_\xi\|_1+\|g_\xi''\|_1
 \ll \log^{C_g}x\,(1+H)^2\delta_{\rm strip}^{-2},
\]
with \(C_g\) also including the quantitative majorant precision. These are the precise norm prerequisites supplied to the checked core. Its logarithmic exponents may depend on \(C_H,B_{\rm strip}\), and the majorant exponent; denote them by \(C_i(C_H,B_{\rm strip},C_g)\). No rescaling claim makes these derivatives free.

Apply the checked theorem only for retained twists and integrate against \(|\widehat w(\xi)|\,d\xi\). The Fourier mass is \(O(D_w)\), so there is no \(H^s\) factor. The resulting errors are
\[
\log^{C_1}x\bigl(MU\epsilon_x+My+MyD\bigr)
\]
and
\[
\log^{C_2}x\bigl(MUV\epsilon_x+M(U+V)y+My^2+My^2D^{3/2}\bigr),
\]
with the exponents now allowed to depend on the chosen derivative norms.

Using \(D\le x^{\Theta_{\rm loc}}\), \(M\le x^{20\zeta}\) or \(x^{40\zeta}\), and \(y\le x^{6/L}\), these are
\[
x\epsilon_x\log^{C_1}x
+x^{20\zeta+\Theta_{\rm loc}+o(1)}
\]
and
\[
x\epsilon_x\log^{C_2}x
+x^{1-\nu+o(1)}
+x^{40\zeta+\frac32\Theta_{\rm loc}+o(1)}.
\]
The stipulated
\[
\epsilon_x=\exp(-cL^2\log L)
\]
is faster than every fixed power of \(\log x\), so it absorbs the now-fixed exponents arising from \(H\), the strips and the majorants. Hence there is a fixed \(\delta_0>0\) such that both retained ranges contribute
\[
O\!\left(x\log^{-A}x+x^{1-\delta_0}\right).
\]

The retained residue remains
\[
Nm^{-1}\pmod q,
\qquad(q,N)=1,\quad(m,q)=1,
\]
and is primitive. Thus the supplied arbitrary-modulus Kloosterman bound applies exactly as in the checked core.

Therefore, for every fixed \(A>0\), uniformly for all allowed sufficiently large even \(N\), charts and \(1\le k\le k_*\),
\[
E_{\rm physical,1+2}
\ll N^{1-\eta}+N(\log N)^{-A}
\]
for some fixed \(\eta>0\). The threshold depends only on the fixed physical, derivative, moment, core and accuracy constants. No squarefree unfolding, sharp coupled mask, original-prime coincidence wall, or high-frequency core estimate is used.
