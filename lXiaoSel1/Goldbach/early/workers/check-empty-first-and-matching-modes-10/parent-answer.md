Assume throughout that all \(\asymp\)-constants are fixed uniformly over the tuples and blocks.

## 1. The actual truncated \(E_1\) is empty

Since \(d\asymp D_{\rm sm}\) and \(dR_{\rm prod}\asymp Q_2Q_3\),
\[
D_{\rm sm}R_{\rm prod}\asymp Q_2Q_3.
\]
Also \(V=x/U\). Hence the stated cutoff satisfies
\[
\begin{aligned}
H_1
&\ll \frac{Q_1D_{\rm sm}R_{\rm prod}}{V}\log^5x\\
&\ll \frac{UQ_1Q_2Q_3}{x}\log^5x\\
&<\frac{U^2Q_2Q_3}{x^{1+\sigma}}\log^5x
\qquad\bigl(Q_1<Ux^{-\sigma}\bigr)\\
&<\frac{x^{1-8\sigma}}{Q_3x^{1+\sigma}}\log^5x
\qquad\bigl(U^2Q_2Q_3^2<x^{1-8\sigma}\bigr)\\
&=\frac{x^{-9\sigma}}{Q_3}\log^5x.
\end{aligned}
\]
Thus
\[
H_1\ll \frac{x^{-9\sigma}}{Q_3}\log^5x\ll x^{-9\sigma}\log^5x<1
\]
eventually, since \(Q_3\ge1\) and the implied constant is fixed. Therefore the sum over nonzero integral frequencies with \(0<|h|\le H_1\) is literally empty. This proves truncated \(E_1=0\) on every actual block, provided “truncated \(E_1\)” denotes the nonzero-frequency part; an \(h=0\) term, if included by definition, is not killed by \(H_1<1\).

For the full Poisson tail, put
\[
T=\frac Vf,\qquad f\asymp YR_{\rm prod}
   \asymp Q_1Q_2Q_3.
\]
The same inequalities, without the cutoff’s logarithmic factor, give
\[
\begin{aligned}
T
&\gg \frac{x}{UQ_1Q_2Q_3}\\
&>\frac{x^{1+\sigma}}{U^2Q_2Q_3}\\
&\gg Q_3x^{9\sigma}\ge x^{9\sigma}.
\end{aligned}
\]
For the fixed Schwartz-type function \(\psi\), with
\[
|\widehat\psi(t)|\le C_\psi e^{-c_\psi\sqrt{|t|}},
\]
monotonicity gives, for \(T\ge1\),
\[
\begin{aligned}
\sum_{h\ge1}e^{-c_\psi\sqrt{hT}}
&\le e^{-c_\psi\sqrt T}
 +\int_1^\infty e^{-c_\psi\sqrt{uT}}\,du\\
&=e^{-c_\psi\sqrt T}
 +\frac2T\int_{\sqrt T}^{\infty}v e^{-c_\psi v}\,dv\\
&\ll e^{-c_\psi\sqrt T}.
\end{aligned}
\]
Consequently
\[
T\sum_{h\ne0}\left|\widehat\psi(hT)\right|
\ll T e^{-c_\psi\sqrt T}
\ll e^{-c'x^{9\sigma/2}}
\]
for some \(c'>0\). Hence, for every fixed \(A,B>0\),
\[
x^B\,T\sum_{h\ne0}|\widehat\psi(hT)|<x^{-A}
\]
for sufficiently large \(x\). Thus polynomially many tuples and fixed divisor multiplicities do not change the conclusion.

This does **not** say the full nonzero-frequency tail vanishes: individual \(\widehat\psi(hT)\) may be nonzero. It says that its absolute total is super-polynomially small, whereas the truncated \(E_1\) is exactly zero because its frequency set is empty.

## 2. Conditional exclusion of the signed-cusp diagonal

Use the stated signed-cusp formula only through its primary diagonal-support condition: a geometric diagonal can occur only when the cusps are equivalent and
\[
m=|au|
\]
with compatible sign, where \(u\in\mathbb Z\setminus\{0\}\).

The actual two-sided mappings give
\[
D_b\asymp UR_1,\qquad C_{\rm len}\asymp UR_2S_2.
\]
Therefore, retaining the constants,
\[
\frac{C_{\rm len}}{D_b}
\ll \frac{R_2S_2}{R_1}.
\]
From
\[
R_i\asymp \frac{Q_3}{t_{0,i}},\qquad
S_i\asymp \frac{Q_2}{s_{0,i}},
\]
and \(1\le s_{0,i},t_{0,i}\le y_{\rm sm}\), one obtains
\[
\frac{R_2}{R_1}
\ll \frac{t_{0,1}}{t_{0,2}}
\le y_{\rm sm},
\qquad
S_2\ll \frac{Q_2}{s_{0,2}}\le Q_2.
\]
Thus
\[
\frac{C_{\rm len}}{D_b}\ll y_{\rm sm}Q_2.
\]
Moreover, \(Q_3\ge1\) and \(U\ge x^{\sigma/3}\) imply
\[
Q_2<\frac{x^{1-8\sigma}}{U^2}
\le x^{1-8\sigma-2\sigma/3}
=x^{1-26\sigma/3}.
\]
With \(\delta_{\rm freq}=\sigma/1000\), the actual max-\(m\) cutoff therefore gives
\[
m\le C_0x^{\sigma/1000}y_{\rm sm}Q_2
\le C_0x^{\,1-\frac{26}{3}\sigma+\frac{\sigma}{1000}
       +\frac1{\log\log x}}.
\]
For large \(x\), \(1/\log\log x<\sigma/2\). Hence
\[
m\le C_0x^{1-\eta},
\qquad
\eta=\left(\frac{26}{3}-\frac12-\frac1{1000}\right)\sigma>0.
\]
Eventually \(C_0x^{-\eta}<c_0\), so
\[
m<c_0x\le |a|=A.
\]
But every proposed matching mode has
\[
m=|au|=|a||u|\ge |a|=A
\]
because \(u\ne0\). This is impossible.

Thus the numerical cutoff excludes the diagonal mode even if the two cusps coincide, including the \(z=1\) or equivalent-cusp case. Fixed dyadic/max-\(m\) constants are absorbed into \(C_0\). Singleton labels \(s_{0,i}=1\) or \(t_{0,i}=1\) only improve the displayed bounds; any conventional \(1/2\) singleton weight changes a coefficient, not the support condition. No general polynomial-scale cusp theorem is being asserted here.
