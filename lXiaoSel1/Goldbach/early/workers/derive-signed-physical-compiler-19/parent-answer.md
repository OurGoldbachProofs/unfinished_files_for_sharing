# Verdict: **CONDITIONAL — LOCAL COMPILER PASS**

The convolution, lower/upper Rosser use, support bookkeeping, and parameter hierarchy below close. The local result is conditional only on:

1. the finite-realization license for the particular policy \(T\), namely the finite checks producing \(c\ge \lambda_T\), the historical-event bound, and the whole-box support licenses; and  
2. the separately supplied raw-density theorem for \(T\).

The raw-density theorem is not used to prove the compiler comparison, so the prospective compiler estimate is not being used circularly.

If the cited finite-realization file is accepted as supplying item 1, then the only conditional input is the separate author’s raw-density theorem. No global Goldbach or numerical integration is used.

---

## 1. Hypothesis ledger

Let
\[
Q_s=\{p<w:p\nmid N\},\qquad
Q_r=\{w\le p<z:p\nmid N\},
\]
where
\[
z=N^{\rho_0},\qquad \rho_0=\frac{19}{96}.
\]
Later \(w=N^\omega\).

The proof uses the following inputs.

### H1: Mertens and the supplied \(V_N\)-asymptotic

For fixed \(c>0\),
\[
V_N(N^c)
=
\left(\frac{2e^{-\gamma}}{c}+o_N(1)\right)\frac{C_N}{\log N}.
\]

This is used only at the final unit conversion, with \(c=\rho_0\).

### H2: The finite raw policy \(T\)

The ordered primes, coarse labels, strict gate buffers, physical levels, endpoint conventions, tags, and frozen histories are finite data. The assertions that

- every first exclusion has odd rank,
- histories do not change in descendants,
- an even-rank action preserves the node,
- prefix-boundary reversion and the original small-last-prime tail are already charged,

are part of the supplied policy.

### H3: Finite-realization license

For the particular \(T\), the finite audit supplies:

1. a complete rough trace on \(Q_r\);
2. the coefficientwise check
   \[
   c(d)\ge \lambda_T(d)
   \]
   on the rough trace, including primes at the \(w,z\) boundaries and all possible raw rough ranks;
3. a finite list \(\mathcal E(T,\omega,J)\) of historical cube/slab events such that
   \[
   V_N(w)\sum_{d\in Q_r}c(d)g_N(d)
   \le
   \sum_{\rm full}\lambda_T(d)g_N(d)
   +
   \bigl(C(T,\omega,J)\tau+o_N(1)\bigr)V_N(z),
   \tag{3.1}
   \]
   where \(C(T,\omega,J)\) is independent of \(\tau,N\);
4. the support-inflation estimate
   \[
   \log d/\log N
   \le
   \Theta+O_T(J\tau)
   \tag{3.2}
   \]
   for every nonzero rough \(c(d)\), with
   \[
   \Theta=\frac{299}{500}.
   \]

The constant in (3.1) is an actual finite sum over event constants:
\[
C(T,\omega,J)=\sum_{e\in\mathcal E(T,\omega,J)}C_e.
\tag{3.3}
\]
No integration is hidden in this statement.

### H4: Suzuki’s two-sided Rosser estimates

Use Suzuki, equations (4.2), (6.1), Lemma 6.1, Lemma 14.7, Definition 8.2, equation (9.5), and Proposition 11.8, with dimension one and Rosser parameter \(2\). Both the upper and lower weighted coefficient estimates are required.

### H5: Strict reserves and whole-box licenses

The positive reserves in the supplied finite realization are fixed. This allows \(\nu_0,\eta,\tau\) to be chosen so that all support and monomial losses remain strictly inside them.

### H6: Raw density

The statement
\[
\sum_{\rm full}\lambda_T(d)g_N(d)
\le
(E+u_{\rm raw}+o_N(1))\frac{C_N}{\log N}
\tag{6.1}
\]
is a separate conditional input. It is not needed for the comparison to \(\sum_{\rm full}\lambda_Tg_N\).

---

## 2. First-exit identity and the rough policy

For a finite prime universe \(Q\), write a policy prefix as a squarefree product \(P\), and let \(\mathcal X\) be its set of first-excluded prefixes. The supplied first-exit identity is
\[
\sum_{d\mid Q}\lambda(d)h(d)
=
\prod_{p\in Q}(1-h(p))
+
\sum_{P\in\mathcal X}
h(P)
\prod_{\substack{p\in Q\\p<\min P}}(1-h(p)).
\tag{2.1}
\]
It follows by starting with the complete expansion
\[
\prod_{p\in Q}(1-h(p))
=
\sum_{d\mid Q}\mu(d)h(d)
\]
and subtracting, one at a time, the full subtrees rooted at first-excluded prefixes. The hypotheses on the policy ensure that these subtrees are disjoint.

If every first exclusion has odd rank, every correction term in (2.1) is nonnegative. Hence
\[
\sum_{d\mid Q}\lambda(d)h(d)
\ge
\prod_{p\in Q}(1-h(p)).
\tag{2.2}
\]

For
\[
h(p)=\mathbf 1_{p\mid n},
\]
this gives
\[
\sum_{d\mid n}\lambda(d)
\ge
\mathbf 1_{(n,\prod_{p\in Q}p)=1}.
\tag{2.3}
\]

For \(h=g_N\), it gives
\[
\sum_{d\mid Q}\lambda(d)g_N(d)
=
\prod_{p\in Q}(1-g_N(p))
+
\text{nonnegative first-exit terms}.
\tag{2.4}
\]

### Construction of \(c\)

For a rough squarefree product \(d\) of final rank \(j\), retain it only after testing every historical odd cube
\[
S_{i-1}+3t_i
\]
against its frozen cap. The endpoint rule is exactly:

- lower endpoint and \(\le\) at even final rank \(j\);
- upper endpoint and \(<\) at odd final rank \(j\).

Then
\[
c(d)=
\begin{cases}
(-1)^j,&\text{if every historical test is retained},\\
0,&\text{otherwise}.
\end{cases}
\tag{2.5}
\]
Set \(c(1)=1\).

The complete historical testing, rather than testing only the last cube, ensures that the first-exit tree of \(c\) is the trace of the frozen full tree. The condition that histories are the same in every descendant and that even-rank actions preserve the node ensures that restriction to \(Q_r\) does not alter the parity of a first exclusion. Thus every first exclusion of \(c\) is odd. Applying (2.2) gives
\[
\sum_{\substack{d\mid n\\d\text{ rough}}}c(d)
\ge
\mathbf 1_{(n,\prod_{p\in Q_r}p)=1}.
\tag{2.6}
\]

The strict buffers and the finite label refinement imply that every raw-retained rough node remains retained. Since the sign at retained rank \(j\) is \((-1)^j\), the finite check is
\[
c(d)\ge \lambda_T(d)
\tag{2.7}
\]
coefficientwise. The cutoff \(J\) is chosen above every raw rough rank that can occur below the final support exponent, so no raw coefficient is lost at the rank cutoff.

### Finite-event estimate

The two first-exit sums for \(c\) and the rough trace of \(T\) differ only when a frozen historical gate is crossed by the mesh refinement. Each such difference is assigned to one of finitely many events
\[
e\in\mathcal E(T,\omega,J).
\]

For an exponent interval \(N^a\le p<N^b\), with \(a\ge\omega\), Mertens gives uniformly over the finite family
\[
\sum_{N^a\le p<N^b}\frac1p
=
\log\frac ba+o_N(1)
\ll \frac{b-a}{a}+o_N(1).
\tag{2.8}
\]
Thus a slab of normalized width at most \(\tau\) contributes \(O(\tau/\omega)+o_N(1)\), with the finite historical products and tags absorbed into \(C_e\). Primes dividing \(N\) only delete \(g_N\)-factors in the numerator; omitted \((1-g_N)\)-factors are harmless in the required upper estimates. One may therefore majorize through unrestricted primes.

Equality labels are not discarded:

- a boundary equality is assigned according to the prescribed half-open endpoint;
- a positive-measure equality slab is retained as its own event;
- if a coarse label contains a nonconstant gate, it must be partitioned at every crossing before the finite-realization claim is valid.

Summing over the finite event list gives (3.1). This accounts for all coordinates and tags and does not delete positive-measure mass.

---

## 3. Uniform dimension-one density hypothesis

Because \(N\) is even,
\[
g_N(2)=0.
\]
Thus the potentially singular prime \(2\) is absent.

For \(p>2\), put
\[
f_p=1-\frac1{p-1}=\frac{p-2}{p-1}.
\]
The comparison with the ordinary Mertens factor is
\[
\frac{f_p^{-1}}{(1-1/p)^{-1}}
=
\frac{(p-1)^2}{p(p-2)}
=
1+\frac1{p(p-2)}.
\tag{3.1}
\]
The product of the right-hand factors converges absolutely over primes. Hence the unrestricted odd-prime product satisfies the usual dimension-one estimates.

Let
\[
V_*(y)=\prod_{2<p<y}f_p.
\]
For \(2\le y\le Y\),
\[
\frac{V_N(y)}{V_N(Y)}
=
\frac{V_*(y)}{V_*(Y)}
\prod_{\substack{y\le p<Y\\p\mid N}}f_p
\le
\frac{V_*(y)}{V_*(Y)}.
\tag{3.2}
\]
Thus removing primes dividing \(N\) can only decrease this ratio relative to the unrestricted odd-prime product. Mertens and (3.1) therefore give an absolute \(K\) such that
\[
\frac{V_N(y)}{V_N(Y)}
\le
\left(1+\frac K{\log y}\right)\frac{\log Y}{\log y}
\qquad(2\le y\le Y).
\tag{3.3}
\]
This \(K\) is uniform in even \(N\).

---

## 4. The two-sided Rosser input

Let
\[
D=N^{\ell_\beta},\qquad w=N^\omega,\qquad
s=\frac{\log D}{\log w}.
\]
Let \(\beta_D^\pm(a)\) be the squarefree Rosser coefficients. They have the form
\[
\beta_D^\pm(a)=\mu(a)\mathbf 1_{a\in\mathcal A^\pm},
\qquad a<D,
\tag{4.1}
\]
with zero-one prefix indicators. Define their divisor sums by
\[
\mathcal B_D^\pm(m)=\sum_{a\mid m}\beta_D^\pm(a).
\tag{4.2}
\]
Then
\[
\mathcal B_D^-(m)
\le
I_w(m)
\le
\mathcal B_D^+(m),
\qquad
I_w(m)=\mathbf 1_{(m,P_N(w))=1}.
\tag{4.3}
\]

It is important that (4.3) is a divisor-sum inequality, not a coefficientwise inequality. A permitted small prime \(p\) with \(p^3<D\) may have \(\beta_D^+(p)=0\); no assertion such as \(\beta_D^+(p)\ge1\) is used.

Choose the fixed exponent in Lemma 14.7 to be
\[
\Delta=\frac12
\]
and choose the auxiliary exponent required by the source, \(d>14\). The two weighted estimates are
\[
\sum_a\beta_D^+(a)g_N(a)
\le
V_N(w)\left(F^+(s)+O_K\!\left(E(s)(\log D)^{-1/2}\right)\right),
\tag{4.4}
\]
and
\[
\sum_a\beta_D^-(a)g_N(a)
\ge
V_N(w)\left(F^-(s)-O_K\!\left(E(s)(\log D)^{-1/2}\right)\right).
\tag{4.5}
\]
Here
\[
F^\pm(s)=1\pm T^\pm(s),
\tag{4.6}
\]
with
\[
T^\pm(s)
\ll
\exp\{-s\log s-s\log\log s+O(s)\},
\tag{4.7}
\]
and
\[
E(s)
=
\exp\{-s\log s+s\log(3s)+O(s)\}.
\tag{4.8}
\]

The lower estimate (4.5) is essential; an upper-only sieve cannot be substituted for it.

For fixed sufficiently large \(s\), (4.7)–(4.8) imply, for some absolute \(c>0\),
\[
|T^+(s)|+|T^-(s)|
+
O_K\!\left(E(s)(\log D)^{-1/2}\right)
\le
O(e^{-cs})+o_N(1).
\tag{4.9}
\]
The \(o_N(1)\) also absorbs the uniform Mertens errors. This is uniform over even \(N\).

---

## 5. Definition of the compiler and the pointwise majorant

Every squarefree \(q\) supported on the allowed primes has a unique decomposition
\[
q=ad,
\tag{5.1}
\]
where \(a\) uses only primes in \(Q_s\) and \(d\) uses only primes in \(Q_r\). The uniqueness is simply the disjointness of the two prime sets; it is not a convolution-side divisor estimate.

Define
\[
\rho_N(ad)
=
c(d)\,
\beta_D^{\operatorname{sgn}c(d)}(a),
\tag{5.2}
\]
with the term omitted when \(c(d)=0\), and set \(\rho_N(q)=0\) off this support.

Since \(|c(d)|\le1\) and \(|\beta_D^\pm(a)|\le1\),
\[
|\rho_N(q)|\le1.
\tag{5.3}
\]
Both factors are squarefree and supported on primes not dividing \(N\), so \(q\) is squarefree and \((q,N)=1\).

### Positive integers

Remove from \(n\) all prime powers whose primes divide \(N\), since no compiler denominator contains such primes. Write the remaining part uniquely as
\[
n=n_s n_r,
\]
where \(n_s\) uses allowed primes below \(w\), and \(n_r\) uses allowed primes at least \(w\). Then
\[
\sum_{q\mid n}\rho_N(q)
=
\sum_{d\mid n_r}
c(d)\,
\mathcal B_D^{\operatorname{sgn}c(d)}(n_s).
\tag{5.4}
\]

If \(n_s>1\), then \(I_w(n)=0\). By (4.3),

- if \(c(d)=1\), then
  \[
  c(d)\mathcal B_D^+(n_s)\ge0;
  \]
- if \(c(d)=-1\), then
  \[
  c(d)\mathcal B_D^-(n_s)
  =
  -\mathcal B_D^-(n_s)\ge0.
  \]

Hence every term in (5.4) is nonnegative, and therefore
\[
\sum_{q\mid n}\rho_N(q)\ge0=I_w(n).
\tag{5.5}
\]

If \(n_s=1\), then \(I_w(n)=1\) and
\[
\mathcal B_D^\pm(1)=1.
\]
Consequently,
\[
\sum_{q\mid n}\rho_N(q)
=
\sum_{d\mid n_r}c(d)
\ge1
\tag{5.6}
\]
by the rough upper-policy property (2.6). Thus
\[
\sum_{q\mid n}\rho_N(q)
\ge
\mathbf 1_{(n,P_N(w))=1}.
\tag{5.7}
\]

### The case \(n=0\)

The Rosser support is finite because \(\beta_D^\pm(a)=0\) for \(a\ge D\), and the rough support is finite. Under the prescribed convention, every denominator in the finite support divides \(0\). Hence
\[
\mathcal B_D^\pm(0)
=
\sum_{a<D}\beta_D^\pm(a).
\tag{5.8}
\]
Applying the finite first-exit proof to \(h(p)=1\) for every small allowed prime gives
\[
\mathcal B_D^-(0)\le0\le\mathcal B_D^+(0).
\tag{5.9}
\]
For sufficiently large \(N\), \(P_N(w)>1\): otherwise the product of all odd primes below \(N^\omega\) would divide \(N\), which is impossible for large \(N\). Thus \(I_w(0)=0\).

Now
\[
\sum_{q\mid0}\rho_N(q)
=
\sum_d c(d)\,
\mathcal B_D^{\operatorname{sgn}c(d)}(0).
\tag{5.10}
\]
Every summand is nonnegative: positive \(c(d)\) multiplies \(\mathcal B_D^+(0)\ge0\), and negative \(c(d)\) multiplies \(\mathcal B_D^-(0)\le0\). Therefore
\[
\sum_{q\mid0}\rho_N(q)\ge0=I_w(0).
\tag{5.11}
\]

This proves the pointwise majorant for every integer, including \(0\).

---

## 6. Weighted sum

Put
\[
S^\pm
=
\sum_a\beta_D^\pm(a)g_N(a).
\tag{6.1}
\]
Because the small and rough prime sets are disjoint and \(g_N\) is multiplicative,
\[
\sum_q\rho_N(q)g_N(q)
=
\sum_d c(d)g_N(d)S^{\operatorname{sgn}c(d)}.
\tag{6.2}
\]

Let
\[
A_+=\sum_{c(d)=1}g_N(d),\qquad
A_-=\sum_{c(d)=-1}g_N(d),\qquad
A_{\rm abs}=A_++A_-.
\tag{6.3}
\]
Using the upper estimate for \(S^+\) and the lower estimate for \(S^-\) gives
\[
\begin{aligned}
\sum_q\rho_N(q)g_N(q)
&\le
V_N(w)\left[
A_+F^+(s)-A_-F^-(s)
\right]
+
V_N(w)A_{\rm abs}R_N(s),
\end{aligned}
\tag{6.4}
\]
where
\[
R_N(s)
=
O(e^{-cs})+o_N(1).
\tag{6.5}
\]
Since
\[
A_+F^+-A_-F^-
=
(A_+-A_-)
+
T^+A_+-T^-A_-,
\]
we obtain
\[
\sum_q\rho_N(q)g_N(q)
\le
V_N(w)\sum_d c(d)g_N(d)
+
V_N(w)A_{\rm abs}
\left(
|T^+|+|T^-|+R_N(s)
\right).
\tag{6.6}
\]

No lower bound has been replaced by an upper-only estimate: the negative coefficients are handled precisely by (4.5).

---

## 7. Absolute rough Euler mass

Since \(|c(d)|\le1\),
\[
A_{\rm abs}
\le
\prod_{\substack{w\le p<z\\p\nmid N}}
\left(1+g_N(p)\right).
\tag{7.1}
\]
For \(p>2\),
\[
1+\frac1{p-1}
=
\frac p{p-1}
=
\left(1-\frac1p\right)^{-1}.
\]
Therefore, by Mertens,
\[
A_{\rm abs}
\ll
\frac{\log z}{\log w}
=
\frac{\rho_0}{\omega}.
\tag{7.2}
\]

Also,
\[
\frac{V_N(w)}{V_N(z)}
=
\prod_{\substack{w\le p<z\\p\nmid N}}
\left(1-\frac1{p-1}\right)^{-1}.
\tag{7.3}
\]
Omitting primes dividing \(N\) only decreases the right-hand side, so it may be majorized by the unrestricted product. Using
\[
\frac{(p-1)/(p-2)}{p/(p-1)}
=
\frac{(p-1)^2}{p(p-2)}
=
1+\frac1{p(p-2)},
\]
whose prime product converges, gives
\[
\frac{V_N(w)}{V_N(z)}
\ll
\frac{\log z}{\log w}
=
\frac{\rho_0}{\omega}.
\tag{7.4}
\]

Thus, uniformly in even \(N\),
\[
\frac{V_N(w)A_{\rm abs}}{V_N(z)}
\ll
\left(\frac{\rho_0}{\omega}\right)^2
\ll \omega^{-2}.
\tag{7.5}
\]
This is the two-factor loss: one from the absolute rough Euler product and one from \(V_N(w)/V_N(z)\).

Combining (6.6), (7.5), and the finite-realization estimate (3.1) yields
\[
\boxed{
\begin{aligned}
\sum_q\rho_N(q)g_N(q)
\le{}&
\sum_{\rm full}\lambda_T(d)g_N(d)\\
&+
\left(
C(T,\omega,J)\tau
+
O\!\left(e^{-c/\eta}\omega^{-2}\right)
+
o_N(1)
\right)V_N(z).
\end{aligned}}
\tag{7.6}
\]

---

## 8. Parameter order and support

Choose \(\nu_0>0\) strictly inside the fixed reserves and put
\[
\ell_\beta=\nu_0\eta,\qquad
\omega=\nu_0\eta^2.
\tag{8.1}
\]
Then
\[
s=\frac{\ell_\beta}{\omega}=\frac1\eta.
\tag{8.2}
\]

Choose \(\eta>0\) sufficiently small that:

1. \(w<z\);
2. the Rosser term
   \[
   O\!\left(e^{-c/\eta}\omega^{-2}\right)
   \]
   is below the allocated normalized error;
3. \(\ell_\beta\) lies inside every fixed small-prime reserve.

Then choose an integer
\[
J>\frac{599}{1000\omega}+2.
\tag{8.3}
\]
This is also above every rough rank that can occur below exponent \(599/1000\), since a rough product of \(j\) primes is at least
\[
w^j=N^{\omega j}.
\]
Thus \(d<N^{599/1000}\) implies
\[
j<\frac{599}{1000\omega}<J-2.
\]

Next choose the finite mesh, of maximum width \(\tau\), so that:

1. it refines every coarse label and every gate boundary;
2. the event contribution \(C(T,\omega,J)\tau\) is below its allocated error;
3. the rough support inflation and small Rosser support fit the reserve:
   \[
   \Theta+O_T(J\tau)+\ell_\beta
   <
   \frac{599}{1000}.
   \tag{8.4}
   \]
Since
   \[
   \frac{599}{1000}-\Theta
   =
   \frac{599}{1000}-\frac{598}{1000}
   =
   \frac1{1000},
   \]
this is possible by taking \(\eta\) and then \(\tau\) sufficiently small.

For every nonzero \(\rho_N(ad)\),
\[
a<D=N^{\ell_\beta}
\]
and, by (3.2),
\[
d<N^{\Theta+O_T(J\tau)}.
\]
Hence
\[
q=ad
<
N^{\Theta+O_T(J\tau)+\ell_\beta}
<
N^{599/1000}.
\tag{8.5}
\]

The relevant local monomial losses are checked separately. Whenever the supplied local coordinates require them, choose \(\nu_0,\eta\) so that
\[
2\ell_\beta,\qquad
2\ell_\beta,\qquad
(2+2\vartheta)\ell_\beta
\tag{8.6}
\]
remain strictly inside their corresponding reserves. These are not an additional support loss in \(q=ad\): the unique small/rough decomposition uses only \(a<D\), not a convolution-side bound such as \(a^2<D\).

Finally choose \(N\) sufficiently large to absorb all finite-family Mertens errors and the \(o_N(1)\) terms.

---

## 9. Conversion to \(C_N/\log N\) and the allowance

With \(c=\rho_0\),
\[
V_N(z)
=
\left(
\frac{2e^{-\gamma}}{\rho_0}
+
o_N(1)
\right)\frac{C_N}{\log N}.
\tag{9.1}
\]
Let
\[
A_0=\frac{2e^{-\gamma}}{\rho_0}.
\]
Given the compiler allowance \(u>0\), choose \(\eta\), then \(J\), then \(\tau\), and finally \(N\), so that
\[
C(T,\omega,J)\tau
+
O\!\left(e^{-c/\eta}\omega^{-2}\right)
+
o_N(1)
<
\frac{u}{A_0}.
\tag{9.2}
\]
Then (7.6) and (9.1) give
\[
\sum_q\rho_N(q)g_N(q)
\le
\sum_{\rm full}\lambda_T(d)g_N(d)
+
\left(u+o_N(1)\right)\frac{C_N}{\log N}.
\tag{9.3}
\]

This spends the compiler allowance once. The raw-density allowance in (6.1) is separate. If the two are later combined into a theorem with a single total allowance \(u\), one may take the raw and compiler allowances to be \(u/2\) each; they should not both be denoted by the same unallocated \(u\).

---

## 10. Final audit

### Proved locally

- The rough trace \(c\) is an upper policy by the odd-first-exit identity.
- The finite raw-to-rough comparison is controlled by finitely many historical events.
- The compiler is a pointwise majorant for every integer, including \(n=0\).
- Both Rosser signs are used correctly.
- The absolute rough mass contributes exactly two logarithmic factors:
  \[
  A_{\rm abs}\ll \rho_0/\omega,\qquad
  V_N(w)/V_N(z)\ll \rho_0/\omega.
  \]
- The Rosser error is
  \[
  O(e^{-c/\eta}\omega^{-2})+o_N(1).
  \]
- The support exponent is
  \[
  \Theta+O_T(J\tau)+\ell_\beta<599/1000.
  \]
- No global Goldbach assertion, numerical integration, or upper-only substitute for the lower Rosser bound is used.

### Exact conditional/unverified step

The finite-realization license for the particular \(T\) is the only finite step that cannot be reconstructed from the analytic argument. It consists of:

1. partitioning any coarse label containing a nonconstant gate at every gate crossing;
2. retaining equality labels with the prescribed half-open convention;
3. verifying raw-retained \(\Rightarrow\) compiler-retained, including boundary primes and the rank cutoff;
4. enumerating the finite historical-event list and its constants \(C_e\).

Without that finite check, the implication “odd first exits plus coarse labels” does **not** by itself imply \(c\ge\lambda_T\) or an \(O(\tau)\) event bound: a gate varying inside a purported frozen label is an explicit counterexample until the label is partitioned.

No additional unlicensed raw-support component is created by the compiler. In particular, the prefix-boundary reversion and original small-last-prime tail are already charged, and the unique small/rough decomposition creates no third convolution-support component.

Thus the appropriate outcome is:

\[
\boxed{\text{CONDITIONAL: LOCAL COMPILER PASS}}
\]

with the raw-density theorem for the supplied licensed policy remaining the separate author’s conditional input.
