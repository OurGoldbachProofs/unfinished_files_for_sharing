## Checked result and scope

Within the requested scope, the reciprocal identity is correct, the five-variable variation bound is correct after minor notation/sign repairs, and the \(W_4\) dummy-variable reindex is exact. The resulting \(y=0\) scalar contribution satisfies the claimed \(x^\epsilon HSBCF\) bound. No claim is made about nonzero-\(y\) norms, packet norms, spectral estimates, the reduction to \(E_3\), or non-Cartesian steps.

### 1. Reciprocal identity

Set
\[
M=qdw_1,\qquad A=n_1w_2,\qquad B=n_2M.
\]
The exact assumptions imply
\[
(A,M)=1,\qquad (B,w_2)=1,\qquad (B,A)=1.
\]
Indeed, \((A,M)=1\) follows from
\[
(n_1,qd)=1,\quad (n_1,w_1)=1,\quad (w_2,qdw_1)=1,
\]
where \((n_1,w_1)=1\) follows from \((w_1,an_1)=1\). Also,
\[
(n_2,n_1w_2)=1,\qquad (M,n_1w_2)=1,
\]
so \((B,A)=1\), while \((n_2,w_2)=1\) and \((M,w_2)=1\) give \((B,w_2)=1\).

Thus the inverses
\[
u=\overline A^{\,M},\quad
v=\overline B^{\,w_2},\quad
z=\overline B^{\,A},\quad
\rho=\overline M^{\,A}
\]
all exist. Since \(Au\equiv1\pmod M\) and \(M\rho\equiv1\pmod A\),
\[
Au+M\rho-1
\]
is divisible by both \(M\) and \(A\), hence by \(MA\). Therefore
\[
\frac{u}{M}+\frac{\rho}{A}\equiv\frac1{MA}\pmod1.
\]

Next, write \(Bv=1+w_2r\). Since \(A=n_1w_2\),
\[
Bn_1v=n_1+n_1w_2r\equiv n_1\pmod A.
\]
Moreover,
\[
B\rho=n_2M\rho\equiv n_2\pmod A,\qquad
B(n_1-n_2)z\equiv n_1-n_2\pmod A.
\]
As \((B,A)=1\), cancellation gives
\[
n_1v\equiv \rho+(n_1-n_2)z\pmod A.
\]
Consequently,
\[
\frac{v}{w_2}=\frac{n_1v}{A}
\equiv\frac{\rho+(n_1-n_2)z}{A}\pmod1.
\]
Combining the identities,
\[
\frac{u}{M}+\frac{v}{w_2}
\equiv
\frac1{MA}+\frac{(n_1-n_2)z}{A}\pmod1.
\]
Hence
\[
\boxed{
\frac{\overline{n_1w_2}^{\,qdw_1}}{qdw_1}
+
\frac{\overline{n_2qdw_1}^{\,w_2}}{w_2}
\equiv
(n_1-n_2)\frac{\overline{n_2qdw_1}^{\,n_1w_2}}{n_1w_2}
+
\frac1{qdw_1w_2n_1}
\pmod1.}
\]
Multiplication by \(ah\) gives the exact phase factorization, with no sign change and with \(w_2\) present in the residual denominator. No congruence \(n_1\equiv n_2\pmod{qd}\) is used here.

The author’s conclusion is correct, but the sentence attributing \((n_1,M)=1\) solely to \((n_1,n_2qdw_1)=1\) should be replaced by the exact argument above.

---

### 2. Five-variable anchored variation

Let the five integer variables be
\[
(q,w_1,w_2,n_1,k),\qquad k=|h|,
\]
and extend the arithmetic coefficient by zero outside its exact support. Iterating one-dimensional Abel summation in these five coordinates expresses the sum as a finite combination of anchored rectangular partial sums multiplied by mixed finite differences of the differentiated function. Each variable is differenced at most once, so
\[
\left|\sum cF\right|
\ll
\sup_{\mathcal R}\left|\sum_{\mathcal R}c\right|
\max_{\delta\in\{0,1\}^5}\|\partial^\delta F\|_\infty.
\]
The constant is absolute in five dimensions. All congruences, coprimality restrictions, interval restrictions, factorization conditions and support remain inside \(c\); no product-support replacement occurs. The \(n_2\)-sum and the first unit-modulus phase may be included in \(c\).

Apply the \(k\)-summation first. For each fixed sign \(\varepsilon\in\{\pm1\}\), put \(h=\varepsilon k\). Every resulting anchored partial sum has the form
\[
\sum_{1\le k\le K}c(\cdots,\varepsilon k),
\]
where \(K\) is an endpoint from the ambient \(k\)-grid, not a value selected from the arithmetic support. Thus it is represented by
\[
\omega^{(\varepsilon)}_h
=\mathbf 1_{\{\varepsilon h>0,\ 1\le |h|\le K\}},
\]
with \(K\) fixed independently of \(q,w_1,w_2,n_1,n_2\). The author’s notation \(\varepsilon=\operatorname{sgn}(h)\) should instead read “fixed \(\varepsilon=\pm1\).”

For the derivative calculation, normalize directly by
\[
q=Q\xi,\qquad w_i=R\eta_i,\qquad n_1=U\nu,\qquad k=H\tau.
\]
If the author’s \(q_0\) denotes a dyadic endpoint, one needs \(q_0\asymp Q\); using \(Q\) avoids that ambiguity. Define
\[
C_a=\frac{aH}{QdR^2U},\qquad
T_0=\frac{HV}{QdR^2}.
\]
Then
\[
P_\varepsilon
=\varepsilon C_a\frac{\tau}{\xi\eta_1\eta_2\nu},
\qquad
T_\varepsilon
=\varepsilon T_0\frac{\tau}{\xi\eta_1\eta_2}.
\]
Using \(H\asymp QDR^2(\log x)^5/V\), \(x=UV\), \(d\asymp D\), and
\(|a|\le x^{1+\kappa}\),
\[
|C_a|
\ll \frac{|a|}{x}\frac Dd(\log x)^5
\ll x^\kappa(\log x)^5,
\qquad
|T_0|\ll(\log x)^5.
\]

For any nonempty set \(J\) of normalized coordinates not containing \(\tau\),
\[
\partial_JP_\varepsilon
=(-1)^{|J|}
\frac{P_\varepsilon}{\prod_{j\in J}j},
\]
where the denominator contains the actual normalized variables in \(J\). If \(J\) contains \(\tau\),
\[
\partial_JP_\varepsilon
=(-1)^{|J|-1}
\frac{\varepsilon C_a}
{\xi\eta_1\eta_2\nu
 \prod_{j\in J\setminus\{\tau\}}j}.
\]
Thus every nonzero derivative is \(O(|C_a|)\), with no \(1/\tau\) factor. The same holds for \(T_\varepsilon\), with derivatives in \(\nu\) equal to zero.

The set-partition chain rule gives
\[
\partial^\delta e(P_\varepsilon)
=e(P_\varepsilon)
\sum_{\pi}\prod_{J\in\pi}(2\pi i\,\partial_JP_\varepsilon),
\]
and hence
\[
|\partial^\delta e(P_\varepsilon)|
\ll(1+|C_a|)^{|\delta|}.
\]
Similarly,
\[
|\partial^\delta\widehat\psi(T_\varepsilon)|
\ll(1+|T_0|)^{|\delta|}.
\]
Here, under the convention
\[
\widehat\psi(t)=\int\psi(u)e(-tu)\,du,
\]
the correct formula is
\[
\widehat\psi^{(j)}(t)
=\int(-2\pi iu)^j\psi(u)e(-tu)\,du.
\]
The author’s displayed positive sign is a harmless sign typo for the absolute bound. Finally,
\[
\left|\partial^\delta\psi(q/Q)\right|
=\left|\partial^\delta\psi(\xi)\right|\ll1.
\]
Leibniz therefore yields uniformly in the \(32\) choices of \(\delta\),
\[
\|\partial^\delta F_\varepsilon\|_\infty
\ll(1+|C_a|)^5(1+|T_0|)^5
\ll x^{5\kappa+o(1)}.
\]
Consequently,
\[
\boxed{
\left|\sum c_\varepsilon F_\varepsilon\right|
\ll x^{5\kappa+o(1)}
\sup_{\mathcal R\ \mathrm{anchored}}
\left|\sum_{\mathcal R}c_\varepsilon\right|.}
\]
The five powers are charged once: the five coordinates are differenced at most once, and the residual phase and Poisson weight are handled in the same partial-summation argument. The outer \(1/d\) is not inserted.

---

### 3. Exact \(W_4\) expansion and reindex

For fixed \(b,c,f\), expand the square using labels \((s_1,h_1)\) and \((s_2,h_2)\). The coefficient is
\[
\lambda_{s_1}\omega_{h_1}
\overline{\lambda_{s_2}}\overline{\omega_{h_2}}.
\]
Because \((b,c)=1\) and \((s_i,c)=1\), put \(z=s_1s_2\). Then
\[
\overline{bs_i}\equiv\bar b\,\bar s_i\pmod c,
\qquad
\bar s_1\equiv s_2\bar z,\qquad
\bar s_2\equiv s_1\bar z.
\]
Therefore
\[
h_1\overline{bs_1}-h_2\overline{bs_2}
\equiv
\bar b\,\bar z\,(h_1s_2-h_2s_1)\pmod c.
\]
Thus the original labels indeed give the cross-numerator
\[
h_1s_2-h_2s_1.
\]

Now interchange the dummy variables \(s_1\leftrightarrow s_2\) throughout the expanded sum. The two \(s\)-ranges and both restrictions \((s_i,ac)=1\) are identical, so this is an exact reindex. The coefficient becomes
\[
\lambda_{s_2}\overline{\lambda_{s_1}}\,
\omega_{h_1}\overline{\omega_{h_2}},
\]
with conjugations preserved, and
\[
h_1s_2-h_2s_1\longmapsto h_1s_1-h_2s_2.
\]
No change to the original phase is made. Set
\[
y=f(h_1s_1-h_2s_2),\qquad z=s_1s_2.
\]
Since the signed dyadic \(f\)-ranges exclude zero,
\[
y=0\iff h_1s_1=h_2s_2.
\]
Also, from \((s_i,ac)=1\),
\[
\boxed{(z,a)=(z,c)=1.}
\]
The same fixed \(\omega\) occurs in both square factors and is independent of \(s,f\) and the raw arithmetic variables.

For the equality count, write uniquely
\[
g=(s_1,s_2),\qquad s_1=gr,\qquad s_2=gt,\qquad (r,t)=1.
\]
Then
\[
h_1s_1=h_2s_2
\iff h_1r=h_2t
\iff h_1=jt,\quad h_2=jr
\]
for a unique nonzero integer \(j\). The height restriction gives
\[
0<|j|\le \frac H{\max(r,t)}.
\]
Since \(s_1,s_2\asymp S\), one has \(g\ll S\) and \(r,t\ll S/g\). Hence
\[
\begin{aligned}
N_{\rm eq}
&\ll
H\sum_{g\ll S}
\sum_{r,t\ll S/g}\frac1{\max(r,t)}\\
&\ll
H\sum_{g\ll S}\frac Sg
\ll HS\log(2S)
\ll_\epsilon x^\epsilon HS,
\end{aligned}
\]
because
\[
\sum_{r,t\le X}\frac1{\max(r,t)}
=\sum_{m\le X}\frac{2m-1}{m}\ll X.
\]
Taking absolute values after expansion and using the one-bounded coefficients and bounded \(b,c\)-weights gives \(O(B)\), \(O(C)\), and \(O(F)\) choices for \(b,c,f\). Therefore
\[
\boxed{
|D_{y=0}|
\ll_\epsilon x^\epsilon HSBCF.}
\]
This estimates only the exact scalar zero numerator; it neither proves nor assumes a nonzero-\(y\) beta norm.

Finally, if \(S=H=1\), choose only \(s=1,h=1\) active, with \(\lambda_1=\omega_1=1\). For every nonzero \(f\), the inner sum has modulus one, so keeping \(f\) outside the square costs \(O(F)\). After expansion, however, every such \(f\) lies at \(y=0,z=1\). A coefficient \(\beta(0,1)\) formed by summing those \(f\)-terms has size \(F\), so an \(\ell^2\) norm over \((y,z)\) can contribute \(F^2\). This is the precise distinction between the scalar \(f\)-outside-square diagonal and folding \(f\) into a beta coefficient before taking a norm.
