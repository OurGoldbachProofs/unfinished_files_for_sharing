### Verdict

The proposed repair is valid. In fact, the stated bound holds with only the seminorm \(A_2\):
\[
|\widehat{\mathcal B}_{\phi}(ir)|+|\check{\mathcal B}_{\phi}(ir)|
 \le C_{a_0,b_0}A_2
 \frac{(1+|\log Y|)(1+Y^{-2r})}{1+Y},
 \qquad 0\le r\le \frac7{64}.
\]
The constant is independent of \(Y,r,F\), apart from the fixed endpoint \(7/64\), which is absorbed into \(C_{a_0,b_0}\). No spectral input is used.

Put \(R=7/64\) and \(\nu_0=2R=7/32\).

### 1. Exact continuation and the \(r=0\) limit

Write \(z\) for the parameter in the source definitions. At \(z=ir\),
\[
\frac{\pi}{\sinh(\pi ir)}
 \frac{J_{2i(ir)}-J_{-2i(ir)}}{2i}
=
\frac{\pi}{2\sin(\pi r)}(J_{2r}(y)-J_{-2r}(y)).
\]
Thus
\[
\widehat{\mathcal B}_{\phi}(ir)
=\frac{\pi}{2\sin(\pi r)}
 \int_0^\infty (J_{2r}(y)-J_{-2r}(y))\phi(y)\frac{dy}{y}.
\]
The connection formula gives
\[
\frac{\pi}{2\sin(\pi r)}(J_{2r}-J_{-2r})
=\pi\sin(\pi r)J_{2r}+\pi\cos(\pi r)Y_{2r}. \tag{1}
\]
Indeed, \(1-\cos(2\pi r)=2\sin^2(\pi r)\) and
\(\sin(2\pi r)=2\sin(\pi r)\cos(\pi r)\). Hence the apparent \(1/r\) singularity is exactly removed, and
\[
\widehat{\mathcal B}_{\phi}(i0)
=\pi\int_0^\infty Y_0(y)\phi(y)\frac{dy}{y}. \tag{2}
\]

Similarly,
\[
\check{\mathcal B}_{\phi}(ir)
=\frac4\pi\cos(\pi r)\int_0^\infty K_{-2r}(y)\phi(y)\frac{dy}{y}
=\frac4\pi\cos(\pi r)\int_0^\infty K_{2r}(y)\phi(y)\frac{dy}{y}, \tag{3}
\]
because the supplied integral representation shows \(K_{-\nu}=K_\nu\). At \(r=0\), this is simply \((4/\pi)\int K_0\phi\,dy/y\). The factors \(\cos(\pi r)\) are bounded above and away from zero on \(0\le r\le R\).

### 2. The small-\(y\) estimates

For real \(\nu\in[-\nu_0,\nu_0]\), differentiating the supplied \(J_\nu\)-series gives
\[
\partial_\nu J_\nu(y)
=\sum_{k\ge0}\frac{(-1)^k(y/2)^{2k+\nu}}
 {k!\Gamma(k+\nu+1)}
 \left(\log\frac y2-\psi(k+\nu+1)\right).
\]
Here \(k+\nu+1\ge25/32\). Elementary uniform bounds for \(\Gamma\) and \(\psi\) on this ray, together with the factorial series, give, for \(0<y\le1\),
\[
|\partial_\nu J_\nu(y)|
 \le C(1+|\log y|)y^{-2r},
 \qquad -2r\le\nu\le2r. \tag{4}
\]
Indeed, \(y^\nu\le y^{-2r}\), while the logarithmic factors are controlled by
\(\log(y/2)\) and \(1+\log(k+1)\), whose weighted series is convergent.

For \(r>0\),
\[
J_{2r}(y)-J_{-2r}(y)
=\int_{-2r}^{2r}\partial_\nu J_\nu(y)\,d\nu.
\]
Since \(\sin(\pi r)\ge2r\) on this range, (4) yields
\[
\left|\frac{\pi}{2\sin(\pi r)}
 (J_{2r}(y)-J_{-2r}(y))\right|
\le C(1+|\log y|)y^{-2r}. \tag{5}
\]
The same estimate holds at \(r=0\) by continuity.

For \(K_{2r}\), split the defining integral at
\[
V=\log(2/y).
\]
On \(0\le v\le V\), use \(e^{-y\cosh v}\le1\) and
\(\cosh(2rv)\le e^{2rv}\). This contributes at most
\[
\int_0^V e^{2rv}\,dv
\le C(1+|\log y|)y^{-2r}, \tag{6}
\]
uniformly as \(r\to0\), using \((e^u-1)/u\le e^u\).

For \(v\ge V\), use
\[
e^{-y\cosh v}\le e^{-ye^v/2},
\qquad s=\frac{ye^v}{2}\ge1.
\]
Then
\[
\int_V^\infty e^{-y\cosh v}\cosh(2rv)\,dv
\le C y^{-2r}\int_1^\infty e^{-s}s^{2r-1}\,ds
\le Cy^{-2r}. \tag{7}
\]
Thus
\[
K_{2r}(y)\le C(1+|\log y|)y^{-2r},\qquad 0<y\le1. \tag{8}
\]

### 3. The large-\(y\) estimates

The \(J_\nu\)-series and its \(y\)- and order-derivatives are uniformly bounded at \(y=1\) for \(0\le\nu\le\nu_0\). Writing
\[
Y_\nu=\frac{\cos(\pi\nu)J_\nu-J_{-\nu}}{\sin(\pi\nu)}
\]
and expressing \(J_\nu-J_{-\nu}\) as an order integral removes the apparent singularity at \(\nu=0\). Consequently, \(Y_\nu(1)\) and \(Y_\nu'(1)\) are also uniformly bounded, including at \(\nu=0\).

For either \(g=J_\nu\) or \(Y_\nu\), put \(u(y)=\sqrt y\,g(y)\). The supplied equation becomes
\[
u''+\left(1+\frac{1/4-\nu^2}{y^2}\right)u=0.
\]
With \(E(y)=|u(y)|^2+|u'(y)|^2\),
\[
|E'(y)|\le \frac{C}{y^2}E(y).
\]
Since the initial data at \(1\) are uniformly bounded and \(y^{-2}\) is integrable,
\[
E(y)\le C,\qquad y\ge1.
\]
Therefore
\[
|J_\nu(y)|+|Y_\nu(y)|\le Cy^{-1/2},\qquad y\ge1, \tag{9}
\]
uniformly in \(0\le\nu\le\nu_0\). This is an energy estimate, not an asymptotic.

Let \(D=y\,d/dy\), \(\nu=2r\), and \(h=y^{-2}\phi\). The Bessel equation gives
\[
y^2g=(\nu^2-D^2)g.
\]
Since \(D\) is self-adjoint for the measure \(dy/y\), compact support permits
\[
\int_0^\infty g\phi\,\frac{dy}{y}
=\int_0^\infty g(\nu^2h-D^2h)\,\frac{dy}{y}. \tag{10}
\]
If \(\mathcal L=t\,d/dt\), then
\[
D^2h=y^{-2}(\mathcal L-2)^2F(y/Y),
\]
so
\[
|\nu^2h-D^2h|\le CA_2y^{-2}. \tag{11}
\]
When the support lies in \(y\ge1\), (9)–(11) imply
\[
\left|\int g\phi\,\frac{dy}{y}\right|
\le CA_2\int_{a_0Y}^{b_0Y}y^{-7/2}\,dy
\le C_{a_0,b_0}A_2Y^{-5/2}. \tag{12}
\]
Equation (1) therefore bounds the large-scale \(\widehat{\mathcal B}\)-transform.

For \(K_{2r}\), using \(\cosh v\ge1+v^2/2\) and
\(2rv\le yv^2/4+4r^2/y\), the integral representation gives
\[
K_{2r}(y)\le Ce^{-y},\qquad y\ge1. \tag{13}
\]
Hence its large-scale integral is \(O(A_2e^{-cY})\).

### 4. All scales and complex tests

Set
\[
Y_-=\min(1,b_0^{-1}),\qquad Y_+=\max(1,a_0^{-1}).
\]
If \(Y\le Y_-\), the support is in \(y\le1\). Integrating (5) and (8), and using
\[
1+|\log y|\le C(1+|\log Y|),\qquad
y^{-2r}\le C_{a_0}Y^{-2r}
\]
on \([a_0Y,b_0Y]\), proves the required estimate.

If \(Y\ge Y_+\), the support is in \(y\ge1\), and (12)–(13) are stronger than the target since \(Y^{-5/2}+e^{-cY}\ll(1+Y)^{-1}\).

The remaining interval \([Y_-,Y_+]\) is compact. There, (5), (8), (9), and (13) give an \(O_{a_0,b_0}(A_2)\) bound directly, while the proposed right-hand side is bounded below by a positive constant uniformly in \(Y\) and \(r\). All estimates use absolute values, so complex \(F\) is allowed.

### 5. Check of the printed log-free failure

Let \(L=\log(1/Y)\) and \(r=L^{-2}\). For a fixed nonnegative bump with
\(\int F(t)\,dt/t>0\), take \(0\le v\le L/2\). On \(y\in[a_0Y,b_0Y]\),
\[
y\cosh v\le ye^v\le b_0\sqrt Y,
\]
so the \(K_{2r}\)-integrand is bounded below by a positive constant for large \(Y\). Thus
\[
K_{2r}(y)\gg L,
\qquad
\check{\mathcal B}_{\phi}(ir)\gg L.
\]
But \(Y^{-2r}=e^{2/L}\to1\), so the printed log-free right side remains bounded. Its failure is therefore genuine.

Finally, if \(Y,Y^{-1}\le x^K\), then
\[
1+|\log Y|\le1+K\log x.
\]
After a Cauchy step, the square satisfies
\[
C(1+K\log x)^2\le x^\epsilon
\]
for every fixed \(K,\epsilon>0\), once \(x\) exceeds a threshold depending only on \(K,\epsilon\). This absorption is purely analytic. If \(\sum_kA_{2,k}<\infty\), the same constants apply termwise and the resulting bounds sum absolutely.
