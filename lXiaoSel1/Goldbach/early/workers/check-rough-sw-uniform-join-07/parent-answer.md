## Verdict

**Conditional PASS for Sections 3–5 and the final local consumer, with \(C_0=1\).**

This verdict assumes exactly the supplied Brun-gap, support, convolution, aggregate \(w\)-tail, and retained-scale statements, together with the supplied uniform Green–Tao/Davenport circle bound. I do **not** certify Section 2.2, its Rankin exponent, or the derivation of the aggregate tail; those remain with the other checker.

Sections 3–5 are sound. The reduced-residue averaging identity gives a cleaner proof than the author’s divisor inclusion and removes the \(\tau(q)\) factor entirely in the Möbius branch. The author’s inclusion route is nevertheless also valid if its \(\tau(q)\) loss is confined to the small-\(q\) range, as it is.

---

## 1. Uniform variation after \(D\)-rescaling

Put
\[
F(n)=g(n)n^{it}.
\]
Then \(|F(n)|\le 1\). For \(D\ge1\), let
\[
J_D=\{m\in\mathbb Z:Dm\in I\},\qquad H_D(m)=F(Dm).
\]
The set \(J_D\) is an interval of consecutive integers. On its convex hull,
\[
\begin{aligned}
\operatorname{Var}(H_D)
&\le \operatorname{Var}(g(Dm))
   +\operatorname{Var}((Dm)^{it})\\
&\le \operatorname{Var}_{[U,2U]}(g)
   +|t|\log\frac{2U}{U}\\
&\le \operatorname{Var}_{[U,2U]}(g)+|t|\log 2\\
&\ll_C(\log x)^B.
\end{aligned}
\]
There is no \(D\)-dependent loss: the factor \(D\) cancels in the logarithmic phase variation. This remains valid for an arbitrarily short \(I\), including a one-point interval.

---

## 2. The exact reduced-residue averaging identity

Let
\[
\mathcal A_q=\{a\bmod q:(a,q)=1\}.
\]
For every sequence \(Y(m)\),
\[
\sum_{\substack{m\in J\\(m,q)=1}}Y(m)
=
\sum_{a\in\mathcal A_q}
\sum_{\substack{m\in J\\m\equiv a\pmod q}}Y(m),
\]
and hence
\[
\boxed{
\frac1{\varphi(q)}
\sum_{\substack{m\in J\\(m,q)=1}}Y(m)
=
\frac1{\varphi(q)}
\sum_{a\in\mathcal A_q}
\sum_{\substack{m\in J\\m\equiv a\pmod q}}Y(m).
}
\tag{2.1}
\]
This is the average of the \(\varphi(q)\) primitive residue-class sums. It is not the \(r=0\) additive Fourier component.

---

## 3. Elementary \(e=1\) progression estimate

Let \(J\) be any interval and let \(H\) have bounded variation. For any residue \(a\bmod q\), the integers in \(J\) are distributed among residue classes with
\[
\#\{m\in J:m\le y,\ m\equiv a\pmod q\}
=
\frac1q\#\{m\in J:m\le y\}+O(1),
\]
uniformly in \(q,a,J,y\). Abel summation therefore gives
\[
\sum_{\substack{m\in J\\m\equiv a\pmod q}}H(m)
=
\frac1q\sum_{m\in J}H(m)
+O\!\left(1+\operatorname{Var}_J(H)\right).
\tag{3.1}
\]
For primitive \(b\), averaging (3.1) over \(a\in\mathcal A_q\) and using (2.1) yields
\[
\boxed{
\sum_{\substack{m\in J\\m\equiv b\pmod q}}H(m)
-\frac1{\varphi(q)}
\sum_{\substack{m\in J\\(m,q)=1}}H(m)
\ll 1+\operatorname{Var}_J(H),
}
\tag{3.2}
\]
uniformly in \(q,b,J\). Thus the elementary route need not lose even a \(\tau(q)\) factor.

For the \(e=1\) Brun expansion, consider a free \(\ell\). If \((\ell,q)>1\), then, because \((b,q)=1\),

- \(\ell m\equiv b\pmod q\) has no solution, and
- \((\ell m,q)>1\) for every \(m\).

Thus both terms vanish. If \((\ell,q)=1\), multiplication by \(\ell^{-1}\bmod q\) reduces the primitive residue test to one for \(m\), and (3.2) applies to
\[
H_\ell(m)=g(\ell m)(\ell m)^{it}.
\]
Its variation is \(O_C((\log x)^B)\), uniformly in \(\ell\).

By the supplied support premise, every free \(\ell\) is \(<U^{1/4}\), so there are at most \(U^{1/4}\) such \(\ell\). Consequently the total progression error is
\[
\ll U^{1/4}(\log x)^B.
\]
Since \(U\ge x^{2\zeta}\),
\[
U^{1/4}(\log x)^B
\ll_{A,\zeta,B}U(\log x)^{-A}.
\]
The supplied absolute Brun-gap error is inherited by both the primitive residue sum and the normalized coprime mean, since \(\varphi(q)^{-1}\le1\). Therefore the \(e=1\) no-\(k\) estimate holds uniformly in all \(q\).

The author’s alternative count
\[
A_{(q)}(y)=\frac{\varphi(q)}q(y-\inf J)+O(\tau(q))
\]
is also correct and gives
\[
O\!\left(1+\frac{\tau(q)}{\varphi(q)}\right)
(1+\operatorname{Var}H).
\]
It is sufficient after restricting to small \(q\), but (3.2) is stronger.

---

## 4. Möbius branch: no \(\tau(q)\) loss

Assume the supplied uniform circle estimate
\[
\sup_{\theta\in\mathbb R}
\left|\sum_{m\le Y}\mu(m)e(m\theta)\right|
\ll_E \frac{Y}{(\log(2Y))^E}
\tag{4.1}
\]
for every \(E>0\), ineffectively.

### 4.1 Weighted short intervals

Let \(J=[L,R]\cap\mathbb Z\), with \(L\ge3\). Abel summation applied to (4.1) gives
\[
\left|
\sum_{m\in J}\mu(m)e(m\theta)H(m)
\right|
\ll_E
\frac{R}{(\log(2L))^E}
\left(1+\operatorname{Var}_J(H)\right).
\tag{4.2}
\]
This is uniform in the interval endpoints. In particular, no lower bound on \(R-L\) is needed.

For any residue \(a\bmod q\),
\[
\mathbf 1_{m\equiv a\pmod q}
=
\frac1q\sum_{r=0}^{q-1}
e\!\left(\frac{r(m-a)}q\right).
\]
The Fourier coefficients have total \(\ell^1\)-norm exactly \(1\). Hence (4.2) gives
\[
\boxed{
\left|
\sum_{\substack{m\in J\\m\equiv a\pmod q}}
\mu(m)H(m)
\right|
\ll_E
\frac{R}{(\log(2L))^E}
\left(1+\operatorname{Var}_J(H)\right),
}
\tag{4.3}
\]
uniformly in \(q,a,J\). No factor \(q\) or \(\tau(q)\) appears.

Applying (2.1) to (4.3),
\[
\left|
\frac1{\varphi(q)}
\sum_{\substack{m\in J\\(m,q)=1}}\mu(m)H(m)
\right|
\ll_E
\frac{R}{(\log(2L))^E}
\left(1+\operatorname{Var}_J(H)\right).
\tag{4.4}
\]
Thus the primitive residue sum and the normalized coprime mean have the same uniform bound. The \(r=0\) additive component has not been substituted for the coprime mean.

### 4.2 Retained convolution terms

For a retained pair \((\ell,w)\), put
\[
D=\ell w.
\]
By the supplied retained-scale premise,
\[
D\le U^{7/16},\qquad
J_D\subset[U/D,2U/D],\qquad
\inf J_D\ge U^{9/16}.
\]
If \((D,q)>1\), both
\[
Dm\equiv b\pmod q
\quad\text{and}\quad
(Dm,q)=1
\]
are impossible, exactly as in the \(e=1\) case.

If \((D,q)=1\), let \(a\equiv D^{-1}b\pmod q\). Then \(a\) is primitive, and
\[
Dm\equiv b\pmod q\iff m\equiv a\pmod q,
\qquad
(Dm,q)=1\iff(m,q)=1.
\]
Using (4.3)–(4.4), the variation bound for \(H_D\), and
\[
\log(U^{9/16})\ge \frac{9}{16}\log U
\ge \frac{9\zeta}{8}\log x,
\]
gives, uniformly in \(q,b\),
\[
\left|
\sum_{\substack{m\in J_D\\Dm\equiv b\pmod q}}
\mu(m)H_D(m)
-\frac1{\varphi(q)}
\sum_{\substack{m\in J_D\\(Dm,q)=1}}
\mu(m)H_D(m)
\right|
\ll_{E,\zeta,C}
\frac{U}{D}(\log x)^{B-E}.
\tag{4.5}
\]

### 4.3 Reciprocal mass

The positive reciprocal mass over all possible retained pairs is bounded by
\[
\begin{aligned}
\sum_{\ell}
\frac1\ell
\sum_{\operatorname{rad}(w)\mid\ell}\frac1w
&=
\sum_{\ell}\frac1\ell
\prod_{p\mid\ell}(1-p^{-1})^{-1}\\
&\le
\prod_{p\le z}
\left(1+\frac1p(1-p^{-1})^{-1}\right)\\
&=
\prod_{p\le z}(1-p^{-1})^{-1}\\
&\ll\log z\ll\log x.
\end{aligned}
\tag{4.6}
\]
Indeed,
\[
\log\prod_{p\le z}(1-p^{-1})^{-1}
=
\sum_{p\le z}\left(\frac1p+O(p^{-2})\right)
\le\log\log z+O(1).
\]
The restriction \(\omega(\ell)\le h\) only decreases the positive sum. Thus (4.6) is valid without even using the retained \(w\)-cutoff.

Summing (4.5) therefore gives
\[
\ll_{E,\zeta,C}
U(\log x)^{B+1-E}.
\]
Choosing
\[
\boxed{E=A+B+2}
\]
is sufficient. The supplied aggregate convolution tail contributes
\[
U^{29/32}(\log U)^4
\ll_{A,\zeta}U(\log x)^{-A},
\]
and the supplied absolute Brun gap contributes the same logarithmic order. Both survive the primitive test and the normalized mean because they are absolute physical-interval errors and \(\varphi(q)^{-1}\le1\).

Hence the Möbius no-\(k\) estimate holds uniformly in all \(q\), with no \(\tau(q)\) loss.

### 4.4 Audit of the author’s divisor-inclusion route

The identity
\[
\mathbf 1_{(m,q)=1}=\sum_{d\mid(q,m)}\mu(d)
\]
does produce a factor \(\tau(q)\), but the author applies it only for
\[
q\le(\log x)^K.
\]
There,
\[
\frac{\tau(q)}{\varphi(q)}\le q\le(\log x)^K,
\]
so the loss is absorbable by choosing, for example,
\[
E=A+B+K+2.
\]
For larger \(q\), the author switches to the direct one-bounded estimate. Thus that route is also valid; its \(\tau(q)\) loss is not uniform in the final result.

---

## 5. Direct large-\(q\) check

Although the reduced-residue argument above already handles every \(q\), the source’s large-\(q\) fallback is also correct.

Since \(|\alpha(n)|\le1\),
\[
\left|
\sum_{\substack{n\in I\\n\equiv b\pmod q}}\alpha(n)
\right|
\le \frac Uq+1,
\tag{5.1}
\]
and
\[
\left|
\frac1{\varphi(q)}
\sum_{\substack{n\in I\\(n,q)=1}}\alpha(n)
\right|
\le \frac{U+1}{\varphi(q)}.
\tag{5.2}
\]

For arbitrary \(q\ge2\),
\[
\begin{aligned}
\log\frac q{\varphi(q)}
&=\sum_{p\mid q}-\log(1-p^{-1})\\
&\le\sum_{p\mid q}\frac1{p-1}\\
&\le2\sum_{p\mid q}\frac1p\\
&\le2\log\log(3q)+O(1),
\end{aligned}
\]
so
\[
\frac q{\varphi(q)}\ll(\log(3q))^2.
\tag{5.3}
\]
This is valid even for extremely large \(q\).

Let \(Q=(\log x)^K\), with any fixed \(K>A+2\), for example \(K=A+3\). For sufficiently large \(x\), the function
\[
q\longmapsto \frac{(\log(3q))^2}{q}
\]
is decreasing for \(q\ge Q\). Therefore, uniformly for every \(q\ge Q\),
\[
\frac{(\log(3q))^2}{q}
\ll_A
\frac{K^2(\log\log x)^2}{(\log x)^K}
\ll_A(\log x)^{-A}.
\]
Thus
\[
\frac Uq+\frac U{\varphi(q)}
\ll_A U(\log x)^{-A}.
\]
The endpoint terms satisfy
\[
1+\frac1{\varphi(q)}
\le2
\ll_{A,\zeta}U(\log x)^{-A},
\]
because \(U\ge x^{2\zeta}\). This verifies the endpoint \(1\) and the arbitrarily-huge-\(q\) case.

---

## 6. Insertion of \((n,k)=1\)

Let the preceding estimate be applied before imposing \((n,k)=1\):
\[
\left|
\sum_{\substack{n\in I\\n\equiv b\pmod q}}\alpha(n)
-\frac1{\varphi(q)}
\sum_{\substack{n\in I\\(n,q)=1}}\alpha(n)
\right|
\ll_A U(\log x)^{-A}.
\tag{6.1}
\]

If \(n\) is \(z\)-rough and \((n,k)>1\), then some prime \(p\mid k\) also divides \(n\), and necessarily \(p>z\). Hence
\[
\begin{aligned}
\sum_{\substack{n\in I\\P^-(n)>z\\(n,k)>1}}|\alpha(n)|
&\le
\sum_{\substack{p\mid k\\p>z}}
\#\{n\in I:p\mid n\}\\
&\le
\sum_{\substack{p\mid k\\p>z}}
\left(\frac Up+1\right)\\
&\le
\left(\frac Uz+1\right)\omega(k).
\end{aligned}
\tag{6.2}
\]
No assumption that \(k\le U\), or that \(k\) has only a bounded number of prime factors, has been made.

The same estimate applies to the normalized coprime mean, with an additional factor \(1/\varphi(q)\le1\). Therefore the total insertion error is at most
\[
\boxed{
2\left(\frac Uz+1\right)\omega(k).
}
\tag{6.3}
\]

Now
\[
z^{-1}\le x^{-1/(\log\log x)^3}
\ll_A(\log x)^{-A},
\]
and
\[
U^{-1}\le x^{-2\zeta}
\ll_{A,\zeta}(\log x)^{-A}.
\]
Thus
\[
\frac Uz+1
=U\left(\frac1z+\frac1U\right)
\ll_{A,\zeta}U(\log x)^{-A}.
\]
Since
\[
\omega(k)\le\tau(k)
\]
for every \(k\ge1\), including \(k=1\), (6.1) and (6.3) give
\[
\boxed{
\left|
\sum_{\substack{n\equiv b\pmod q\\(n,k)=1}}\alpha(n)
-\frac1{\varphi(q)}
\sum_{(n,kq)=1}\alpha(n)
\right|
\le C_A\,U\,\tau(k)\,(\log x)^{-A}.
}
\tag{6.4}
\]

The exponent is exactly
\[
\boxed{C_0=1},
\]
independently of \(A\).

---

## 7. Quantifiers and constants

For every fixed \(A>0\), there are \(x_0\) and \(C_A\) such that (6.4) holds for all admissible \(x\ge x_0\), all intervals \(I\subset[U,2U]\), all \(q,k\ge1\), and all primitive \(b\bmod q\).

The constant may depend on
\[
A,\ \zeta,\ B,\ C,
\]
and the fixed chart data. It does not depend on
\[
q,\ k,\ b,\ I,\ U,\ z,\ g,\ t,
\]
or any later global residue.

In the reduced-residue proof, the Möbius circle input is requested with
\[
E=A+B+2.
\]
If one instead follows the author’s divisor-inclusion route, one may take any fixed small-\(q\) cutoff exponent \(K>A+2\) and then
\[
E=A+B+K+2.
\]

The Möbius constant is **ineffective**, because the supplied Green–Tao circle constant is ineffective. No GRH is used. The \(e=1\) argument in Sections 3–5 is elementary and effective, subject to the effectiveness of the separately checked truncation premises.

## Final classification

- **Sections 3–5:** verified.
- **Final local SW consumer:** conditional PASS, with \(C_0=1\).
- **Conditional input:** the explicitly supplied Brun/support/convolution/tail/retained-scale estimates and the supplied uniform circle bound.
- **Not certified here:** Section 2.2, including the Rankin exponent issue.
- **Scope:** this proves only the local auxiliary-coprimality estimate. Its use in the medium-slot convolution is precisely the replacement of a local primitive progression sum by its normalized coprime mean. It yields no new global Goldbach exponent by itself.
