## Decision abstract

**REJECT.** The coarse \(W\) split is locally repairable, but the proof’s first fatal step is (4): it silently replaces every historical odd-cube cap by the current \(\lambda_{\mathcal B}\). The supplied contract permits an earlier cap, and no stated inequality proves \(\lambda_j+(J+2)\tau<\ell_{\mathcal B}\). Hence the full-square invariant, (11), and both allocation cases remain unproved. The greedy argument also does not specify one endpoint-vector partition; if \(p\) is an actual prime, failure and \(B\) depend on the tuple. Further repairable defects include the omitted pointwise \(W_i\) inference, omission of \(q\) in the \(P_3\) seed, an unproved residual capacity, and the false “unit groups” wording. Most exponent algebra is correct.

## Precise failure

### 1. The coarse dichotomy is repairable, but not exactly as written

The author correctly obtains
\[
\lambda_{\mathcal B}
=\min(\Theta-2e,\Gamma_{\mathcal B}-2e)
=\Gamma_{\mathcal B}-2e,
\]
because every eligible branch infimum is at most
\[
\Lambda=\frac{153}{256}<\Theta=\frac{299}{500}.
\]

If
\[
\inf_{\mathcal B}A_1<\lambda_{\mathcal B}+\frac e2,
\]
then, using the stated coarse-width bound,
\[
\sup_{\mathcal B}A_1
\le \inf_{\mathcal B}A_1+\frac{\chi}{2}
<\lambda_{\mathcal B}+\frac e2+\frac e{20}
=\lambda_{\mathcal B}+\frac{11e}{20}.
\]
Since \(\lambda_{\mathcal B}=\Gamma_{\mathcal B}-2e\),
\[
\sup_{\mathcal B}A_1
<\Gamma_{\mathcal B}-\frac{29e}{20}<\Gamma_{\mathcal B}. \tag{1}
\]

The author’s one-point argument is not the required inference. The correct pointwise argument is:
\[
\Gamma_{\mathcal B}
=\inf_{\mathbf t\in\mathcal B}\max(A_1(\mathbf t),W_i(\mathbf t))
\]
implies
\[
\max(A_1(\mathbf t),W_i(\mathbf t))\ge\Gamma_{\mathcal B}
\]
at every point. By (1), \(A_1(\mathbf t)<\Gamma_{\mathcal B}\) throughout, hence
\[
W_i(\mathbf t)\ge\Gamma_{\mathcal B}
\quad\text{throughout }\mathcal B. \tag{2}
\]
No constancy of \(W_i\) is needed. Consequently
\[
\Gamma_{\mathcal B}=\inf_{\mathcal B}W_i,
\qquad
\ell=\lambda_{\mathcal B}+e=\Gamma_{\mathcal B}-e,
\]
and
\[
\ell-\sup_{\mathcal B}A_1>\frac{9e}{20},
\qquad
W_i-\ell\ge e. \tag{3}
\]

Thus this part can be repaired. The author’s displayed estimates contain enough information, but the essential pointwise step is absent.

For the active function \(W_i=W(t_k)\), with \(k=2\) or \(3\), one has \(t_k\le t_1\le\rho_0-4e\). Therefore
\[
W_i\ge W(\rho_0-4e)>W(\rho_0)=\frac{67}{128},
\]
so (2) also justifies
\[
\frac{67}{128}\le\Gamma_{\mathcal B}\le\Lambda.
\]

### 2. First fatal gap: historical caps were replaced by the current cap

The source contract says that a retained historical odd cube at rank \(j\) was certified at its then-current cap, say \(\lambda_j\):
\[
S_{j-1}^{c_j}+3t_j^{c_j}\le\lambda_j,
\]
with strict inequality at an odd-final upper corner and non-strict inequality at an even-final lower corner. It does not license the author’s replacement
\[
\lambda_j=\lambda_{\mathcal B}
\]
for every historical rank.

The proof instead writes
\[
S_{j-1}+3t_j\le\lambda
\]
and then concludes
\[
S_{j-1}^{+}+2t_j^{+}<\ell.
\]
This is unsupported precisely when a retained first historical cube uses an earlier cap. “Equality/inherited labels stay with their licensed histories” makes this distinction essential.

The initial full-square gates for \(j=1,2\) can be proved directly in the \(W\)-case. Since
\[
t_1^+\le\rho_0-4e<\frac15,
\]
and \(t_2^+\le t_1^+\),
\[
2t_1^+<A_1(t_1^+),
\]
and
\[
t_1^++2t_2^+\le3t_1^+<A_1(t_1^+).
\]
Therefore (3) gives
\[
2t_1^+<\ell,\qquad t_1^++2t_2^+<\ell. \tag{4}
\]
Thus the rank-one and rank-two square gates are not the problem.

For the retained third odd cube and later inherited gates, however, the proof needs a finite cap-compatibility statement. A sufficient missing lemma is:

> For every historical odd rank \(j\) retained in the fixed \(W\)-history, if \(\lambda_j\) is the actual cap used by its source certificate, then
> \[
> \lambda_j+(J+2)\tau+\delta_{\rm dy}<\ell,
> \tag{H}
> \]
> where \(\delta_{\rm dy}\) bounds all fixed endpoint/dyadic exponent disturbances. For an even descendant, the source corner relation
> \[
> S_{j-1}+2t_j\le S_{j-2}+3t_{j-1}
> \]
> must then be applied to the preceding certified cube at its own corner and historical cap.

A stronger source statement such as \(\lambda_j\le\lambda_{\mathcal B}\), derived from the actual C0–C4 formulas, would imply (H) after choosing \((J+2)\tau+\delta_{\rm dy}<e\). But no such comparison is stated or derived in the candidate. Merely referring to C0–C4 is not a checkable derivation.

Without (H), the claimed invariant
\[
\prod_{i<j}P_iP_j^2<D
\tag{5}
\]
is not established for the first relevant historical rank. Then (11) in the first-failure argument is unavailable, so the subsequent refusals, cap change, and no-failure estimates do not prove the theorem.

This is the first unsupported implication and is sufficient for rejection.

### 3. The seed algebra is mostly correct, but the \(P_3\) comparison drops \(q\)

The model identities are correct:
\[
3-5\Lambda=\frac3{256},
\]
and, for \(q=\alpha=1,\zeta=0,T=W(z)\),
\[
u_2-v-z=0,
\]
while
\[
u_1-v-z=\frac{525}{8704}+\frac{49z}{272}>0.
\]

The author also correctly derives, for actual \(T\),
\[
u_2-v-z
=\frac{8(W(z)-T)-g(\alpha-1)}3, \tag{6}
\]
and
\[
u_1-v-z
=\frac{525}{8704}+\frac{49z}{272}
+\frac{8-6g}{3-4g}(W(z)-T). \tag{7}
\]

However,
\[
P_3=N^{t_3^+}=x^{q t_3^+},
\]
not \(x^{t_3^+}\). The required comparisons are therefore
\[
u_2-v-q t_3^+
=
\frac{8(W(z)-T)-g(\alpha-1)}3
-\bigl(qt_3^+-z\bigr), \tag{8}
\]
and
\[
u_1-v-q t_3^+
=
\frac{525}{8704}+\frac{49z}{272}
+\frac{8-6g}{3-4g}(W(z)-T)
-\bigl(qt_3^+-z\bigr). \tag{9}
\]
The proof establishes only a bound on \(t_3^+-z\), then immediately concludes \(P_3\le x^{u_0-v}\). This omits the \(q\)-factor. The strict reserve can repair it: choose the endpoint and parameter bounds so that
\[
|qt_3^+-z|
\]
is below the positive margins in (8)–(9). But that calculation is absent.

The same issue is hidden in the phrases “stable for either sign of \(q-1\)” and “fixed dyadic factors are absorbed.” A checkable proof must choose, for example,
\[
|q-1|<\delta_q,\qquad |\alpha-1|<\delta_\alpha,
\]
with \(\delta_q,\delta_\alpha,\zeta,\tau\) below explicit fractions of the \(e\)-reserve, and must choose \(N\) so fixed multiplicative endpoint constants contribute less than the remaining exponent margin. Here \(q\) is not independently selectable: it is \(\log_xN\), so its closeness must later be obtained from \(\kappa,\kappa_0,c_0\), and a sufficiently large \(N\).

The first two seed inequalities themselves have the correct perturbation structure. The author’s lower bounds can be made uniform, but “after choosing sufficiently small” is not the requested quantitative continuity check.

### 4. Residual capacities are not all proved legal

With
\[
r=\log_xU,\quad a=r-\zeta,\quad d=T-2\zeta,\quad v=2T-1,
\]
one has
\[
A\ge x^\zeta>1,\qquad x^v>1
\]
from \(T>1/2\). For the third initial capacity,
\[
\frac{D}{Ax^v}
=x^{1-T-\zeta-r}.
\]
Using
\[
r\le\frac13+\frac{\zeta}{2},\qquad T<\frac58,
\]
gives
\[
1-T-\zeta-r
>\frac1{24}-\frac{3\zeta}{2}.
\]
Thus it is \(>1\) after choosing \(\zeta<1/36\). The author does not prove this. The placement argument only handles the second seed slot; it does not by itself prove that an unused third capacity is legal.

### 5. The first-failure algebra is correct only after two missing interfaces

Once a valid full-square invariant and a deterministic endpoint partition are supplied, the refusal algebra is correct. If
\[
P_1'p>A,\qquad P_2'p>x^v,\qquad
P_3'p>\frac{D}{Ax^v},
\]
and
\[
P_1'P_2'P_3'p^2\le D,
\]
then with \(B=P_2'p\),
\[
B>x^v,
\]
\[
ABP_3'
<(P_1'p)(P_2'p)P_3'
\le D,
\]
and
\[
P_1'B(P_3'p)\le D
\]
together with the third refusal gives
\[
P_1'B<Ax^v.
\]
The first refusal gives \(A/P_1'<p\), hence
\[
B<px^v.
\]
If \(p\le P_3\le x^{u_0-v}\), then \(B<x^{u_0}\).

The later two-group argument is also algebraically sound:
\[
P_1'r>A,\qquad P_1'BP_3'r^2\le D
\]
imply
\[
ABP_3'r<P_1'BP_3'r^2\le D,
\]
so group 3 accepts.

The quantifier problem is that the proof never clearly declares \(p\) and the \(P_i'\) to be fixed upper-endpoint slot bounds. If they are actual primes or actual products, the first refusal and \(B\) vary with the individual tuple. The final sentence “No prime is reassigned according to tuple” does not repair that. The required construction is a single greedy partition of the fixed ordered endpoint vector, depending only on that vector, \(U,x,N\), and the fixed capacities; actual tuple primes are then bounded by their assigned endpoint slots.

Likewise, “every later ordered slot is at most \(P_3\)” must be stated for the fixed endpoint bounds, including any dyadic constants, not merely inferred from actual prime ordering.

### 6. The no-failure and exponent arithmetic are essentially correct

The no-failure argument correctly uses only
\[
Q_1\le A,\qquad Q_2\le x^v,\qquad
Q_3\le\frac{D}{Ax^v};
\]
it does not assume \(Q_2\ge x^v\).

The author omitted the explicitly requested pre-\(\beta\) bounds. They are:

#### No failure
\[
A^2B_2B_3^2
\le \frac{D^2}{x^v}
=x^{1-4\zeta}, \tag{10}
\]
\[
N^gAB_1B_2^5B_3^2
\le N^gD^2x^{3v}
=x^{qg+8T-3-4\zeta}, \tag{11}
\]
and
\[
A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}
\le
x^{(8-6g)T-(3-4g)-(4+4g)\zeta}. \tag{12}
\]

#### First failure
Using \(B>x^v\), \(B\le x^{u_0}\), and \(B_3\le D/(AB)\),
\[
A^2B_2B_3^2
<\frac{D^2}{x^v}
=x^{1-4\zeta}, \tag{13}
\]
\[
N^gAB_1B_2^5B_3^2
\le N^gD^2B^3
\le x^{2-(\alpha-q)g-4\zeta}, \tag{14}
\]
and
\[
A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}
\le D^{2+2g}B^{3-4g}
\le x^{2-(4+4g)\zeta}. \tag{15}
\]

The final \(U\)-bounds follow by multiplying respectively by
\[
\left(\frac UA\right)^2=x^{2\zeta},\qquad
\frac UA=x^\zeta,\qquad
\left(\frac UA\right)^{1+2g}=x^{(1+2g)\zeta}.
\]
This validates the candidate’s final exponent calculations. The strict no-failure margins require a quantitative choice ensuring
\[
8T+\alpha g<8\Lambda+g=5,
\]
not merely an appeal to perturbation.

The sentence “Groups 1 and 2 remain unit groups” is false whenever those groups contain primes. The correct statement is that the \(\beta\)-factor does not multiply groups 1 or 2. A genuinely empty group has product \(1\) and convolution \(\delta_1\); a nonempty group is not a unit group.

The proposed \(\beta\) payment is otherwise sufficient if
\[
q(2+2g)\ell_\beta<\sigma,
\]
because \(2+2g\) dominates the group-3 exponent in all three relevant moments. Fixed dyadic constants must be paid by choosing \(N\) large, not by calling nonempty groups unit.

### 7. The \(p=w\) discussion should not be used as written

The actual shared convention is
\[
\text{small primes }<w,\qquad \text{rough primes }\ge w.
\]
Thus equality \(p=w\) is already covered. No exceptional prime needs to be charged.

The author’s conditional instruction to “charge the one prime \(p=w\)” is not an analytic proof. If equality were separately excluded, one would have to show that removing or separately treating that one prime preserves the same coefficient, density normalization, valuation history, and endpoint partition. The candidate does none of this. The correct repair is simply to retain the source’s actual \(\ge w\) convention.

### 8. The hierarchy is incomplete but repairable

A valid order would be:

1. Fix \(e,\chi\), the coarse buffers, and the outer prime cutoff.
2. Choose \(\zeta>0\) below all seed and residual-capacity margins; set
   \[
   \sigma=\zeta/2000.
   \]
3. Fix the allowed \(\nu_0>0\), choose \(\eta\) small, and set
   \[
   \ell_\beta=\nu_0\eta,\qquad \omega=\nu_0\eta^2,
   \]
   also ensuring the \(\beta\)-margin.
4. Choose an integer
   \[
   J>\Theta/\omega+2.
   \]
5. Choose the fine \(\tau\) so that all endpoint lifts, including any source-prescribed \((J+2)\tau\) losses, fit in the strict reserves.
6. Fix all moment, divisor, log, and Fourier orders and their bounded constants.
7. Choose
   \[
   \kappa\le
   \min\!\left(\kappa_*,\frac{\sigma}{200},
   \frac1{2K_{\rm mom}}\right),
   \]
   and
   \[
   \kappa_0<
   \min\!\left(\omega,\frac{\kappa}{4(1+\kappa)}\right),
   \qquad
   \frac{.599}{1-\kappa_0}<\frac{1199}{2000}.
   \]
8. Only then choose an even \(N\) large enough that fixed dyadic factors, lower bounds on \(q=\log_xN\), and all finite constants are absorbed.

The candidate omits the explicit \(J>\Theta/\omega+2\) and the final \(N\)-step. It also treats \(q\) as freely choosable before the \(\kappa,\kappa_0,N\) part of the hierarchy. No tail payment is used, which is correct; the needed strict exponent reserves must themselves be retained.

## Self-audit

- **Scope:** This audit treats only the active \(W\)-branch. It does not assume the ordinary selected branch or any all-\(U\) cover.
- **Coarse labels:** The repaired argument uses the whole-box infimum and pointwise lower bound; it does not assume \(W_i\) is constant.
- **Historical ranks:** Ranks \(1,2\) admit direct full-square checks. The retained third cube and inherited ranks require the missing historical-cap comparison.
- **Parity:** The source’s lower-corner non-strict even test and upper-corner strict odd test must be retained at each actual historical cap; the candidate does not do so.
- **Ordering:** The first-failure partition must be defined on fixed upper-endpoint slots. The candidate’s notation does not establish that quantifier.
- **Boundary convention:** The actual source convention includes \(p=w\); no exceptional-prime argument is needed.
- **Exponents:** The displayed model identities, \(u_1/u_2\) perturbations, first-failure algebra, and final moment exponents are essentially correct. The missing \(q\) in the third seed and the omitted pre-\(\beta\) bounds are local defects.
- **Constants:** Fixed dyadic factors require a final large-\(N\) choice. They cannot simply be identified with the fine mesh parameter without proof.
- **No overclaim:** No numerical \(G(a)\), GRH, full signed prime-pair estimate, new density theorem, or Lean acceptance is asserted.
