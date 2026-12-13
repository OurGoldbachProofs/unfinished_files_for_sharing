## Corrected proof

The conclusion is repairable. The essential correction is to distinguish the frozen \(B_\nu\) from the actual packet norm.

### 1. Norms and premises

Keep the frozen definition
\[
B_\nu^2=\sum_{n,z}|\beta(\nu n,z)|^2
\]
unchanged, but define the actual positive-packet norm
\[
\widehat B_\nu^2
 :=\sum_{z\sim Z}\sum_{\substack{n\\(n,\mathfrak a)=1}}
 |\beta(\nu n,z)|^2.
\]
The residual phases \(e(\mp n/z)\) have modulus one, so
\(\widehat B_\nu\le B_\nu\). However, the sets indexed by \(\nu\) in the \(\widehat B_\nu\)-sum are disjoint: if \(N=\nu n\), \(\nu\mid\mathfrak a^\infty\), and \((n,\mathfrak a)=1\), then \(\nu\) is uniquely the \(\mathfrak a\)-supported part of \(N\). Hence
\[
\sum_{\nu\mid\mathfrak a^\infty}\widehat B_\nu^2\le B^2.
\tag{1}
\]
No corresponding assertion for the frozen \(B_\nu\) is valid.

We use the supplied estimates uniformly over nonempty \(\nu\)-slices, \(z\sim Z\), and the common nonempty interval \(I\). The positive old-form packet estimate
\[
p_\nu\ll x^\epsilon(|\mathfrak a|\nu)^{\vartheta/2}
\]
is a premise. The continuous normalization is the named positive input; holomorphic terms occur only on the sign-compatible branch. The partial-dyad/common-phase premise is imported, not reproved here. The negative \(n\)-branch is covered only if its analogous positive packet estimate is supplied.

Put
\[
L=\frac Y\nu,\qquad
T_0=\frac{|\mathfrak a|PY}{C^2},\qquad
q=1+Y_0^2.
\]
Then
\[
Y_0^2=16\pi^2\frac{T_0}{Z},\qquad
q\asymp\frac{Z+T_0}{Z},
\]
and
\[
P_0=\frac{PC^4Z}{|\mathfrak a|PY+C^2Z}
=\frac{PC^2Z}{Z+T_0}.
\tag{2}
\]

### 2. Regular per-mode term

For a nonempty dyadic interval, including a singleton at \(P=\tfrac12\),
\[
\#I\ll P,
\]
not literally \(\#I\le P\). Thus the regular \(m\)-norm contributes only a fixed constant times \(P\).

The correct denominator comparison is
\[
1+Y_0^2\le (1+Y_0)^2\le2(1+Y_0)^2,
\]
more precisely \((1+Y_0)^2\le2(1+Y_0^2)\). The first inequality gives
\[
\frac{(1+|\log Y_0|)^2}{(1+Y_0)^2}
\ll x^\epsilon\frac1q.
\tag{3}
\]
The upper comparison only gives comparability; it is not the direction needed by itself.

At fixed \(z\), apply the supplied positive direct-sum estimate with
\[
u_0=L/z,\quad v_0=P/z,\quad
A_0=\|\widehat b_{\nu,z}\|_2,\quad B_0\ll\sqrt P.
\]
Cauchy is taken inside each Maass, holomorphic, or continuous component before adding components. If \(\mathcal I_{\nu,z}\) denotes the resulting fixed-level expression, then
\[
|\mathcal I_{\nu,z}|^2
\ll x^\epsilon q^{-1}
\left(q+\frac Lz\right)
\left(q+\frac Pz\right)P\widehat B_{\nu,z}^2.
\tag{4}
\]

The level sum has \(O(Z)\) terms. Its scalar is \(C\sqrt z\), and level Cauchy contributes \(\sqrt Z\), hence \(Z\) after squaring. Therefore
\[
\begin{aligned}
|\mathcal L_{P,\nu}^{\rm reg}|^2
&\ll x^\epsilon
Z\sum_{z\sim Z}C^2z\,q^{-1}
\left(q+\frac Lz\right)
\left(q+\frac Pz\right)P\widehat B_{\nu,z}^2\\
&\ll x^\epsilon C^2Z^2Pq^{-1}
\left(q+\frac LZ\right)
\left(q+\frac PZ\right)\widehat B_\nu^2\\
&\ll x^\epsilon P_0
(L+Z+T_0)(P+Z+T_0)\widehat B_\nu^2.
\end{aligned}
\tag{5}
\]
Multiplication by the squared packet cost gives
\[
|\mathcal L_{P,\nu}^{\rm reg}|^2
\ll x^\epsilon P_0(|\mathfrak a|\nu)^\vartheta
(L+Z+T_0)(P+Z+T_0)\widehat B_\nu^2.
\tag{6}
\]
No \(1/z\) cusp-density factor has been inserted.

### 3. Exceptional term

Set
\[
X=\frac1{Y_0},\qquad X_0=1+\frac ZL,\qquad
W=\left(1+\frac X{\sqrt{X_0}}\right)^2.
\]
For \(0\le\tau_j\le\vartheta\),
\[
1+X^{\tau_j}
\le
2\left(1+\frac X{\sqrt{X_0}}\right)^{\tau_j}
(1+X_0)^{\tau_j/2}.
\]
Since \(X_0,W\ge1\),
\[
(1+X_0)^{\tau_j/2}\le2^{\tau_j/2}X_0^{\tau_j/2},
\quad
X_0^{\tau_j/2}\le X_0^{\tau_j},
\quad
W^{\tau_j/2}\le W^{\tau_j}.
\]
Thus, up to a fixed constant,
\[
1+X^{\tau_j}\ll_\vartheta X_0^{\tau_j}W^{\tau_j}.
\tag{7}
\]
This justifies assigning the supplied \(X_0^{\tau_j}\)-weighted norm to the \(n\)-side and the \(W^{\tau_j}\)-weighted norm to the \(m\)-side.

The exceptional \(m\)-norm is already summed over \((z,j)\), so it is used once, with no additional level-Cauchy \(Z\). The scalar square remains on the \(n\)-side:
\[
\sum_{z\sim Z}C^2z\left(1+\frac Lz\right)\widehat B_{\nu,z}^2
\ll C^2(L+Z)\widehat B_\nu^2.
\tag{8}
\]
Consequently,
\[
|\mathcal L_{P,\nu}^{\rm exc}|^2
\ll x^\epsilon\frac{C^2}{q}(|\mathfrak a|\nu)^\vartheta
(L+Z)P(P+Z)
\left[1+\left(\frac{PW}{(P+Z)^2}\right)^\vartheta\right]
\widehat B_\nu^2.
\tag{9}
\]

Now
\[
W\le2\left(1+\frac1{Y_0^2X_0}\right),
\]
and, exactly,
\[
\frac1{Y_0^2X_0}
=\frac{C^2Z}{16\pi^2|\mathfrak a|\nu P(L+Z)}.
\]
Therefore
\[
(|\mathfrak a|\nu)^\vartheta W^\vartheta
\ll
(|\mathfrak a|\nu)^\vartheta+
\frac{(C^2Z)^\vartheta}
{P^\vartheta(L+Z)^\vartheta}.
\tag{10}
\]
The first term in (10), together with the “\(1\)” in (9), is absorbed in (6), since
\[
P^{1+\vartheta}(P+Z)^{1-2\vartheta}
\le P(P+Z).
\]
In the second term, \((|\mathfrak a|\nu)^\vartheta\) cancels exactly. It is only here that this cancellation occurs. Since \(C^2P/q\ll P_0\), the continuation term is
\[
\ll x^\epsilon P_0
(C^2Z)^\vartheta
(L+Z)^{1-\vartheta}
(P+Z)^{1-2\vartheta}\widehat B_\nu^2.
\tag{11}
\]
Using \(L=Y/\nu\le Y\) gives the required \((Y+Z)^{1-\vartheta}\).

Finally, if \(\mathcal L_P=\sum_\nu\mathcal L_{P,\nu}\), the supplied number of nonempty slices is \(x^{o(1)}\), and one Cauchy inequality over that set costs \(x^{o(1)}\) once. Apply (1) only after (11). This proves
\[
\boxed{
|\mathcal L_P|^2\ll x^{\epsilon+o(1)}P_0
\left[
\sum_{\nu\mid\mathfrak a^\infty}
(|\mathfrak a|\nu)^\vartheta
\left(\frac Y\nu+Z+T_0\right)
(P+Z+T_0)B_\nu^2
+
(C^2Z)^\vartheta
(Y+Z)^{1-\vartheta}
(P+Z)^{1-2\vartheta}B^2
\right].
}
\tag{12}
\]
Here the regular \(\widehat B_\nu\) was relaxed to the frozen \(B_\nu\) only after all per-mode estimates. The exceptional \(B^2\) was obtained from \(\widehat B_\nu\), not from the false inequality \(\sum B_\nu^2\le B^2\).

### 4. Restoring \(D_b/C\)

Write \(D=D_b\). Restore the factor once:
\[
\mathcal K_{P,\ne0}=\frac DC\mathcal L_P.
\]
The actual nonempty cutoff satisfies
\[
P\le x^\delta\frac CD.
\tag{13}
\]
No nonexistent interval is assigned length \(C/D\); this also covers \(C/D<1\) and a partial dyad with \(P>C/D\).

The exact identity
\[
\begin{aligned}
&(Z+T_0)\bigl((L+Z)(P+Z)+ZT_0\bigr)\\
&\qquad-Z(L+Z+T_0)(P+Z+T_0)
=T_0LP\ge0
\end{aligned}
\]
gives
\[
\frac{Z(L+Z+T_0)(P+Z+T_0)}{Z+T_0}
\le(L+Z)(P+Z)+ZT_0.
\tag{14}
\]
Since
\[
\frac{D^2}{C^2}P_0=\frac{D^2PZ}{Z+T_0},
\]
the regular term is bounded by
\[
D^2P\bigl((L+Z)(P+Z)+ZT_0\bigr).
\]
Using (13),
\[
D^2P(P+Z)\le x^{2\delta}C(C+DZ),
\]
and
\[
D^2PZT_0
=|\mathfrak a|YZ\,\frac{D^2P^2}{C^2}
\le x^{2\delta}|\mathfrak a|YZ.
\tag{15}
\]

For the exceptional continuation term, with \(\alpha=1-2\vartheta>0\),
\[
P+Z\le x^\delta\frac{C+DZ}{D},
\]
so
\[
D^2P(P+Z)^\alpha
\le x^{(2-2\vartheta)\delta}
CD^{2\vartheta}(C+DZ)^\alpha.
\tag{16}
\]
Thus its returned contribution is
\[
x^{(2-2\vartheta)\delta}
C(CD\sqrt Z)^{2\vartheta}
(Y+Z)^{1-\vartheta}(C+DZ)^{1-2\vartheta}B^2.
\tag{17}
\]

The \(m=0\) term is not optional slack. If the claimed \(\mathcal K\) includes it, the supplied estimate gives
\[
|\mathcal K_0|\ll x^\epsilon D\sqrt{YZ}\,M.
\]
Applying the triangle inequality once to \(\mathcal K_{\ne0}+\mathcal K_0\) yields the required squared cost
\[
D^2YZM^2=D^2YZB^2
\]
on this fixed beta dyad. The \(y=0\) contribution is outside this task and is not being estimated.

Therefore, before renaming the final epsilon,
\[
\boxed{
|\mathcal K|^2\ll x^{\epsilon+2\delta+o(1)}\mathcal J^2,
}
\]
where
\[
\begin{aligned}
\mathcal J^2={}&
\sum_{\nu\mid\mathfrak a^\infty}(|\mathfrak a|\nu)^\vartheta
\left\{
C\left(\frac Y\nu+Z\right)(C+DZ)
+|\mathfrak a|YZ
\right\}B_\nu^2\\
&+\left\{
C(CD\sqrt Z)^{2\vartheta}
(Y+Z)^{1-\vartheta}
(C+DZ)^{1-2\vartheta}
+D^2YZ
\right\}B^2.
\end{aligned}
\tag{18}
\]
The regular loss is \(x^{2\delta}\), while the exceptional loss is \(x^{(2-2\vartheta)\delta}\); hence the explicit combined loss is \(x^{2\delta+\epsilon+o(1)}\). Renaming the final epsilon gives the source notation \(x^\epsilon\mathcal J^2\).

### Self-audit

The scalar square \(C^2z\) is retained. Regular level Cauchy contributes \(Z\), whereas the exceptional level-summed \(m\)-norm is used only once. Both \(Y_0\) regimes are covered by (3). The factors \(X_0,W\) are compared, not falsely identified. Singleton intervals use \(\#I\ll P\). Signs affect only the explicitly assumed packet/holomorphic inputs. No \(\nu^{\vartheta-1}\)-sum, unequal-dyad substitution, physical \(H\)-estimate, or \(E_3\) claim is used.

**Status: PROVED FROM LISTED INPUTS**, in the positive/sign-compatible scope, with \(\widehat B_\nu\) used internally and the frozen \(B_\nu\) left unchanged.
