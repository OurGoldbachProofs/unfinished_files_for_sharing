## 1. Scope and notation

Set
\[
L=\frac{Y}{\nu},\qquad
T_0=\frac{|\mathfrak a|PY}{C^2},\qquad
q=1+Y_0^2.
\]
Since
\[
Y_0^2=16\pi^2\frac{|\mathfrak a|PY}{C^2Z}
      =16\pi^2\frac{T_0}{Z},
\]
we have
\[
q\asymp \frac{Z+T_0}{Z}.
\]
All implied constants below are absolute. The packet estimate is written as
\[
p_\nu\ll x^\epsilon(|\mathfrak a|\nu)^{\vartheta/2},
\qquad
p_\nu^2\ll x^\epsilon(|\mathfrak a|\nu)^\vartheta.
\]

The proof is for the positive-input theorem stated in the frozen inputs. The negative \(n\)-branch is identical only after assuming its analogous packet norm. The phases \(e(\mp n/z)\) have modulus one and therefore do not alter any norm. Holomorphic terms are retained only for the sign-compatible branch. The continuous estimate is the named positive continuous input.

At fixed \(z\), the regular measures are exactly
\[
\frac1{\cosh \pi t},\qquad \frac1{2\pi},\qquad \frac{dt}{\pi}
\]
for Maass, holomorphic, and continuous components. The cusp parameter \(\mu(\mathfrak c)=1/z\) is not inserted as a spectral weight.

---

## 2. Regular per-mode polynomial

For fixed \(\nu,z\), the component large-sieve estimate supplies the \(n\)-side cumulative norm
\[
\ll x^\epsilon\left(T^2+\frac Lz\right)\|b_{\nu,z}\|_2^2.
\]
The supplied common-interval \(m\)-side estimate has parameter \(P/z\). Thus the stated component estimate is applied with
\[
u_0=\frac Lz,\qquad v_0=\frac Pz,\qquad
A_0=\|b_{\nu,z}\|_2,\qquad B_0\le \sqrt{\#I}\le \sqrt P.
\]
Cauchy is taken inside each component before the positive direct-sum components are added.

The effective Bessel factor satisfies
\[
\frac{(1+|\log Y_0|)^2}{(1+Y_0)^2}
 \ll x^\epsilon\frac1{1+Y_0^2}
 =\frac{x^\epsilon}{q},
\]
because \((1+Y_0)^2\le 2(1+Y_0^2)\). This is the only use of the regular Bessel denominator.

The fixed-\(z\) scalar is \(C\sqrt z\), whose square is \(C^2z\). Cauchy over the dyadic levels contributes a further factor \(\sqrt Z\), hence \(Z\) after squaring. Therefore, for one \(\nu\),
\[
\begin{aligned}
|\mathcal L_{P,\nu}^{\rm reg}|^2
&\ll x^\epsilon
 Z\sum_{z\sim Z}C^2z\,
 \frac1q
 \left(q+\frac Lz\right)
 \left(q+\frac Pz\right)
 \|b_{\nu,z}\|_2^2\,P \\
&\ll x^\epsilon
 C^2Z^2\frac Pq
 \left(q+\frac LZ\right)
 \left(q+\frac PZ\right)
 \sum_{z\sim Z}\|b_{\nu,z}\|_2^2.
\end{aligned}
\]
Here \(z\asymp Z\) was used only inside the two norm parameters and in \(C^2z\); no \(1/z\) measure factor was introduced. Since
\[
Z\left(q+\frac LZ\right)\asymp Z+T_0+L,\qquad
Z\left(q+\frac PZ\right)\asymp Z+T_0+P,
\]
we obtain
\[
|\mathcal L_{P,\nu}^{\rm reg}|^2
\ll x^\epsilon
\frac{PC^2Z}{Z+T_0}
(|\mathfrak a|\nu)^\vartheta
(L+Z+T_0)(P+Z+T_0)B_\nu^2.
\]
Moreover,
\[
\frac{PC^2Z}{Z+T_0}
=\frac{PC^4Z}{|\mathfrak a|PY+C^2Z}
=P_0.
\]
Thus
\[
|\mathcal L_P^{\rm reg}|^2
\ll x^\epsilon P_0
\sum_{\nu\mid\mathfrak a^\infty}
(|\mathfrak a|\nu)^\vartheta
\left(\frac Y\nu+Z+T_0\right)
(P+Z+T_0)B_\nu^2.
\]

Joining the nonempty \(\nu\)-slices costs at most the supplied \(x^{o(1)}\) slice count once, outside the \(\nu\)-sum. No divisor estimate is used here.

---

## 3. Exceptional Cauchy and cancellation

Put
\[
X=\frac1{Y_0},\qquad
X_0=1+\frac ZL,\qquad
W=\left(1+\frac X{\sqrt{X_0}}\right)^2.
\]
The permitted level-independent choice \(X_0\asymp1+Z/L\) is valid because \(z\asymp Z\). For \(\tau_j\le\vartheta\),
\[
1+X^{\tau_j}
\le
2\left(1+\frac X{\sqrt{X_0}}\right)^{\tau_j}
 (1+X_0)^{\tau_j/2}
=
2W^{\tau_j/2}X_0^{\tau_j/2}.
\]
A single Cauchy inequality over \((z,j)\) therefore places weight \(X_0^{\tau_j}\) on the \(n\)-norm and \(W^{\tau_j}\) on the \(m\)-norm.

The supplied exceptional \(m\)-norm is already summed over \((z,j)\); it is used once and no additional factor \(Z\) is inserted. On the \(n\)-side, the scalar square gives
\[
\begin{aligned}
\sum_{z\sim Z}C^2z
 \left(1+\frac Lz\right)\|b_{\nu,z}\|_2^2
&\ll C^2\sum_{z\sim Z}(z+L)\|b_{\nu,z}\|_2^2\\
&\ll C^2(Z+L)B_\nu^2.
\end{aligned}
\]
Again, the \(L/z\) comes solely from the stated fixed-level norm.

Using \((1+Y_0)^{-2}\ll q^{-1}\), the exceptional bound is
\[
\begin{aligned}
|\mathcal L_{P,\nu}^{\rm exc}|^2
\ll x^\epsilon
\frac{C^2}{q}(|\mathfrak a|\nu)^\vartheta
(L+Z)P(P+Z)
\left[
1+\left(\frac{PW}{(P+Z)^2}\right)^\vartheta
\right]B_\nu^2.
\end{aligned}
\tag{1}
\]

The part with “\(1\)” in (1) is bounded by the regular expression because
\[
\frac{C^2}{q}P(L+Z)(P+Z)
\le
P_0(L+Z+T_0)(P+Z+T_0).
\]

For the continuation part, first note that
\[
W\le 2\left(1+\frac1{Y_0^2X_0}\right).
\]
Exactly,
\[
\frac1{Y_0^2X_0}
=
\frac{C^2Z}{16\pi^2|\mathfrak a|PY}\frac L{L+Z}
=
\frac{C^2Z}{16\pi^2|\mathfrak a|\nu P(L+Z)}.
\]
Consequently,
\[
\begin{aligned}
(|\mathfrak a|\nu)^\vartheta W^\vartheta
&\ll
(|\mathfrak a|\nu)^\vartheta
+
\frac{(C^2Z)^\vartheta}
     {P^\vartheta(L+Z)^\vartheta}.
\end{aligned}
\tag{2}
\]
The first term is again absorbed in the regular polynomial. In the second term, the packet factor \((|\mathfrak a|\nu)^\vartheta\) cancels exactly. Substitution into (1) gives
\[
\frac{C^2}{q}
\frac{(C^2Z)^\vartheta}{P^\vartheta(L+Z)^\vartheta}
(L+Z)P^{1+\vartheta}(P+Z)^{1-2\vartheta}B_\nu^2,
\]
hence
\[
x^\epsilon
P_0(C^2Z)^\vartheta
(L+Z)^{1-\vartheta}(P+Z)^{1-2\vartheta}B_\nu^2.
\]
Since \(L=Y/\nu\le Y\),
\[
(L+Z)^{1-\vartheta}\le(Y+Z)^{1-\vartheta}.
\]

Finally, the retained condition \((n,\mathfrak a)=1\) makes the packets disjoint. If
\[
N=\nu n,\qquad \nu\mid\mathfrak a^\infty,\qquad (n,\mathfrak a)=1,
\]
then \(\nu\) is uniquely the \(\mathfrak a\)-supported part of \(N\). Thus
\[
\sum_{\nu\mid\mathfrak a^\infty}B_\nu^2
=
\sum_{\nu,n,z}
|\beta(\nu n,z)|^2
\le
\sum_{N,z}|\beta(N,z)|^2=B^2.
\]
Therefore
\[
|\mathcal L_P^{\rm exc}|^2
\ll x^\epsilon P_0
(C^2Z)^\vartheta
(Y+Z)^{1-\vartheta}
(P+Z)^{1-2\vartheta}B^2.
\]

Combining regular and exceptional parts proves
\[
\boxed{
|\mathcal L_P|^2\ll x^\epsilon P_0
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
\]

No claim
\[
\sum_{\nu\mid\mathfrak a^\infty}\nu^{\vartheta-1}=O_\vartheta(1)
\]
is used. If the later \(1/\nu\) bound for \(B_\nu^2\) is invoked, the corresponding divisor product is only \(x^{o(1)}\), uniformly for polynomially bounded \(\mathfrak a\), and that loss is charged once to the whole sum.

---

## 4. Restoring \(D_b/C\)

Write \(D=D_b\), and restore the Poisson factor once:
\[
\mathcal K_P=\frac DC\,\mathcal L_P.
\]
Let the actual nonempty cutoff satisfy
\[
P\le x^\delta\frac CD.
\]
No integer interval is replaced by the nonintegral number \(C/D\). If \(C/D<1\), nonemptiness simply forces \(C/D\ge x^{-\delta}\). A last partial dyad with \(P>C/D\) is still covered by the displayed upper bound. Singleton intervals satisfy \(\#I=1\le P\).

The elementary inequality used in the source is exact:
\[
\begin{aligned}
&(Z+T_0)\bigl((L+Z)(P+Z)+ZT_0\bigr)\\
&\quad-
Z(L+Z+T_0)(P+Z+T_0)
=T_0LP\ge0.
\end{aligned}
\]
Hence
\[
\frac{Z(L+Z+T_0)(P+Z+T_0)}{Z+T_0}
\le (L+Z)(P+Z)+ZT_0.
\]

Since
\[
\frac{D^2}{C^2}P_0=\frac{D^2PZ}{Z+T_0},
\]
the regular part is at most
\[
D^2P\bigl((L+Z)(P+Z)+ZT_0\bigr).
\]
Using \(P\le x^\delta C/D\),
\[
D^2P(P+Z)
\le x^{2\delta}C(C+DZ),
\]
and
\[
D^2PZT_0
=
|\mathfrak a|YZ\,\frac{D^2P^2}{C^2}
\le x^{2\delta}|\mathfrak a|YZ.
\]
Thus the regular returned term is
\[
x^\epsilon\sum_{\nu\mid\mathfrak a^\infty}
(|\mathfrak a|\nu)^\vartheta
\left\{
C\left(\frac Y\nu+Z\right)(C+DZ)
+|\mathfrak a|YZ
\right\}B_\nu^2.
\]

For the exceptional continuation term,
\[
\begin{aligned}
\frac{D^2}{C^2}P_0(C^2Z)^\vartheta
(P+Z)^{1-2\vartheta}
&\le
D^2PC^{2\vartheta}Z^\vartheta
(P+Z)^{1-2\vartheta}.
\end{aligned}
\]
Since \(1-2\vartheta>0\) and
\[
P+Z\le x^\delta\frac{C+DZ}{D},
\]
we obtain
\[
D^2P(P+Z)^{1-2\vartheta}
\le
x^{(2-2\vartheta)\delta}
CD^{2\vartheta}(C+DZ)^{1-2\vartheta}.
\]
Therefore
\[
\frac{D^2}{C^2}P_0
(C^2Z)^\vartheta
(Y+Z)^{1-\vartheta}
(P+Z)^{1-2\vartheta}
\le
x^{O(\delta)}
C(CD\sqrt Z)^{2\vartheta}
(Y+Z)^{1-\vartheta}
(C+DZ)^{1-2\vartheta}.
\]
The supplied estimates actually prove the exceptional bound without the additional term \(D^2YZB^2\). That term is nonnegative slack, so adding it gives exactly
\[
\boxed{
\begin{aligned}
|\mathcal K|^2\ll x^\epsilon\mathcal J^2,
\quad
\mathcal J^2={}&
\sum_{\nu\mid\mathfrak a^\infty}
(|\mathfrak a|\nu)^\vartheta
\left\{
C\left(\frac Y\nu+Z\right)(C+DZ)
+|\mathfrak a|YZ
\right\}B_\nu^2\\
&+
\left\{
C(CD\sqrt Z)^{2\vartheta}
(Y+Z)^{1-\vartheta}
(C+DZ)^{1-2\vartheta}
+D^2YZ
\right\}B^2.
\end{aligned}
}
\]
The factors \(x^{2\delta}\), dyadic logarithms, and the single slice-count loss are absorbed by choosing the final epsilon larger than \(2\delta+o(1)\). No \(\sigma\)-dependent arithmetic substitution is made here.

The separate \(m=0\) input remains
\[
W_{4,m=0}\ll x^\epsilon D_b\sqrt{YZ}\,M,
\qquad
M^2=\sum|\beta|^2.
\]
It is not identified with \(D_b\), with the dyadic mass \(B\), or with the later comparison number \(B_*=UR\).

---

## 5. Self-audit

- The scalar square \(C^2z\) is retained. The only \(1/z\) factors are the supplied norm parameters \(L/z\) and \(P/z\), never a cusp-density weight.
- The regular level Cauchy contributes \(Z\), while the exceptional \(m\)-norm is already level-summed and is not multiplied by another \(Z\).
- Both small and large \(Y_0\) are covered by
  \((1+Y_0)^{-2}\ll(1+Y_0^2)^{-1}\).
- For \(z\asymp Z\), replacing \(L/z,P/z\) by constant multiples of \(L/Z,P/Z\) is valid; no exponential sum is transferred to a larger range.
- A singleton \(I\) has \(\#I=1\le P\). Empty modes contribute zero, and no nonexistent interval is assigned length \(C/D\).
- The exceptional cancellation of \(|\mathfrak a|\nu\) occurs only in (2). The regular packet factor remains.
- The positive continuous normalization and sign-compatible holomorphic component are used only as named inputs.
- No unequal-dyad scale substitution, physical \(H\)-estimate, \(A_{\rm out}\) comparison, or \(E_3\) claim is made.

**Status: PROVED FROM LISTED INPUTS**, for the explicitly stated positive-input/sign-compatible scope.
