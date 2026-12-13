## Verdict

**Reject the preceding audit’s claimed missing overall factor \(P\).** Its observation
\[
\left\|\mathbf 1_I(m)e(m\omega)\right\|_2^2\asymp P
\]
is correct, but that factor is already packaged into the source’s \(P_0\). Adding another \(P\) double-counts the same \(m\)-interval mass.

There is one genuine information gap: the excerpts do not print the complete post-Fourier-separated Kuznetsov expression or the multiplicative scalar in the fixed-cusp conversion. Thus the exact \(C^2Z\) normalization cannot be authenticated completely from the snippets. That is **insufficient information**, not evidence for another \(P\).

For the physical consumer \(\mathfrak a=N>0\), the signed-residue issue does not arise.

---

## 1. Exact scalar ledger

Fix \(\nu\mid\mathfrak a^\infty\), and put
\[
q=|\mathfrak a|\nu,\qquad L=\frac{Y}{\nu},
\]
and, for fixed level \(z\),
\[
b_{\nu,z}^2:=\sum_{n\asymp L}|\beta(\nu n,z)|^2,
\qquad
\sum_{z\asymp Z}b_{\nu,z}^2=B_\nu^2.
\]

### Poisson/Kuznetsov normalization

Poisson gives
\[
\frac{D}{c}=\frac{D}{C}\frac{C}{c}.
\]
The source defines \(\mathcal L_P\) before restoring \(D/C\). Thus the residual test-weight normalization is linear \(C\), hence squared \(C^2\). The factor \(D/C\) is restored only at the end.

There is no Jacobian factor \(P\) when writing \(v=m/P\): \(m\) remains a discrete summation variable, while
\[
\widehat\psi(mD/c)
=
\widehat\psi\!\left(\frac{PD}{C}\,t\sqrt{\frac{\zeta}{vw}}\right)
\]
is uniformly normalized under \(P\ll x^\epsilon C/D\). Fourier coefficients in \(v\) have summable \(\ell^1\)-norm, not a power of \(P\).

### The two coefficient norms

The source explicitly uses
\[
R(n)=\sqrt{|n|}\,\rho^{\rm ABL}(n)=\rho^{\rm DI}(n).
\]
Therefore the large-sieve estimates are already stated for the normalized coefficients; no additional \(\sqrt L\) or \(\sqrt P\) should be inserted into the coefficient vectors.

The oldform packet has positive squared norm
\[
\|\boldsymbol\beta_{\nu,z}\|_{\rm pk}^2
\ll_\epsilon z^\epsilon q^\vartheta b_{\nu,z}^2,
\qquad \vartheta=2\theta=\frac7{32}.
\]
Thus the packet factor is linear \(q^{\vartheta/2}\), squared \(q^\vartheta\).

For the \(m\)-side, the source’s coefficient is
\[
b_m=\mathbf 1_I(m)e(m\omega),\qquad |b_m|=1,\qquad |I|\asymp P.
\]
Hence
\[
\sum_m|b_m|^2\asymp P.
\]
Consequently the regular norms are
\[
\mathfrak Q_{z,1}(T;\boldsymbol\beta_{\nu,z})
\ll_\epsilon
z^\epsilon q^\vartheta
\left(T^2+\frac Lz\right)b_{\nu,z}^2,
\]
and
\[
\mathfrak Q_{z,\infty}(T;b)
\ll_\epsilon
z^\epsilon
P\left(T^2+\frac Pz\right).
\]
Thus there are two distinct appearances of \(P\):

* the overall \(P\) is the squared \(\ell^2\)-mass of the interval;
* the inner \(P/z\) is the length term in the large sieve.

The source accounts for both.

The Maass, holomorphic and continuous constants are already part of the positive measure \(d\mu_z\); they contribute no further scalar. On the exceptional spectrum, \(1/\cosh(\pi t_j)\asymp1\), again giving no \(P\)-factor.

---

## 2. Bessel scalar and the meaning of \(P_0\)

The source’s variables satisfy
\[
T_0=\frac{|\mathfrak a|PY}{C^2},
\qquad
Y_0^2=\frac{16\pi^2|\mathfrak a|PY}{C^2Z}
      =16\pi^2\frac{T_0}{Z}.
\]
Therefore
\[
\frac{Z}{Z+T_0}
=
\frac{16\pi^2}{16\pi^2+Y_0^2}.
\]

The stated Bessel bounds give, after the shell summation,
\[
\mathfrak h(Y_0)
\ll_\epsilon
x^\epsilon\frac{1+|\log Y_0|}{1+Y_0},
\]
with
\[
\mathfrak h(Y_0)^2
\ll_\epsilon
\frac{x^\epsilon}{1+Y_0^2}
\ll_\epsilon
x^\epsilon\frac{Z}{Z+T_0}.
\]
The logarithmic factor is absorbed into \(x^\epsilon\), including at \(Y_0\asymp1\).

Now rewrite the source prefactor:
\[
\begin{aligned}
P_0
&=\frac{PC^4Z}{|\mathfrak a|PY+C^2Z}\\
&=\frac{PC^2Z}{Z+T_0}\\
&=P\,C^2\frac{16\pi^2}{16\pi^2+Y_0^2}.
\end{aligned}
\]
This displays the roles exactly:

\[
\boxed{
P_0
=
\underbrace{P}_{m\text{-coefficient norm squared}}
\underbrace{C^2}_{\text{residual Poisson/Kuznetsov normalization}}
\underbrace{\frac{Z}{Z+T_0}}_{\text{Bessel/test-function scale}} .
}
\]

Thus \(P_0\) is not a \(P\)-free prefactor to which the \(m\)-norm factor must be appended.

---

## 3. Regular contribution before and after squaring

Set
\[
F_L(z)=1+Y_0^2+\frac Lz,\qquad
F_P(z)=1+Y_0^2+\frac Pz.
\]
For a fixed \(\nu,z\), the shell estimate gives the linear bound
\[
|S_z|
\ll_\epsilon
x^\epsilon
\mathfrak h(Y_0)
q^{\vartheta/2}b_{\nu,z}\sqrt P
\sqrt{F_L(z)F_P(z)}.
\]
Here \(\sqrt P\) is precisely the amplitude corresponding to
\(\sum_m|b_m|^2\asymp P\).

Under the source’s fixed-cusp convention, the scaling
\[
\sigma_1=
\begin{pmatrix}\sqrt z&0\\ \sqrt z&1/\sqrt z\end{pmatrix}
\]
is consistent with a linear cusp scalar \(\sqrt z\). The regular part also has the stated level-Cauchy factor \(\sqrt Z\). Hence, after summing \(z\asymp Z\),
\[
\boxed{
|\mathcal L_{P,\nu}^{\rm reg}|
\ll_\epsilon
x^\epsilon
\underbrace{C}_{\text{Poisson/Kuznetsov}}
\underbrace{\sqrt Z}_{\text{cusp}}
\underbrace{\sqrt Z}_{\text{level Cauchy}}
\underbrace{\sqrt P}_{m\text{-norm}}
\mathfrak h(Y_0)
q^{\vartheta/2}B_\nu
\sqrt{F_L(Z)F_P(Z)} .
}
\]
Equivalently, the linear scalar is \(CZ\sqrt P\).

Using
\[
F_L(Z)\ll \frac{L+Z+T_0}{Z},
\qquad
F_P(Z)\ll \frac{P+Z+T_0}{Z},
\]
squaring gives
\[
\begin{aligned}
|\mathcal L_{P,\nu}^{\rm reg}|^2
&\ll_\epsilon
x^\epsilon C^2Z^2P\,
\mathfrak h(Y_0)^2
q^\vartheta B_\nu^2
F_L(Z)F_P(Z)\\
&\ll_\epsilon
x^\epsilon C^2Z^2P
\frac{Z}{Z+T_0}
q^\vartheta B_\nu^2
\frac{(L+Z+T_0)(P+Z+T_0)}{Z^2}\\
&=
x^\epsilon
\frac{PC^2Z}{Z+T_0}
q^\vartheta
(L+Z+T_0)(P+Z+T_0)B_\nu^2\\
&=
x^\epsilon P_0q^\vartheta
(L+Z+T_0)(P+Z+T_0)B_\nu^2.
\end{aligned}
\]
This is exactly the first term of `ana:spectral-polynomial`.

The parent audit’s proposed \(P_0P\) would correspond to using
\[
\|b\|_2^2\asymp P^2,
\]
which is false.

---

## 4. Exceptional contribution: the same \(P\) is already used

The source’s level-average \(m\)-norm is
\[
\mathcal E_m^2
\ll_\epsilon
P(P+Z)
\left[
1+
\left\{
\frac{P(1+X/\sqrt{X_0})^2}{(P+Z)^2}
\right\}^{\vartheta}
\right],
\]
where
\[
X=\frac1{Y_0},\qquad X_0=1+\frac ZL.
\]
Thus its linear Cauchy amplitude contains
\[
\sqrt{P(P+Z)}.
\]

For the arithmetic cancellation, use \(q=|\mathfrak a|\nu\) and \(L=Y/\nu\):
\[
qX^2
=
\frac{C^2Z}{16\pi^2PL},
\]
so
\[
q^\vartheta
\left(\frac{X}{\sqrt{X_0}}\right)^{2\vartheta}
=
\left(
\frac{C^2}{16\pi^2P}\frac{Z}{L+Z}
\right)^\vartheta.
\]
The powered part of the \(m\)-norm contributes
\[
P(P+Z)
\left(\frac{P}{(P+Z)^2}\right)^\vartheta
=
P^{1+\vartheta}(P+Z)^{1-2\vartheta}.
\]
Multiplication by the preceding \(P^{-\vartheta}\) leaves exactly
\[
P(P+Z)^{1-2\vartheta}.
\]
That remaining \(P\) is the numerator \(P\) in \(P_0\).

More explicitly, with the same non-\(P\) cusp/test scalar as above, the squared exceptional bound before simplification is
\[
\begin{aligned}
|\mathcal L_{P,\nu}^{\rm exc}|^2
\ll_\epsilon{}&
x^\epsilon C^2Z\,\mathfrak h(Y_0)^2q^\vartheta
\left(1+\frac LZ\right)B_\nu^2\\
&\times
P(P+Z)
\left[
1+
\left\{
\frac{P(1+X/\sqrt{X_0})^2}{(P+Z)^2}
\right\}^{\vartheta}
\right].
\end{aligned}
\]
For the \(X\)-dependent part,
\[
\begin{aligned}
|\mathcal L_{P,\nu}^{\rm exc}|^2
\ll_\epsilon{}&
x^\epsilon
C^2Z\frac{Z}{Z+T_0}
q^\vartheta\frac{L+Z}{Z}
P^{1+\vartheta}(P+Z)^{1-2\vartheta}
\left(\frac{X}{\sqrt{X_0}}\right)^{2\vartheta}B_\nu^2\\
\ll_\epsilon{}&
x^\epsilon
\frac{PC^2Z}{Z+T_0}
(C^2Z)^\vartheta
(L+Z)^{1-\vartheta}
(P+Z)^{1-2\vartheta}B_\nu^2\\
\le{}&
x^\epsilon P_0
(C^2Z)^\vartheta
(Y+Z)^{1-\vartheta}
(P+Z)^{1-2\vartheta}B_\nu^2.
\end{aligned}
\]
This is exactly the second term in `ana:spectral-polynomial`. Again, no additional \(P\) remains.

---

## 5. Restoring \(D/C\)

The source has
\[
\left(\frac DC\right)^2P_0
=
\frac{D^2PZ}{Z+T_0},
\]
not \(D^2P^2Z/(Z+T_0)\).

The displayed elementary inequality is independently verifiable:
\[
\frac{Z(L+Z+T_0)(P+Z+T_0)}{Z+T_0}
\le (L+Z)(P+Z)+ZT_0,
\]
because after multiplication by \(Z+T_0\), the difference is
\[
T_0LP\ge0.
\]

Thus
\[
\begin{aligned}
\frac{D^2PZ}{Z+T_0}
(L+Z+T_0)(P+Z+T_0)
&\le
D^2P\bigl((L+Z)(P+Z)+ZT_0\bigr).
\end{aligned}
\]
Using \(P\le x^\epsilon C/D\),
\[
D^2P(P+Z)\ll x^\epsilon C(C+DZ),
\]
and
\[
D^2PZT_0
=
\frac{D^2|\mathfrak a|P^2YZ}{C^2}
\ll x^\epsilon |\mathfrak a|YZ.
\]
For the exceptional term,
\[
D^2P(P+Z)^{1-2\vartheta}
\le
CD^{2\vartheta}(C+DZ)^{1-2\vartheta}.
\]
Consequently the returned polynomial is exactly the source’s
\[
\begin{aligned}
\mathcal J^2={}&
\sum_{\nu\mid\mathfrak a^\infty}
(|\mathfrak a|\nu)^\vartheta
\left\{
C(Y/\nu+Z)(C+DZ)+|\mathfrak a|YZ
\right\}B_\nu^2\\
&+
\left\{
C(CD\sqrt Z)^{2\vartheta}
(Y+Z)^{1-\vartheta}
(C+DZ)^{1-2\vartheta}
+D^2YZ
\right\}B^2.
\end{aligned}
\]
There is no extra \(C/D\) factor.

---

## 6. Simple parameter check

Take an odd prime \(M>8\) and set
\[
P=C=M,\qquad D=Y=1,\qquad Z=4,\qquad
\mathfrak a=M,\qquad \nu=1.
\]
Then all relevant intervals are nonempty, \(P=C/D\), and \((\mathfrak a,z)=1\) for \(z\asymp4\). Moreover
\[
L=1,\qquad T_0=\frac{M\cdot M}{M^2}=1,
\qquad
Y_0=\frac{4\pi M}{2M}=2\pi,
\]
so all smooth/Bessel arguments are independent of \(M\). Also
\[
P_0=\frac{M\cdot M^2\cdot4}{1+4}=\frac45M^3.
\]

For the regular term, the linear scalar is
\[
C\sqrt Z\sqrt Z\sqrt P\asymp M\sqrt M,
\]
and the \(m\)-large-sieve factor contributes another \(\sqrt P\) through
\(\sqrt{P+Z+T_0}\). After squaring, the \(P\)-degree is \(M^3\) from the first scalar and \(M\) from the inner large-sieve factor. The source has precisely
\[
P_0(P+Z+T_0)\asymp M^3\cdot M=M^4.
\]
An extra overall \(P\) would incorrectly give \(M^5\).

For the exceptional powered term, the packet factor \(M^{\vartheta/2}\) cancels against the continuation factor \(M^{-\vartheta/2}\); the linear \(m\)-norm is \(\asymp M\), and the residual normalization is \(C\asymp M\). Its square is \(M^4\), matching
\[
P_0(C^2Z)^\vartheta(P+Z)^{1-2\vartheta}
\asymp M^3M^{2\vartheta}M^{1-2\vartheta}=M^4.
\]
The alleged extra \(P\) would again predict the wrong power.

---

## 7. Sign and remaining conditional interface

For the physical residue \(\mathfrak a=N>0\), the supplied ABL phase and Drappeau factor give
\[
e\!\left(\frac{n(\mathfrak a\nu-1)}z\right)
e\!\left(-\frac{\mathfrak a\nu n}{z}\right)
=e(-n/z).
\]
Any replacement by \(|\mathfrak a|\) and branchwise signs concerns a general signed extension, not this positive consumer.

The one item not independently recoverable from the excerpts is the complete multiplicative output of the fixed-cusp conversion. The displayed \(\sigma_1\) and the source’s \(P_0\) are consistent with the linear \(\sqrt z\) factor used above, but the actual converted formula is not printed. Therefore:

* **Missing-\(P\) defect:** not established; the allegation is rejected as a double count.
* **Exact \(C^2Z\) cusp/Kuznetsov normalization:** conditional on the source’s omitted conversion display; strictly, insufficient supplied information.
* **Returned polynomial:** consistent with the supplied scalar count; no corrected \(C/D\) factor is warranted.
* **Later substitutions into \(D_0,D_1,D_2\):** remain outside this scoped audit.

No whole-paper or Goldbach-exponent conclusion follows.
