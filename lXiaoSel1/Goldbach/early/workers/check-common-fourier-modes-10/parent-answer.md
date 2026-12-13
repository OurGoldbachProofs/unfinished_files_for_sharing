## Verdict: FAIL, narrowly and repairably

The Fourier calculus is essentially correct, but (18) violates the required truncation convention, and the later spectral input does not explicitly split the sign of \(u\). The first issue makes the displayed identity false as written.

### 1. Actual counterexample to the notation in (18)

The symbol \(\mathcal K_{\ne0}\) in (18) ordinarily denotes the full nonzero-frequency part, whereas its right-hand side only contains \(0<|m|\le M_*\). This is not merely cosmetic.

Take
\[
C=\tfrac12,\qquad \mathfrak a=u=z=1,\qquad Y=Z=1,
\]
and let \(\beta(1,1)=1\) be the only nonzero coefficient. Since
\[
\psi(c/C)\ne0\Longrightarrow \tfrac12\le 2c\le\tfrac52,
\]
the only positive integer \(c\) is \(c=1\), and \(\psi(c/C)=\psi(2)=1\). At modulus \(1\), the phase and Kloosterman sum are both \(1\). Thus the full nonzero-frequency part is
\[
D\sum_{m\ne0}\widehat\psi(mD)
=\sum_{b\in\mathbb Z}\psi(b/D)-D\widehat\psi(0).
\]
Call this \(G(D)\). It is real-analytic for \(D>0\), by the uniformly convergent Poisson representation. For \(D<2/5\), no positive integer lies in \([D/2,5D/2]\), while \(\psi(0)=0\), so
\[
G(D)=-D\widehat\psi(0)\ne0.
\]
Hence \(G\) is not identically zero and has only isolated zeros. Consequently one may choose arbitrarily large, polynomially bounded \(D\) with \(G(D)\ne0\), in particular \(D>x^\delta/2\). Then
\[
M_*=x^\delta C/D=\frac{x^\delta}{2D}<1.
\]
The truncated nonzero set is empty, so the right side of (18) is zero, while the full \(\mathcal K_{\ne0}\) equals \(G(D)\ne0\). This is an admissible counterexample to (18) under its displayed notation.

The required correction is
\[
\mathcal K_{\rm tr}:=
D\sum_{u,z}\beta(u,z)
\sum_{\substack{c\ge1\\(c,z)=1}}\frac{\psi(c/C)}c
\sum_{\substack{m\in\mathbb Z\\0<|m|\le M_*}}
\widehat\psi(mD/c)S(m\bar z,\mathfrak au;c),
\]
and then
\[
\mathcal K=\mathcal K_{\rm tr}+\mathcal K_0+\mathcal E_{\rm tail}.
\]
Equation (18) must have \(\mathcal K_{\rm tr}\), not \(\mathcal K_{\ne0}\), on the left.

### 2. Signed cusp conversion is correct

With \(M=|m|\), \(\sigma=\operatorname{sgn}(m)\), and \(n=\mathfrak au\),
\[
S(\sigma M\bar z,n;c)=S(M\bar z,\sigma n;c)
\]
follows from \(d\mapsto-d\). Inverting the supplied premise gives
\[
S(M\bar z,\sigma n;c)
=e(-\sigma n/z)S_{\infty,1}(M,\sigma n;c\sqrt z).
\]
Thus the extracted scalar
\[
C\sqrt z\,e(-\sigma\mathfrak au/z)
\]
and measure \(1/(c\sqrt z)\) are exact. The condition \((c,z)=1\) is retained. No extra \(1/z\) factor appears.

The normalization \(D/C\) is extracted once. However, the self-audit’s statement that the “sole \(D/C\)” is the outer factor is literally inaccurate: \(Q=PD/C\) also necessarily occurs inside the Fourier argument. The correct statement is that the **measure-normalizing prefactor** \(D/C\) occurs once.

### 3. Common Fourier representation and mixed bounds

The coordinate identities are correct:
\[
t=\frac Cc\sqrt{\frac{vw}{\zeta}},\qquad
\frac{\sigma MD}{c}
=\sigma\frac{PD}{C}\,t\sqrt{\frac{v\zeta}{w}}.
\]
Hence the normalized amplitude is exactly
\[
H_{P,\sigma}
=\psi\!\left(\frac{\sqrt{vw/\zeta}}t\right)
\widehat\psi\!\left(\sigma Qt\sqrt{\frac{v\zeta}{w}}\right),
\qquad Q=\frac{PD}{C}.
\]

On the support of the fixed cutoff,
\[
A=\sqrt{vw/\zeta},\qquad B=\sqrt{v\zeta/w}
\]
are bounded above and away from zero. Since \(\psi(A/t)\) is supported only when \(A/t\in[1/2,5/2]\), one has
\[
\frac{2A}{5}\le t\le2A.
\]
Thus all \(t\)-supports lie in one fixed compact subinterval of \((0,\infty)\). Every mixed derivative is a finite combination of bounded derivatives of \(\psi(A/t)\) and terms
\[
Q^a\widehat\psi^{(a)}(\sigma QtB).
\]
Because \(tB\) is bounded away from zero, Schwartz decay controls these uniformly for every \(Q>0\). Periodization introduces only finitely many translates, so integration by parts gives the claimed summable coefficient bounds. The logarithmic \(t\)-derivatives are the right uniform seminorm; the dyadic \(q\)-partition preserves it and has only \(O(1)\) active indices. This part passes.

### 4. Sliced beta norms and the missing sign split

The Fourier phases preserve both required norms:
\[
\sum_{u,z}|\beta_k(u,z)|^2=B^2,
\qquad
\sum_{n,z}|\beta_k(\nu n,z)|^2
=\sum_{n,z}|\beta(\nu n,z)|^2=B_\nu^2,
\]
because both phase factors have modulus one. The cusp phase also preserves these norms if absorbed into the weight.

The candidate does not, however, explicitly split \(u\) before invoking signed Kuznetsov. Its schematic transform with branch \(\operatorname{sgn}(\sigma\mathfrak au)\) is not one fixed Bessel branch while both signs of \(u\) remain summed. Define instead
\[
\beta_{k,\varepsilon}(u,z)
=\beta_k(u,z)\mathbf 1_{\varepsilon u>0},
\qquad \varepsilon=\pm1.
\]
For fixed \((\sigma,\varepsilon)\),
\[
\operatorname{sgn}(\sigma\mathfrak au)
=\sigma\,\operatorname{sgn}(\mathfrak a)\,\varepsilon,
\]
so the signed Kuznetsov branch is fixed. The interval \(I_P\), phase
\[
\omega_k=\frac r{4P},
\]
and test function remain independent of \(z\) and spectral height. This is a purely algebraic correction, not a missing estimate.

Therefore the finite analytic core passes after these repairs, but the submitted equation (18) and spectral-branch formulation do not pass as written.
