## Decision card

| Interface | Decision |
|---|---|
| Drappeau Lemma 4.3 at \(q=z,\ r=z,\ s=1\) | **Authenticated.** The identity has no magnitude factor. Its phase is \(e(n/z)\), and the ordinary first index is \(m\bar z\bmod c\). |
| Fixed-\(z\) scalar | **Authenticated:** \(\displaystyle D/c=(D/C)\bigl(C\sqrt z/(c\sqrt z)\bigr)\). Thus the separated Kuznetsov sum retains linear \(C\sqrt z\), while \(D/C\) is restored afterward. |
| Proposed \(\displaystyle P_0^{\rm prop}=\frac{C^2ZP}{1+|\mathfrak a|PY/(C^2Z)}\) | **Rejected as written.** It is \(Z\) times Chan’s displayed \(P_0\). The scalar ledger gives \(\displaystyle P_0^{\rm Chan}=\frac{PC^2}{1+T_0/Z}=\frac{PC^2Z}{Z+T_0}\), not the proposed expression. |
| Missing-\(P\) allegation | **Still rejected.** The interval norm is \(\sum_m|1_I(m)e(m\omega)|^2\asymp P\), and that \(P\) is already in \(P_0^{\rm Chan}\). |
| Regular package | The scalar \(P_0^{\rm Chan}\) follows from the shell calculation. However, Drappeau’s exact cusp parameter gives \(\mu(\infty)=1\), not \(1/z\). Thus the asserted factor \(P+Z+T_0\) requires an additional exact Pascadi regular estimate; Drappeau Prop. 4.7 alone gives \(PZ+Z+T_0\). |
| Exceptional package | **Not authenticated with the common \(P_0\).** Drappeau’s exceptional transform bound is \(1+Y_0^{-\tau_j}\), with no regular Bessel factor \(\mathfrak h(Y_0)^2\). The level-average theorem already performs the level Cauchy, so one must not add another \(Z\). |
| Phase/index for \(\mathfrak a=N>0\) | **Repaired below.** Positive and negative \(u\)-branches must be written separately; the positive branch leaves \(e(-n/z)\), while the negative branch leaves \(e(+n/z)\). |
| Scope | No \(G(\mathfrak a)\), convolution theorem, or whole-paper conclusion is asserted. |

---

# 1. Conventions and exact kernel before Poisson

Let
\[
\mathfrak a=a=N>0,
\]
and retain the source restrictions
\[
u\asymp Y,\qquad z\asymp Z,\qquad (\mathfrak a,z)=1.
\]
For a fixed level \(z\), write the part of `ana:kernel` as
\[
\mathcal K_z
=
\sum_u\beta(u,z)
\sum_{\substack{c\ge 1,\ b\in\mathbb Z\\(c,bz)=1}}
\psi(c/C)\psi(b/D)
e\!\left(\frac{au\,\overline{zb}}c\right).
\tag{1}
\]
Here \(\overline{zb}\) is taken modulo \(c\). Since
\[
(c,bz)=1\iff (c,z)=1\ \text{and}\ (b,c)=1,
\]
the inverse is well-defined, and
\[
\overline{zb}\equiv \bar z\,\bar b\pmod c.
\]

The restriction \((c,z)=1\) must be retained: it is exactly the restriction required by Drappeau Lemma 4.3 below.

---

# 2. Poisson summation: the exact \(D/c\) factor

For fixed \(c\) and \(z\), the source’s Poisson identity is
\[
\sum_{(b,c)=1}\psi(b/D)
e\!\left(\frac{au\bar z\,\bar b}{c}\right)
=
\frac Dc\sum_{m\in\mathbb Z}
\widehat\psi(mD/c)\,
S(m\bar z,au;c),
\tag{2}
\]
where the right-hand Kloosterman sum is the ordinary untwisted sum. One can also obtain the first index directly from
\[
S(m,au\bar z;c)=S(m\bar z,au;c)
\]
by replacing the summation residue \(x\) by \(\bar z x\).

Thus the exact fixed-\(z\), nonzero signed frequency block \(I\) is
\[
\boxed{
\mathcal K_{z,I}
=
D\sum_u\beta(u,z)
\sum_{\substack{c\ge1\\(c,z)=1}}
\frac{\psi(c/C)}c
\sum_{m\in I}
\widehat\psi(mD/c)\,
S(m\bar z,au;c).
}
\tag{3}
\]
The zero frequency is separate. No factor involving \(P\) occurs in passing from the discrete variable \(m\) to a block \(I\).

---

# 3. Exact Drappeau cusp conversion

Drappeau Lemma 4.3 is now supplied with the visually checked overbars. In the specialization
\[
q=z=rs,\qquad r=z,\qquad s=1,\qquad q_0=1,
\]
the character is trivial and
\[
\sigma_\infty=I,\qquad
\sigma_1=
\begin{pmatrix}
\sqrt z&0\\
\sqrt z&1/\sqrt z
\end{pmatrix}.
\]
The allowed moduli are
\[
\mathcal C(\infty,1)=\{c\sqrt z:(c,z)=1\}.
\]
The identity becomes
\[
S_{\infty,1}(m,n;c\sqrt z)
=
e(n/z)\,
S(m\bar z,n;c),
\tag{4}
\]
where \(\bar z\) is the inverse of \(z\bmod c\). There is no multiplicative magnitude factor.

Consequently,
\[
S(m\bar z,au;c)
=
e(-au/z)\,
S_{\infty,1}(m,au;c\sqrt z).
\tag{5}
\]
This direction is important: the ordinary sum in Poisson carries \(e(-au/z)\) when rewritten as the cusp Kloosterman sum.

Substituting (5) into (3) gives
\[
\mathcal K_{z,I}
=
D\sqrt z
\sum_u\beta(u,z)e(-au/z)
\sum_{\substack{c\ge1\\(c,z)=1}}
\psi(c/C)
\sum_{m\in I}\widehat\psi(mD/c)
\frac{S_{\infty,1}(m,au;c\sqrt z)}{c\sqrt z}.
\tag{6}
\]
The factor \(\sqrt z\) in (6) comes solely from
\[
\frac1c=\frac{\sqrt z}{c\sqrt z};
\]
it does not come from the Kloosterman identity.

The complete scalar decomposition is therefore
\[
\boxed{
\frac Dc
=
\frac DC\,
\frac{C\sqrt z}{c\sqrt z}.
}
\tag{7}
\]
Define
\[
\boxed{
\begin{aligned}
\mathcal L_{z,I}
={}&C\sqrt z
\sum_u\beta(u,z)e(-au/z)
\sum_{\substack{c\ge1\\(c,z)=1}}
\psi(c/C)\\
&\qquad\times
\sum_{m\in I}\widehat\psi(mD/c)
\frac{S_{\infty,1}(m,au;c\sqrt z)}{c\sqrt z}.
\end{aligned}}
\tag{8}
\]
Then
\[
\boxed{\mathcal K_{z,I}=\frac DC\,\mathcal L_{z,I}.}
\tag{9}
\]

Thus:

* \(D/c\) is the Poisson factor;
* \(D/C\) is extracted and restored only after the spectral estimate;
* the residual linear scalar at fixed \(z\) is \(C\sqrt z\);
* no linear or squared \(P\) is introduced by this change.

---

# 4. Bessel argument and Fourier separation

For a positive \(m,u\) block, put
\[
Y_0=\frac{4\pi\sqrt{aPY}}{C\sqrt Z},\qquad
v=\frac mP,\qquad
w=\frac uY,\qquad
\zeta=\frac zZ,
\]
and let
\[
\xi
=
\frac{4\pi\sqrt{amu}}{c\sqrt z\,Y_0}.
\tag{10}
\]
The actual Drappeau Bessel argument is
\[
x_{m,u,z,c}
=
\frac{4\pi\sqrt{amu}}{c\sqrt z}
=
Y_0\xi.
\tag{11}
\]
From (10),
\[
\xi=\frac{C\sqrt{vw}}{c\sqrt\zeta},
\]
hence
\[
\boxed{\frac cC=\frac{\sqrt{vw/\zeta}}{\xi}.}
\tag{12}
\]

The Fourier factor is exactly
\[
\begin{aligned}
\frac{mD}{c}
&=
\frac{PD}{C}\,
\frac{m/P}{c/C}\\
&=
\frac{PD}{C}\,
\xi\sqrt{\frac{v\zeta}{w}}.
\end{aligned}
\tag{13}
\]
Thus the normalized amplitude is
\[
F(v,w,\zeta,\xi)
=
\psi\!\left(\frac{\sqrt{vw/\zeta}}{\xi}\right)
\widehat\psi\!\left(
\frac{PD}{C}\xi\sqrt{\frac{v\zeta}{w}}
\right).
\tag{14}
\]
The \(\sqrt{v/w}\) in (13) is the exact algebra. It is still uniformly bounded on the fixed compact box and therefore creates no parameter scalar.

Since \(v,w,\zeta\) vary in fixed compact sets and the support of \(\psi(c/C)\) restricts \(\xi\) to a fixed compact subset of \((0,\infty)\), one may expand
\[
F(v,w,\zeta,\xi)
=
\sum_{\mathbf k\in\mathbb Z^3}
h_{\mathbf k}(\xi)
e(k_1v+k_2w+k_3\zeta),
\tag{15}
\]
after a fixed smooth extension from the compact box. The Fourier decay can be chosen above the fixed number of Bessel derivatives. The coefficient norms are summable. The parameter \(PD/C\) in (14) can cost \(x^\epsilon\) when
\[
P\ll x^\epsilon C/D,
\]
but it contributes no power of \(P\).

For a fixed Fourier mode, (8) becomes
\[
\begin{aligned}
\mathcal L_{z,I}
={}&
\sum_{\mathbf k}C\sqrt z
\sum_u
\beta_{\mathbf k}(u,z)e(-au/z)
\sum_{m\in I}e(k_1m/P)\\
&\qquad\times
\sum_{\substack{c\ge1\\(c,z)=1}}
h_{\mathbf k}(\xi)
\frac{S_{\infty,1}(m,au;c\sqrt z)}{c\sqrt z},
\end{aligned}
\tag{16}
\]
where
\[
\beta_{\mathbf k}(u,z)
=
\beta(u,z)e(k_2u/Y+k_3z/Z)
\]
is another coefficient of the same \(\ell^2\)-norm. For each mode,
\[
\omega_{\mathbf k}=k_1/P
\]
is independent of \(z\), so the \(m\)-coefficient is
\[
b_m=1_I(m)e(m\omega_{\mathbf k}).
\tag{17}
\]
The level-average theorem is applied to each Fourier mode separately and then summed using the Fourier \(\ell^1\)-norm. No level-dependent exponential is being introduced.

There is no Jacobian \(P\) in (15): \(m\) remains a discrete summation variable. The only \(P\) on the \(m\)-side is
\[
\boxed{\|b\|_2^2=\sum_{m\in I}|b_m|^2=|I|\asymp P.}
\tag{18}
\]

For negative \(m\) or \(u\), the same formulas hold with absolute values in the Bessel argument and the sign retained in \(\widehat\psi(mD/c)\). The sign selects the same-sign or opposite-sign Kuznetsov formula.

---

# 5. Kuznetsov normalization and the coefficient lengths

For a fixed Fourier mode, set
\[
\phi_{\mathbf k}(x)=h_{\mathbf k}(x/Y_0).
\tag{19}
\]
Then the inner \(c\)-sum in (16) is exactly of Drappeau’s form
\[
\sum_{\widetilde c\in\mathcal C(\infty,1)}
\frac{S_{\infty,1}(m,au;\widetilde c)}{\widetilde c}
\phi_{\mathbf k}\!\left(
\frac{4\pi\sqrt{mau}}{\widetilde c}
\right),
\qquad \widetilde c=c\sqrt z.
\tag{20}
\]

Drappeau Lemma 4.5 gives, in the positive same-sign case,
\[
\sum_{\widetilde c}
\frac{S_{\infty,1}(m,n;\widetilde c)}{\widetilde c}
\phi\!\left(\frac{4\pi\sqrt{mn}}{\widetilde c}\right)
=
H+E+M.
\tag{21}
\]
The Maass term contains
\[
\frac{\sqrt{mn}}{\cosh(\pi t_f)}
\rho_{f,\infty}(m)\rho_{f,1}(n),
\]
and the Eisenstein term contains
\[
\frac1{4\pi}
\frac{\sqrt{mn}}{\cosh(\pi t)}
\rho_{\mathfrak c,\infty}(m,t)\rho_{\mathfrak c,1}(n,t).
\]

With
\[
R^M(n)=\sqrt{|n|}\,\rho^M(n),
\]
the product is
\[
\sqrt{mn}\,\rho(m)\rho(n)=R^M(m)R^M(n).
\tag{22}
\]
Thus no additional \(\sqrt P\) or \(\sqrt L\) is inserted when passing to the normalized coefficient vectors. The same applies to the holomorphic normalization, where the \(\Gamma(k)\) factor is absorbed by the stated \(R^H\)-normalization.

The continuous measure in Chan’s positive norm is \(dt/\pi\), whereas Drappeau’s \(E\)-term has \(1/(4\pi)\). This is only the absolute factor
\[
\frac1{4\pi}=\frac14\frac1\pi.
\]
Likewise, the Maass weight \(1/\cosh(\pi t)\) is already present. These conventions need not agree term by term; they differ, for the present purpose, only by fixed constants. They introduce no \(C,z,P,Y\) scalar.

---

# 6. Phase and oldform packet for \(a=N>0\)

## Positive \(u\)-branch

Write
\[
u=\nu n,\qquad \nu\mid a^\infty,\qquad (n,a)=1.
\]
The supplied ABL positive-frequency identity is
\[
R_v(a\nu n)
=
\lambda_v(a\nu)
e\!\left(\frac{n(a\nu-1)}z\right)
R_v(n).
\tag{23}
\]
The cusp conversion in (5) contributes
\[
e(-au/z)=e(-a\nu n/z).
\]
Therefore
\[
e\!\left(\frac{n(a\nu-1)}z\right)
e\!\left(-\frac{a\nu n}z\right)
=
e(-n/z).
\tag{24}
\]
Hence the positive-branch packet coefficient is
\[
\boxed{
\beta_\nu^+(n,z)
=
1_{(n,a)=1}\beta(\nu n,z)e(-n/z).
}
\tag{25}
\]

## Negative \(u\)-branch

For \(u=-\nu n\), \(n>0\), the negative-index ABL identity has the negative phase
\[
R_v(-a\nu n)
=
\lambda_v(a\nu)
e\!\left(-\frac{n(a\nu-1)}z\right)
R_v(-n).
\tag{26}
\]
The cusp conversion now contributes
\[
e(-au/z)=e(+a\nu n/z).
\]
Thus
\[
e\!\left(-\frac{n(a\nu-1)}z\right)
e\!\left(\frac{a\nu n}z\right)
=
e(n/z).
\tag{27}
\]
The negative branch should therefore be written separately as
\[
\boxed{
\beta_\nu^-(n,z)
=
1_{(n,a)=1}\beta(-\nu n,z)e(n/z).
}
\tag{28}
\]
These are unit phases and do not alter the coefficient norms. Chan’s single displayed formula is the positive branch; treating both signs with the same phase would be a sign error.

The inverse in the first Kloosterman index is exactly
\[
\bar z\pmod c.
\]
No inverse of \(a\) occurs in this specialization. Since \(a=N>0\), no signed-residue or \(|a|\)-branch ambiguity occurs.

The accepted ABL packet estimate has linear cost
\[
(a\nu)^{7/64+\epsilon}
=(a\nu)^{\vartheta/2+\epsilon},
\qquad \vartheta=\frac7{32},
\]
and therefore squared cost
\[
(a\nu)^\vartheta x^\epsilon.
\tag{29}
\]
No common eigenvalue is assumed across oldform dilations.

---

# 7. Regular spectrum: exact scalar ledger

Let
\[
L=\frac Y\nu,\qquad
b_{\nu,z}^2
=
\sum_{n\asymp L}|\beta_\nu(n,z)|^2,
\qquad
\sum_{z\asymp Z}b_{\nu,z}^2=B_\nu^2.
\]
The fixed-level regular norm at cusp \(1\) gives
\[
\mathfrak Q_{z,1}(T;\beta_\nu)
\ll_\epsilon
(zLT)^\epsilon
\left(T^2+\frac Lz\right)b_{\nu,z}^2.
\tag{30}
\]

The interval coefficient has squared norm \(P\). The exact Drappeau cusp parameter is
\[
\mu(1)=\frac1z,\qquad
\mu(\infty)=1.
\tag{31}
\]
Thus Drappeau Prop. 4.7 gives, at infinity,
\[
\mathfrak Q_{z,\infty}(T;b)
\ll_\epsilon
(zPT)^\epsilon
(T^2+P)P.
\tag{32}
\]
Chan’s displayed uniform line
\[
\mathfrak Q_{z,\mathfrak c}(T;b)
\ll
(T^2+L/z)\|b\|_2^2
\]
is therefore not a consequence of Drappeau Prop. 4.7 at \(\mathfrak c=\infty\). At infinity its Drappeau parameter is \(1\), not \(1/z\).

Let
\[
\mathfrak h(Y_0)
=
\frac{1+|\log Y_0|}{1+Y_0}.
\]
The regular part of Drappeau Lemma 4.4 yields
\[
\mathfrak h(Y_0)^2
\ll_\epsilon
\frac1{1+Y_0^2}
\ll_\epsilon
\frac Z{Z+T_0},
\qquad
T_0=\frac{aPY}{C^2},
\tag{33}
\]
because
\[
Y_0^2=16\pi^2\frac{T_0}{Z}.
\]

At fixed \(z,\nu\), the shell estimate gives
\[
|S_{z,\nu}|
\ll_\epsilon
x^\epsilon
\mathfrak h(Y_0)
(a\nu)^{\vartheta/2}
b_{\nu,z}\sqrt P
\sqrt{
\left(1+Y_0^2+\frac Lz\right)
\left(1+Y_0^2+\mu(\infty)P\right)
}.
\tag{34}
\]

For the regular sum over \(z\), pull out \(\sqrt z\asymp\sqrt Z\) from the fixed-level cusp scalar. Cauchy over the \(\asymp Z\) levels contributes another \(\sqrt Z\). Therefore the linear scalar is
\[
C\sqrt Z\cdot\sqrt Z=CZ.
\tag{35}
\]
Consequently,
\[
|\mathcal L_{P,\nu}^{\rm reg}|^2
\ll_\epsilon
x^\epsilon
C^2Z^2P\,
\mathfrak h(Y_0)^2
(a\nu)^\vartheta
B_\nu^2
F_LF_P,
\tag{36}
\]
where
\[
F_L\ll \frac{L+Z+T_0}{Z}.
\tag{37}
\]

Using the exact Drappeau value \(\mu(\infty)=1\),
\[
F_P
=
1+Y_0^2+P
\ll
\frac{PZ+Z+T_0}{Z}.
\tag{38}
\]
If one instead assumes Chan’s stronger, non-Drappeau bound \(T^2+P/z\) at infinity, then
\[
F_P\ll \frac{P+Z+T_0}{Z}.
\tag{39}
\]

In either case, the scalar part of (36) is
\[
C^2Z^2P
\frac Z{Z+T_0}
\frac1Z\frac1Z
=
\frac{PC^2Z}{Z+T_0}.
\tag{40}
\]
Thus the regular scalar is
\[
\boxed{
P_0^{\rm Chan}
=
\frac{PC^2Z}{Z+T_0}
=
\frac{PC^2}{1+T_0/Z}.
}
\tag{41}
\]

With Chan’s asserted infinity norm, this produces
\[
P_0^{\rm Chan}
(a\nu)^\vartheta
(L+Z+T_0)(P+Z+T_0)B_\nu^2.
\tag{42}
\]
With the exact Drappeau cusp parameter, the directly supported expression is instead
\[
P_0^{\rm Chan}
(a\nu)^\vartheta
(L+Z+T_0)(PZ+Z+T_0)B_\nu^2.
\tag{43}
\]
A precise additional Pascadi statement would be needed to replace (43) by (42): namely, a regular positive norm at identity-scaled infinity, in the stated \(R\)-normalization, that genuinely gives the \(P/z\) length term or an appropriate level-average substitute.

---

# 8. Why the proposed \(P_0\) has one extra \(Z\)

Chan’s displayed definition is
\[
P_0^{\rm Chan}
=
\frac{PC^4Z}{aPY+C^2Z}.
\tag{44}
\]
Since
\[
aPY=C^2T_0,
\]
dividing numerator and denominator by \(C^2Z\) gives
\[
P_0^{\rm Chan}
=
\frac{PC^2}{1+T_0/Z}
=
\frac{PC^2Z}{Z+T_0}.
\tag{45}
\]

The proposed quantity is
\[
P_0^{\rm prop}
=
\frac{PC^2Z}{1+T_0/Z}
=
\frac{PC^2Z^2}{Z+T_0}
=
Z\,P_0^{\rm Chan}.
\tag{46}
\]
It is therefore not an alternative rewriting of the source’s \(P_0\). The scalar ledger (36)–(40) produces (45), not (46).

Restoring the external Poisson factor gives
\[
\left(\frac DC\right)^2P_0^{\rm Chan}
=
\frac{D^2PZ}{Z+T_0},
\tag{47}
\]
whereas the proposed quantity would give
\[
\frac{D^2PZ^2}{Z+T_0}.
\tag{48}
\]
The additional \(Z\) is not supplied by the cusp identity, Fourier separation, or level Cauchy.

---

# 9. Exceptional spectrum: the common \(P_0\) is not established

The accepted exceptional inputs have the following scope:

* the fixed-level \(n\)-norm is at cusp \(1\), where \(\mu(1)=1/z\);
* the \(m\)-norm is averaged over \(z\asymp Z\) at identity-scaled infinity;
* the same interval \(I\) and phase \(\omega\) occur at every level.

For the exceptional part, the fixed-level cusp scalar can be handled directly in the Hilbert-space Cauchy step:
\[
\left|
C\sum_{z\asymp Z}\sqrt z
\sum_j A_{z,j}B_{z,j}
\right|^2
\le
C^2
\left(\sum_{z,j}z|A_{z,j}|^2\right)
\left(\sum_{z,j}|B_{z,j}|^2\right).
\tag{49}
\]
The factor \(z\asymp Z\) in the first norm gives squared scalar \(C^2Z\). The level-average theorem in the second norm already sums over \(z\); no further level-Cauchy factor \(\sqrt Z\) should be inserted.

The relevant exceptional transform estimate from Drappeau Lemma 4.4 is
\[
|\widetilde\phi(i\tau/2)|+|\check\phi(i\tau/2)|
\ll
1+Y_0^{-\tau}.
\tag{50}
\]
With
\[
X=\frac1{Y_0},
\]
this is \(1+X^\tau\). Unlike the regular transform, it has no factor
\[
\mathfrak h(Y_0)^2\asymp \frac Z{Z+T_0}.
\tag{51}
\]

Using the source’s continuation expressions, the exceptional squared bound before simplification is therefore
\[
\begin{aligned}
|\mathcal L_{P,\nu}^{\rm exc}|^2
\ll_\epsilon{}&
x^\epsilon C^2Z\,
(a\nu)^\vartheta
\left(1+\frac LZ\right)B_\nu^2\\
&\times
P(P+Z)
\left[
1+
\left\{
\frac{P(1+X/\sqrt{X_0})^2}{(P+Z)^2}
\right\}^{\vartheta}
\right],
\end{aligned}
\tag{52}
\]
where
\[
X_0=1+\frac ZL=\frac{L+Z}{L}.
\tag{53}
\]
There is no \(\mathfrak h(Y_0)^2\) in (52).

For the \(X\)-dependent powered term,
\[
X^2
=
\frac{C^2Z}{16\pi^2aPY}.
\tag{54}
\]
Since \(Y=\nu L\),
\[
\frac{(a\nu)X^2}{X_0}
=
\frac{C^2Z}{16\pi^2P(L+Z)}.
\tag{55}
\]
Thus
\[
\begin{aligned}
&(a\nu)^\vartheta
P(P+Z)
\left(\frac{P}{(P+Z)^2}\right)^\vartheta
\left(\frac X{\sqrt{X_0}}\right)^{2\vartheta}\\
&\qquad\ll
P(P+Z)^{1-2\vartheta}
\left(\frac{C^2Z}{L+Z}\right)^\vartheta.
\end{aligned}
\tag{56}
\]
Multiplying by \(C^2Z(1+L/Z)\) gives
\[
\boxed{
|\mathcal L_{P,\nu}^{\rm exc,power}|^2
\ll_\epsilon
x^\epsilon
C^2P\,
(C^2Z)^\vartheta
(L+Z)^{1-\vartheta}
(P+Z)^{1-2\vartheta}
B_\nu^2.
}
\tag{57}
\]
Summing over \(\nu\mid a^\infty\) and using
\[
\sum_\nu B_\nu^2\le B^2
\]
gives the same expression with \(B^2\).

By contrast, Chan’s displayed second term would require
\[
P_0^{\rm Chan}
(C^2Z)^\vartheta
(L+Z)^{1-\vartheta}
(P+Z)^{1-2\vartheta}B^2.
\tag{58}
\]
The ratio of the source’s prefactor to the directly obtained prefactor in (57) is
\[
\frac{P_0^{\rm Chan}}{C^2P}
=
\frac Z{Z+T_0}.
\tag{59}
\]
This is precisely the regular Bessel factor \(\mathfrak h(Y_0)^2\), which Drappeau’s exceptional estimate does not supply.

For the proposed \(P_0^{\rm prop}\), the corresponding ratio is
\[
\frac{P_0^{\rm prop}}{C^2P}
=
\frac{Z^2}{Z+T_0}.
\tag{60}
\]
This is not uniformly \(\ge1\); for example, with \(Z=1\) and \(T_0\to\infty\), it tends to zero. Therefore the proposed extra-\(Z\) prefactor does not repair the exceptional step.

A precise repair would require an additional estimate, for the actual separated test functions \(\phi_{\mathbf k}(x)=h_{\mathbf k}(x/Y_0)\), of the form
\[
|\widetilde\phi_{\mathbf k}(i\tau/2)|
+
|\check\phi_{\mathbf k}(i\tau/2)|
\ll_\epsilon
x^\epsilon
\mathfrak h(Y_0)\bigl(1+Y_0^{-\tau}\bigr)
\tag{61}
\]
with summable \(\mathbf k\)-norm, or an equivalently stronger exceptional norm estimate. Drappeau Lemma 4.4 as supplied gives only (50), not (61).

---

# 10. Final self-audit

1. **No revival of the missing-\(P\) claim.**  
   Fourier separation has no Jacobian in \(P\), and \(\|1_Ie(m\omega)\|_2^2\asymp P\). That \(P\) is already present in both the source scalar and the interval norm. No second overall \(P\) is admissible.

2. **No hidden magnitude in Drappeau Lemma 4.3.**  
   The identity itself is unit-magnitude. The \(\sqrt z\) appears only because the ordinary Poisson denominator \(c\) must be written as
   \[
   \frac1c=\frac{\sqrt z}{c\sqrt z}
   \]
   before applying cusp Kuznetsov.

3. **The overbar is essential.**  
   The ordinary first index is \(m\bar z\bmod c\). Replacing it by \(m\), or replacing it by an inverse involving \(a\), is not justified.

4. **The phase direction is repaired.**  
   Lemma 4.3 gives cusp \(=\ e(n/z)\times\) ordinary, hence ordinary \(=e(-n/z)\times\) cusp. For \(a=N>0\), the positive branch leaves \(e(-n/z)\), and the negative branch leaves \(e(+n/z)\).

5. **Regular versus exceptional level Cauchy are different.**  
   Regular fixed-level norms require an additional Cauchy over \(\asymp Z\) levels, giving squared \(C^2Z^2\). The exceptional level-average norm already sums over \(z\), leaving squared cusp scalar \(C^2Z\). Adding another \(Z\) there would double-count the level average.

6. **Coefficient normalization is not double-counted.**  
   Drappeau’s \(\sqrt{mn}\) becomes \(R(m)R(n)\). No additional \(\sqrt P\) or \(\sqrt L\) is introduced.

7. **Transform constants are harmless.**  
   Drappeau’s continuous factor \(1/(4\pi)\) differs from Chan’s \(dt/\pi\) normalization by an absolute constant. The Maass factor \(1/\cosh(\pi t)\) is already present. Neither changes \(C,z,P,Y\).

8. **Exact remaining gaps.**  
   The cusp/Kuznetsov scalar is no longer underdetermined. The remaining local gaps are:
   * the exact Pascadi regular norm at identity-scaled infinity needed to justify the source’s \(P+Z+T_0\) rather than the Drappeau-supported \(PZ+Z+T_0\);
   * a special exceptional transform or norm estimate that supplies the missing regular Bessel factor in (58).

No conclusion about \(G(a)\), the full restricted-convolution proposition, or the paper as a whole follows from this audit.
