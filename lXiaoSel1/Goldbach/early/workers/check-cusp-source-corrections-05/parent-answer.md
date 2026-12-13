## Corrected verdict

The latest negative conclusions do not survive the source corrections.

1. The actual scalar is
   \[
   P_0=\frac{PC^4Z}{aPY+C^2Z}
      =\frac{PC^2Z}{Z+T_0}
      =\frac{PC^2}{1+T_0/Z},
   \qquad T_0=\frac{aPY}{C^2}.
   \]
   Thus the root expression with an additional factor \(Z\) is wrong.

2. At level \(z\), both relevant cusps have parameter \(1/z\):
   \[
   \mu(1)=\frac{(1,z)}z=\frac1z,\qquad
   \mu(\infty)=\mu(1/z)=\frac{(z,1)}z=\frac1z.
   \]
   The claim \(\mu(\infty)=1\) comes from using the wrong representative \(1/1\), which is the cusp \(1\), not infinity.

3. Pascadi Lemma D gives, for exceptional parameters,
   \[
   \widehat{\mathcal B}_\phi(ir),\check{\mathcal B}_\phi(ir)
   \ll \frac{1+Y^{-2r}}{1+Y}.
   \]
   Hence the exceptional transform has the large-\(Y\) denominator. The earlier objection based only on Drappeau Lemma 4.4 is inapplicable.

With these corrections, the regular fixed-level estimate and the exceptional level-averaged estimate both produce the same
\[
P_0=\frac{PC^2Z}{Z+T_0}.
\]
I therefore recover the source’s two terms in `ana:spectral-polynomial`, with no extra \(Z\), no missing coefficient-mass factor \(P\), and no second exceptional level-Cauchy factor.

There is one branchwise phase correction: for \(u<0\), the residual packet phase is \(e(+n/z)\), not \(e(-n/z)\). This changes no norm or scalar. No remaining power-factor defect is visible within this spectral packet, conditional on the supplied ABL, Pascadi, and Kuznetsov inputs. This is not a verdict on the later dispersion or on \(G(a)\).

---

# 1. Fixed-level Poisson and cusp conversion

Put \(a=\mathfrak a=N>0\). For a fixed level \(z\), the nonzero-frequency part of the kernel is
\[
\mathcal K_{z,I}
=
D\sum_u\beta(u,z)
\sum_{\substack{c\ge1\\(c,z)=1}}
\frac{\psi(c/C)}c
\sum_{m\in I}
\widehat\psi\!\left(\frac{mD}{c}\right)
S(m\bar z,au;c).
\tag{1}
\]
The restriction \((c,z)=1\) comes from
\[
(c,bz)=1\iff (c,z)=1,\ (b,c)=1.
\]

For \(q=z=rs\), \(r=z\), \(s=1\), Drappeau Lemma 4.3 uses
\[
\sigma_\infty=I,\qquad
\sigma_1=
\begin{pmatrix}
\sqrt z&0\\
\sqrt z&1/\sqrt z
\end{pmatrix},
\]
and gives
\[
S_{\infty,1}(m,n;c\sqrt z)
=
e(n/z)S(m\bar z,n;c),
\qquad (c,z)=1.
\tag{2}
\]
There is no magnitude factor. Consequently,
\[
S(m\bar z,au;c)
=
e(-au/z)S_{\infty,1}(m,au;c\sqrt z).
\tag{3}
\]

The exact scalar conversion is
\[
\frac Dc
=
\frac DC\,\frac{C\sqrt z}{c\sqrt z}.
\tag{4}
\]
Thus, if
\[
\begin{aligned}
\mathcal L_{z,I}
={}&C\sqrt z\sum_u\beta(u,z)e(-au/z)
\sum_{\substack{c\ge1\\(c,z)=1}}\psi(c/C)\\
&\qquad\times
\sum_{m\in I}\widehat\psi\!\left(\frac{mD}{c}\right)
\frac{S_{\infty,1}(m,au;c\sqrt z)}{c\sqrt z},
\end{aligned}
\tag{5}
\]
then
\[
\boxed{\mathcal K_{z,I}=\frac DC\,\mathcal L_{z,I}.}
\tag{6}
\]
The residual fixed-level scalar is therefore \(C\sqrt z\), not \(C\sqrt Z\) and not \(C\sqrt{Zz}\). The factor \(D/C\) is restored only after the spectral estimate.

---

# 2. Normalized variables and the common \(m\)-functional

For a positive block, put
\[
Y_0=\frac{4\pi\sqrt{aPY}}{C\sqrt Z},\qquad
v=\frac mP,\qquad
w=\frac uY,\qquad
\zeta=\frac zZ,
\]
and
\[
t=\frac{4\pi\sqrt{amu}}{c\sqrt z\,Y_0}.
\tag{7}
\]
Then
\[
t=\frac{C\sqrt{vw/\zeta}}c,\qquad
\frac cC=\frac{\sqrt{vw/\zeta}}t.
\tag{8}
\]
The Fourier-transform argument is
\[
\frac{mD}{c}
=
\frac{PD}{C}\,t\sqrt{\frac{v\zeta}{w}}.
\tag{9}
\]
For signed blocks, the square roots use absolute values and the sign is retained in the argument of \(\widehat\psi\). Thus the normalized amplitude is
\[
F(v,w,\zeta,t)
=
\psi\!\left(\frac{\sqrt{vw/\zeta}}t\right)
\widehat\psi\!\left(
\frac{PD}{C}\,t\,\operatorname{sgn}(m)
\sqrt{\frac{v\zeta}{w}}
\right).
\tag{10}
\]
It has no dependence on \(a\). On the fixed compact boxes in \(v,w,\zeta\), expand
\[
F(v,w,\zeta,t)
=
\sum_{\mathbf k\in\mathbb Z^3}
h_{\mathbf k}(t)
e(k_1v+k_2w+k_3\zeta).
\tag{11}
\]
The \(h_{\mathbf k}\) have summable coefficient norms, with enough decay to control the fixed number of Bessel derivatives required below. The parameter \(PD/C\) in (10) can be absorbed using the stated decay of \(\widehat\psi\); under the cutoff \(P\ll x^\epsilon C/D\), this costs only \(x^\epsilon\), not a power of \(P\).

For a fixed mode,
\[
e(k_1v)=e(k_1m/P)=e(m\omega_{\mathbf k}),
\qquad
\omega_{\mathbf k}=k_1/P,
\tag{12}
\]
while the \(u,z\) phases are absorbed into the coefficient
\[
\beta_{\mathbf k}(u,z)
=
\beta(u,z)e(k_2u/Y+k_3z/Z)e(-au/z).
\tag{13}
\]
Thus the interval \(I\) and the phase \(\omega_{\mathbf k}\) are common to every level. This is exactly what Pascadi Theorem J requires.

There is no Jacobian in passing from \(m\) to \(v=m/P\): \(m\) remains an integer summation variable. Hence
\[
b_m=1_I(m)e(m\omega_{\mathbf k})
\]
has
\[
\boxed{\|b\|_2^2=\sum_{m\in I}|b_m|^2=\#I\asymp P.}
\tag{14}
\]
This is the sole coefficient-mass factor \(P\) on the \(m\)-side.

For a nonempty endpoint interval with comparison length below \(1/2\), one uses the large-sieve length \(1/2\). Since \(Z\ge1\), this is absorbed by the source’s \(L+Z+T_0\) or \(Y+Z\) factors.

---

# 3. The two cusp parameters

Drappeau’s parameter is
\[
\mu(u/w)=\frac{(w,q/w)}q.
\]
At level \(q=z\):

- The cusp \(1\) is represented by \(1/1\), so
  \[
  \mu(1)=\frac{(1,z)}z=\frac1z.
  \]

- Infinity is equivalent to \(1/z\), not to \(1/1\). Hence
  \[
  \mu(\infty)=\mu(1/z)
  =\frac{(z,z/z)}z
  =\frac{(z,1)}z
  =\frac1z.
  \]

Pascadi’s preliminaries state this explicitly: infinity is represented by \(1/q\), and the canonical identity scaling for infinity is compatible with that representative. Likewise, for \(q=rs\), \((r,s)=1\), the cusp \(1/s\) has parameter \(1/q\). Here \(s=1\).

Therefore the supplied regular large sieve, at either cusp, gives
\[
\mathfrak Q_{z,\mathfrak c}(T;b)
\ll_\epsilon
(zLT)^\epsilon
\left(T^2+\frac Lz\right)\|b\|_2^2.
\tag{15}
\]
This is precisely the source’s `ana:regular-large-sieve`. The earlier \(T^2+P\) factor at infinity resulted from the incorrect value \(\mu(\infty)=1\).

The scaling matrix at cusp \(1\) differs from Pascadi’s canonical scaling only by an allowed upper-triangular translation. Such a change multiplies Fourier coefficients by unit phases and does not alter any quadratic norm.

---

# 4. Compatibility of coefficient and transform normalizations

Drappeau’s Kuznetsov formula displays factors \(\sqrt{mn}\rho(m)\rho(n)\). In the DI/Pascadi normalization,
\[
R^M(n)=\sqrt{|n|}\,\rho^{\rm ABL}(n),
\]
so
\[
\sqrt{mn}\,\rho^{\rm ABL}(m)\rho^{\rm ABL}(n)
=
R^M(m)R^M(n).
\tag{16}
\]
Thus no further \(\sqrt P\) or \(\sqrt L\) is introduced.

The holomorphic normalization
\[
R^H_{jk,\mathfrak c}(n)
=
\left(\frac{(k-1)!}{(4\pi)^{k-1}}\right)^{1/2}
n^{-(k-1)/2}\psi_{jk,\mathfrak c}(n)
\]
and the continuous normalization
\[
R^E_{\mathfrak d,\mathfrak c}(n,t)
=
n^{it}\varphi_{\mathfrak d\mathfrak c}(n;1/2+it)
\]
are exactly the sequences appearing in Pascadi Lemma H. Hence the regular norm in the source is compatible with the transforms from Pascadi Proposition E.

For the test function
\[
\phi_{\mathbf k}(x)=h_{\mathbf k}(x/Y_0),
\]
Pascadi Lemma D gives:

- for regular spectral parameters,
  \[
  |\mathcal H_{\mathbf k}(r)|
  \ll
  \mathfrak h(Y_0)
  :=\frac{1+|\log Y_0|}{1+Y_0};
  \tag{17}
  \]

- for exceptional parameters \(r=\theta_j\), \(0<\theta_j<1/2\),
  \[
  |\widehat{\mathcal B}_{\phi_{\mathbf k}}(i\theta_j)|
  +
  |\check{\mathcal B}_{\phi_{\mathbf k}}(i\theta_j)|
  \ll
  \frac{1+Y_0^{-2\theta_j}}{1+Y_0}.
  \tag{18}
  \]

Since
\[
Y_0^2=16\pi^2\frac{T_0}{Z},
\tag{19}
\]
we have
\[
\mathfrak h(Y_0)^2
\ll_\epsilon \frac Z{Z+T_0},
\qquad
\frac1{(1+Y_0)^2}
\ll \frac Z{Z+T_0}.
\tag{20}
\]
The logarithmic factor in the regular estimate is harmless.

---

# 5. Oldform packet and both signs of \(u\)

Write
\[
u=\nu n,\qquad \nu\mid a^\infty,\qquad (n,a)=1.
\]
For positive \(u\), the supplied ABL identity is
\[
R_v(a\nu n)
=
\lambda_v(a\nu)
e\!\left(\frac{n(a\nu-1)}z\right)R_v(n).
\tag{21}
\]
The cusp conversion contributes \(e(-a\nu n/z)\), so
\[
e\!\left(\frac{n(a\nu-1)}z\right)e(-a\nu n/z)
=
e(-n/z).
\tag{22}
\]
Thus the positive branch is
\[
\boxed{
\beta_\nu^+(n,z)
=
1_{(n,a)=1}\beta(\nu n,z)e(-n/z).
}
\tag{23}
\]

For \(u=-\nu n\), the negative-index identity is
\[
R_v(-a\nu n)
=
\lambda_v(a\nu)
e\!\left(-\frac{n(a\nu-1)}z\right)R_v(-n).
\tag{24}
\]
Now the cusp conversion contributes
\[
e(-a(-\nu n)/z)=e(a\nu n/z),
\]
and therefore
\[
e\!\left(-\frac{n(a\nu-1)}z\right)e(a\nu n/z)
=
e(n/z).
\tag{25}
\]
Hence
\[
\boxed{
\beta_\nu^-(n,z)
=
1_{(n,a)=1}\beta(-\nu n,z)e(n/z).
}
\tag{26}
\]
The source’s displayed single formula is therefore the positive-\(u\) branch. The negative branch must be written separately. Both phases are unit modulus and do not change any \(\ell^2\) norm.

Define precisely
\[
b_{\nu,z,\pm}^2
=
\sum_{\substack{n>0\\(n,a)=1}}
|\beta(\pm\nu n,z)|^2,
\qquad
B_\nu^2=\sum_z(b_{\nu,z,+}^2+b_{\nu,z,-}^2).
\tag{27}
\]
The \(a\)-primary decomposition is unique, so
\[
\sum_\nu B_\nu^2\le B^2.
\tag{28}
\]

Let
\[
\theta_{\rm KS}=\frac7{64},\qquad
\vartheta=2\theta_{\rm KS}=\frac7{32}.
\]
The supplied ABL oldform packet estimate gives amplitude cost
\[
(a\nu)^{\theta_{\rm KS}+\epsilon}
=
(a\nu)^{\vartheta/2+\epsilon},
\tag{29}
\]
and therefore squared cost
\[
(a\nu)^{\vartheta+\epsilon}.
\tag{30}
\]
The ABL change of basis is made within the oldspace associated with a fixed newform; it does not move an eigenvalue across unrelated newforms. The same orthonormal spectral basis and positive spectral measure are retained on the \(m\)- and \(n\)-sides. The packet coefficient is prepared before Poisson separation, so it has no dependence on the future phase \(\omega\).

---

# 6. Regular spectrum and the exact \(P_0\)

Put
\[
L=\frac Y\nu.
\]
At fixed \(z,\nu\), the positive regular norm and the Bessel shell summation give
\[
\begin{aligned}
|\mathcal S_{z,\nu}|
\ll_\epsilon{}&
x^\epsilon
(a\nu)^{\vartheta/2}
\mathfrak h(Y_0)
b_{\nu,z}\sqrt P\\
&\times
\left[
\left(1+Y_0^2+\frac Lz\right)
\left(1+Y_0^2+\frac Pz\right)
\right]^{1/2}.
\end{aligned}
\tag{31}
\]
The two norm lengths are exactly:

- \(L/z\) at cusp \(1\), since \(\mu(1)=1/z\);
- \(P/z\) at infinity, since \(\mu(\infty)=1/z\).

The factor \(\sqrt P\) is exactly (14). No second \(P\) is introduced.

For the regular part, both large sieves are fixed-level estimates. Therefore one applies Cauchy over the approximately \(Z\) levels. Since the fixed-level cusp scalar is \(C\sqrt z\),
\[
\begin{aligned}
\left|
C\sum_{z\asymp Z}\sqrt z\,\mathcal S_{z,\nu}
\right|^2
&\le
C^2\left(\sum_{z\asymp Z}z\right)
\left(\sum_{z\asymp Z}|\mathcal S_{z,\nu}|^2\right)\\
&\ll C^2Z^2\sum_{z\asymp Z}|\mathcal S_{z,\nu}|^2.
\end{aligned}
\tag{32}
\]
Thus
\[
\begin{aligned}
|\mathcal L_{P,\nu}^{\rm reg}|^2
\ll_\epsilon{}&
x^\epsilon C^2Z^2P\,
\mathfrak h(Y_0)^2
(a\nu)^\vartheta
B_\nu^2\\
&\times
\left(1+Y_0^2+\frac LZ\right)
\left(1+Y_0^2+\frac PZ\right).
\end{aligned}
\tag{33}
\]
Using (19)–(20),
\[
\mathfrak h(Y_0)^2
\ll_\epsilon \frac Z{Z+T_0},
\tag{34}
\]
and
\[
1+Y_0^2+\frac LZ
\ll \frac{L+Z+T_0}{Z},
\qquad
1+Y_0^2+\frac PZ
\ll \frac{P+Z+T_0}{Z}.
\tag{35}
\]
The scalar part of (33) is therefore
\[
C^2Z^2P\,
\frac Z{Z+T_0}\,
\frac1Z\frac1Z
=
\frac{PC^2Z}{Z+T_0}.
\tag{36}
\]
Hence
\[
\boxed{
P_0
=
\frac{PC^2Z}{Z+T_0}
=
\frac{PC^4Z}{aPY+C^2Z}.
}
\tag{37}
\]
The regular term is
\[
\boxed{
P_0
\sum_{\nu\mid a^\infty}
(a\nu)^\vartheta
(L+Z+T_0)(P+Z+T_0)B_\nu^2,
\qquad L=Y/\nu.
}
\tag{38}
\]

This also shows exactly where a proposed
\[
\frac{PC^2Z}{1+T_0/Z}
=
\frac{PC^2Z^2}{Z+T_0}
\]
would acquire an extra \(Z\): it does not arise from either norm, the cusp conversion, or the level Cauchy step.

---

# 7. Exceptional transform and the level-averaged norm

For an exceptional Maass form, write
\[
\theta_j=\sqrt{\frac14-\lambda_j},
\qquad
\tau_j=2\theta_j\le\vartheta.
\]
Set
\[
X=\frac1{Y_0},
\qquad
X_0=1+\frac ZL=\frac{L+Z}{L},
\qquad
A=\frac X{\sqrt{X_0}}.
\tag{39}
\]
Pascadi Lemma D gives
\[
|\mathcal H_j|
\ll
\frac{1+X^{\tau_j}}{1+Y_0}.
\tag{40}
\]
This is the decisive difference from Drappeau’s weaker bound.

The source inequality
\[
1+X^{\tau_j}
\ll
(1+A)^{\tau_j}X_0^{\tau_j/2}
\tag{41}
\]
allows the factor \(X_0^{\tau_j/2}\) to be absorbed into the fixed-level \(n\)-norm by taking its exceptional weight to be \(\sqrt{X_0}\). Since
\[
\sqrt{X_0}
=
\sqrt{1+\frac ZL}
\ll \max\!\left(1,\frac zL\right)
\qquad(z\asymp Z),
\tag{42}
\]
this lies in the permitted range of Pascadi Theorem A. It yields
\[
\sum_{\rm exc}
(\sqrt{X_0})^{\tau_j}
\left|
\sum_n\beta_\nu(n,z)R_{j,1}(n)
\right|^2
\ll_\epsilon
(zL)^\epsilon
\left(1+\frac Lz\right)b_{\nu,z}^2.
\tag{43}
\]
Summing over \(z\asymp Z\) gives
\[
\left(1+\frac LZ\right)B_\nu^2
\tag{44}
\]
up to \(x^\epsilon\).

## 7.1 The common-interval \(m\)-norm

For a common interval and phase, Pascadi Theorem J gives
\[
\sum_{z\asymp Z}\sum_{\rm exc}
W^{\tau_j}
\left|
\sum_{m\in I}e(m\omega)R_{j,\infty}(m)
\right|^2
\ll_\epsilon
(ZP)^\epsilon P(P+Z)
\tag{45}
\]
when
\[
W\ll \max\!\left(P,\frac{Z^2}{P}\right).
\tag{46}
\]
For a partial interval, the source’s finite Fourier expansion of its indicator gives a logarithmic \(\ell^1\) cost and produces only common phases \(\omega+k/M\); no level-dependent phase is introduced.

The continuation to arbitrary \(W\ge1\) is also justified. At infinity, Lemma H and the corrected parameter \(\mu(\infty)=1/z\) give, at each level,
\[
\sum_{\rm exc}
\left|
\sum_m b_mR_{j,\infty}(m)
\right|^2
\ll_\epsilon
\left(1+\frac Pz\right)P.
\]
Summing over \(z\asymp Z\) gives the unweighted bound \(P(P+Z)\). If
\[
W\ge \max\!\left(P,\frac{Z^2}{P}\right),
\]
then
\[
(P+Z)^2\le 4P\max\!\left(P,\frac{Z^2}{P}\right),
\]
so
\[
W\ll \frac{PW^2}{(P+Z)^2}.
\]
Since \(\tau_j\le\vartheta\),
\[
W^{\tau_j}
\ll
1+
\left(\frac{PW^2}{(P+Z)^2}\right)^\vartheta.
\]
Consequently,
\[
\boxed{
\sum_{z\asymp Z}\sum_{\rm exc}
W^{\tau_j}
\left|
\sum_{m\in I}e(m\omega)R_{j,\infty}(m)
\right|^2
\ll_\epsilon
x^\epsilon P(P+Z)
\left[
1+
\left\{\frac{PW^2}{(P+Z)^2}\right\}^\vartheta
\right].
}
\tag{47}
\]
Taking \(W=1+A\) gives exactly the source’s common-interval norm.

---

# 8. Exceptional Cauchy is performed only once

The exceptional \(m\)-norm already sums over \(z\). Therefore one must not first apply fixed-level spectral Cauchy and then another Cauchy over levels. Instead,
\[
\begin{aligned}
\left|
C\sum_{z\asymp Z}\sqrt z
\sum_j \mathcal H_j A_{z,\nu,j}B_{z,j}
\right|^2
&\le
C^2
\left(\sum_{z,j}z|A_{z,\nu,j}|^2\right)
\left(\sum_{z,j}|B_{z,j}|^2\right)\\
&\ll
C^2Z
\left(\sum_{z,j}|A_{z,\nu,j}|^2\right)
\left(\sum_{z,j}|B_{z,j}|^2\right).
\end{aligned}
\tag{48}
\]
Thus the exceptional fixed scalar is \(C^2Z\), not \(C^2Z^2\).

Using (40), (41), (43), (47), and the squared packet cost gives
\[
\begin{aligned}
|\mathcal L_{P,\nu}^{\rm exc}|^2
\ll_\epsilon{}&
x^\epsilon
C^2Z\frac1{(1+Y_0)^2}
(a\nu)^\vartheta
\left(1+\frac LZ\right)B_\nu^2\\
&\times
P(P+Z)
\left[
1+
\left\{
\frac{P(1+A)^2}{(P+Z)^2}
\right\}^\vartheta
\right].
\end{aligned}
\tag{49}
\]
This is the corrected exceptional analogue of the earlier calculation.

Since
\[
\frac1{(1+Y_0)^2}
\ll \frac Z{Z+T_0},
\tag{50}
\]
the common large-\(Y_0\) factor is present.

## 8.1 The unpowered part

The “1” part of (49) is
\[
C^2Z\frac Z{Z+T_0}
\left(1+\frac LZ\right)P(P+Z)
=
P_0(L+Z)(P+Z).
\]
Hence it is bounded by
\[
P_0(a\nu)^\vartheta
(L+Z+T_0)(P+Z+T_0)B_\nu^2,
\]
and is absorbed into the regular term.

## 8.2 The powered part

Because \(2\vartheta=7/16<1\),
\[
(1+A)^{2\vartheta}\le 1+A^{2\vartheta}.
\tag{51}
\]
The new part is therefore bounded by
\[
C^2Z\frac1{(1+Y_0)^2}
\left(1+\frac LZ\right)P(P+Z)
\left(
\frac{a\nu P A^2}{(P+Z)^2}
\right)^\vartheta.
\tag{52}
\]
Now
\[
X^2
=
\frac{C^2Z}{16\pi^2aPY},
\qquad
Y=\nu L,
\qquad
X_0=\frac{L+Z}{L}.
\]
Therefore
\[
a\nu A^2
=
\frac{a\nu X^2}{X_0}
=
\frac{C^2Z}{16\pi^2P(L+Z)},
\tag{53}
\]
and hence
\[
\frac{a\nu P A^2}{(P+Z)^2}
=
\frac{C^2Z}
{16\pi^2(L+Z)(P+Z)^2}.
\tag{54}
\]
Substituting (54) into (52), and suppressing the harmless factor \(16\pi^2\), gives
\[
\begin{aligned}
& C^2Z\frac1{(1+Y_0)^2}
\left(1+\frac LZ\right)P(P+Z)
\left(
\frac{C^2Z}{(L+Z)(P+Z)^2}
\right)^\vartheta\\
&\qquad\ll
C^2\frac1{(1+Y_0)^2}P
(C^2Z)^\vartheta
(L+Z)^{1-\vartheta}
(P+Z)^{1-2\vartheta}.
\end{aligned}
\tag{55}
\]
Using (50),
\[
C^2\frac1{(1+Y_0)^2}P
\ll
\frac{PC^2Z}{Z+T_0}
=P_0.
\tag{56}
\]
Thus
\[
|\mathcal L_{P,\nu}^{\rm exc,power}|^2
\ll_\epsilon
x^\epsilon
P_0
(C^2Z)^\vartheta
(L+Z)^{1-\vartheta}
(P+Z)^{1-2\vartheta}
B_\nu^2.
\tag{57}
\]
Since \(L=Y/\nu\le Y\), and the packet bookkeeping gives \(\sum_\nu B_\nu^2\le B^2\),
\[
\boxed{
|\mathcal L_P^{\rm exc,power}|^2
\ll_\epsilon
x^\epsilon
P_0
(C^2Z)^\vartheta
(Y+Z)^{1-\vartheta}
(P+Z)^{1-2\vartheta}
B^2.
}
\tag{58}
\]

This is exactly the second term in the source, now with the same \(P_0\) as the regular term.

---

# 9. Reconstructed spectral polynomial

Combining (38) and (58),
\[
\boxed{
\begin{aligned}
|\mathcal L_P|^2\ll_\epsilon x^\epsilon P_0\bigg\{&
\sum_{\nu\mid a^\infty}
(a\nu)^\vartheta
\left(\frac Y\nu+Z+T_0\right)
(P+Z+T_0)B_\nu^2\\
&+
(C^2Z)^\vartheta
(Y+Z)^{1-\vartheta}
(P+Z)^{1-2\vartheta}B^2
\bigg\},
\end{aligned}
}
\tag{59}
\]
where
\[
\boxed{
P_0
=
\frac{PC^4Z}{aPY+C^2Z}
=
\frac{PC^2Z}{Z+T_0}.
}
\tag{60}
\]
This is the source’s `ana:spectral-polynomial`.

Restoring the external Poisson scalar gives
\[
\left(\frac DC\right)^2P_0
=
\frac{D^2PZ}{Z+T_0},
\tag{61}
\]
not \(D^2PZ^2/(Z+T_0)\).

---

# 10. Self-audit and remaining qualifications

1. **The coefficient-mass \(P\) is counted once.**  
   It enters through
   \[
   \|1_Ie(m\omega)\|_2^2\asymp P.
   \]
   The change \(v=m/P\) creates no Jacobian. The other appearances of \(P\) in \(Y_0,T_0\), and the exceptional continuation are analytic parameters, not additional coefficient mass.

2. **Regular and exceptional level Cauchy are not interchangeable.**  
   Regular estimates are fixed-level, so the outer level Cauchy yields squared scalar \(C^2Z^2\). The exceptional \(m\)-norm is already level-averaged, so one global Cauchy yields \(C^2Z\). No second \(Z\) is inserted.

3. **Both cusp parameters are \(1/z\).**  
   Infinity is represented by \(1/z\); \(1/1\) represents the cusp \(1\). This corrects both fixed-level regular norms.

4. **The exceptional denominator is genuine.**  
   It comes from Pascadi Lemma D:
   \[
   \frac{1+Y_0^{-2\theta_j}}{1+Y_0}.
   \]
   It is not supplied by Drappeau’s weaker Lemma 4.4 alone.

5. **The oldform packet is not double-counted.**  
   Its amplitude cost is \((a\nu)^{\vartheta/2+\epsilon}\), hence squared cost \((a\nu)^\vartheta\). The packet acts within the supplied ABL positive quadratic norm; the same spectral basis and measure are retained. No eigenvalue is slid across unrelated oldforms.

6. **The \(u<0\) phase is different.**  
   The correct residual phases are
   \[
   u>0:\ e(-n/z),\qquad
   u<0:\ e(+n/z).
   \]
   Both are unit phases. This is a local branchwise correction, not a scalar defect.

7. **Negative \(m\)-blocks cause no new parameter factor.**  
   At trivial character one may use the usual conjugation symmetry of Kloosterman sums and a real orthonormal spectral basis, reducing negative indices to positive ones with the opposite-sign Kuznetsov transform and phase \(-\omega\). Pascadi Lemma D bounds both relevant transforms.

8. **The zero frequency is not part of \(P_0\).**  
   The \(m=0\) Poisson term remains the separately bounded contribution. None of the estimates above silently includes it.

9. **Remaining boundary of the check.**  
   The conclusion is conditional on the supplied statements of ABL Lemmas 3.1–3.2 and (3.3), Pascadi Lemma D/H and Theorems A/J, and the standard cusp Kuznetsov formula. In particular, the \(\nu\)-sum uses the supplied ABL positive quadratic packet estimate; it would not follow from the pointwise coefficient identity alone without that additional norm input. Within the stated dependency boundary, however, no remaining power-factor gap is present in this spectral packet.
