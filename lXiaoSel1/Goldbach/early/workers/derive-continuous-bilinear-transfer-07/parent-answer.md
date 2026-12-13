## Scope and verdict

I check only the ABL positive oldform packet and its Cauchy consumer in the specialization
\[
\chi=1,\qquad Q=z,\qquad \text{cusp }1/s\text{ with }s=1,\qquad (a,z)=1,
\]
with \(a,z,Y\ll x^C\). I use only the supplied ABL extract and do not rederive the downstream Chan estimate.

### Verdict

1. **The asserted specialization \(K=1\) is not correct.**  
   ABL Lemma 3.1 gives
   \[
   K=\frac{Q}{dQ_1}=\frac{z}{dQ_1}
   \]
   in this specialization, not \(K=1\) for every dilation. It equals \(1\) only when \(dQ_1=z\). Consequently, the proposed \(K\)-free positive inequality is not the ABL inequality. The source-correct packet has an additional outer sum over \(K\mid z\) and transformed coefficients supported on multiples of \(K\).

2. **For cuspidal Maaß oldspaces, the finite-dimensional positivity argument does extend to arbitrary nonnegative weights constant on each oldspace.**  
   This includes regular spectral weights, exceptional indicators, and weights \(W_\nu(t)\) depending on an outer \(\nu\), provided they depend only on the common spectral parameter of the block. The holomorphic argument is the same with \(\theta=0\), and the allowed weight must be constant on each finite Petersson oldspace, for example \(W_\nu(k)\).

3. **For the continuous spectrum, the supplied extract does not authenticate the arbitrary-weight extension.**  
   It states the standard Eisenstein version of Lemma 3.2 and begins constructing an orthogonal basis, but it does not supply the pointwise-in-\(t\) normalization, positive-definite completion argument, or explicit continuous analogue of the Lemma 3.1 coefficient identity needed to insert an arbitrary measurable \(W(t)\). I give the exact conditional premise below. This is a bounded source gap, not evidence that the extension is false.

4. **The bilinear use is legal by weighted spectral Cauchy, with the original \(M_f\) untouched.**  
   For \(\nu\)-dependent exceptional weights, one should split \(A_f=\sum_\nu A_{\nu,f}\) before Cauchy. The number of \(\nu\)'s is uniformly \(x^{o(1)}\), hence \(x^\varepsilon\), without assuming a fixed prime set. No eigenvalue is moved through \(M_f\).

---

## 1. Exact audit of the per-dilation identity

### 1.1 The source value of \(K\)

The supplied Lemma 3.1 defines
\[
K=\frac{(s,d)Q/s}{(dQ_1,Q/s)}.
\]
Here the cusp parameter is \(s=1\), while the sign of the Fourier index will be denoted by \(\sigma\in\{\pm1\}\). Thus
\[
K=\frac{Q}{(dQ_1,Q)}.
\]
Since \(d\mid Q/Q_1\), one has \(dQ_1\mid Q\), and therefore
\[
\boxed{K=K_d=\frac{Q}{dQ_1}=\frac{z}{dQ_1}.}
\]
In particular,
\[
K_d=1\quad\Longleftrightarrow\quad dQ_1=z.
\]
It is not true for all \(d\mid z/Q_1\). This also agrees with the fact that ABL Lemma 3.2 retains a sum over \(K\mid Q_2\), rather than setting \(K=1\).

### 1.2 Correct specialization of Lemma 3.1

Apply Lemma 3.1 with its multiplicative variables equal to \(a\nu\) and \(n\), where
\[
\nu\mid a^\infty,\qquad (n,a)=1.
\]
Then \((a\nu,n)=1\). With
\[
R_{f,1}(m)=\sqrt{|m|}\,\rho_{f,1}(m),
\]
the source identity specializes to
\[
\boxed{
R_{F_d,1}(\sigma a\nu n)
=
\delta_{K_d\mid n}\,
\lambda_{F,d}(a\nu)\,
e\!\left(\sigma\frac{n(a\nu-K_d)}{z}\right)
R_{F_d,1}(\sigma K_d n).
}
\tag{1}
\]
The plus sign in the additive phase occurs for \(\sigma=+1\), and the minus sign for \(\sigma=-1\).

The source remarks make clear that the Hecke eigenvalue is that of a form depending on \(F,s,d,Q\). Thus it must be denoted \(\lambda_{F,d}\), not by one eigenvalue common to all dilates. The supplied bound is
\[
|\lambda_{F,d}(a\nu)|
\ll_\varepsilon (a\nu)^{\theta+\varepsilon},
\qquad \theta=\frac{7}{64}
\]
in the Maaß case.

The proposed formulas
\[
R_{F_d,1}(\sigma a\nu n)
=\lambda_{F,d}(a\nu)e\!\left(\sigma\frac{n(a\nu-1)}z\right)R_{F_d,1}(\sigma n)
\]
are precisely the \(K_d=1\) specialization of (1). They are not the source identity for a general oldform dilation.

---

## 2. Corrected transformed coefficients and positive packet

Fix one Fourier sign \(\sigma\in\{\pm1\}\), and retain the original functional
\[
A_f
=
\sum_{y>0}
\beta(\sigma y,z)e\!\left(-\sigma\frac{ay}{z}\right)
R_{f,1}(\sigma ay).
\tag{2}
\]

Every \(y\) has a unique decomposition
\[
y=\nu n,\qquad \nu\mid a^\infty,\qquad (n,a)=1.
\]
Since the support is \(Y\le y\le 2Y\), one has \(\nu\le 2Y\).

### 2.1 The source-correct transformed coefficient

For a fixed source value \(K=K_d\), put
\[
\boxed{
\beta_{\nu,K,\sigma}(m;z)
=
\mathbf 1_{K\mid m}\mathbf 1_{(m,a)=1}
\beta\!\left(\sigma\nu\frac mK,z\right)
e\!\left(-\sigma\frac mz\right).
}
\tag{3}
\]
Because \(K\mid z\) and \((a,z)=1\), one also has \((K,a)=1\).

Indeed, if \(m=Kn\), then
\[
e\!\left(-\sigma\frac{a\nu n}{z}\right)
e\!\left(\sigma\frac{n(a\nu-K)}{z}\right)
=
e\!\left(-\sigma\frac{Kn}{z}\right)
=
e\!\left(-\sigma\frac mz\right).
\]
Consequently, for an actual dilation \(F_d\),
\[
\boxed{
A_{F_d}
=
\sum_{\substack{\nu\mid a^\infty\\ \nu\le 2Y}}
\lambda_{F,d}(a\nu)
\sum_{m\ge1}
\beta_{\nu,K_d,\sigma}(m;z)R_{F_d,1}(\sigma m).
}
\tag{4}
\]
This is the corrected per-dilation formula. It does not assert the same formula for the orthonormal oldspace basis vector \(F^{(g)}\), because \(\lambda_{F,d}\) can vary with \(d\). The passage from (4) to a full-basis quadratic estimate is exactly where ABL uses positivity.

For \(K=1\), (3) reduces to the coefficient proposed in the question:
\[
\beta_{\nu,1,\sigma}(n;z)
=
\mathbf 1_{(n,a)=1}\beta(\sigma\nu n,z)e(-\sigma n/z).
\]
Thus the earlier coefficient is the \(K=1\) special case, not the full ABL packet.

### 2.2 Coefficient norms

Define
\[
B_{\nu,z}^2
=
\sum_{(n,a)=1}|\beta(\sigma\nu n,z)|^2.
\]
The unique decomposition \(y=\nu n\) gives
\[
\sum_{\nu\mid a^\infty}B_{\nu,z}^2
=
\sum_{y>0}|\beta(\sigma y,z)|^2.
\]
Moreover, since \(m=Kn\) is a bijection,
\[
\sum_m|\beta_{\nu,K,\sigma}(m;z)|^2=B_{\nu,z}^2.
\]
No factor of \(K\) enters the coefficient norm. The coefficients in (3) are independent of the individual spectral basis vector and of the later parameter \(\omega\); \(K\) is an outer summation parameter after the oldspace positivity step.

### 2.3 Weighted positivity for cuspidal Maaß forms

Let \(\mathcal B_{\mathrm{cusp}}(z)\) be the full cuspidal basis obtained from the ABL oldspace bases. For a nonnegative weight \(W(t)\), constant on every oldspace, write
\[
\|L\|_W^2
=
\sum_{f\in\mathcal B_{\mathrm{cusp}}(z)}
W(t_f)|L_f|^2.
\]
Define
\[
C_{\nu,K,f}
=
\sum_{m\ge1}\beta_{\nu,K,\sigma}(m;z)R_{f,1}(\sigma m).
\tag{5}
\]

The source-correct weighted consequence is
\[
\boxed{
\|A\|_W^2
\ll_\varepsilon x^\varepsilon
\sum_{K\mid z}
\sum_{\substack{\nu\mid a^\infty\\ \nu\le2Y}}
(a\nu)^{2\theta}
\|C_{\nu,K}\|_W^2.
}
\tag{6}
\]
For the standard ABL weight, this is the corresponding specialization of Lemma 3.2. The extension to arbitrary block-constant \(W\) follows from the source proof:

1. Eq. (3.3) expresses each oldspace basis vector as a linear combination of the normalized dilates \(F_d\).
2. The finite-dimensional Cauchy step is pointwise in the oldspace. Since all vectors in that oldspace have the same spectral parameter, \(W(t_F)\) factors out.
3. Formula (4) applies only to the individual \(F_d\).
4. Each \(F_d\) has norm one. It can therefore be completed to an orthonormal basis of its oldspace, and Bessel's inequality gives the positive square completion used in ABL.
5. Grouping the pairs \((Q_1,d)\) by \(K=z/(dQ_1)\) produces the outer \(K\mid z\) sum. For fixed \(K\), the completed oldspaces form a subset of the full level-\(z\) basis, so extending the positive sum to the full basis is harmless.
6. The \(\varepsilon\)-loss from \(|\lambda_{F,d}(a\nu)|^2\) is absorbed into \(x^\varepsilon\).

The requested \(K\)-free inequality would be obtained by deleting the \(K\)-sum in (6). That deletion is not justified by ABL for a general oldspace.

### 2.4 Holomorphic case

ABL explicitly defines
\[
F_d(z)=d^{k/2}F(dz)
\]
and states that this is an isometry for the Petersson norm. The same oldspace basis argument and positivity completion apply. Deligne's bound permits
\[
\theta=0.
\]
Thus (6) remains valid with the factors \((a\nu)^{2\theta}\) omitted, or they may harmlessly be retained because they are at least \(1\).

The precise weight restriction is:

- \(W\) must be constant on each finite oldspace;
- in particular, any nonnegative function \(W(k)\), or \(W_\nu(k)\), is allowed;
- a weight depending on the oldspace basis label \(g\), the dilation \(d\), or the individual orthonormal basis vector is not covered by the source completion argument.

---

## 3. Uniform number of relevant \(\nu\) and divisor costs

Let
\[
N_a(Y)
=
\#\{\nu:\nu\mid a^\infty,\ \nu\le2Y\}.
\]
For \(a,Y\le x^C\), this is uniformly \(x^{o(1)}\).

Indeed, for any \(\delta>0\), Rankin's inequality gives
\[
N_a(Y)
\le
(2Y)^\delta
\sum_{\nu\mid a^\infty}\nu^{-\delta}
=
(2Y)^\delta
\prod_{p\mid a}(1-p^{-\delta})^{-1}.
\]
Choose
\[
\delta=\frac1{\log\log x}.
\]
Since \(p^{-\delta}\le2^{-\delta}\),
\[
\prod_{p\mid a}(1-p^{-\delta})^{-1}
\le
(1-2^{-\delta})^{-\omega(a)}
\ll
(C/\delta)^{\omega(a)}.
\]
The standard elementary bound
\[
\omega(a)\ll_C\frac{\log x}{\log\log x}
\]
follows from the size of a product of distinct primes. Hence
\[
\log N_a(Y)
\ll_C
\frac{\log x}{\log\log x}
+
\frac{\log x\,\log\log\log x}{\log\log x}
=o(\log x).
\]
Therefore
\[
\boxed{N_a(Y)\ll_C x^\varepsilon}
\tag{7}
\]
for every fixed \(\varepsilon>0\). This is uniform in \(a\) and does not assume that the prime divisors of \(a\) form a fixed set.

The remaining source costs are likewise harmless:

- \(\tau(z)\ll_\varepsilon z^\varepsilon\) controls the outer \(K\mid z\) sum;
- the divisor sums in Eq. (3.3)–(3.4), including the \(\xi_g(d)\) estimates, are already absorbed by ABL's \(Q^\varepsilon\);
- \(a,z,Y\ll x^C\) turns all fixed-power losses into \(x^\varepsilon\) after reducing \(\varepsilon\);
- no factor \(z\), no number of levels, and no level averaging is introduced.

---

## 4. Continuous-spectrum interface: exact source gap

### 4.1 What the supplied source actually states

The supplied Lemma 3.2 states that the same inequality holds with the Eisenstein contribution \(E_{1/s}\) in place of the cuspidal contribution, with the \(a^{2\theta}\) and \(\nu^{2\theta}\) factors removable.

The supplied proof further states:

- the Eisenstein series \(E_{\chi_1,\chi_2}(z,s)\) are Hecke eigenfunctions;
- their dilates span the relevant level-\(Q\) Eisenstein space;
- one can extract an “orthogonal basis as above”;
- the necessary ingredients are in the cited source [Y].

Those are exact source statements. They authenticate the standard Eisenstein version as a quoted ABL conclusion.

### 4.2 What is not supplied

The excerpt does not state all of the following in a form that permits insertion of an arbitrary measurable spectral weight:

1. a pointwise-in-\(t\) decomposition into finite-dimensional oldform blocks;
2. that the stated orthogonality is with respect to a positive-definite inner product for which the relevant dilation vectors have norm one;
3. measurability of the normalized basis in \(t\);
4. the explicit continuous-spectrum analogue of (1), including its \(K\)-factor, additive sign, and normalization;
5. the uniform bound for the corresponding \(\lambda\)-factor;
6. the pointwise Bessel/completion step analogous to the cuspidal one.

This matters because Eisenstein series are not being completed inside an ordinary finite-dimensional subspace of \(L^2\) in the same way as cusp forms. One cannot infer the needed positive quadratic completion merely from the phrase “orthogonal basis.”

### 4.3 Exact conditional premise that would close the gap

The following is a sufficient additional source input.

> **Continuous block-completion premise (C).** For almost every spectral parameter \(t\), and for every continuous oldspace block \(\mathcal V_{\mathfrak b}(t)\), there is a measurable finite-dimensional positive-definite inner product and an orthonormal basis
> \[
> \{E_{\mathfrak b}^{(g)}(t)\}
> \]
> such that all members have the same spectral parameter \(t\), every normalized dilation occurring in the ABL basis construction has norm one, and its cusp-\(1\) Fourier coefficients satisfy the continuous analogue of Lemma 3.1 with the same \(K\)- and sign conventions and with the required uniform Hecke-factor bound.

Under (C), the weighted argument is immediate pointwise in \(t\). If \(u=E_{\mathfrak b,d}(t)\) is a normalized dilation and
\[
L(v)=\sum_m c_mR_{v,1}(\sigma m),
\]
then finite-dimensional Bessel gives
\[
|L(u)|^2
\le
\sum_{g}|L(E_{\mathfrak b}^{(g)}(t))|^2.
\]
Multiplying by any nonnegative measurable \(W(t)\), summing over blocks, and integrating gives
\[
\begin{aligned}
&\int W(t)\sum_{\mathfrak b,g}
|A_{E_{\mathfrak b}^{(g)}(t)}|^2\,dt\\
&\qquad\ll_\varepsilon x^\varepsilon
\sum_{K\mid z}\sum_{\nu\mid a^\infty,\ \nu\le2Y}
(a\nu)^{2\theta}
\int W(t)\sum_{\mathfrak b,g}
|C_{\nu,K,E_{\mathfrak b}^{(g)}(t)}|^2\,dt.
\end{aligned}
\tag{8}
\]
For the source's Eisenstein version, the \((a\nu)^{2\theta}\) factors may be omitted; retaining them is harmless because they are at least \(1\). The integrals are understood in the extended nonnegative sense; no decay of \(W\) is needed for the pointwise positivity argument itself.

Thus the arbitrary-weight continuous extension is proved **conditionally on (C)**. It is not established by the supplied extract alone.

---

## 5. Legal bilinear use by spectral Cauchy

Let
\[
S=\sum_f H(t_f)A_f\overline{M_f},
\qquad
M_f=\sum_{m\in I}e(m\omega)R_{f,\infty}(m),
\tag{9}
\]
where the sum notation includes the continuous spectral integral. The interval \(I\) and parameter \(\omega\) are the original common ones, independent of \(z\), and are not changed below.

### 5.1 Regular positive weight

Let \(W(t)>0\) be a regular positive spectral normalization. For example, ABL's weight has the form
\[
W_0(t)=\frac{(1+|t|)^\kappa}{\cosh(\pi t)}.
\]
Weighted Cauchy gives the allocation
\[
|S|^2
\le
\left(\sum_f W(t_f)|A_f|^2\right)
\left(\sum_f \frac{|H(t_f)M_f|^2}{W(t_f)}\right).
\tag{10}
\]
Applying (6), or its continuous counterpart when its positive-packet premise is available, yields
\[
\boxed{
|S|^2
\ll_\varepsilon x^\varepsilon
\left(
\sum_{K\mid z}\sum_{\nu\mid a^\infty,\ \nu\le2Y}
(a\nu)^{2\theta}
\sum_f W(t_f)|C_{\nu,K,f}|^2
\right)
\left(
\sum_f\frac{|H(t_f)M_f|^2}{W(t_f)}
\right).
}
\tag{11}
\]
For holomorphic forms, use the corresponding weight and omit or retain the \(\theta\)-factor as above.

The \(M_f\) in the second factor is exactly the original functional in (9). No \(K\), \(\nu\), or \(\lambda_{F,d}\) has been transferred to it.

### 5.2 Exceptional weights depending on \(\nu\)

Define the actual \(\nu\)-slice of the original functional before any transformation:
\[
A_{\nu,f}
=
\sum_{\substack{n\ge1\\(n,a)=1}}
\beta(\sigma\nu n,z)
e\!\left(-\sigma\frac{a\nu n}{z}\right)
R_{f,1}(\sigma a\nu n).
\tag{12}
\]
Then
\[
A_f=\sum_{\nu\mid a^\infty,\ \nu\le2Y}A_{\nu,f}.
\]

Assume the positive packet has been proved separately for each slice:
\[
\sum_f W_\nu(t_f)|A_{\nu,f}|^2
\ll_\varepsilon x^\varepsilon
\sum_{K\mid z}(a\nu)^{2\theta}
\sum_f W_\nu(t_f)|C_{\nu,K,f}|^2.
\tag{13}
\]
This is the correct way to use a weight depending on \(\nu\): apply positivity to \(A_{\nu,f}\) first, not to the already summed \(A_f\) with a single \(\nu\)-dependent weight.

For strictly positive \(W_\nu\), decompose
\[
S=\sum_\nu S_\nu,\qquad
S_\nu=\sum_f H(t_f)A_{\nu,f}\overline{M_f}.
\]
Cauchy over the combined index \((\nu,f)\) gives
\[
\begin{aligned}
|S|^2
&\le
\left(\sum_\nu\sum_f W_\nu(t_f)|A_{\nu,f}|^2\right)
\left(\sum_\nu\sum_f
\frac{|H(t_f)M_f|^2}{W_\nu(t_f)}\right)\\
&\ll_\varepsilon x^\varepsilon
\left(
\sum_\nu\sum_{K\mid z}
(a\nu)^{2\theta}
\sum_f W_\nu(t_f)|C_{\nu,K,f}|^2
\right)
\left(
\sum_\nu\sum_f
\frac{|H(t_f)M_f|^2}{W_\nu(t_f)}
\right).
\end{aligned}
\tag{14}
\]
Equivalently, applying Cauchy separately and then over \(\nu\) gives
\[
\boxed{
|S|^2
\ll_\varepsilon
N_a(Y)x^\varepsilon
\sum_\nu\sum_{K\mid z}
(a\nu)^{2\theta}
\left(\sum_f W_\nu(t_f)|C_{\nu,K,f}|^2\right)
\left(\sum_f\frac{|H(t_f)M_f|^2}{W_\nu(t_f)}\right).
}
\tag{15}
\]
By (7), \(N_a(Y)\ll x^\varepsilon\), so this remains an \(x^\varepsilon\)-loss.

### 5.3 Indicator weights

If \(W_\nu(t)\) is an exceptional indicator and may vanish, the Cauchy step is applied on
\[
\{f:W_\nu(t_f)>0\}.
\]
This is valid only if the corresponding slice of the bilinear expression is already supported there—for example, if \(H(t)\) vanishes outside that support. An inequality controlling only
\[
\sum_f W_\nu(t_f)|A_{\nu,f}|^2
\]
does not control contributions where \(W_\nu(t_f)=0\). This support condition must be part of the exceptional argument.

### 5.4 What has not been used

The formulas above do not use any identity of the form
\[
A_f\stackrel{?}{=}\lambda_f(\cdots),
\qquad
\lambda_f M_f\stackrel{?}{=}\cdots.
\]
The per-dilation identity holds for \(F_d\), not generally for the orthonormal oldbasis vector \(F^{(g)}\), and \(\lambda_{F,d}\) need not be independent of \(d\). The only passage is:

\[
\text{per-dilation identity}
\longrightarrow
\text{positive quadratic domination}
\longrightarrow
\text{weighted Cauchy}.
\]

No future \(\omega\) enters \(\beta_{\nu,K,\sigma}\); no level averaging or spectral large sieve is being used.

---

## 6. Self-audit and bounded conclusion

### Exact source statements used

- ABL Eq. (3.3): the oldspace basis expansion and divisor-size bound for \(\xi_g(d)\).
- ABL Lemma 3.1: the \(K\)-dependent Fourier-coefficient identity and the fact that the Hecke factor can depend on \(f,s,d,Q\).
- ABL's positivity step: each normalized \(f_d\) is completed to an orthonormal basis of its oldspace.
- ABL Lemma 3.2: the \(K\)-sum and the statement that the holomorphic and Eisenstein versions are analogous, with the \(\theta\)-factors removable.
- The supplied continuous-spectrum discussion: Hecke eigenfunctions, dilation spanning, and existence of an orthogonal basis.

### New consequences proved here

- The specialization
  \[
  K_d=\frac{z}{dQ_1},
  \]
  and hence the correction of the proposed \(K=1\) formulas.
- The source-correct coefficient \(\beta_{\nu,K,\sigma}\) in (3).
- The block-constant weighted positivity extension for cuspidal and holomorphic oldspaces.
- The uniform bound \(N_a(Y)\ll x^\varepsilon\).
- The regular and \(\nu\)-dependent weighted Cauchy inequalities (11), (14), and (15).

### Not established from the supplied source

- The \(K\)-free positive inequality as stated in the question.
- The arbitrary measurable-weight extension for continuous spectrum without premise (C).
- Any bilinear oldform identity transferring eigenvalues between cusps.
- Any downstream Chan scalar, level average, or \(G(a)\) statement.

### Consequence for the claimed scalar

If Chan's scalar cites the \(K\)-free packet as an ABL consequence, that citation is incorrect. The \(K\)-issue is potentially repairable at \(x^\varepsilon\)-cost by retaining the outer \(K\mid z\) sum, but that repaired packet must actually be used.

If the exceptional part of the scalar requires a continuous-spectrum weight \(W_\nu(t)\), the supplied ABL extract does not by itself prove the necessary weighted positive packet. The exact missing input is the pointwise continuous block-completion premise (C). Without that premise, the exceptional continuous contribution is not source-authenticated and can invalidate the claimed proof, though it does not by itself disprove the underlying scalar estimate.
