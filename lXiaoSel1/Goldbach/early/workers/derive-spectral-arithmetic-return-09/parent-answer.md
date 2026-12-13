## Scope and notation

I take the returned polynomial (RP) as an explicit premise and do not prove its component estimates. I also use only the listed positive norm, counting, and continuation inputs. No spectral comparison or common-scale padding is asserted.

Write
\[
A=|\mathfrak a|,\qquad s_i=s_{0,i},\quad t_i=t_{0,i},\quad s_it_i=d,
\]
and rename the beta masses
\[
M_0^2=(HS_1)^2F,\qquad
M_\nu^2\ll x^\varepsilon\frac{1+H/S_1}{\nu}M_0^2.
\]
The exceptional mass \(M^2\) has the same common bound; if it is assembled from \(\nu\)-slices, this follows using
\[
\sum_{\nu\mid A^\infty}\nu^{-1}=x^{o(1)}.
\]
Thus no beta norm is denoted by \(D_*\). Set
\[
D_*=UR,\quad C_*=URS,\quad Z_*=S^2,\quad
Y_*=\frac{UR^2S^3}{V}.
\]

## 1. Actual-dyad envelopes

Let
\[
s_+=\max(s_1,s_2),\qquad s_-=\min(s_1,s_2).
\]
Since \(t_i=d/s_i\),
\[
R\asymp \frac{Q_3s_+}{d},\qquad
S\asymp \frac{Q_2}{s_-}.
\]
Here \(1\le s_i\le d\), because \(t_i\ge1\). Hence, up to fixed rough-range constants,
\[
R^2S\ll Q_3^2Q_2,
\]
\[
R^2S^5\ll Q_3^2Q_2^5,
\]
and, since \(5-2\vartheta>0\),
\[
R^{2+2\vartheta}S^{5-2\vartheta}
 \ll Q_3^{2+2\vartheta}Q_2^{5-2\vartheta}.
\]
These are direct consequences of the two actual factorizations, not enlarged arithmetic ranges. Therefore
\[
D_0=\frac{U^2R^2S}{x}
 \ll \frac{U^2Q_2Q_3^2}{x}<x^{-8\sigma},
\]
and the two listed return targets give
\[
D_1=\frac{A^\vartheta UQR^2S^5}{x^2}<x^{-15\sigma},
\qquad
D_2=\frac{U^{1+2\vartheta}QR^{2+2\vartheta}S^{5-2\vartheta}}{x^2}
 <x^{-15\sigma}.
\]
Also \(R\ll Q_3\), so
\[
D_*^2=(UR)^2\ll U^2Q_3^2\le U^2Q_2Q_3^2<x^{1-8\sigma}<x.
\]

For a nonempty \(y\)-dyad,
\[
Y\ll FHS_1
 \ll \frac{UD_{\rm sm}R_{\rm prod}^2S_1(\log x)^5}{V}.
\]
Since \(R_{\rm prod}\asymp R_iS_i\ll RS\), \(S_1\le S\), and
\(D_{\rm sm}\le y_{\rm sm}^2\),
\[
Y\ll x^{o(1)}Y_*.
\]
Similarly,
\[
Z\asymp S_1^2\ll S^2=Z_*,\qquad
D_b\ll UR_1\ll D_*,\qquad
C\ll UR_2S_2\ll C_*.
\]

Define the source comparison number
\[
H_0=\frac{QR^2S^2}{V}.
\]
The physical \(H\) satisfies
\[
\frac H{H_0}
 \ll D_{\rm sm}(\log x)^5
 \left(\frac{R_{\rm prod}}{RS}\right)^2
 \ll y_{\rm sm}^2(\log x)^5=x^{o(1)}.
\]
Moreover,
\[
\frac{S}{S_1}\asymp \frac{s_+}{s_1}\le \frac{y_{\rm sm}^2}{d}\le y_{\rm sm}^2,
\]
and hence
\[
\frac H{S_1}
 \ll x^{o(1)}\frac{H_0}{S_1}
=x^{o(1)}\frac QU D_0\frac S{S_1}
 \le x^{-9\sigma+o(1)}<1.
\]
Thus the factor \(1+H/S_1\) is retained in the mass estimate and is \(O(1)\) on the listed ranges.

## 2. Reduction of the conditional polynomial

All coefficients in RP are nonnegative and increasing in \(C,D_b,Y,Z\), because
\(0<\vartheta=7/32<1/2\). Thus the actual lengths may be replaced, dyad by dyad, by the comparison numbers above.

Since
\[
\frac{Y_*}{Z_*}=\frac{UR^2S}{V}=D_0<1,
\]
and, on a nonempty integer dyad, \(S\ge1\), we have
\[
Y_*+Z_*\le2Z_*,\qquad
C_*+D_*Z_*\le2D_*Z_*.
\]
Consequently,
\[
C_*(Y_*/\nu+Z_*)(C_*+D_*Z_*)
 \ll C_*D_*Z_*^2,
\]
and
\[
\begin{aligned}
&C_*(C_*D_*\sqrt{Z_*})^{2\vartheta}
 (Y_*+Z_*)^{1-\vartheta}(C_*+D_*Z_*)^{1-2\vartheta}\\
&\qquad\ll
C_*^{1+2\vartheta}D_*Z_*^{2-2\vartheta}.
\end{aligned}
\]

Every \(\nu\)-term is bounded using \(M_\nu^2\ll x^\varepsilon(1+H/S_1)M_0^2/\nu\). The remaining sum is
\[
\sum_{\nu\mid A^\infty}\nu^{\vartheta-1}
=\prod_{p\mid A}(1-p^{-(1-\vartheta)})^{-1}
=x^{o(1)},
\]
uniformly for polynomially bounded \(A\). The slice count and logarithmic dyads contribute one \(x^{o(1)}\), not a fresh positive subpower for every integer summand.

For the actual last nonempty Poisson dyad, the supplied continuation gives one factor \(x^\delta\). We do not use \(C/D_b\) as the length of a nonexistent interval. Thus, conditional on RP,
\[
\begin{aligned}
\mathcal J^2\ll x^{\delta+\varepsilon+o(1)}
(1+H/S_1)M_0^2\{&
A^\vartheta C_*D_*Z_*^2
+A^{1+\vartheta}Y_*Z_*\\
&+C_*^{1+2\vartheta}D_*Z_*^{2-2\vartheta}
+D_*^2Y_*Z_*\}.
\end{aligned}
\tag{1}
\]
The last term is precisely the supplied \(m=0\) cost after squaring; it is not counted again.

## 3. Unequal fourth-power normalizer

The actual prefactor is
\[
\frac{A_{\rm out}^4}{(U^2/Q)^4}
=\frac1{U^4d^2R_1^2R_2^2S_1^4S_2^2}.
\]
Its ratio to \(1/(U^4R^4S^6)\) is
\[
\Lambda_N
=\frac{R^4S^6}{d^2R_1^2R_2^2S_1^4S_2^2}.
\]
Using the actual factorizations,
\[
d^2R_1^2R_2^2S_1^4S_2^2
 \asymp \frac{Q_3^4Q_2^6}{d^2s_1^2},
\]
so
\[
\Lambda_N\asymp
\begin{cases}
\dfrac{(s_1/s_2)^6}{d^2},&s_1\ge s_2,\\[1ex]
\dfrac{(s_2/s_1)^4}{d^2},&s_1\le s_2.
\end{cases}
\tag{2}
\]
The constraints \(1\le s_i,t_i\le y_{\rm sm}\) imply
\[
\frac d{y_{\rm sm}}\le s_i\le\min(d,y_{\rm sm}).
\]
If \(d\le y_{\rm sm}\), then \(s_+/s_-\le d\); if \(d\ge y_{\rm sm}\), then
\(s_+/s_-\le y_{\rm sm}^2/d\). Applying this to (2) gives
\[
\Lambda_N\ll y_{\rm sm}^4.
\]
This is sharp up to constants: the crossed choice
\[
d\asymp y_{\rm sm},\qquad
(s_1,t_1)\asymp(y_{\rm sm},1),\qquad
(s_2,t_2)\asymp(1,y_{\rm sm})
\]
gives \(\Lambda_N\asymp y_{\rm sm}^4\). At \(d=y_{\rm sm}^2\), the constraints force
\(s_i=t_i\asymp y_{\rm sm}\); the invalid pair \((d,1)\) is not admissible.

For the common count,
\[
\frac{(1+H/S_1)(HS_1)^2F}
     {(H_0S)^2(U/Q)}
\ll x^{o(1)}
(1+H/S_1)\left(\frac{S_1}{S}\right)^2
\ll x^{o(1)}.
\]
Since
\[
\frac{(H_0S)^2(U/Q)}{U^4R^4S^6}
=\frac{Q}{U^3V^2},
\]
the complete scalar multiplying (1) is
\[
\frac{A_{\rm out}^4}{(U^2/Q)^4}
(1+H/S_1)(HS_1)^2F
\ll x^{o(1)}y_{\rm sm}^4\frac{Q}{U^3V^2}.
\tag{3}
\]

The four actual monomial ratios are therefore:

\[
\begin{array}{c|c}
\text{monomial}&\text{ratio after }Q/(U^3V^2)\\ \hline
A^\vartheta C_*D_*Z_*^2
&D_1\\[1mm]
A^{1+\vartheta}Y_*Z_*
&(A/x)D_1\\[1mm]
C_*^{1+2\vartheta}D_*Z_*^{2-2\vartheta}
&D_2\\[1mm]
D_*^2Y_*Z_*
&QR^4S^5/V^3
\end{array}
\]
For the last row,
\[
\frac{QR^4S^5/V^3}{D_1}
=\frac{(UR)^2}{xA^\vartheta}\le1,
\]
because \(D_*^2<x\) and \(A\ge1\). Hence
\[
\left|\frac{W_{{\rm bare},\ne0}}{U^2/Q}\right|^4
\ll x^{\delta+\varepsilon+o(1)}y_{\rm sm}^4
\bigl((1+A/x)D_1+D_2\bigr).
\tag{4}
\]
This is the required fourth-root relation.

## 4. The separate \(y=0\) branch

Using the supplied absolute cost,
\[
\begin{aligned}
\frac{A_{\rm out}^2}{(U^2/Q)^2}
HS_1D_bFC
&\ll
\frac{HS_1(UR_1)(U/Q)(UR_2S_2)}
     {U^2dR_1R_2S_1^2S_2}\\
&=\frac{HU}{QdS_1}.
\end{aligned}
\]
Since \(d\asymp D_{\rm sm}\) and \(R_{\rm prod}\asymp R_1S_1\),
\[
\frac{HU}{QdS_1}
\ll x^{o(1)}\frac{UR_{\rm prod}^2}{VS_1}
\asymp x^{o(1)}\frac{UR_1^2S_1}{V}
\le x^{o(1)}D_0.
\]
Thus
\[
\left|\frac{W_{{\rm bare},y=0}}{U^2/Q}\right|
\ll x^{\varepsilon/2+o(1)}D_0^{1/2}.
\tag{5}
\]

## 5. Conditional \(E_3(d)\) and \(d\)-summation

Using \(A/x\le x^\kappa\), \(D_0<x^{-8\sigma}\), and
\(D_1,D_2<x^{-15\sigma}\), the single supplied variation cost
\(x^{5\kappa+o(1)}\) gives, conditionally on the \(y=0\) estimate,
\[
|E_3(d)|
\ll \frac{U^2}{Q}\left(
x^{-4\sigma+5\kappa+\varepsilon/2+o(1)}
+x^{-15\sigma/4+21\kappa/4+(\delta+\varepsilon)/4+o(1)}
\right).
\tag{6}
\]
Choose, for example,
\[
\delta=\frac{\sigma}{1000},
\qquad
\varepsilon_{\rm total}=\frac{\sigma}{1000},
\]
and reserve another \(\sigma/100\) for all \(x^{o(1)}\) factors. With
\(\kappa\le\sigma/100\), both exponents in (6) are eventually \(<-3\sigma\). Therefore
\[
|E_3(d)|\ll \frac{U^2}{Q}x^{-3\sigma}.
\]
The harmonic sum itself is only
\[
\sum_{d\asymp D_{\rm sm}}\frac1d\ll1.
\]
If the convolution has the separate outer normalization \(D_{\rm sm}^{-1}\), then
\[
\left|D_{\rm sm}^{-1}\sum_{d\asymp D_{\rm sm}}\frac{E_3(d)}d\right|
\ll \frac{U^2}{D_{\rm sm}Q}x^{-3\sigma}.
\tag{7}
\]
Without that separate normalization, the factor \(D_{\rm sm}^{-1}\) must not be inserted.

### Self-audit

- The crossed endpoint \(s_1\gg s_2\) is exactly where the \(y_{\rm sm}^4\) loss occurs; it is subpower and is retained.
- Signs of \(y\) and \(m\) are never used for cancellation. The \(m=0\) term remains inside RP.
- Varying \(z\) is handled only by the monotone replacement \(Z\ll S^2\); no exponential sum is transferred to a larger smooth dyad.
- Small/large \(Y_0\) and singleton \(I\) belong to the proof of RP and are not re-proved here.
- If there is no nonzero \(y\), only (5) remains. If \(y\ne0\) but there is no nonzero \(m\), only the \(m=0\) monomial remains and the \(x^\delta\) loss is unnecessary.

**PROVED FROM LISTED INPUTS:** the unequal-dyad arithmetic return, including the \(y_{\rm sm}^4\) normalizer loss, the four monomial ratios, the separate \(y=0\) branch, and the conditional \(E_3(d)\) bound. The returned polynomial itself and the original \(S_3\) conclusion are not proved.
