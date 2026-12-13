## PASS

Set
\[
\widehat\psi(\xi)=\int_{\mathbb R}\psi(t)e(-t\xi)\,dt,\qquad
S(r,s;c)=\sum_{\substack{d\bmod c\\(d,c)=1}}e\!\left(\frac{rd+s\bar d}{c}\right).
\]
All constants below may depend on the fixed \(\psi\), the fixed polynomial bounds, and fixed derivative orders, but not on the moving variables.

### 1. Poisson expansion and common truncation

Since \((c,bz)=1\) is equivalent to \((c,z)=1\) and \((b,c)=1\), Poisson summation on each reduced residue class gives, exactly,
\[
\mathcal K
=D\sum_{u,z}\beta(u,z)
 \sum_{\substack{c\ge1\\(c,z)=1}}\frac{\psi(c/C)}c
 \sum_{m\in\mathbb Z}\widehat\psi(mD/c)S(m\bar z,\mathfrak au;c).
\tag{1}
\]
This agrees with the supplied formula, including the transform sign.

Put
\[
M_*=x^\delta C/D
\]
for any fixed \(\delta>0\). On the support of \(\psi(c/C)\),
\[
C/2\le c\le 5C/2.
\]
Thus, for every Schwartz decay order \(L\),
\[
\sum_{|m|>M_*}\left|\widehat\psi(mD/c)\right|
 \ll_L\sum_{|m|>M_*}
 \left(1+|m|D/C\right)^{-L}
 \ll_L x^{-\delta(L-1)}.
\tag{2}
\]
Using \(|S(r,s;c)|\le c\), the number of supported \(c\)'s is \(O(1+C)\), and
\[
\sum_{u,z}|\beta(u,z)|\ll \sqrt{YZ}\,B,
\]
the discarded contribution is
\[
\ll_L D(1+C)\sqrt{YZ}\,B\,x^{-\delta(L-1)}.
\]
All displayed parameters are polynomially bounded, so choosing \(L\) after the target \(A\) proves
\[
\mathcal K-\mathcal K_{|m|\le M_*}
=O_A(x^{-A}B).
\tag{3}
\]
This is one truncation common to every \(u,z,c\). If \(M_*<1\), the retained nonzero-frequency set is empty; no assumption such as \(C/D\gg1\) was used.

For \(m=0\), \(S(0,n;c)\) is the Ramanujan sum \(c_n(c)\). Since \(\mathfrak au\ne0\),
\[
|c_{\mathfrak au}(c)|\le(\mathfrak au,c)\le \tau(|\mathfrak au|)\ll_\varepsilon x^\varepsilon.
\]
Consequently
\[
\begin{aligned}
|\mathcal K_0|
&\le D|\widehat\psi(0)|
 \sum_{u,z}|\beta(u,z)|
 \sum_{c\ge1}\frac{|\psi(c/C)|}{c}|c_{\mathfrak au}(c)|  \\
&\ll_\varepsilon x^\varepsilon D\sqrt{YZ}\,B.
\end{aligned}
\tag{4}
\]
This is the required separate zero-frequency cost.

### 2. Signed conversion and the exact cusp scalar

For positive \(M\), the elementary symmetry
\[
S(-M\bar z,n;c)=S(M\bar z,-n;c)
\]
follows by replacing the reduced residue \(d\) by \(-d\). Hence, with
\[
\sigma=\operatorname{sgn}(m),\qquad M=|m|,\qquad n=\mathfrak au,
\]
we have
\[
S(\sigma M\bar z,n;c)=S(M\bar z,\sigma n;c).
\]
The supplied cusp identity gives
\[
S(M\bar z,\sigma n;c)
=e(-\sigma n/z)S_{\infty,1}(M,\sigma n;c\sqrt z).
\tag{5}
\]
Thus negative Poisson frequencies have been converted to positive \(M\), while the second index becomes \(\sigma n\). No Fourier sign was discarded: \(\widehat\psi(\sigma MD/c)\) remains signed.

The Poisson factor is normalized as
\[
\frac Dc=\frac DC\,\frac{C\sqrt z}{c\sqrt z}.
\tag{6}
\]
Therefore the exact fixed-\(z\) scalar before restoring \(D/C\) is
\[
C\sqrt z\,e(-\sigma\mathfrak au/z).
\tag{7}
\]
The condition \((c,z)=1\) remains in the Kloosterman sum.

### 3. The common normalized amplitude

Partition positive integers into half-open dyadic intervals
\[
I_P=\{M\in\mathbb Z:P<M\le \min(2P,M_*)\},
\qquad P=2^j,\quad P\ge \tfrac12.
\]
The final interval may be clipped. In particular, \(P=1/2\) gives the singleton \(I_{1/2}=\{1\}\) when retained. Generally
\[
\#I_P\le P+1\ll P,
\]
so the dyadic scale \(P\) is not being confused with the cardinality.

For \(M\in I_P\), set
\[
v=M/P,\qquad w=|u|/Y,\qquad \zeta=z/Z,
\]
and
\[
t=\frac{4\pi\sqrt{|\mathfrak a|M|u|}}{c\sqrt z\,Y_0},
\qquad
Y_0=\frac{4\pi\sqrt{|\mathfrak a|PY}}{C\sqrt Z}.
\]
Direct substitution gives
\[
t=\frac Cc\sqrt{\frac{vw}{\zeta}},
\qquad
\frac cC=\frac{\sqrt{vw/\zeta}}t,
\tag{8}
\]
and
\[
\frac{\sigma MD}{c}
=\sigma\frac{PD}{C}\,t\sqrt{\frac{v\zeta}{w}}.
\tag{9}
\]
Hence the complete smooth amplitude is
\[
H_{P,\sigma}(v,w,\zeta;t)
=
\psi\!\left(\frac{\sqrt{vw/\zeta}}t\right)
\widehat\psi\!\left(
\sigma\frac{PD}{C}t\sqrt{\frac{v\zeta}{w}}
\right).
\tag{10}
\]

Choose a fixed \(\chi\in C_c^\infty((1/2,5/2))\), equal to one on \([1,2]\), and periodize
\[
\chi(v)\chi(w)\chi(\zeta)H_{P,\sigma}(v,w,\zeta;t)
\]
with common period \(4\) in each variable. The periodization is smooth and agrees with \(H_{P,\sigma}\) on the dyadic box. Write
\[
H_{P,\sigma}(v,w,\zeta;t)
=\sum_{\mathbf r=(r,s,\ell)\in\mathbb Z^3}
h_{P,\sigma,\mathbf r}(t)
e\!\left(\frac{rv+sw+\ell\zeta}{4}\right),
\tag{11}
\]
where
\[
h_{P,\sigma,\mathbf r}(t)
=\frac1{4^3}\int_{[0,4]^3}
G_{P,\sigma}(v,w,\zeta;t)
e\!\left(-\frac{rv+sw+\ell\zeta}{4}\right)\,dv\,dw\,d\zeta.
\tag{12}
\]

On the fixed support of \(\chi\), all derivatives of
\[
\sqrt{vw/\zeta},\qquad \sqrt{v\zeta/w}
\]
and their reciprocals are bounded. Moreover, the support of
\(\psi(\sqrt{vw/\zeta}/t)\) forces \(t\) into a fixed compact subinterval of \((0,\infty)\). Thus differentiation in \(t\) never encounters \(t=0\). If
\[
Q=PD/C,
\]
every mixed derivative is a finite sum involving
\[
Q^a\widehat\psi^{(a)}\!\left(\sigma Qt\sqrt{v\zeta/w}\right),
\]
together with bounded derivatives of the square-root factors and of
\(\psi(\sqrt{vw/\zeta}/t)\). Schwartz decay gives, uniformly in \(Q>0\),
\[
\sup_{t>0}
\max_{j\le J}
\left\|\partial_v^\alpha\partial_w^\beta
\partial_\zeta^\gamma
(t\partial_t)^jG_{P,\sigma}\right\|_\infty
\ll_{\alpha,\beta,\gamma,J,\psi}1.
\tag{13}
\]
Integrating (12) by parts \(N\) times in each torus variable therefore gives
\[
\max_{j\le J}\|(t\partial_t)^jh_{P,\sigma,\mathbf r}\|_\infty
\ll_{J,N,\psi}
\prod_{\nu=1}^3(1+|r_\nu|)^{-N}.
\tag{14}
\]
Taking \(N>1\),
\[
\sum_{\mathbf r\in\mathbb Z^3}
\max_{j\le J}\|(t\partial_t)^jh_{P,\sigma,\mathbf r}\|_\infty
\ll_{J,\psi}1.
\tag{15}
\]
This explicitly charges every derivative of \(\widehat\psi\) and every mixed derivative used in Fourier integration by parts.

If the Bessel test must have one dyadic support, choose a fixed smooth partition
\(\sum_q\eta(2^qt)=1\), and replace \(h\) by
\[
h_{P,\sigma,\mathbf r,q}(t)=\eta(2^qt)h_{P,\sigma,\mathbf r}(t).
\]
Since \(h\) has fixed compact support, only \(O(1)\) indices \(q\) occur, and
\[
\|(t\partial_t)^j\eta(2^qt)\|_\infty
=\|(s\partial_s)^j\eta(s)\|_\infty.
\]
Thus (15) remains valid. For the physical argument \(x\), \(h(x/Y_0)\) has the same logarithmic derivatives; ordinary derivatives carry exactly \(Y_0^{-j}\).

### 4. Absolutely summable spectral input

Let \(k=(\mathbf r,q)\), and define
\[
\beta_k(u,z)
=\beta(u,z)e\!\left(\frac{s|u|}{4Y}\right)e\!\left(\frac{\ell z}{4Z}\right),
\qquad
\omega_k=\frac r{4P}.
\tag{16}
\]
For every \(k\),
\[
\sum_{u,z}|\beta_k(u,z)|^2=B^2.
\tag{17}
\]
Equations (1), (5), (6), and (11) give the exact pre-spectral identity
\[
\begin{aligned}
\mathcal K_{\ne0}
={}&\frac DC
\sum_{\sigma=\pm1}\sum_P\sum_k
\sum_{u,z}\beta_k(u,z)\,
C\sqrt z\,e(-\sigma\mathfrak au/z)\\
&\quad\times
\sum_{M\in I_P}e(M\omega_k)
\sum_{\substack{c\ge1\\(c,z)=1}}
\frac{S_{\infty,1}(M,\sigma\mathfrak au;c\sqrt z)}
     {c\sqrt z}
h_{P,\sigma,k}\!\left(
\frac{4\pi\sqrt{|\mathfrak a|M|u|}}
     {c\sqrt z\,Y_0}
\right).
\end{aligned}
\tag{18}
\]
The \(k\)-sum is absolutely summable by (15), so this is a legitimate linear identity for arbitrary complex \(\beta\). The interval \(I_P\) and phase \(\omega_k\) are independent of \(z\).

Applying the supplied signed Kuznetsov formula at each fixed \(z\), its Maass packet has, schematically,
\[
\sum_j\mathcal B^{\operatorname{sgn}(\sigma\mathfrak au)}_{j,z}
   (h_{P,\sigma,k})
R_{j,\infty}(M)R_{j,1}(\sigma\mathfrak au),
\]
with the source's holomorphic, continuous and diagonal packets interpreted similarly. Consequently its \(M\)-factor is exactly
\[
\sum_{M\in I_P}e(M\omega_k)R_{j,\infty}(M),
\]
which is the required common input to the one-interval/one-phase level-average theorem. The spectral height enters only through the standard signed Bessel functional. The cusp parameter \(1/z\) at infinity is unchanged. No oldform statement is used here, and the cusp phase in (7) is not inserted a second time.

No full-interval completion is needed because the stated theorem accepts the clipped interval \(I_P\). If only a full-interval version were available, discrete Fourier completion on a cyclic interval of length \(2P\) would cost \(O(\log P)\): the Fourier coefficients of an interval indicator have total variation \(O(\log P)\). They depend only on \(P,I_P\), never on \(z\), and each coefficient changes only the single phase \(\omega_k\).

### Self-audit

- If \(PD/C\gg1\), Schwartz decay strengthens (14) to \(O_{J,N}((PD/C)^{-N})\).
- If \(|\mathfrak a|\asymp x^{1+\kappa}\), it enters through \(Y_0\), the Bessel argument, and the phase, but not through the mixed-derivative constants.
- If \(\operatorname{sgn}(m)\operatorname{sgn}(\mathfrak au)<0\), then \(\sigma\mathfrak au<0\); the signed Kuznetsov branch is the opposite-sign branch, while \(h\) still contains \(\widehat\psi(\sigma\cdot)\). The cusp scalar is \(e(-\sigma\mathfrak au/z)=e(|\mathfrak au|/z)\). A later positive-index oldform packet therefore sees the opposite phase, independently of \(m\).
- A single nonzero \(\beta\) is covered directly; no cancellation or positivity was used.
- The sole \(D/C\) is the outer factor in (18). The sole residual normalization is \(C\sqrt z\).
- Before Fourier separation, the weights depend on \(m,z\) through \(v,\zeta\). After separation, \(h_{P,\sigma,k}\) depends only on \(P,\sigma,k,t\); the \(z,m\)-phases are respectively in \(\beta_k\) and \(e(M\omega_k)\).
- The spectral height occurs only in the Bessel transform. The condition \((c,z)=1\) remains exactly where displayed.

All requested endpoint, sign, truncation, norm, and mixed-seminorm claims are therefore proved.
