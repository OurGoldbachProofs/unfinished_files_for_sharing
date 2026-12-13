## Conditional audit

I accept the returned polynomial RP only as the stated premise; I do not derive it. Write \(A=|\mathfrak a|\), \(D=D_b\), and reserve \(B,B_\nu\) for the beta norms. Thus \(D_*=UR\) below is a comparison length, not a beta mass. Fixed constants from rough-range endpoints and nonempty dyads are retained.

### 1. Per-mode factor ledger

At fixed genuine \(\nu\mid A^\infty\) and fixed \(z\), the two cusp signs have the same positive measures. The positive and negative \(n\)-branches are treated separately, with residuals \(e(\mp n/z)\); no sign cancellation is used. The scalar \(C\sqrt z\) contributes \(C^2z\) after squaring.

For the regular part,
\[
Y_0^2=\frac{16\pi^2APY}{C^2Z}
      \asymp\frac{T_0}{Z},\qquad
T_0=\frac{APY}{C^2}.
\]
On a nonempty mode dyad, \(\#I\ll P\), including a singleton interval. Hence the effective Bessel denominator and interval mass give
\[
\frac{C^2Z\,\#I}{1+Y_0^2}
 \ll \frac{PC^2Z}{Z+T_0}
 =P_0
 =\frac{PC^4Z}{APY+C^2Z}.
\]
This remains valid for small or large \(Y_0\), and for a genuine last \(Y_0\)-dyad of size comparable to \(1/2\). The factor \(1+|\log Y_0|\) is \(x^{o(1)}\). The remaining regular factors have \(u_0=L/z\), \(v_0=P/z\); the quoted elementary inequality bounds them by the nonnegative alternatives encoded in RP.

The positive sliced packet contributes
\[
(A\nu)^{\vartheta+2\varepsilon}
\]
after squaring, relabelled as \(x^\varepsilon(A\nu)^\vartheta\). Slicing is performed before any \(\nu\)-dependent weight, and
\[
\|b_{\nu,z}\|_2^2\le \|\beta(\nu\,\cdot,z)\|_2^2.
\]
The condition \((n,A)=1\) and \(K_{\rm old}=1\) are retained. The number of nonempty slices is only \(x^{o(1)}\).

For the exceptional part, the \(n\)-norm is used with the permitted \(X_0^\tau\)-weight, while the already-\((z,j)\)-summed \(m\)-norm is used in one Cauchy step only. Thus its level-average norm is not squared a second time. Poisson restoration contributes \(D/C\) exactly once. The factor \(A\nu\) may cancel only in the exceptional continuation comparison; it is not cancelled from either term in the \(\nu\)-summed brace.

The resulting ledger is precisely the three nonnegative pieces
\[
\begin{aligned}
& (A\nu)^\vartheta
 C(Y/\nu+Z)(C+DZ)B_\nu^2,\qquad
 (A\nu)^\vartheta AYZB_\nu^2,\\
& C(CD\sqrt Z)^{2\vartheta}(Y+Z)^{1-\vartheta}
 (C+DZ)^{1-2\vartheta}B^2,\qquad
 D^2YZB^2,
\end{aligned}
\]
with the last term the separate \(m=0\) term. For the beta masses,
\[
B_\nu^2\ll x^\varepsilon\frac{1+H/S_1}{\nu}(HS_1)^2F,
\]
and the \(\nu=1\) instance bounds \(B^2\). Moreover
\[
\sum_{\nu\mid A^\infty}\nu^{\vartheta-1}
=\prod_{p\mid A}(1-p^{-(1-\vartheta)})^{-1}
\le \zeta(1-\vartheta)=O(1),
\]
uniformly in polynomially bounded \(A\). Thus no positive subpower is charged per integer summand.

Let \(c\) be the fixed continuation exponent. I do not assume \(c=1\). The precise remaining join premise is, for example, \(c\le10\); then choose
\[
\delta=\frac{\sigma}{10000}.
\]
If the component proof produces another fixed \(c\), replace \(10\) accordingly. The continuation loss is applied only to nonzero-mode terms, never to \(m=0\).

### 2. Actual dyad envelopes

Put \(s_+=\max(s_1,s_2)\) and \(s_-=\min(s_1,s_2)\). The actual factorizations give
\[
R\asymp\frac{Q_3s_+}{d},\qquad
S\asymp\frac{Q_2}{s_-}.
\]
Since \(s_+\le d\) and \(s_-\ge1\),
\[
R^2S\ll Q_3^2Q_2,\quad
R^2S^5\ll Q_3^2Q_2^5,\quad
R^{2+2\vartheta}S^{5-2\vartheta}
 \ll Q_3^{2+2\vartheta}Q_2^{5-2\vartheta}.
\]
Consequently, with endpoint constants,
\[
D_0\ll x^{-8\sigma},\qquad D_1,D_2\ll x^{-15\sigma}.
\]
Also \(D_*^2=(UR)^2\ll U^2Q_3^2\ll x^{1-8\sigma}<x\) eventually.

Using \(F\ll U/Q\), \(D_{\rm sm}\le y_{\rm sm}^2\), \(R_{\rm prod}\ll RS\), and \(S_1\le S\),
\[
Y\ll FHS_1
 \ll x^{o(1)}\frac{UR^2S^3}{V}=x^{o(1)}Y_*.
\]
Likewise
\[
Z\asymp S_1^2\ll S^2=Z_*,\quad
D\ll UR_1\ll D_*,\quad
C\ll UR_2S_2\ll C_*.
\]

For the physical \(H\), set \(H_0=QR^2S^2/V\). Then
\[
\frac H{H_0}\ll D_{\rm sm}(\log x)^5
 \left(\frac{R_{\rm prod}}{RS}\right)^2=x^{o(1)}.
\]
The correct unequal-factor ratio is
\[
\frac S{S_1}\asymp\frac{s_1}{s_-},
\]
not \(s_+/s_1\). Since
\[
\frac{s_1}{s_-}\le\frac{s_+}{s_-}\le\frac{y_{\rm sm}^2}{d},
\]
it is still subpower. Therefore
\[
\frac H{S_1}
 \ll x^{o(1)}\frac QU D_0\frac S{S_1}
 \ll x^{-9\sigma+o(1)}<1.
\]

All exponents in RP are positive. If a nonempty \(S\)-dyad has \(S\ge c_S>0\), rather than \(S\ge1\), then
\[
C_*+D_*Z_*\ll D_*Z_*,
\]
with a fixed constant depending only on \(c_S\). Also \(Y_*/Z_*=D_0\ll1\). Hence monotone replacement gives
\[
\begin{aligned}
\mathcal J_{\ne0}^2\ll x^{c\delta+\varepsilon+o(1)}
(1+H/S_1)M_0^2\{&
A^\vartheta C_*D_*Z_*^2+A^{1+\vartheta}Y_*Z_*\\
&+C_*^{1+2\vartheta}D_*Z_*^{2-2\vartheta}\},
\end{aligned}
\]
while the \(m=0\) term is
\[
\mathcal J_0^2\ll x^{\varepsilon+o(1)}
(1+H/S_1)M_0^2D_*^2Y_*Z_*.
\]

### 3. Fourth-power normalizer and monomial table

The true coefficient prefactor satisfies
\[
\frac{A_{\rm out}^4}{(U^2/Q)^4}
=\frac1{U^4d^2R_1^2R_2^2S_1^4S_2^2}.
\]
Relative to \(1/(U^4R^4S^6)\), its ratio is
\[
\Lambda_N\asymp
\begin{cases}
(s_1/s_2)^6/d^2,&s_1\ge s_2,\\
(s_2/s_1)^4/d^2,&s_1\le s_2.
\end{cases}
\]
The constraints \(d/y_{\rm sm}\le s_i\le\min(d,y_{\rm sm})\) imply
\[
\Lambda_N\ll y_{\rm sm}^4.
\]
This is attained at the crossed admissible endpoint
\[
d\asymp y_{\rm sm},\quad
(s_1,t_1)\asymp(y_{\rm sm},1),\quad
(s_2,t_2)\asymp(1,y_{\rm sm}),
\]
not at \(d\asymp y_{\rm sm}^2\).

Since
\[
\frac{(1+H/S_1)(HS_1)^2F}{(H_0S)^2(U/Q)}
\ll x^{o(1)}(1+H/S_1)(S_1/S)^2=x^{o(1)},
\]
the complete scalar is
\[
x^{o(1)}y_{\rm sm}^4\frac{Q}{U^3V^2}.
\]

The four exact ratios are
\[
\begin{array}{c|c}
\text{monomial}&\text{ratio}\\ \hline
A^\vartheta C_*D_*Z_*^2&D_1\\
A^{1+\vartheta}Y_*Z_*&(A/x)D_1\\
C_*^{1+2\vartheta}D_*Z_*^{2-2\vartheta}&D_2\\
D_*^2Y_*Z_*&QR^4S^5/V^3
\end{array}
\]
and
\[
\frac{QR^4S^5/V^3}{D_1}
=\frac{D_*^2}{xA^\vartheta}\ll1.
\]
Thus, for the actual \(y\ne0\) branch, including its \(m=0\) term,
\[
\left|\frac{W_{{\rm bare},y\ne0}}{U^2/Q}\right|^4
\ll x^{\varepsilon+o(1)}y_{\rm sm}^4
\left[x^{c\delta}\{D_1+(A/x)D_1+D_2\}+D_1\right].
\]

### 4. The \(y=0\) branch and \(E_3\)

The supplied \(y=0\) absolute cost uses \(A_{\rm out}^2\), not \(A_{\rm out}^4\):
\[
\frac{A_{\rm out}^2}{(U^2/Q)^2}HS_1DFC
\ll \frac{HU}{QdS_1}
\ll x^{o(1)}D_0.
\]
Hence
\[
\left|\frac{W_{{\rm bare},y=0}}{U^2/Q}\right|
\ll x^{\varepsilon/2+o(1)}D_0^{1/2}.
\]

After the single supplied variation cost \(x^{5\kappa+o(1)}\), the nonzero-\(y\) contribution satisfies
\[
|E_{3,y\ne0}(d)|
\ll\frac{U^2}{Q}
x^{-15\sigma/4+21\kappa/4+(c\delta+\varepsilon)/4+o(1)}.
\]
Conditioning the total bound on the supplied \(y=0\) estimate gives
\[
|E_3(d)|
\ll\frac{U^2}{Q}\left(
x^{-4\sigma+5\kappa+\varepsilon/2+o(1)}
+x^{-15\sigma/4+21\kappa/4+(c\delta+\varepsilon)/4+o(1)}
\right).
\]
Choose total \(\varepsilon=\sigma/1000\), budget \(c\le10\), and reserve \(\sigma/100\) for all logarithms, dyads, endpoint constants and other \(x^{o(1)}\) factors. Since \(\kappa\le\sigma/100\), both exponents are eventually \(<-3\sigma\). Thus
\[
|E_3(d)|\ll\frac{U^2}{Q}x^{-3\sigma}.
\]

Finally, no external \(D_{\rm sm}^{-1}\) normalization is inserted. For the actual harmonic block,
\[
E_2=\sum_{d\asymp D_{\rm sm}}\frac{E_3(d)}d.
\]
Since \(\sum_{d\asymp D_{\rm sm}}1/d\ll1\) and
\[
D_{\rm sm}\le y_{\rm sm}^2=x^{2/\log\log x}
\le x^{5\sigma/2}
\]
eventually, the strict saved power buys the desired factor:
\[
|E_2|
\ll\frac{U^2}{Q}x^{-3\sigma}
\ll\frac{U^2}{D_{\rm sm}Q}x^{-\sigma/2}.
\]

If there is no nonzero \(y\), only the \(y=0\) branch remains. If \(y\ne0\) but there is no nonzero \(m\), only the RP \(m=0\) term remains and no continuation factor is needed.

**PROVED FROM LISTED INPUTS**, conditional on RP, its positive component/normalization premises, the beta bounds, the supplied \(y=0\) and variation estimates, and the explicit fixed continuation budget \(c\le10\). No proof of RP or of the original source-wide theorem is claimed.
