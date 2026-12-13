# Decision card

| Item | Finding |
|---|---|
| Candidate Vaughan identity | **Exactly correct** for complementary truncations. |
| Elementary implication from Type I + Type II | **Valid**, provided Type II permits coefficients depending on \(x\), as “for all bounded factorized weights” normally does. |
| Choice of cutoffs | \(U=V=x^{.24}\) works: \(UV=x^{.48}<x^{.49}\), and the Type II factor lies in \((x^{.24},x^{.76})\), hence in the allowed region. No constant is lost. |
| Extra envelope on \(b^*\) | **None needed.** In particular, no strict \(\tau(n)^C\) bound is used. |
| Quantifier issue | Choose the stronger log exponent first, then choose one \(L\), hence one \(Q=(\log x)^L\), and use that same \(w^*\) in every estimate. |
| Prime-power removal | Valid using only \(\Lambda\le \log N\) and the elementary count/weighted sum of proper prime powers. |
| Status | Conditional reduction only. Type II remains open, so no unconditional \(G(1)\) or new Goldbach result follows. |

---

## 1. General fixed-\(w\) implication

Let
\[
I=(x/2,x],
\]
and fix a complex sequence \(w=w_x\), with no pointwise hypothesis on \(w\).

For a fixed \(D\ge1\), assume the two estimates

\[
\sum_{m\le x^{.49}}\tau(m)^D
\max_J\left|
\sum_{\substack{x/2<mn\le x\\ n\in J}}w_{mn}
\right|
\ll_D \frac{x}{(\log x)^D},
\tag{TI\(_D\)}
\]

and, for all coefficients satisfying
\[
|\xi_m|\le \tau(m)^D,\qquad |\kappa_n|\le \tau(n)^D,
\]
including coefficients depending on \(x\),

\[
\left|
\sum_{\substack{(x/2)^{.24}<m\le x^{.76}\\x/2<mn\le x}}
\xi_m\kappa_n w_{mn}
\right|
\ll_D\frac{x}{(\log x)^D}.
\tag{TII\(_D\)}
\]

Then, for all sufficiently large \(x\),
\[
\boxed{
\left|\sum_{k\in I}\Lambda(k)w_k\right|
\ll_D \frac{x\log x}{(\log x)^D}.
}
\tag{1.1}
\]

Thus Type I and Type II at exponent \(D=B+2\) imply
\[
\sum_{k\in I}\Lambda(k)w_k\ll_B\frac{x}{(\log x)^B}.
\tag{1.2}
\]

### Exact Vaughan identity

Write
\[
\mu_U(n)=\mu(n)\mathbf 1_{n\le U},\qquad
\mu_{>U}=\mu-\mu_U,
\]
and similarly
\[
\Lambda_V(n)=\Lambda(n)\mathbf 1_{n\le V},\qquad
\Lambda_{>V}=\Lambda-\Lambda_V.
\]

The proposed identity is
\[
\Lambda
=
\mu_U*\log
-\mu_U*\Lambda_V*1
+\Lambda_V
+\mu_{>U}*\Lambda_{>V}*1.
\tag{1.3}
\]

It is exact. Indeed, using \(\log=\Lambda*1\),
\[
\begin{aligned}
&\mu_U*\log-\mu_U*\Lambda_V*1
+\Lambda_V+\mu_{>U}*\Lambda_{>V}*1\\
&=\mu_U*\Lambda_{>V}*1
+\Lambda_V+\mu_{>U}*\Lambda_{>V}*1\\
&=\mu*\Lambda_{>V}*1+\Lambda_V\\
&=(\mu*1)*\Lambda_{>V}+\Lambda_V\\
&=\Lambda_{>V}+\Lambda_V=\Lambda.
\end{aligned}
\tag{1.4}
\]

Here \(\mu*1=\varepsilon\), the Dirichlet identity.

---

## 2. The four terms

Take
\[
U=V=x^{.24}.
\tag{2.1}
\]

Apply (1.3) to the outer \(\Lambda(k)\), where \(k\in I\).

### 2.1 The \(\mu_U*\log\) term

It is
\[
S_1
=
\sum_{d\le U}\mu(d)
\sum_{\substack{r\ge1\\dr\in I}}\log r\,w_{dr}.
\tag{2.2}
\]

For fixed \(d\), the set
\[
R_d=\{r:dr\in I\}
\]
is an interval. Discrete partial summation gives
\[
\left|
\sum_{r\in R_d}\log r\,w_{dr}
\right|
\ll
\log x\,
\max_J\left|
\sum_{\substack{r\in J\\dr\in I}}w_{dr}
\right|.
\tag{2.3}
\]

The logarithm is therefore paid using precisely the maximal-interval Type I input. Since \(d\le U=x^{.24}<x^{.49}\) and \(|\mu(d)|\le1\),
\[
|S_1|
\ll
\log x\sum_{d\le x^{.49}}
\max_J\left|
\sum_{\substack{r\in J\\dr\in I}}w_{dr}
\right|
\ll_D\frac{x\log x}{(\log x)^D}.
\tag{2.4}
\]

### 2.2 The \(\mu_U*\Lambda_V*1\) term

Put
\[
h(m)=(\mu_U*\Lambda_V)(m)
=
\sum_{\substack{ab=m\\a\le U,\ b\le V}}\mu(a)\Lambda(b).
\tag{2.5}
\]

Then
\[
S_2
=
-\sum_{m\le UV}h(m)
\sum_{\substack{r\ge1\\mr\in I}}w_{mr}.
\tag{2.6}
\]

The coefficient has the pointwise bound
\[
|h(m)|
\le
\sum_{b\mid m}\Lambda(b)
=\log m
\le\log x.
\tag{2.7}
\]

Moreover,
\[
m\le UV=x^{.48}<x^{.49}.
\tag{2.8}
\]
Therefore Type I gives
\[
|S_2|
\ll
\log x\sum_{m\le x^{.49}}
\max_J\left|
\sum_{\substack{r\in J\\mr\in I}}w_{mr}
\right|
\ll_D\frac{x\log x}{(\log x)^D}.
\tag{2.9}
\]

No divisor-bound replacement for \(h\) is needed.

### 2.3 The \(\Lambda_V\) term

For sufficiently large \(x\),
\[
V=x^{.24}<x/2.
\]
Every \(k\in I=(x/2,x]\) therefore satisfies \(k>V\), so
\[
\Lambda_V(k)=0.
\tag{2.10}
\]
Thus this term vanishes exactly.

### 2.4 The \(\mu_{>U}*\Lambda_{>V}*1\) term

Keeping the convolution variables literal,
\[
S_4
=
\sum_{\substack{d>U,\ e>V,\ r\ge1\\der\in I}}
\mu(d)\Lambda(e)w_{der}.
\tag{2.11}
\]

Group \(n=er\), and define
\[
K_V(n)
=
(\Lambda_{>V}*1)(n)
=
\sum_{\substack{e\mid n\\e>V}}\Lambda(e).
\tag{2.12}
\]
Then
\[
S_4
=
\sum_{d>U}\mu(d)
\sum_{\substack{n\ge1\\dn\in I}}K_V(n)w_{dn}.
\tag{2.13}
\]

The coefficient satisfies
\[
0\le K_V(n)
\le\sum_{e\mid n}\Lambda(e)
=\log n.
\tag{2.14}
\]
Since \(dn\le x\), one has \(n\le x\), and hence
\[
0\le \frac{K_V(n)}{\log x}\le1.
\tag{2.15}
\]

If \(K_V(n)\ne0\), then \(n\) has a divisor \(e>V\), so
\[
n>V.
\tag{2.16}
\]
Consequently, for every nonzero term in (2.13),
\[
d>U=x^{.24}
\]
and
\[
d<\frac{x}{n}<\frac{x}{V}=x^{.76}.
\tag{2.17}
\]
Also
\[
x^{.24}>(x/2)^{.24}.
\tag{2.18}
\]

Thus every nonzero term lies in the exact Type II region
\[
(x/2)^{.24}<d<x^{.76},\qquad x/2<dn\le x.
\]
Apply Type II with
\[
\xi_d=\mu(d),\qquad
\kappa_n=\frac{K_V(n)}{\log x}.
\tag{2.19}
\]
Both satisfy the requested bound, in fact with modulus at most \(1\). Hence
\[
|S_4|
\ll
\log x\frac{x}{(\log x)^D}
=
\frac{x\log x}{(\log x)^D}.
\tag{2.20}
\]

Combining (2.4), (2.9), (2.10), and (2.20) proves (1.1).

---

## 3. Application to the adapted comparator

Now take
\[
a_n=\Lambda(N-n),\qquad
w_n^*=a_n-b_n^*,
\qquad x=N/2.
\]

The exact identity
\[
\sum_{n\in I}\Lambda(n)\Lambda(N-n)
=
\sum_{n\in I}\Lambda(n)w_n^*
+
\sum_{n\in I}\Lambda(n)b_n^*
\tag{3.1}
\]
holds.

Assume the positive benchmark
\[
\sum_{n\in I}\Lambda(n)b_n^*\ge c x
\tag{P}
\]
uniformly for all sufficiently large even \(N\).

Then the general implication above gives, for any fixed requested \(B>0\),
\[
\sum_{n\in I}\Lambda(n)w_n^*
\ll_B\frac{x}{(\log x)^B}
\tag{3.2}
\]
provided Type I and Type II are invoked at the stronger exponent \(D\ge B+2\). Taking, for example, \(B=1\), the error is \(o(x)\), so eventually
\[
\sum_{n\in I}\Lambda(n)\Lambda(N-n)
\ge c x-O\!\left(\frac{x}{\log x}\right)
\ge \frac c2x.
\tag{3.3}
\]

Thus one may take \(c'=c/2\), after increasing the eventual threshold.

### Exact \(B,L,Q\) quantifier order

The order must be:

1. Fix the final requested saving \(B>0\).
2. Choose one stronger exponent
   \[
   D\ge B+2.
   \]
3. Choose one fixed \(L\), sufficiently large for the accepted Type I estimate at exponent \(D\), and satisfying any fixed-\(L\) requirement in the benchmark argument.
4. Set once and for all
   \[
   Q=(\log x)^L
   \]
   and hence define the single family \(w^*=w^*_{N,Q}\).
5. Use Type I\(_D\), Type II\(_D\), and (P) for that same \(Q\) and that same \(w^*\).

No different \(Q\) is selected for the logarithm term, the \(UV\) term, the Type II term, or the benchmark. There are only finitely many estimates, and the stronger exponent \(D\) pays all three logarithmic factors simultaneously.

---

## 4. Removing both kinds of proper prime powers

For \(n\in I=(N/4,N/2]\),
\[
\frac N4<n\le\frac N2,
\qquad
\frac N2\le N-n<\frac{3N}{4}.
\tag{4.1}
\]
Thus both arguments lie between fixed positive multiples of \(N\). In particular,
\[
a_n=\Lambda(N-n)\le\log N,\qquad \Lambda(n)\le\log N.
\tag{4.2}
\]

Let
\[
\mathcal P_2=\{q^r:q\ \text{prime},\ r\ge2\}
\]
be the proper prime powers. The elementary count
\[
\#\{m\le Y:m\in\mathcal P_2\}
\le
\sum_{2\le r\le \log_2Y}Y^{1/r}
\ll \sqrt Y\log Y
\tag{4.3}
\]
holds. The prime \(q=2\) is included.

Keeping the actual \(\Lambda\)-weights gives the slightly sharper estimate
\[
\begin{aligned}
\sum_{\substack{m\le Y\\m\in\mathcal P_2}}\Lambda(m)
&=
\sum_{r\ge2}\sum_{q\le Y^{1/r}}\log q\\
&\ll
\sqrt Y\log Y+Y^{1/3}\log^2Y\\
&\ll \sqrt Y\log Y.
\end{aligned}
\tag{4.4}
\]

Therefore the contribution from \(n\in\mathcal P_2\) is
\[
\begin{aligned}
\sum_{\substack{n\in I\\n\in\mathcal P_2}}
\Lambda(n)\Lambda(N-n)
&\le
\log N
\sum_{\substack{n\le 3N/4\\n\in\mathcal P_2}}\Lambda(n)\\
&\ll \sqrt N\log^2N.
\end{aligned}
\tag{4.5}
\]

For the reflected proper prime powers, the map \(n\mapsto N-n\) is injective and \(N-n\in[N/2,3N/4)\). Hence
\[
\begin{aligned}
\sum_{\substack{n\in I\\N-n\in\mathcal P_2}}
\Lambda(n)\Lambda(N-n)
&\le
\log N
\sum_{\substack{m\le3N/4\\m\in\mathcal P_2}}\Lambda(m)\\
&\ll \sqrt N\log^2N.
\end{aligned}
\tag{4.6}
\]

Thus the total contribution where at least one of \(n,N-n\) is a proper prime power is
\[
O(\sqrt N\log^2N)=o(x).
\tag{4.7}
\]
Using only the count (4.3) and \(\Lambda\le\log N\) would also give the sufficient, weaker bound \(O(\sqrt N\log^3N)\).

Since every term in the correlation is nonnegative, (3.3) and (4.7) imply that, for all sufficiently large even \(N\), some \(n\in I\) has both \(n\) and \(N-n\) prime. The endpoint \(n=N/2\) is retained, and no exceptional treatment of the prime \(2\) is needed; indeed both arguments exceed \(2\) once \(N\) is sufficiently large.

Hence, conditionally,
\[
\boxed{\text{every sufficiently large even }N\text{ is a sum of two primes}.}
\]

---

## 5. Self-audit and exact remaining interface

1. **Identity:** The four-term Vaughan identity was verified algebraically, not assumed.
2. **Type I logarithm:** It was handled by partial summation against the maximal interval sum; it was not silently replaced by a divisor weight.
3. **Mixed Type I coefficient:**  
   \[
   |(\mu_U*\Lambda_V)(m)|\le\log m,
   \]
   so one logarithmic factor is paid by the stronger exponent.
4. **Type II coefficient:**  
   \[
   (\Lambda_{>V}*1)(n)=\sum_{\substack{e\mid n\\e>V}}\Lambda(e)\le\log n,
   \]
   and division by \(\log x\) makes it bounded by \(1\).
5. **Endpoints:** The surviving Type II factor is \(d>U=x^{.24}\) and, whenever its partner coefficient is nonzero, \(d<x/V=x^{.76}\). There is no factor \(2^{.24}\).
6. **No \(b^*\) norm:** The proof never invokes \(|b_n^*|\ll\tau(n)^C\), or any pointwise estimate on \(b^*\). It uses only the assumed estimates for \(w^*\) and the positive \(\Lambda\)-weighted benchmark.
7. **Coefficient quantifier:** Type II must cover the \(x\)-dependent coefficient
   \[
   \kappa_n=\frac{1}{\log x}\sum_{\substack{e\mid n\\e>x^{.24}}}\Lambda(e).
   \]
   This is included under the stated “all bounded factorized weights” hypothesis. If an external Type II theorem only allowed coefficients fixed independently of \(x\), this exact uniformity would be the missing assumption.
8. **Status:** This does not prove Type II. It proves only that the accepted Type I estimate, the stated all-coefficient Type II estimate, and benchmark positivity yield the desired nonnegative correlation. Therefore no unconditional Goldbach conclusion follows.

No computation or finite checker was executed.
