# Verdict: **CONDITIONAL**

The signed Rosser assembly is valid after several local corrections, but the appended proof is not a literal PASS as written. The finite mesh/event construction is not audited or accepted here; the theorem below uses only the supplied rough inequalities as hypotheses. No raw-density theorem is used.

## 1. Source and rough-input ledger

Let
\[
\rho_0=\frac{19}{96},\qquad z=N^{\rho_0},\qquad w=N^\omega,
\]
and
\[
Q_s=\{p<w:p\nmid N\},\qquad
Q_r=\{w\le p<z:p\nmid N\}.
\]
Since \(N\) is even, \(2\notin Q_s\cup Q_r\). Extend \(g_N\) multiplicatively, with \(g_N(1)=1\).

### Rough inputs actually used

Assume the supplied \(c\) satisfies:

1. \(c(1)=1\), \(c(d)\in\{-1,0,1\}\), and its support consists of squarefree products of primes in \(Q_r\);
2. coefficientwise
   \[
   c(d)\ge \lambda_{\rm rough}(d),
   \]
   where \(\lambda_{\rm rough}\) is the restriction of one frozen odd-first-exit raw policy;
3. the supplied comparison
   \[
   V_N(w)\sum_d c(d)g_N(d)
   \le
   \sum_{\rm full}\lambda_T(d)g_N(d)
   +
   \bigl(C(T,\omega,J)\tau+o_N(1)\bigr)V_N(z),
   \tag{R1}
   \]
   where \(C(T,\omega,J)\) is independent of \(\tau,N\);
4. the supplied support estimate
   \[
   \log d/\log N\le \Theta+C_TJ\tau,
   \qquad \Theta=\frac{299}{500},
   \tag{R2}
   \]
   for every nonzero \(c(d)\);
5. the supplied strict physical licenses.

No construction of \(c\), event list, mesh partition, or proof of (R1)–(R2) is used below.

### Source premises

The Suzuki input is taken in the following form. Let
\[
D=N^{\ell_\beta},\qquad s=\frac{\log D}{\log w},
\]
and let \(\beta_D^\pm\) be the source’s Rosser coefficients on the allowed small-prime set \(Q_s\), or equivalently under the source’s documented deletion convention for primes dividing \(N\). They satisfy:

- squarefree support in \(Q_s\), \(a<D\);
- \(\beta_D^\pm(1)=1\) and
  \[
  \beta_D^\pm(a)=\mu(a)\mathbf 1_{a\in\mathcal A^\pm};
  \]
- with
  \[
  \mathcal B_D^\pm(m)=\sum_{a\mid m}\beta_D^\pm(a),
  \]
  the true bracket
  \[
  \mathcal B_D^-(m)\le I_w(m)\le \mathcal B_D^+(m),
  \qquad
  I_w(m)=\mathbf 1_{(m,P_N(w))=1},
  \tag{S1}
  \]
  including \(m=0\), with positive-divisor convention;
- the two weighted estimates
  \[
  \sum_a\beta_D^+(a)g_N(a)
  \le
  V_N(w)\left(
  F^+(s)+O_K\!\left(E_{14.7}(s)(\log D)^{-1/2}\right)
  \right),
  \tag{S2}
  \]
  \[
  \sum_a\beta_D^-(a)g_N(a)
  \ge
  V_N(w)\left(
  F^-(s)-O_K\!\left(E_{14.7}(s)(\log D)^{-1/2}\right)
  \right),
  \tag{S3}
  \]
  where
  \[
  F^\pm(s)=1\pm T^\pm(s).
  \]

The supplied source envelope is
\[
E_{14.7}(s)
=
\exp\!\left\{-s\log s+s\log\log(3s)+O(s)\right\},
\tag{S4}
\]
not the candidate’s expression with \(s\log(3s)\). Also,
\[
T^\pm(s)\ll
\exp\{-s\log s-s\log\log s+O(s)\}.
\tag{S5}
\]

Finally, assume the supplied asymptotic is uniform over even \(N\):
\[
V_N(N^\rho)
=
\left(\frac{2e^{-\gamma}}{\rho}+o_N(1)\right)
\frac{C_N}{\log N}
\qquad(\rho>0\text{ fixed}).
\tag{S6}
\]

## 2. Corrections to the candidate

### A. The assertion that \(c\) is an odd-first-exit tree is unsupported

The candidate’s construction and discussion do not establish that the coefficient array \(c\) is a prefix tree. Different rounded historical tests at different final parities can destroy prefix consistency. Moreover, \(c\ge\lambda_{\rm rough}\) does **not** imply that every raw-retained node remains retained:

- if \(\lambda_{\rm rough}(d)=1\), then \(c(d)=1\);
- if \(\lambda_{\rm rough}(d)=-1\), then \(c(d)=0\) is allowed;
- if \(\lambda_{\rm rough}(d)=0\), several values of \(c(d)\) are allowed.

Thus the candidate’s “raw-retained \(\Rightarrow\) compiler-retained” assertion is not available. The signed assembly does not need it.

The correct rough upper bound is obtained directly from the raw policy. Set
\[
h(p)=
\begin{cases}
\mathbf 1_{p\mid n_r},&p\in Q_r,\\
0,&p\in Q_s.
\end{cases}
\]
The raw odd-first-exit identity gives
\[
\sum_{d\mid n_r}\lambda_{\rm rough}(d)
\ge
\mathbf 1_{(n_r,\prod_{p\in Q_r}p)=1}.
\]
Since \(c-\lambda_{\rm rough}\ge0\) coefficientwise,
\[
\sum_{d\mid n_r}c(d)
\ge
\sum_{d\mid n_r}\lambda_{\rm rough}(d)
\ge
\mathbf 1_{(n_r,\prod_{p\in Q_r}p)=1}.
\tag{1}
\]
No first-exit property is asserted for \(c\) itself.

### B. The \(T^-\) sign in the displayed expansion is wrong

The bracket
\[
A_+F^+-A_-F^-
\]
is correct. But since \(F^+=1+T^+\) and \(F^-=1-T^-\),
\[
\begin{aligned}
A_+F^+-A_-F^-
&=A_+(1+T^+)-A_-(1-T^-)\\
&=A_+-A_-+A_+T^++A_-T^-.
\end{aligned}
\tag{2}
\]
The candidate has \(-A_-T^-\). Its later absolute-value estimate survives because
\[
A_+T^++A_-T^-
\le A_{\rm abs}(|T^+|+|T^-|).
\]

### C. The candidate’s \(E(s)\) formula is wrong

The expression
\[
\exp\{-s\log s+s\log(3s)+O(s)\}
\]
does not by itself imply \(O(e^{-cs})\): its displayed leading terms reduce to \(s\log 3+O(s)\). The source’s \(\log\log(3s)\) is essential for the stated exponential decay.

This does not destroy the final theorem for two reasons:

1. the correct source envelope (S4) decays exponentially in \(s\);
2. even without using its decay, \(s=1/\eta\) is fixed before \(N\), so
   \[
   E(s)(\log D)^{-1/2}=o_N(1).
   \]

### D. The divisor sum must not be confused with a coefficient

At a small prime \(p\),
\[
\beta_D^+(p)\in\{0,-1\},
\]
whereas
\[
\mathcal B_D^+(p)=1+\beta_D^+(p)\in\{0,1\}.
\]
The needed statement is
\[
\mathcal B_D^+(p)\ge I_w(p)=0,
\]
not \(\beta_D^+(p)\ge1\). More generally, one must never demand \(\mathcal B_D^+(m)\ge1\) for every integer \(m\). The proof below uses only the true bracket (S1).

### E. Negative integers were omitted

The candidate treats positive integers and \(0\), but its claim “every integer” omits \(n<0\). This is repaired by observing that positive divisors of \(n\) and \(|n|\) coincide.

### F. Deletion of primes dividing \(N\) should be explicit

The candidate later says that the small Rosser factor is supported only on primes not dividing \(N\), but its definition of \(\beta_D^\pm\) should explicitly use the deleted-prime Rosser system or the source’s equivalent zero-weight convention. One cannot simply take unrestricted coefficients and assert without explanation that they vanish on primes dividing \(N\).

The required uniform dimension-one estimate is valid. For \(2\le y<Y\),
\[
\frac{V_N(y)}{V_N(Y)}
=
\prod_{\substack{y\le p<Y\\p\nmid N}}\frac{p-1}{p-2}.
\]
Omitting primes dividing \(N\) only decreases this product, and
\[
\frac{p-1}{p-2}
=
\frac p{p-1}
\left(1+\frac1{p(p-2)}\right).
\]
The correction product converges absolutely. Hence Mertens gives an absolute \(K\), independent of even \(N\), such that
\[
\frac{V_N(y)}{V_N(Y)}
\le
\left(1+\frac K{\log y}\right)\frac{\log Y}{\log y}.
\tag{3}
\]
No numerical value of \(K\) is needed.

## 3. Corrected conditional theorem

### Theorem — signed small/rough Rosser compiler

Fix the frozen raw policy \(T\), the supplied strict licenses, and an admissible \(\nu_0>0\). Choose parameters in the order
\[
\eta,\qquad
\omega=\nu_0\eta^2,\qquad
\ell_\beta=\nu_0\eta,\qquad
J,\qquad
\tau,\qquad
N,
\tag{4}
\]
so that
\[
D=N^{\ell_\beta},\qquad
s=\frac{\ell_\beta}{\omega}=\frac1\eta.
\]

Assume the rough inputs (R1)–(R2), the raw odd-first-exit identity, the Suzuki premises (S1)–(S5), and the uniform asymptotic (S6).

For nonzero \(c(d)\), define
\[
\rho_N(ad)
=
c(d)\beta_D^{\operatorname{sgn}c(d)}(a),
\tag{5}
\]
where \(a\) is supported on \(Q_s\), \(d\) is supported on \(Q_r\), and terms with \(c(d)=0\) are omitted. Set \(\rho_N(q)=0\) elsewhere.

Then, for all sufficiently large even \(N\):

1. every nonzero \(\rho_N(q)\) is squarefree, supported on primes not dividing \(N\), and
   \[
   |\rho_N(q)|\le1;
   \tag{6}
   \]

2. for every integer \(n\), including \(n<0\) and \(n=0\),
   \[
   \sum_{q\mid n}\rho_N(q)\ge I_w(n);
   \tag{7}
   \]

3. if
   \[
   \Theta+C_TJ\tau+\ell_\beta<\frac{599}{1000},
   \tag{8}
   \]
   then
   \[
   \operatorname{supp}\rho_N\subset\{q:q<N^{599/1000}\};
   \tag{9}
   \]

4. there is an absolute \(c_0>0\) such that
   \[
   \boxed{
   \begin{aligned}
   \sum_q\rho_N(q)g_N(q)
   \le{}&
   \sum_{\rm full}\lambda_T(d)g_N(d)\\
   &+
   \left(
   C(T,\omega,J)\tau
   +O\!\left(e^{-c_0/\eta}\omega^{-2}\right)
   +o_N(1)
   \right)V_N(z).
   \end{aligned}}
   \tag{10}
   \]

Consequently, for every prescribed compiler allowance \(u>0\), parameters can be chosen in the order (4), followed by \(N\), so that
\[
\sum_q\rho_N(q)g_N(q)
\le
\sum_{\rm full}\lambda_T(d)g_N(d)
+
\bigl(u+o_N(1)\bigr)\frac{C_N}{\log N}.
\tag{11}
\]

This \(u\) is the signed-compiler allowance only. It is not also the allowance of a later raw-density theorem.

## 4. Proof of the corrected assembly

### Pointwise majorant

Let \(n\ne0\), put \(m=|n|\), and remove primes dividing \(N\). There is a unique factorization
\[
m=m_s m_r,
\]
where \(m_s\) uses only primes in \(Q_s\) and \(m_r\) only primes in \(Q_r\). Uniqueness follows from the disjointness of the prime sets.

Then
\[
\sum_{q\mid n}\rho_N(q)
=
\sum_{d\mid m_r}
c(d)\,
\mathcal B_D^{\operatorname{sgn}c(d)}(m_s).
\tag{12}
\]

If \(m_s>1\), then \(I_w(m_s)=0\). By (S1),
\[
\mathcal B_D^+(m_s)\ge0,\qquad
\mathcal B_D^-(m_s)\le0.
\]
Thus a term with \(c(d)=1\) is nonnegative, and a term with \(c(d)=-1\) is also nonnegative. Hence
\[
\sum_{q\mid n}\rho_N(q)\ge0=I_w(n).
\tag{13}
\]

If \(m_s=1\), then \(\mathcal B_D^\pm(1)=1\), and (1) gives
\[
\sum_{q\mid n}\rho_N(q)
=
\sum_{d\mid m_r}c(d)\ge1=I_w(n).
\tag{14}
\]

For \(n=0\), every positive integer in the finite support divides \(0\). For sufficiently large \(N\), \(P_N(w)>1\), so \(I_w(0)=0\). The source bracket gives
\[
\mathcal B_D^-(0)\le0\le\mathcal B_D^+(0).
\]
Therefore
\[
\sum_{q\mid0}\rho_N(q)
=
\sum_d c(d)\mathcal B_D^{\operatorname{sgn}c(d)}(0)\ge0,
\tag{15}
\]
because positive \(c(d)\) uses \(\mathcal B_D^+\), while negative \(c(d)\) uses \(\mathcal B_D^-\). This proves (7) for every integer.

### Weighted estimate

Write
\[
S_D^\pm=\sum_a\beta_D^\pm(a)g_N(a),
\]
and
\[
A_+=\sum_{c(d)=1}g_N(d),\qquad
A_-=\sum_{c(d)=-1}g_N(d),\qquad
A_{\rm abs}=A_++A_-.
\]
Unique small/rough factorization and multiplicativity give
\[
\sum_q\rho_N(q)g_N(q)
=
\sum_d c(d)g_N(d)S_D^{\operatorname{sgn}c(d)}.
\tag{16}
\]
Using the upper estimate for \(S_D^+\) and the lower estimate for \(S_D^-\),
\[
\sum_q\rho_N(q)g_N(q)
\le
V_N(w)\left(A_+F^+-A_-F^-\right)
+
V_N(w)A_{\rm abs}R_N(s),
\tag{17}
\]
where, by (S4)–(S5) and \(s=1/\eta\),
\[
R_N(s)=O(e^{-c_0/\eta})+o_N(1).
\tag{18}
\]
Using the corrected expansion (2),
\[
\begin{aligned}
\sum_q\rho_N(q)g_N(q)
\le{}&
V_N(w)\sum_d c(d)g_N(d)\\
&+
V_N(w)A_{\rm abs}
\left(
|T^+|+|T^-|+O(e^{-c_0/\eta})+o_N(1)
\right).
\end{aligned}
\tag{19}
\]

Since \(|c(d)|\le1\),
\[
A_{\rm abs}
\le
\prod_{\substack{w\le p<z\\p\nmid N}}
\left(1+\frac1{p-1}\right)
=
\prod_{\substack{w\le p<z\\p\nmid N}}\frac p{p-1}
\ll
\frac{\log z}{\log w}
=
\frac{\rho_0}{\omega}.
\tag{20}
\]
Also, uniformly in even \(N\),
\[
\frac{V_N(w)}{V_N(z)}
\ll
\frac{\log z}{\log w}
=
\frac{\rho_0}{\omega}.
\tag{21}
\]
Therefore
\[
\frac{V_N(w)A_{\rm abs}}{V_N(z)}
\ll
\left(\frac{\rho_0}{\omega}\right)^2
\ll\omega^{-2}.
\tag{22}
\]
Combining (19), (22), and the supplied rough inequality (R1) yields (10).

### Support

For every nonzero \(\rho_N(ad)\),
\[
a<D=N^{\ell_\beta},
\]
and (R2) gives
\[
d\le N^{\Theta+C_TJ\tau}.
\]
Thus
\[
ad<N^{\Theta+C_TJ\tau+\ell_\beta}
<N^{599/1000}
\]
under (8). No extra convolution-side support component is created.

### Parameter order and conversion

First choose \(\eta\) so that:

- \(w<z\);
- \(s=1/\eta\) is in the source’s large-\(s\) range;
- \(\ell_\beta\) and \(\omega\) satisfy the strict licenses;
- \(e^{-c_0/\eta}\omega^{-2}\) is below the desired deterministic error budget.

Then choose the finite integer \(J\) required by the supplied finite license. With \(\eta\) and \(J\) fixed, choose \(\tau>0\) so that both
\[
C(T,\omega,J)\tau
\]
and
\[
\Theta+C_TJ\tau+\ell_\beta-\Theta
\]
are below their respective budgets. This is possible because \(C(T,\omega,J)\) is independent of \(\tau,N\). Choose \(N\) last to absorb all \(o_N(1)\) terms and ensure the finite support and source conventions are in force.

Finally, using (S6) with \(\rho=\rho_0\),
\[
V_N(z)
=
\left(
\frac{2e^{-\gamma}}{\rho_0}+o_N(1)
\right)\frac{C_N}{\log N}.
\tag{23}
\]
Choosing the deterministic coefficient in (10) strictly below
\[
u\left(\frac{2e^{-\gamma}}{\rho_0}\right)^{-1}
\]
before sending \(N\to\infty\) gives (11). The compiler allowance is spent once.

## 5. Material gaps and boundary of this audit

1. **Finite mesh construction:** not verified. The theorem assumes the supplied \(c\ge\lambda_{\rm rough}\), rough comparison, support bound, and licenses. It does not infer them from the candidate’s historical-test construction.
2. **Raw density:** not used and not audited.
3. **Suzuki Lemma 14.7:** used as a classical source premise. Its proof is not reproduced.
4. **Uniform \(V_N\)-asymptotic:** must be the supplied uniform-in-even-\(N\) statement. A pointwise-in-\(N\) asymptotic would not suffice for the stated conversion.
5. **Deletion convention:** the Rosser coefficients must be explicitly those associated with the allowed small-prime set, or with the source’s equivalent deletion of primes dividing \(N\).
6. **Negative integers:** the candidate omitted them; the corrected proof uses \(|n|\).
7. **No global consequence:** no raw-density estimate, numerical \(K\), or Goldbach-type conclusion is asserted.

## Self-audit

- The sign of the lower Rosser estimate was checked: negative \(c(d)\) is multiplied by \(S_D^-\), so the lower bound is the correct one.
- The \(F^-\) expansion was recalculated; the \(T^-\) term has a plus sign.
- The pointwise proof does not assume that \(c\) is a tree and does not assume raw-retained nodes remain retained.
- The proof uses \(\mathcal B_D^\pm\), not coefficientwise positivity of \(\beta_D^\pm\), and never requires \(\mathcal B_D^+\ge1\) universally.
- The cases \(n<0\) and \(n=0\) were checked separately.
- All support and error constants were kept symbolic; no numerical \(K\) was introduced.
- The finite event/mesh material and the raw-density theorem were deliberately excluded.

\[
\boxed{\text{CONDITIONAL: corrected signed assembly; the appended proof is not PASS as written.}}
\]
