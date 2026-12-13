# M78 fresh independent check: **PASS with one interface sharpening**

No tools or execution were used. I do not re-prove the retained weighted-BV Type I or Siegel–Walfisz benchmark arguments; I only check that their stated conclusions match this consumer.

## Decision / repair card

| Item | Independent finding |
|---|---|
| Exact Vaughan identity | **PASS.** The four-term identity is exact for arbitrary complementary truncations. |
| Choice \(U=V=x^{.24}\) | **PASS.** \(UV=x^{.48}<x^{.49}\); the nonzero Type II factor lies in \(x^{.24}<m<x^{.76}\), with no \(2^{.24}\) or other fixed-factor enlargement. |
| Type I logarithm | **PASS.** Discrete partial summation against the maximal-interval bound pays exactly one \(\log x\), including for complex \(w\). |
| Mixed Type I coefficient | **PASS.** \(|(\mu_{\le U}*\Lambda_{\le V})(m)|\le \log m\), with support \(m\le UV\). |
| Type II coefficient | **PASS.** \(0\le(\Lambda_{>V}*1)(n)/\log x\le1\). |
| Signed/complex handling | **PASS.** No positivity or pointwise bound on \(w\) or \(b^*\) is used. |
| Minimal Type II interface | **Sharpen.** The consumer needs only the single \(x\)-dependent pair \(\mu(m)\mathbf 1_{m>U}\) and \((\Lambda_{>V}*1)(n)/\log x\), not the full arbitrary-coefficient norm. This is only a logical weakening of the hypothesis; it is not claimed easier or proved. |
| Same \(Q\) | **PASS.** One fixes the requested saving, then one \(L\), then one \(Q=(\log x)^L\), and uses the same \(w^*\) in Type I, Type II, and \(P\). |
| Retained I/P fit | **PASS.** The previously retained statements are exactly of the required form after renaming their divisor exponent to the stronger exponent \(D\). |
| Prime-power removal | **PASS.** It uses only the actual \(\Lambda\)-weights and the elementary proper-prime-power count; no \(\tau(n)\) bound on \(b^*\) is used. |
| Periodic-column GRH | **No formal credit.** Such a lemma is neither supplied nor assumed. At most it could address fixed-column sub-sums after expanding the divisor coefficient; it does not supply the full physical Type II estimate. |
| Overall | **Conditional reduction PASS.** Type II remains open. No unconditional \(G(1)\), \(G(a)\), numerical result, or new Goldbach theorem follows. |

The only notational repair is to write the first physical coefficient as  
\[
\xi_x(m)=\mu(m)\mathbf 1_{m>x^{.24}},
\]
rather than merely \(\mu(m)\) when it is placed in the standard Type II region.

---

## 1. Exact identity

Put
\[
\mu_{\le U}=\mu\,\mathbf 1_{n\le U},\qquad
\mu_{>U}=\mu-\mu_{\le U},
\]
and similarly define \(\Lambda_{\le V},\Lambda_{>V}\). Then
\[
\boxed{
\Lambda=
\mu_{\le U}*\log
-\mu_{\le U}*\Lambda_{\le V}*1
+\Lambda_{\le V}
+\mu_{>U}*\Lambda_{>V}*1.
}
\]

Indeed, using \(\log=\Lambda*1\),
\[
\begin{aligned}
&\mu_{\le U}*\log-\mu_{\le U}*\Lambda_{\le V}*1
+\mu_{>U}*\Lambda_{>V}*1+\Lambda_{\le V}\\
&=\mu_{\le U}*\Lambda_{>V}*1
+\mu_{>U}*\Lambda_{>V}*1+\Lambda_{\le V}\\
&=\mu*\Lambda_{>V}*1+\Lambda_{\le V}\\
&=(\mu*1)*\Lambda_{>V}+\Lambda_{\le V}\\
&=\Lambda_{>V}+\Lambda_{\le V}=\Lambda.
\end{aligned}
\]
There is no missing endpoint or truncation term.

---

## 2. General fixed-sequence implication

Let \(I=(x/2,x]\), and let \(w=w_x\) be any complex sequence. Define
\[
M_m(w)=
\max_J\left|
\sum_{\substack{n\in J\\x/2<mn\le x}}w_{mn}
\right|,
\]
where \(J\) ranges over integer intervals.

Assume, at one fixed exponent \(D\),
\[
\sum_{m\le x^{.49}}\tau(m)^D M_m(w)
\ll_D\frac{x}{(\log x)^D}.
\tag{TI\(_D\)}
\]

For the Type II input, it is enough to assume the single physical estimate
\[
\left|
\sum_{\substack{(x/2)^{.24}<m\le x^{.76}\\x/2<mn\le x}}
\xi_x(m)\kappa_x(n)w_{mn}
\right|
\ll_D\frac{x}{(\log x)^D},
\tag{PHYS\(_D\)}
\]
where
\[
\boxed{
\xi_x(m)=\mu(m)\mathbf 1_{m>x^{.24}},
\qquad
\kappa_x(n)=
\frac{(\Lambda_{>x^{.24}}*1)(n)}{\log x}.
}
\tag{2.1}
\]

Then
\[
\boxed{
\left|\sum_{k\in I}\Lambda(k)w_k\right|
\ll_D\frac{x\log x}{(\log x)^D}.
}
\tag{2.2}
\]

### 2.1 The \(\mu_{\le U}*\log\) term

With \(U=x^{.24}\),
\[
S_1=\sum_{d\le U}\mu(d)
\sum_{\substack{r\ge1\\dr\in I}}\log r\,w_{dr}.
\]
For fixed \(d\), the allowed \(r\)'s form an interval. Abel summation, valid for complex \(w\), gives
\[
\left|\sum_{\substack{r\ge1\\dr\in I}}\log r\,w_{dr}\right|
\ll \log x\,M_d(w).
\]
For example, the total variation of \(\log r\) over an interval contained in \([1,x]\) is \(O(\log x)\). Since \(|\mu(d)|\le1\) and \(d\le x^{.24}<x^{.49}\),
\[
|S_1|
\ll \log x\sum_{d\le x^{.49}}M_d(w)
\ll_D\frac{x\log x}{(\log x)^D}.
\tag{2.3}
\]

No divisor envelope is needed here.

### 2.2 The \(\mu_{\le U}*\Lambda_{\le V}*1\) term

Set
\[
h(m)=(\mu_{\le U}*\Lambda_{\le V})(m)
=\sum_{\substack{ab=m\\a\le U,\ b\le V}}\mu(a)\Lambda(b).
\]
Then
\[
S_2=-\sum_{m\le UV}h(m)
\sum_{\substack{r\ge1\\mr\in I}}w_{mr}.
\]
Its support is
\[
m\le UV=x^{.48}<x^{.49}.
\]
Moreover,
\[
|h(m)|
\le \sum_{b\mid m}\Lambda(b)
=\log m
\le\log x.
\]
Therefore
\[
|S_2|
\ll\log x\sum_{m\le x^{.49}}M_m(w)
\ll_D\frac{x\log x}{(\log x)^D}.
\tag{2.4}
\]

This uses the actual coefficient bound; no replacement by \(\tau(m)^C\) is needed.

### 2.3 The \(\Lambda_{\le V}\) term

For sufficiently large \(x\),
\[
V=x^{.24}<x/2.
\]
Thus \(\Lambda_{\le V}(k)=0\) for every \(k\in(x/2,x]\), so this term vanishes exactly.

### 2.4 The remaining convolution

Keeping all variables literal,
\[
S_4=
\sum_{\substack{d>U,\ e>V,\ r\ge1\\der\in I}}
\mu(d)\Lambda(e)w_{der}.
\]
Put \(n=er\) and
\[
K_V(n)=(\Lambda_{>V}*1)(n)
=\sum_{\substack{e\mid n\\e>V}}\Lambda(e).
\]
Then
\[
S_4=
\sum_{d>U}\mu(d)
\sum_{\substack{n\ge1\\dn\in I}}K_V(n)w_{dn}.
\]

The elementary coefficient bound is
\[
0\le K_V(n)\le\sum_{e\mid n}\Lambda(e)=\log n.
\]
Since \(dn\le x\), one has \(n\le x\), and therefore
\[
0\le \kappa_x(n)=\frac{K_V(n)}{\log x}\le1.
\tag{2.5}
\]

If \(K_V(n)\ne0\), then \(n\) has a divisor \(e>V\), hence \(n>V\). Thus
\[
d>U=x^{.24},
\qquad
d<\frac{x}{n}<\frac{x}{V}=x^{.76}.
\]
Also
\[
x^{.24}>(x/2)^{.24}.
\]
Consequently every nonzero term lies inside the standard Type II region, with no fixed-factor loss. Hence
\[
S_4=\log x
\sum_{\substack{(x/2)^{.24}<d\le x^{.76}\\x/2<dn\le x}}
\xi_x(d)\kappa_x(n)w_{dn},
\]
and PHYS\(_D\) gives
\[
|S_4|
\ll_D\frac{x\log x}{(\log x)^D}.
\tag{2.6}
\]

Combining the four terms proves (2.2).

---

## 3. Relation to the full arbitrary-coefficient Type II hypothesis

The task's stronger hypothesis says, for all complex factorized coefficients
\[
|\xi_m|\le\tau(m)^D,\qquad |\kappa_n|\le\tau(n)^D,
\]
that the Type II sum is bounded. It implies PHYS\(_D\), because
\[
|\xi_x(m)|\le1\le\tau(m)^D,\qquad
|\kappa_x(n)|\le1\le\tau(n)^D.
\]

The converse is not asserted: PHYS\(_D\) is only one prescribed coefficient instance. Thus the exact logical relation is
\[
\text{all-coefficient Type II at }D
\quad\Longrightarrow\quad
\text{PHYS}_D,
\]
and the parent reduction needs only the latter.

The coefficients in PHYS\(_D\) depend on \(x\). Therefore any external Type II theorem invoked to prove it must permit \(x\)-dependent coefficients and cutoffs. A theorem restricted to coefficients fixed independently of \(x\) would not fit.

No claim is made that this single physical estimate is easier, standard, or proved.

---

## 4. Same \(Q\), same \(w^*\), and uniform thresholds

For the actual comparator, take
\[
x=N/2,\qquad
a_n=\Lambda(N-n),\qquad
w_n^*=a_n-b_n^*.
\]

The correct quantifier order is:

1. Fix the final desired logarithmic saving \(B>0\).
2. Choose a stronger exponent, for example
   \[
   D=B+2.
   \]
3. Apply the retained weighted-BV Type I result at divisor exponent \(D\). It requires a fixed \(L\) above a finite threshold depending on \(D\).
4. Choose one such fixed \(L\), also satisfying any fixed-\(L\) requirement in the benchmark or Type II interface.
5. Define once and for all
   \[
   Q=(\log x)^L
   \]
   and hence the single family
   \[
   b^*=b^*_{N,Q},\qquad
   w^*=a-b^*.
   \]
6. Use Type I\(_D\), PHYS\(_D\), and \(P\) for that same \(Q\) and that same \(w^*\).

The retained Type I statement has exactly the required maximal-interval form after replacing its displayed exponent by \(D\). The retained benchmark statement is exactly
\[
\sum_{n\in I}\Lambda(n)b_n^*
\ge c x
\tag{P}
\]
for all sufficiently large even \(N\), with the same \(b^*_{N,Q}\). Its Siegel–Walfisz proof is available for every fixed \(L\), so the larger \(L\) required by Type I causes no mismatch.

The reduction then gives
\[
\begin{aligned}
\sum_{n\in I}\Lambda(n)\Lambda(N-n)
&=\sum_{n\in I}\Lambda(n)w_n^*
 +\sum_{n\in I}\Lambda(n)b_n^*\\
&\ge cx-O_D\!\left(\frac{x\log x}{(\log x)^D}\right)\\
&\ge \frac c2x
\end{aligned}
\tag{4.1}
\]
for all sufficiently large even \(N\).

The eventual threshold is the maximum of the finitely many thresholds from:

- the retained Type I estimate at \((D,L)\);
- the retained benchmark estimate at the same \(L\);
- the assumed physical Type II estimate;
- the elementary cutoff and prime-power estimates.

All are uniform in sufficiently large even \(N\). No different \(Q\) is chosen in different terms.

---

## 5. Removal of both kinds of proper prime powers

For \(n\in I=(N/4,N/2]\),
\[
\frac N4<n\le\frac N2,\qquad
\frac N2\le N-n<\frac{3N}{4}.
\]
Thus both arguments lie between fixed positive multiples of \(N\), including at the endpoint \(n=N/2\). In particular,
\[
\Lambda(n)\le\log N,\qquad
\Lambda(N-n)\le\log N.
\]

Let
\[
\mathcal P_2=\{p^r:p\text{ prime},\ r\ge2\}.
\]
The elementary count is
\[
\#\{m\le Y:m\in\mathcal P_2\}
\le \sum_{2\le r\le\log_2Y}Y^{1/r}
\ll \sqrt Y\log Y.
\tag{5.1}
\]
The prime \(2\) is included.

Hence, using only the count and \(\Lambda\le\log N\),
\[
\sum_{\substack{n\in I\\n\in\mathcal P_2}}
\Lambda(n)\Lambda(N-n)
\ll \sqrt N\log^3N,
\tag{5.2}
\]
and, by injectivity of \(n\mapsto N-n\),
\[
\sum_{\substack{n\in I\\N-n\in\mathcal P_2}}
\Lambda(n)\Lambda(N-n)
\ll \sqrt N\log^3N.
\tag{5.3}
\]
Keeping the actual \(\Lambda\)-weights improves these to \(O(\sqrt N\log^2N)\), but the elementary count bound already suffices. Both are \(o(x)\).

Therefore the total contribution where either argument is a proper prime power is \(o(x)\). Since all terms in the original correlation are nonnegative, (4.1) implies that, conditionally, some \(n\in I\) has both \(n\) and \(N-n\) prime. For sufficiently large \(N\), both arguments exceed \(2\), so no exceptional prime-\(2\) endpoint remains.

No bound on \(b_n^*\), and in particular no invalid \(\tau(n)^C\) envelope, enters this step.

---

## 6. Periodic-column GRH scope

No periodic-column GRH lemma is supplied or assumed here, so it gives **no formal coverage** of PHYS\(_D\).

Expanding the physical coefficient makes the possible scope transparent:
\[
\begin{aligned}
&\sum_{m,n}\mu(m)\mathbf 1_{m>U}
\frac{(\Lambda_{>V}*1)(n)}{\log x}w^*_{mn}\\
&\qquad=
\frac1{\log x}
\sum_{m>U}\sum_{e>V}
\mu(m)\Lambda(e)
\sum_{\substack{r\ge1\\x/2<mer\le x}}
w^*_{mer}.
\end{aligned}
\tag{6.1}
\]
For fixed \(m,e\), the reflected factor
\[
\Lambda(N-mer)
\]
lies on the arithmetic-progression column \(N\bmod me\). Also, \(b^*_{mer}\) is periodic in \(r\) after expanding its finite Ramanujan-sum polynomial and coprimality mask. Thus a suitably stated GRH periodic-column lemma might address these fixed-\((m,e)\) inner sub-sums.

It would not automatically cover:

- the outer sum over \(m\);
- the outer prime-power divisor sum over \(e>V\);
- the \(x\)-dependent cutoff in \(\mu(m)\mathbf 1_{m>U}\);
- the \(x\)-dependent, nonperiodic coefficient
  \[
  \kappa_x(n)=\frac1{\log x}\sum_{\substack{e\mid n\\e>V}}\Lambda(e);
  \]
- uniformity over the moduli and interval lengths occurring in (6.1);
- the \(Q\)- and \(N\)-dependent periodic decomposition of \(b^*\);
- or the final bilinear estimate at \(x/\log^D x\).

If the lemma contains a separate GRH Möbius-versus-periodic-sequence clause, it might additionally address appropriate fixed-column pieces involving \(\mu(m)\), but an \(\Lambda\)-in-progression lemma alone does not. In no case does the expansion by itself prove PHYS\(_D\). An exact lemma statement, coefficient class, modulus range, and uniformity would have to be checked before assigning it any further coverage.

---

## 7. Final conditional status and minimal assumptions

The parent-facing reduction passes with the following precise conditional interface:

1. For one fixed \(D>B+1\), the retained maximal-interval Type I estimate for the single chosen \(w^*_{N,Q}\).
2. For the same \(w^*_{N,Q}\), the single \(x\)-dependent physical Type II estimate with
   \[
   \xi_x(m)=\mu(m)\mathbf 1_{m>x^{.24}},
   \qquad
   \kappa_x(n)=\frac{(\Lambda_{>x^{.24}}*1)(n)}{\log x}.
   \]
3. The retained positive \(\Lambda\)-weighted benchmark \(P\) for the same \(Q\).
4. One fixed \(L\), chosen before defining \(Q\), and one common eventual threshold uniform over even \(N\).

No pointwise growth hypothesis on \(b^*\), no positivity of \(b^*\), and no strict reflected-divisor envelope are required.

**Verdict:** the conditional reduction is valid and is eligible for one selective Astra milestone review. It is not automatic acceptance, and the physical Type II estimate remains open. No unconditional \(G(1)\), \(G(a)\), numerical progress, or new Goldbach result follows.
