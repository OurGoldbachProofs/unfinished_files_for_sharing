# Decision card

**Status: reject the implication as written.** The moving-\(\mathfrak a\) arithmetic is essentially controlled, and the common-frequency construction is plausible. The first unrepaired failure is a normalization loss in the spectral Cauchy step: with the explicitly stated \(m\)-coefficient
\[
B(t)=\sum_{m\in I}e(m\omega)R_{t,\infty}(m),
\]
the regular and exceptional \(m\)-norms contain a factor \(P\). Consequently `ana:spectral-polynomial` is missing an overall factor \(P\). This propagates to an unpriced factor \(C/D\) in `ana:returned-polynomial`.

There is also a literal signed-residue error in the packet phase, but it is locally repairable by treating the signs of \(\mathfrak a\) and \(u\) branchwise.

---

## 1. Variable and operator ledger

Write \(D_b\) for the kernel’s \(b\)-scale, to distinguish it from the outer divisor \(d\).

| Stage | Free/averaged variables | Fixed data and dependence |
|---|---|---|
| `ana:kernel` | Sum over \(u,z,c,b\) | \(\mathfrak a\) fixed; \(u\) signed, \(|u|\asymp Y\); \(z\asymp Z\), \((\mathfrak a,z)=1\); \(c\asymp C\), \(b\asymp D_b\) |
| Poisson in \(b\) | New signed frequency \(m\) | Factor \(D_b/c\); cutoff from \(\widehat\psi(mD_b/c)\), independent of \(\mathfrak a,z,u\) |
| Dyadic Poisson block | \(m\asymp P\), finite logarithmic union | Same signed interval \(I\) for every \(z\); no supremum over \(z\) |
| Bessel normalization | Normalized \(v,w,\zeta,t\) | \(\mathfrak a\) occurs only through \(Y_0\), not through the smooth amplitude |
| Fourier separation | Fourier index summed with \(\ell^1\)-summable coefficients | One \(I\) and one additive phase \(\omega\) per Fourier term; remaining phases are absorbed into the arbitrary \(u,z\) coefficient |
| Cusp packet | \(u=\pm\nu n\), \(\nu\mid\mathfrak a^\infty\), \((n,\mathfrak a)=1\) | ABL dilation index is internal; packet coefficients do not depend on \(m\) |
| Kuznetsov | Spectral label, with Maass/holomorphic/continuous components | \(z\) remains a level; regular part uses fixed-level norms and a level Cauchy; exceptional part uses a level average |
| Returned polynomial | Sum over Poisson blocks | No supremum over \(\mathfrak a\); all \(\mathfrak a\)-dependence is through \(Y_0,T_0\) and the packet factor |

No operation permits an oldform coefficient or eigenvalue to depend on the future Poisson frequency.

---

## 2. Kernel and common-frequency construction

For fixed \(c\), the condition \((c,bz)=1\) is equivalent to \((c,z)=1\) and \((b,c)=1\); it does not impose \((b,z)=1\). Thus the stated Poisson identity is consistent:
\[
\sum_{(b,c)=1}\psi(b/D_b)e(\mathfrak a u\bar z\,\bar b/c)
=
\frac{D_b}{c}\sum_{m\in\mathbb Z}\widehat\psi(mD_b/c)
S(m\bar z,\mathfrak a u;c).
\]

For \(m=0\),
\[
|S(0,\mathfrak a u;c)|\le(\mathfrak a u,c),
\]
and hence
\[
\sum_{c\asymp C}\frac{(\mathfrak a u,c)}c\ll_\epsilon
x^\epsilon,
\]
after the divisor bound. Cauchy in \(u,z\) gives
\[
\mathcal K_0\ll_\epsilon x^\epsilon D_b\sqrt{YZ}\,B,
\]
so its square is \(x^\epsilon D_b^2YZB^2\), as claimed.

For the Bessel variable, using
\[
Y_0=\frac{4\pi\sqrt{|\mathfrak a|PY}}{C\sqrt Z},
\qquad
t=\frac{4\pi\sqrt{|\mathfrak a|mu}}{c\sqrt z\,Y_0},
\]
one obtains
\[
\frac cC=\frac{\sqrt{vw/\zeta}}t,
\qquad
\frac{4\pi\sqrt{|\mathfrak a|mu}}{c\sqrt z}=tY_0.
\]
Moreover the two visible smooth factors become, up to fixed constants,
\[
\psi\!\left(\frac{\sqrt{vw/\zeta}}t\right),
\qquad
\widehat\psi\!\left(
\frac{PD_b}{C}\,t\sqrt{\frac{\zeta}{vw}}
\right).
\]
Thus the normalized smooth amplitude is independent of \(\mathfrak a\). Since \(P\ll x^\epsilon C/D_b\), its derivative bounds are uniform. Fourier expansion in \(v\) supplies an additive phase \(e(kv)=e(km/P)\); Fourier phases in \(w,\zeta\) can be absorbed into the arbitrary \(u,z\) coefficient. This gives a common \(I\) and \(\omega\) at every level. No \(\mathfrak a\)-dependent frequency interval is needed.

The finite signed cases are harmless: same-sign \(mu\) use the ordinary Kuznetsov kernel, opposite signs use the opposite-sign kernel; the positive direct-sum norm remains an upper bound. The stated Bessel shell estimate is summable, and \(Y_0\asymp1\) is covered by
\[
|\mathcal H(t)|\ll\frac{1+|\log Y_0|}{1+Y_0}.
\]

For a partial interval, expansion of \(\mathbf 1_I\) modulo an integer \(P_0>4P\) has
\[
\sum_k|c_k|\ll\log(2+P).
\]
Minkowski in the Hilbert space indexed by \((z,j)\), followed by Theorem J for each common phase \(\omega+k/P_0\), gives the quoted logarithmic loss. This does not require a level-dependent exponential vector.

---

## 3. Packet phase and oldforms

The literal source formula
\[
R_v(\mathfrak a\nu n)
=\lambda_v(\mathfrak a\nu)e(n(\mathfrak a\nu-1)/z)R_v(n)
\]
is not valid for negative \(\mathfrak a\) under the supplied ABL statement. The positive-index phase is
\[
e\!\left(n(|\mathfrak a|\nu-1)/z\right).
\]

Let \(\varepsilon=\operatorname{sgn}(\mathfrak a u)\). Combining the positive- and negative-index versions of ABL Lemma 3.1 gives, at the phase level,
\[
R_{f_d,1}(\varepsilon|\mathfrak a|\nu n)
=
\Lambda_{f,d}(|\mathfrak a|\nu)
e\!\left(\varepsilon n(|\mathfrak a|\nu-1)/z\right)
R_{f_d,1}(\varepsilon n).
\]
The Drappeau factor is
\[
e(-\mathfrak a u/z)
=e(-\varepsilon|\mathfrak a|\nu n/z),
\]
so their product is
\[
e(-\varepsilon n/z).
\]
Thus the actual branchwise coefficient is
\[
\mathbf 1_{(n,\mathfrak a)=1}
\beta(\operatorname{sgn}(u)\nu n,z)e(-\varepsilon n/z)
\]
against \(R_{f_d,1}(\varepsilon n)\). For \(\operatorname{sgn}(u)=\operatorname{sgn}(\mathfrak a)\), this reduces to the source’s \(e(-n/z)\) formula after relabelling the signed branch. The opposite branch uses the negative-index formula and \(e(+n/z)\). Reflection of \(\beta\) also reduces negative \(\mathfrak a\) to positive \(\mathfrak a\). Hence this is a genuine literal misstatement, but not a fatal moving-residue dependence.

Since \((\mathfrak a,z)=1\) and \(\nu\mid\mathfrak a^\infty\), the ABL \(K\)-factor is \(1\). Formula (3.3) and the positive square-norm inequality give, for Maass forms,
\[
\sum_g|A_g|^2
\ll_\epsilon
z^\epsilon(|\mathfrak a|\nu)^{2\theta}B_\nu^2
=
z^\epsilon(|\mathfrak a|\nu)^\vartheta B_\nu^2,
\qquad \vartheta=2\theta=7/32.
\]
For holomorphic and continuous components the arithmetic factor is absent, so using the Maass factor is a valid upper bound. No eigenvalue is assumed common to the dilates: the ABL positive-norm inequality is applied to the entire packet vector, while the \(m\)-functional remains attached to the same orthonormal level-\(z\) basis.

The arithmetic factor in the exceptional continuation does cancel. With
\[
X=\frac1{Y_0}
=\frac{C\sqrt Z}{4\pi\sqrt{|\mathfrak a|PY}},
\qquad
X_0=1+\frac{Z\nu}{Y},
\]
one has
\[
(|\mathfrak a|\nu)^\vartheta
\left(\frac{X}{\sqrt{X_0}}\right)^{2\vartheta}
=
\left(
\frac{C^2}{16\pi^2P}\frac{Z\nu}{Y+Z\nu}
\right)^\vartheta
\le
\left(\frac{C^2Z}{P}\right)^\vartheta.
\]
Also
\[
\left(1+\frac{Y}{\nu Z}\right)
\left(\frac{Z\nu}{Y+Z\nu}\right)^\vartheta
\le (Y+Z)^{1-\vartheta}.
\]
Thus no extra \(|\mathfrak a|\)- or \(\nu\)-power is needed in the second spectral term. The source’s \((C^2Z)^\vartheta\) is a permissible, though loose, choice.

---

## 4. First unrepaired failure: a missing factor \(P\)

The source explicitly defines
\[
B(t)=\sum_{m\in I}e(m\omega)R_{t,\infty}(m).
\]
For the regular norm,
\[
\mathfrak Q_{z,\infty}(T;b)
\ll (zPT)^\epsilon
\left(T^2+\frac Pz\right)\sum_{m\in I}|e(m\omega)|^2
\asymp
(zPT)^\epsilon
P\left(T^2+\frac Pz\right).
\]
Therefore the norm-bound amplitude \(B_0\) has \(B_0^2\) containing \(P\). The shell estimate is linear in \(A_0B_0\); after squaring, the factor \(P\) remains. The level Cauchy step cannot remove it.

The exceptional statement has the same issue even more visibly. The source itself writes
\[
\|B\|_{\rm exc}^2
\ll_\epsilon
P(P+Z)\left[
1+\left\{
\frac{P(1+X/\sqrt{X_0})^2}{(P+Z)^2}
\right\}^\vartheta
\right].
\]
Cauchy with the \(n\)-norm again gives a factor \(P\).

Scaling the common Fourier factor by \(P^{-1/2}\) does not repair this: the same factor \(P^{1/2}\) must then be absorbed into the Fourier-separated \(u,z\) coefficient, increasing \(B_\nu^2\) by \(P\). The product of the two norm bounds is invariant.

Hence the displayed estimate should contain, from the supplied normalizations,
\[
\boxed{
|\mathcal L_P|^2
\ll_\epsilon
x^\epsilon P_0\,P
\left\{
\text{the two braces in \texttt{ana:spectral-polynomial}}
\right\}.
}
\]
The source has dropped this overall \(P\). This is not an \(x^\epsilon\) loss: \(P\) may be a positive power of \(x\).

---

## 5. Consequence for `ana:returned-polynomial`

Since
\[
T_0=\frac{|\mathfrak a|PY}{C^2},
\qquad
P_0=\frac{PC^4Z}{|\mathfrak a|PY+C^2Z}
=\frac{PC^2Z}{T_0+Z},
\]
restoring the Poisson factor gives
\[
\left(\frac{D_b}{C}\right)^2P_0
=
\frac{D_b^2PZ}{T_0+Z}.
\]
Without the missing factor, the source’s algebra is correct. In particular,
\[
\frac{Z(L+Z+T_0)(P+Z+T_0)}{Z+T_0}
\le (L+Z)(P+Z)+ZT_0
\]
and \(P\le C/D_b\) give its two spectral monomials.

With the necessary extra \(P\), however, one must bound
\[
\frac{D_b^2P^2Z}{T_0+Z}.
\]
Using \(P\le x^\epsilon C/D_b\) produces an additional factor \(C/D_b\). Thus the corrected returned estimate has the form
\[
\widetilde{\mathcal J}^2
\ll_\epsilon
x^\epsilon\left[
\frac{C}{D_b}\,\mathcal J_{\rm spec,source}^2
+
D_b^2YZB^2
\right],
\]
where \(\mathcal J_{\rm spec,source}^2\) denotes the two spectral terms displayed in `ana:returned-polynomial`.

Therefore the exact unpriced monomial is
\[
\boxed{\frac{C}{D_b}}.
\]
It cannot be absorbed into \(x^\epsilon\) without an additional bound. The supplied excerpts do not contain the substitutions expressing \(C,D_b,Y,Z\) in terms of the later \(U,Q,R,S\), so a simultaneous admissible exponent example for the final \(D_0,D_1,D_2\) budget cannot be honestly extracted here. The correct audit conclusion is that the budget is not authenticated until this factor is carried through or bounded.

---

## 6. External-premise and self-audit classification

### Proven local defects

1. The signed packet identity uses \(\mathfrak a\) where the supplied ABL phase uses \(|\mathfrak a|\). This is repairable branchwise as above.
2. The spectral polynomial omits the coefficient-length factor \(P\) from both the regular and exceptional \(m\)-norms. This is the first unrepaired failure and invalidates the displayed returned polynomial.

### Conditional or unverified premises

- The application of Pascadi Theorem A at cusp \(1\) is conditional on Pascadi’s convention identifying the supplied scaling
  \[
  \sigma_1=\begin{pmatrix}\sqrt z&0\\ \sqrt z&1/\sqrt z\end{pmatrix}
  \]
  with cusp parameter \(\mu=1/z\). The excerpt does not define \(\mu\), so this cannot be independently settled from the supplied text.
- The use of Theorems A and J with \(R=\sqrt{|n|}\rho\) is conditional on their \(\rho\) being the DI-normalized coefficient. If their \(\rho\) is instead the unnormalized ABL coefficient, additional length factors arise.
- The exact smooth amplitude after all fixed-cusp conversions is not displayed, although the stated variable change removes \(\mathfrak a\) from the visible Poisson/Kloosterman amplitude.
- The earlier dispersion, bare-Cauchy reductions, partial summations, endpoint partitions, and the omitted scale substitutions into \(D_0,D_1,D_2\) remain assumed, not audited here.

### Checks that pass

- Fixed versus moving \(\mathfrak a\): no hidden \(\mathfrak a\)-dependent Poisson interval or frequency is needed.
- Coprimality: \((\mathfrak a,z)=1\) and \(\nu\mid\mathfrak a^\infty\) give the ABL \(K=1\) case.
- Oldforms: the positive-norm packet estimate does not require a common eigenvalue and does not alter the \(m\)-side spectral measure.
- Common interval: the partial-interval Fourier expansion has only logarithmic \(\ell^1\) cost.
- Zero frequency: the stated \(D_b\sqrt{YZ}\,B\) bound is consistent.
- Near-endpoint lengths: \(Y/\nu\ge1/2\) on a nonempty packet support, and a nonempty Poisson block has length at least \(1/2\); \(Y_0\asymp1\) causes no singular loss.
- No additional \(|\mathfrak a|\) or \(\nu\) factor is missing from the exceptional continuation.

**Final decision:** the moving-residue packet arithmetic can be repaired and its \(\mathfrak a\)-dependence is controlled, but `ana:kernel` \(\not\Rightarrow\) `ana:spectral-polynomial` as written because of the missing \(P\). Consequently `ana:returned-polynomial` and the downstream \(D_0,D_1,D_2\) acceptance are not authenticated. No conclusion about \(G(a)\) or the whole paper follows.
