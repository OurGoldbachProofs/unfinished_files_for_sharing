## Verdict: PROVED FROM LISTED INPUTS

The proof is conditional only on the expressly named positive sliced ABL input, the positive continuous normalization, the parallel Fourier-mode premise, and—if the \(y=0\) term is included—the supplied scalar estimate. No spectral polynomial, returned polynomial, or padding theorem is used.

Write \(A=|\mathfrak a|\), \(Q=Q_1\), and \(y_{\rm sm}=x^{1/\log\log x}\).

### 1. Per-mode factor ledger

For fixed \(z,\nu\), put
\[
L=\frac{Y}{\nu},\qquad
Y_0=4\pi\sqrt{\frac{APY}{C^2Z}},\qquad
T_0=\frac{APY}{C^2},\qquad
q=1+Y_0^2.
\]
Thus
\[
q=1+\frac{(4\pi)^2T_0}{Z}.
\]

The positive spectral measures at the two cusps have normalization \(1/z\). Hence the square of the scalar prefactor \(C\sqrt z\), followed by the positive measure normalization, contributes
\[
(C\sqrt z)^2\frac1z=C^2.
\]
The interval norm satisfies \(B_0^2=\#I\le P\). The logarithmic factor is \(x^{o(1)}\), and
\[
\frac1{(1+Y_0)^2}\le \frac1{1+Y_0^2}.
\]
Consequently the squared archimedean factor is
\[
x^{o(1)}\frac{C^2P}{1+Y_0^2}
 \asymp
\frac{PC^2Z}{Z+T_0}
=P_0.
\]
The harmless \(4\pi\)-constant is absorbed by the fixed endpoint constants. This proves the source comparison factor
\[
P_0=\frac{PC^4Z}{APY+C^2Z}
   =\frac{PC^2Z}{Z+T_0}.
\]
For small \(Y_0\), \(P_0\asymp PC^2\); for large \(Y_0\),
\[
P_0\ll \frac{C^4Z}{AY}.
\]
Thus neither endpoint regime loses a power.

For the exceptional part, the fixed-\(z\) weighted \(n\)-norm gives, after summing \(z\asymp Z\),
\[
\sum_z z\left(1+\frac Lz\right)\|b_{\nu,z}\|_2^2
 \ll x^\epsilon(Z+L)B_\nu^2.
\]
The level-average \(m\)-norm is used once:
\[
\sum_{z,j}\|m_{z,j}\|_2^2W^{\tau_j}
 \ll x^\epsilon(P+Z)P.
\]
Set
\[
r=\frac{(P+Z)^2}{P}\asymp \max\left(P,\frac{Z^2}{P}\right).
\]
For the continuation branch choose
\[
W=\max\left(1,\frac{r}{\sqrt{A\nu}}\right).
\]
Then
\[
1+\left(\frac{PW}{(P+Z)^2}\right)^\vartheta
 \le 1+(A\nu)^{-\vartheta/2}.
\]
Multiplication by the positive sliced ABL cost
\((A\nu)^{\vartheta/2+\epsilon}\) leaves one branch with the cost and one branch with the \(A\nu\)-factor cancelled. This cancellation is used only here.

The component ledger is therefore:

| component | decisive factor | \(\nu\)-sum | comparison monomial |
|---|---:|---:|---:|
| \(Q_{z,\mathfrak c}\), \(T^2\)-branch | positive packet supplies \(A(A\nu)^\vartheta\) | \(\sum\nu^{\vartheta-1}\) | \(A^{1+\vartheta}YZ\) |
| \(Q_{z,\mathfrak c}\), \(L/z\)-branch | \(L/z=Y/(\nu z)\) | \(\sum\nu^{-2}\) | \(B^2YZ\) |
| exceptional transform | one Cauchy; \(C^2z\) is squared before the square root | \(\sum\nu^{\vartheta/2-1/2}\) | \(A^\vartheta CBZ^2\) |
| exceptional continuation | \(r\asymp\max(P,Z^2/P)\), \(W=r/\sqrt{A\nu}\) | no positive \(\nu\)-power after cancellation | \(C^{1+2\vartheta}BZ^{2-2\vartheta}\) |

The first row uses the bounded-coefficient support estimate
\(\|b_{\nu,z}\|_2^2\ll x^{o(1)}YZ\); the second retains the true \(B_\nu^2\) estimate. In the exceptional rows, splitting \(P\le Z\) and \(P\ge Z\), substituting the two bounds for \(P_0\), and using \(r\asymp\max(P,Z^2/P)\) gives the displayed powers. The same level-average norm is not inserted once per \(z\) or \(j\).

All sums are uniform in polynomially bounded \(a,Y\). For example,
\[
\sum_{\nu\mid a^\infty}\nu^{\vartheta-1}
 \le \prod_{p\mid a}(1-p^{\vartheta-1})^{-1}
 \ll_\vartheta 1,
\]
and similarly for the other exponents. The supplied \(x^{o(1)}\) bound on nonempty slices is charged once, not once per integer. The positive and negative \(n\)-branches are treated as a positive direct sum; their residual phases \(e(\mp n/z)\) are not used for cancellation. Opposite signs omit the holomorphic component, as stipulated.

### 2. The two actual dyads

Set
\[
R=\max(R_1,R_2),\qquad S=\max(S_1,S_2),
\]
and
\[
D_*=UR,\quad C_*=URS,\quad Z_*=S^2,\quad
Y_*=\frac{UR^2S^3}{V}.
\]
These are comparison numbers only.

Since \(R_i\asymp Q_3/t_{0i}\) and \(S_i\asymp Q_2/s_{0i}\),
\[
\frac{R}{R_i}\asymp\frac{t_{0i}}{\min(t_{01},t_{02})},
\qquad
\frac{S}{S_i}\asymp\frac{s_{0i}}{\min(s_{01},s_{02})}.
\]
Also
\[
\frac{D_b}{C}
 \ll \frac{R_1}{R_2S_2}
 =\frac1S\left(\frac{R_1}{R_2}\right)\left(\frac{S}{S_2}\right)
 \ll \frac{y_{\rm sm}^2}{S}.
\]
No enlarged arithmetic range is introduced.

Define
\[
H_*=\frac{QR^2S^2}{V}.
\]
Because
\[
R_{\rm prod}^2\asymp \frac{Q_2^2Q_3^2}{d^2}
 \ll \frac{R^2S^2}{1},
\]
the physical bound gives
\[
H\ll x^{o(1)}D_{\rm sm}(\log x)^5H_*
       \ll x^{o(1)}H_*.
\]
Moreover,
\[
1+\frac{H}{S_1}
 \le \frac{S}{S_1}\left(1+\frac{H}{S}\right)
 \ll x^{o(1)}\left(1+\frac{H_*}{S}\right),
\]
and
\[
(HS_1)^2\ll x^{o(1)}(H_*S)^2.
\]
Thus, with
\[
B_*^2=
\frac UQ\left(1+\frac{H_*}{S}\right)(H_*S)^2
=
\frac{UQR^4S^6}{V^2}
\left(1+\frac{QR^2S}{V}\right),
\]
the supplied \(B_\nu^2\) estimate and the divisor sums give
\[
B\ll x^{o(1)}B_*.
\]
Likewise
\[
Y\ll FHS_1\ll x^{o(1)}Y_*,
\qquad Z\asymp S_1^2\le S^2=Z_*.
\]

The fourth-power normalizer is exactly
\[
\frac{A_{\rm out}^4}{(U^2/Q)^4}
 =
\frac1{U^4d^2R_1^2R_2^2S_1^4S_2^2}.
\]
Relative to \(1/(U^4R^4S^6)\), its factor is
\[
\Lambda=
\frac{R^4S^6}{d^2R_1^2R_2^2S_1^4S_2^2}.
\]
Writing \(s_< =\min(s_{01},s_{02})\), \(s_>=\max(s_{01},s_{02})\), and similarly for \(t\), one obtains
\[
\Lambda\asymp
\frac{s_{01}^2s_>^4}{d^2s_<^6}.
\]
If \(s_{01}=s_>\), then
\[
\Lambda\asymp\frac{(s_>/s_<)^6}{d^2}\le s_>^4\le y_{\rm sm}^4.
\]
If \(s_{01}=s_<\), then
\[
\Lambda\asymp\frac{(s_>/s_<)^4}{d^2}
 \le d^2\le y_{\rm sm}^4.
\]
The endpoint factorizations
\[
(s_{01},t_{01})=(d,1),\qquad
(s_{02},t_{02})=(1,d)
\]
show that the loss \(y_{\rm sm}^4\) is attainable. It is nevertheless
\[
y_{\rm sm}^4=x^{4/\log\log x}=x^{o(1)}.
\]

For ordinary Poisson dyads, \(P\le C/D_b\), the geometric dyadic sum of \(P_0\) is bounded by its endpoint. If the last dyad is nonempty,
\[
\frac C{D_b}<P\le x^\delta\frac C{D_b},
\]
then the crude bound \(P_0\le PC^2\) gives exactly one additional \(x^\delta\). This factor is retained below. If there is no such dyad, it is absent.

### 3. Monomial table

After restoration, the actual normalization is bounded by
\[
\frac{x^{o(1)}x^\delta}{U^4R^4S^7}.
\]
The four comparisons are:

\[
\frac{A^\vartheta C_*B_*Z_*^2}{U^4R^4S^7}
 =\frac{A^\vartheta B_*}{U^3R^3S^2},
\]
which is \(\le D_1\) provided
\[
B_*\le \frac{U^2QR^5S^7}{V^2}.
\]

\[
\frac{A^{1+\vartheta}Y_*Z_*}{U^4R^4S^7}
 =\frac{A^{1+\vartheta}}{U^3R^2S^2V},
\]
which is \(\le (A/x)D_1\) provided
\[
UQR^4S^7\le V^2.
\]

\[
\frac{C_*^{1+2\vartheta}B_*Z_*^{2-2\vartheta}}
     {U^4R^4S^7}
 =
\frac{B_*}{U^{3-2\vartheta}R^{3-2\vartheta}S^{2+2\vartheta}},
\]
which is \(\le D_2\) under the same linear bound on \(B_*\).

\[
\frac{B_*^2Y_*Z_*}{U^4R^4S^7}
 =
\frac{B_*^2}{U^3R^2S^2V},
\]
which is \(\le D_1\) provided
\[
B_*^2\le
\frac{A^\vartheta U^2QR^4S^7}{V}.
\]

The linear \(B_*\) bound follows from the physical \(H\)-bound. If a nonzero \(h_i\) exists, then
\[
V\ll x^{o(1)}QR^2S^2.
\]
Also
\[
\frac{QR^2S}{V}
 =\frac{UQR^2S}{x}
 <x^{-9\sigma}
\]
from \(Q<Ux^{-\sigma}\) and \(U^2Q_2Q_3^2<x^{1-8\sigma}\). Therefore
\[
\frac{B_*^2}
 {(U^2QR^5S^7/V^2)^2}
 \ll
 \frac{x^{o(1)}V^2}{U^3QR^6S^8}
 \ll x^{o(1)}\frac{Q}{U^3R^2S^4}
 \ll x^{-\sigma+o(1)}.
\]
The fourth-row bound is immediate since
\[
1+\frac{QR^2S}{V}\ll1
\]
while \(A^\vartheta US^7V\ge x^{\vartheta+o(1)}\).

For the second row, let
\[
U=x^u,\quad Q=x^q,\quad R=x^r,\quad S=x^s.
\]
A nonzero \(h_i\) gives, from the physical upper bound,
\[
1-u\le q+2r+2s+o(1),
\]
whereas \(Q<Ux^{-\sigma}\) gives \(q\le u-\sigma\). Hence
\[
\begin{aligned}
3u+q+4r+7s
&\ge 3u+q+2(2r+2s)\\
&\ge 3u+q+2(1-u-q-o(1))\\
&=2+u-q-o(1)\\
&\ge2+\sigma-o(1).
\end{aligned}
\]
This is precisely \(UQR^4S^7\le V^2x^{-\sigma+o(1)}\).

The supplied \(m=0\) cost is absorbed by the first row. Indeed, the pin
\[
U^2R^2S<x^{1-8\sigma}
\]
and \(A\ge c_0x\) imply
\[
\sqrt{Y_*}\le A^\vartheta S^3.
\]
Therefore
\[
D_b\sqrt{YZ}\,B
 \ll x^{o(1)}
 \frac{A^\vartheta C_*B_*Z_*^2}{S}.
\]
Thus \(m=0\) is included, not omitted.

### 4. Return and exponents

Choose
\[
\eta=\frac{\sigma}{100},\qquad
\delta=\frac{\sigma}{1000},\qquad
\varepsilon=\frac{\sigma}{10000}.
\]
The finite number of \(\varepsilon\)-losses is \(<\eta\); all dyadic counts, endpoint constants, logarithms, \(D_{\rm sm}\), factorization labels, and \(y_{\rm sm}\)-powers are \(x^{o(1)}\).

The actual nonzero-\(y\) contribution satisfies
\[
\left(\frac{W_{\rm bare}}{U^2/Q}\right)_{\ne0}^{\!2}
\ll
x^{\eta+o(1)}
\left(D_1+\frac AxD_1+D_2\right).
\]
After the single variation cost \(x^{5\kappa+o(1)}\),
\[
E_{3,\ne0}(d)
\ll
x^{5\kappa+\eta+o(1)}
\left(D_1+\frac AxD_1+D_2\right).
\]
Since \(A/x\le x^\kappa\), the pins give
\[
D_1,D_2\ll x^{-15\sigma+o(1)},\qquad
\frac AxD_1\ll x^{\kappa-15\sigma+o(1)}.
\]
Hence
\[
\boxed{
E_{3,\ne0}(d)\ll
x^{\,6\kappa-15\sigma+\eta+o(1)}
}.
\]

If there is no nonzero \(y\), this contribution is zero. If \(y\ne0\) but there is no nonzero \(m\), only the displayed \(m=0\) estimate remains and is already included.

Conditionally on the supplied \(y=0\) scalar estimate,
\[
HS_1D_bFC
 \ll x^{o(1)}\frac{U^3R^4S^4}{V},
\]
so its normalized contribution is
\[
\ll x^{o(1)}\frac1{xS^2}\le D_0.
\]
Since \(D_0<x^{-8\sigma}\), the conditional total is
\[
\boxed{
E_3(d)\ll
x^{\,5\kappa-8\sigma+\eta+o(1)}
}.
\]
Finally,
\[
\sum_{d\le y_{\rm sm}^2}\frac1d\ll\log y_{\rm sm}=x^{o(1)},
\]
and the two factorization-label sums are subpower by the supplied input. Thus a final \(1/d\)-weighted \(d\)-sum adds no polynomial exponent.

The endpoint checks are uniform: \(s_{01}\gg s_{02}\) is covered by the explicit \(\Lambda\) and \(D_b/C\) bounds; varying \(z\asymp Z\) changes only fixed constants; small and large \(Y_0\) are covered by the two \(P_0\) bounds; and a singleton \(I\) has \(\#I=1\le P\). No sign of \(y\) or \(m\), and no holomorphic opposite-sign component, is used for cancellation.
