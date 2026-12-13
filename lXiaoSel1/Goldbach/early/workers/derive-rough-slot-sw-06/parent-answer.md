## Verdict

Yes—under the stated bounded-variation hypothesis and using the supplied Green–Tao circle specialization, the displayed local auxiliary-coprimality estimate can be proved with

\[
C_0=1.
\]

The claimed intermediate exponents are also recoverable:

- the Brun insertion has error \(O_A(U(\log x)^{-A})\);
- the Möbius convolution tail is
  \[
  O\!\left(V_\ell^{7/8}\tau(\ell)^2\right)
  \]
  for fixed \(\ell\), and
  \[
  O\!\left(U^{29/32}(\log U)^3\right)
  \]
  after summing over all free \(\ell\), hence certainly within the claimed
  \(U^{29/32}(\log U)^4\);
- the smallest remaining inner variable is at least \(U^{9/16}\).

There is one implication that must not be left implicit: the principal additive Fourier component is not the normalized coprime mean. The latter has to be treated separately, for example by Möbius inclusion over divisors of \(q\). That argument is supplied below. Thus this is a missing line in a compressed proof, not a failure of the local lemma.

The Möbius branch is ineffective because the supplied Green–Tao bound is ineffective. No GRH is used. The \(e=1\) branch is elementary.

---

# Uniform statement

Fix \(\zeta>0\), \(B,C\ge 0\). For every \(A>0\), there are \(x_0\) and \(C_A\) such that the following holds.

Let \(x\ge x_0\), and suppose

\[
x^{2\zeta}\le U\le x^{1/3+\zeta/2},
\qquad
x^{1/(\log\log x)^3}\le z\le x^{2/(\log\log x)^3}.
\]

Let \(I\) be any real subinterval of \([U,2U]\). Let

\[
\alpha(n)=e(n)\mathbf 1_I(n)\mathbf 1_{P^-(n)>z}g(n)n^{it},
\qquad e=1\ \text{or}\ \mu,
\]

where

\[
|g|\le 1,\qquad
\operatorname{Var}_{[U,2U]}(g)+|t|
 \le C(\log x)^B.
\]

Then, for every \(q,k\ge1\) and every \(b\) with \((b,q)=1\),

\[
\left|
\sum_{\substack{n\equiv b\pmod q\\(n,k)=1}}\alpha(n)
-\frac1{\varphi(q)}
\sum_{(n,kq)=1}\alpha(n)
\right|
\le
C_A U\,\tau(k)\,(\log x)^{-A}.
\]

The constant \(C_A\) may depend on \(A,\zeta,B,C\) and fixed chart data, but not on \(q,k,b,I,U,z,g,t\), or any later global residue. For the Möbius branch it is ineffective.

---

# 1. Signed Brun insertion

Put

\[
L=\log\log x,\qquad
h=2\lfloor L^2\rfloor,
\]

so \(h\) is even. Define

\[
\mathcal E_h(z)=
\left\{\ell\ge1:
\ell\ \text{squarefree},\
p\mid\ell\Rightarrow p\le z,\
\omega(\ell)\le h
\right\},
\]

and

\[
S_h(n)=
\sum_{\substack{\ell\in\mathcal E_h(z)\\\ell\mid n}}\mu(\ell).
\]

This is a signed Bonferroni truncation, not a positive sieve upper or lower bound.

## 1.1 Exact pointwise error

Let

\[
r=\#\{p\le z:p\mid n\}.
\]

Then

\[
S_h(n)=\sum_{j=0}^{\min(h,r)}(-1)^j\binom rj.
\]

Thus:

- if \(r=0\), then \(S_h(n)=1\);
- if \(1\le r\le h\), then \(S_h(n)=0\);
- if \(r>h\), the alternating-binomial identity gives
  \[
  S_h(n)=(-1)^h\binom{r-1}{h}
       =\binom{r-1}{h},
  \]
  since \(h\) is even.

Therefore

\[
S_h(n)-\mathbf 1_{P^-(n)>z}
=
\binom{r-1}{h}\mathbf 1_{r>h}\ge0.
\]

Moreover,

\[
\binom{r-1}{h}
=\frac{h+1}{r}\binom r{h+1}
\le \binom r{h+1}.
\]

The last binomial counts squarefree divisors \(d\mid n\) having exactly \(h+1\) prime factors, all at most \(z\). Hence

\[
\left|
S_h(n)-\mathbf 1_{P^-(n)>z}
\right|
\le
\sum_{\substack{d\mid n\\d\ \mathrm{squarefree}\\
p\mid d\Rightarrow p\le z\\\omega(d)=h+1}}1.
\]

This is an absolute estimate. No squeezing of a signed \(\mu\)-weight between positive weights is involved.

## 1.2 Support and the counting \(+1\)

Every such \(d\) satisfies

\[
d\le z^{h+1}.
\]

The local-scale assumptions imply, for sufficiently large \(x\),

\[
\log z^{h+1}
\le
(2L^2+1)\frac{2\log x}{L^3}
=
\left(\frac4L+\frac2{L^3}\right)\log x,
\]

whereas

\[
\log U^{1/4}\ge \frac{\zeta}{2}\log x.
\]

Since \(\zeta>0\) is fixed before \(x\to\infty\),

\[
z^{h+1}<U^{1/4}
\]

for all sufficiently large \(x\).

For an arbitrary interval \(I\subset[U,2U]\), the number of multiples of \(d\) in \(I\) is at most

\[
\frac Ud+1.
\]

The support bound gives \(d<U^{1/4}\), so \(U/d>1\), and therefore

\[
\frac Ud+1\le \frac{2U}{d}.
\]

Thus the \(+1\) is harmless here; it is not discarded.

## 1.3 Factorial estimate

Summing the preceding pointwise error over \(I\),

\[
\begin{aligned}
\sum_{n\in I}
\left|S_h(n)-\mathbf 1_{P^-(n)>z}\right|
&\le
2U
\sum_{\substack{d\ \mathrm{squarefree}\\
p\mid d\Rightarrow p\le z\\
\omega(d)=h+1}}\frac1d\\
&\le
\frac{2U}{(h+1)!}
\left(\sum_{p\le z}\frac1p\right)^{h+1}.
\end{aligned}
\]

Using

\[
\sum_{p\le z}\frac1p\le \log\log z+O(1)\le L+O(1)
\]

and

\[
(h+1)!\ge \left(\frac{h+1}{e}\right)^{h+1},
\]

we obtain

\[
\sum_{n\in I}
\left|S_h(n)-\mathbf 1_{P^-(n)>z}\right|
\le
2U
\left(\frac{e(L+O(1))}{h+1}\right)^{h+1}.
\]

Since \(h=2\lfloor L^2\rfloor\), the right side is

\[
O\!\left(U\left(\frac{C}{L}\right)^{2L^2}\right),
\]

which is smaller than \(U(\log x)^{-A}\) for every fixed \(A\). Therefore

\[
\boxed{
\sum_{n\in I}
\left|S_h(n)-\mathbf 1_{P^-(n)>z}\right|
\ll_A U(\log x)^{-A}.
}
\]

The same bound applies after multiplication by \(e(n)g(n)n^{it}\), because that factor has modulus at most \(1\).

## 1.4 Strict versus non-strict cutoff

The exact convention corresponding to \(P^-(n)>z\) is to sieve by primes \(p\le z\). If the source instead uses \(p<z\), the two indicators differ only when \(z\) itself is prime and \(z\mid n\). The total discrepancy is at most

\[
\frac Uz+1.
\]

The lower bound on \(z\) gives

\[
z^{-1}\le x^{-1/L^3}\ll_A(\log x)^{-A},
\]

and \(1\ll_A U(\log x)^{-A}\). Thus even the wrong convention is repairable by a harmless \(O_A(U(\log x)^{-A})\) term. Using \(p\le z\) makes the identity exact.

---

# 2. The Möbius convolution

For squarefree \(\ell\) and \(n=\ell v\),

\[
\mu(n)=\mu(\ell v)
=\mu(\ell)\mu(v)\mathbf 1_{(v,\ell)=1}.
\]

The exact identity used is

\[
\mu(v)\mathbf 1_{(v,\ell)=1}
=
\sum_{\substack{w\mid v\\p\mid w\Rightarrow p\mid\ell}}
\mu(v/w).
\tag{2.1}
\]

This permits arbitrary powers in \(w\).

## 2.1 Verification prime by prime

At a prime \(p\mid\ell\), if \(p^a\Vert v\), the local sum in (2.1) is

\[
\sum_{j=0}^{a}\mu(p^{a-j})
=\mu(p^a)+\mu(p^{a-1}),
\]

with only the exponents \(a-j=0,1\) contributing. It is \(1\) for \(a=0\) and \(0\) for every \(a\ge1\).

At \(p\nmid\ell\), only \(w\)'s exponent \(0\) is permitted, so the local factor is \(\mu(p^a)\). These are exactly the local factors of
\(\mu(v)\mathbf 1_{(v,\ell)=1}\). Thus (2.1) is exact, including the edge case where \(v\) contains \(p^e\) for \(p\mid\ell\).

Multiplying the Brun expansion by \(\mu(n)\), writing \(n=\ell v\), gives

\[
\mu(n)S_h(n)
=
\sum_{\ell\in\mathcal E_h(z)}
\sum_{\substack{w\mid v\\p\mid w\Rightarrow p\mid\ell}}
\mu(v/w).
\]

Writing \(v=wm\), this becomes

\[
\mu(n)S_h(n)
=
\sum_{\ell\in\mathcal E_h(z)}
\sum_{\substack{w\ge1\\\operatorname{rad}(w)\mid\ell}}
\mu(m)\mathbf 1_{\ell wm=n}.
\tag{2.2}
\]

No restriction on powers of primes in \(w\) has been inserted.

## 2.2 The \(w\)-tail for fixed \(\ell\)

Put

\[
V_\ell=\frac U\ell,\qquad
Y_\ell=V_\ell^{1/4}.
\]

For fixed \(\ell,w\), the number of \(m\) with \(\ell wm\in I\) is at most

\[
\frac{V_\ell}{w}+1.
\]

Also \(w\le 2V_\ell\) whenever such an \(m\) exists. Therefore the absolute contribution of \(w>Y_\ell\) is at most

\[
R_\ell
\le
V_\ell
\sum_{\substack{w>Y_\ell\\\operatorname{rad}(w)\mid\ell}}\frac1w
+
\sum_{\substack{Y_\ell<w\le2V_\ell\\
\operatorname{rad}(w)\mid\ell}}1.
\tag{2.3}
\]

For the first sum, Rankin's trick with exponent \(1/2\) gives

\[
\sum_{\substack{w>Y_\ell\\\operatorname{rad}(w)\mid\ell}}\frac1w
\le
Y_\ell^{-1/2}
\prod_{p\mid\ell}(1-p^{-3/2})^{-1}.
\]

For the second,

\[
\sum_{\substack{Y_\ell<w\le2V_\ell\\
\operatorname{rad}(w)\mid\ell}}1
\le
(2V_\ell)^{1/2}
\prod_{p\mid\ell}(1-p^{-1/2})^{-1}.
\]

For every prime, including \(p=2\),

\[
(1-p^{-3/2})^{-1}<4,\qquad
(1-p^{-1/2})^{-1}<4.
\]

Since \(\ell\) is squarefree,

\[
4^{\omega(\ell)}=\tau(\ell)^2.
\]

Consequently,

\[
R_\ell
\ll
V_\ell Y_\ell^{-1/2}\tau(\ell)^2
+
V_\ell^{1/2}\tau(\ell)^2
\ll
V_\ell^{7/8}\tau(\ell)^2.
\]

Thus the source's fixed-\(\ell\) rate is correct:

\[
\boxed{R_\ell\ll V_\ell^{7/8}\tau(\ell)^2.}
\]

No exceptional small-prime factor is missing.

## 2.3 Summing over all free \(\ell\)

Every \(\ell\in\mathcal E_h(z)\) satisfies

\[
\ell\le z^h<U^{1/4}.
\]

Therefore

\[
\sum_{\ell\in\mathcal E_h(z)}R_\ell
\ll
U^{7/8}
\sum_{\ell\le U^{1/4}}
\tau(\ell)^2\ell^{-7/8}.
\]

From

\[
\sum_{n\le X}\tau(n)^2\ll X(\log(2X))^3,
\]

partial summation or a dyadic decomposition gives

\[
\sum_{n\le X}\tau(n)^2n^{-7/8}
\ll
X^{1/8}(\log(2X))^3.
\]

Taking \(X=U^{1/4}\),

\[
\sum_{\ell\in\mathcal E_h(z)}R_\ell
\ll
U^{7/8}U^{1/32}(\log U)^3
=
U^{29/32}(\log U)^3.
\]

Hence, certainly,

\[
\boxed{
\sum_{\ell}R_\ell
\ll U^{29/32}(\log U)^4.
}
\]

Since \(U\ge x^{2\zeta}\),

\[
U^{29/32}(\log U)^4
\ll_A U(\log x)^{-A}.
\]

Thus the complete convolution tail is negligible at the requested logarithmic scale.

---

# 3. Unrough estimates for the retained terms

For the retained part,

\[
w\le V_\ell^{1/4}.
\]

Since \(\ell<U^{1/4}\),

\[
\ell w
\le
\ell\left(\frac U\ell\right)^{1/4}
=
U^{1/4}\ell^{3/4}
\le
U^{1/4}U^{3/16}
=
U^{7/16}.
\]

Thus every \(m\) with \(\ell wm\in[U,2U]\) satisfies

\[
m\ge \frac U{\ell w}\ge U^{9/16}.
\]

This recovers the claimed smallest inner scale.

For \(D=\ell w\), define

\[
H_D(y)=g(Dy)(Dy)^{it}.
\]

On every interval whose image lies in \([U,2U]\),

\[
\operatorname{Var}(H_D)
\le
\operatorname{Var}(g)+|t|\log 2
\ll_C(\log x)^B.
\tag{3.1}
\]

This is the only place the variation hypothesis is used.

## 3.1 The elementary \(e=1\) progression lemma

For any interval \(J\), any bounded-variation \(H\), and any primitive residue \(a\bmod q\),

\[
\sum_{\substack{m\in J\\m\equiv a(q)}}H(m)
-
\frac1{\varphi(q)}
\sum_{\substack{m\in J\\(m,q)=1}}H(m)
\ll
\left(1+\frac{\tau(q)}{\varphi(q)}\right)
\left(1+\operatorname{Var}_J(H)\right).
\tag{3.2}
\]

Indeed, the counting functions satisfy

\[
A_a(y)=\frac{y-\inf J}{q}+O(1)
\]

and, by inclusion-exclusion,

\[
A_{(q)}(y)
=
\frac{\varphi(q)}q(y-\inf J)+O(\tau(q)).
\]

Thus

\[
A_a(y)-\frac1{\varphi(q)}A_{(q)}(y)
=
O\!\left(1+\frac{\tau(q)}{\varphi(q)}\right),
\]

uniformly in the endpoints. Discrete Stieltjes integration against \(H\) gives (3.2). Closed versus half-open intervals change the bound by an absolute \(O(1)\).

For fixed \(\ell\), put \(D=\ell\). If \((\ell,q)>1\), then no \(\ell m\) can be congruent to a primitive residue modulo \(q\), and no \(\ell m\) is coprime to \(q\); both terms are exactly zero. If \((\ell,q)=1\), (3.2) applies to \(H_\ell\).

There are at most \(z^h<U^{1/4}\) free \(\ell\). Therefore, for \(q\le(\log x)^K\), the total error of the finite \(e=1\) expansion is

\[
\ll
U^{1/4}(\log x)^{B+K},
\]

which is \(O_A(U(\log x)^{-A})\).

## 3.2 The supplied Green–Tao circle input

The supplied theorem specializes to

\[
\sup_{\theta\in\mathbb R}
\left|\sum_{n\le Y}\mu(n)e(n\theta)\right|
\ll_E
\frac{Y}{(\log(2Y))^E}
\tag{3.3}
\]

for every \(E>0\), ineffectively. This follows by taking the fixed rational circle and the Lipschitz functions \(\cos(2\pi x)\), \(\sin(2\pi x)\).

For any interval \(J=[L,R]\), \(L\ge2\), and any bounded-variation \(H\), partial summation gives

\[
\left|
\sum_{m\in J}\mu(m)e(m\theta)H(m)
\right|
\ll_E
\frac{R}{(\log(2L))^E}
\left(1+\operatorname{Var}_J(H)\right).
\tag{3.4}
\]

The finite Fourier expansion

\[
\mathbf 1_{m\equiv a(q)}
=
\frac1q\sum_{r=0}^{q-1}e\!\left(\frac{r(m-a)}q\right)
\]

has \(q\) terms, but the factor \(1/q\) cancels their number. Hence

\[
\left|
\sum_{\substack{m\in J\\m\equiv a(q)}}\mu(m)H(m)
\right|
\ll_E
\frac{R}{(\log(2L))^E}
\left(1+\operatorname{Var}_J(H)\right).
\tag{3.5}
\]

This is uniform in \(q,a\), and the interval endpoints.

For the normalized coprime mean, use

\[
\mathbf 1_{(m,q)=1}
=
\sum_{d\mid(q,m)}\mu(d).
\]

Thus

\[
\sum_{\substack{m\in J\\(m,q)=1}}\mu(m)H(m)
=
\sum_{d\mid q}\mu(d)
\sum_{\substack{m\in J\\m\equiv0(d)}}\mu(m)H(m).
\]

Applying (3.5) to every residue class \(0\bmod d\) gives

\[
\left|
\sum_{\substack{m\in J\\(m,q)=1}}\mu(m)H(m)
\right|
\ll_E
\tau(q)
\frac{R}{(\log(2L))^E}
\left(1+\operatorname{Var}_J(H)\right).
\tag{3.6}
\]

This is the necessary distinction between the principal Fourier component and the coprime mean. The \(r=0\) Fourier component is \(q^{-1}\sum H\mu\), not
\(\varphi(q)^{-1}\sum_{(m,q)=1}H\mu\); (3.6) proves the latter separately.

## 3.3 Applying the circle estimate to every \(\ell,w\)

For the retained pair \((\ell,w)\), let \(D=\ell w\). If \((D,q)>1\), both the primitive residue contribution and the coprime mean vanish exactly. If \((D,q)=1\), multiplication by \(D^{-1}\bmod q\) converts the primitive residue test for \(Dm\) into a primitive residue test for \(m\), and

\[
(Dm,q)=1\iff(m,q)=1.
\]

The inner interval has lower endpoint at least \(U^{9/16}\). Since

\[
\log U\ge 2\zeta\log x,
\]

its logarithm is bounded below by a positive constant times \(\log x\). By (3.1), (3.5), and (3.6),

\[
\begin{aligned}
&\left|
\sum_{\substack{m\in J_D\\Dm\equiv b(q)}}\mu(m)H_D(m)
-\frac1{\varphi(q)}
\sum_{\substack{m\in J_D\\(Dm,q)=1}}\mu(m)H_D(m)
\right|\\
&\qquad\ll_E
\frac{U}{D}
(\log x)^{B-E}
\left(1+\frac{\tau(q)}{\varphi(q)}\right).
\end{aligned}
\tag{3.7}
\]

For \(q\le(\log x)^K\), one may use
\(\tau(q)/\varphi(q)\le q\le(\log x)^K\).

The reciprocal sum over all retained \(\ell,w\) is bounded without using the cutoff:

\[
\begin{aligned}
\sum_{\ell\in\mathcal E_h(z)}
\frac1\ell
\sum_{\operatorname{rad}(w)\mid\ell}\frac1w
&=
\sum_{\ell\in\mathcal E_h(z)}
\frac1\ell
\prod_{p\mid\ell}(1-p^{-1})^{-1}\\
&\le
\prod_{p\le z}
\left(1+\frac1{p-1}\right)\\
&=
\prod_{p\le z}(1-p^{-1})^{-1}\\
&\ll \log z\ll\log x.
\end{aligned}
\tag{3.8}
\]

Thus, if \(E\ge A+B+K+2\), summing (3.7) gives

\[
O_A\!\left(U(\log x)^{-A}\right).
\]

More explicitly, one can take, for example,

\[
K=A+B+10,\qquad E=A+B+K+4.
\]

Thus the Green–Tao input is requested with \(A+B+O(1)\) additional logarithmic accuracy: \(B\) pays for bounded variation, and the remaining powers pay for the divisor and Euler-product losses.

Combining this with the convolution tail and the Brun insertion proves, for all small \(q\),

\[
\left|
\sum_{\substack{n\in I\\n\equiv b(q)}}\alpha(n)
-\frac1{\varphi(q)}
\sum_{\substack{n\in I\\(n,q)=1}}\alpha(n)
\right|
\ll_A U(\log x)^{-A}.
\tag{3.9}
\]

Here the same absolute Brun and convolution-tail estimates apply to the normalized mean, since \(1/\varphi(q)\le1\).

---

# 4. Large \(q\)

Let \(q>(\log x)^K\). Directly,

\[
\left|
\sum_{\substack{n\in I\\n\equiv b(q)}}\alpha(n)
\right|
\le \frac Uq+1,
\]

and

\[
\left|
\frac1{\varphi(q)}
\sum_{\substack{n\in I\\(n,q)=1}}\alpha(n)
\right|
\le \frac{U+1}{\varphi(q)}.
\]

The elementary bound

\[
\frac q{\varphi(q)}
=
\prod_{p\mid q}(1-p^{-1})^{-1}
\ll (\log(3q))^2
\]

follows from

\[
\sum_{p\mid q}\frac1{p-1}
\le 2\sum_{p\mid q}\frac1p
\le 2\sum_{p\le q}\frac1p
\le 2\log\log q+O(1).
\]

For \(q\ge(\log x)^K\), with \(K\) as above,

\[
\frac{(\log(3q))^2}{q}
\ll
\frac{K^2(\log\log x)^2}{(\log x)^K}
\ll_A(\log x)^{-A}.
\]

Therefore

\[
\frac Uq+\frac U{\varphi(q)}
\ll_A U(\log x)^{-A}.
\]

The endpoint terms satisfy

\[
1+\frac1{\varphi(q)}
\ll_A U(\log x)^{-A}
\]

because \(U\ge x^{2\zeta}\). Hence (3.9) holds for every \(q\ge1\), uniformly in \(q\) and in the endpoints of \(I\).

---

# 5. Insertion of \((n,k)=1\)

Let \(\alpha_0(n)=\alpha(n)\) be the rough sequence before auxiliary coprimality. From (3.9),

\[
\left|
\sum_{\substack{n\in I\\n\equiv b(q)}}\alpha_0(n)
-\frac1{\varphi(q)}
\sum_{\substack{n\in I\\(n,q)=1}}\alpha_0(n)
\right|
\ll_A U(\log x)^{-A}.
\tag{5.1}
\]

Now compare with the \((n,k)=1\) restrictions.

If \(n\) is \(z\)-rough and \((n,k)>1\), then some prime \(p\mid k\) divides \(n\). Necessarily \(p>z\). Hence, by the union bound,

\[
\sum_{\substack{n\in I\\P^-(n)>z\\(n,k)>1}}|\alpha(n)|
\le
\sum_{\substack{p\mid k\\p>z}}
\left(\frac Up+1\right)
\le
\left(\frac Uz+1\right)\omega(k).
\tag{5.2}
\]

No variation estimate is needed here: \(|g(n)n^{it}|\le1\). The same bound applies to the normalized coprime mean, with an additional factor \(1/\varphi(q)\le1\). Therefore

\[
\begin{aligned}
&\left|
\sum_{\substack{n\equiv b(q)\\(n,k)=1}}\alpha(n)
-\frac1{\varphi(q)}
\sum_{(n,kq)=1}\alpha(n)
\right|\\
&\qquad\le
\text{error in (5.1)}
+
2\left(\frac Uz+1\right)\omega(k).
\end{aligned}
\tag{5.3}
\]

The lower bounds on \(U,z\) give

\[
\frac1z\le x^{-1/(\log\log x)^3}\ll_A(\log x)^{-A},
\qquad
\frac1U\ll_A(\log x)^{-A}.
\]

Thus

\[
\frac Uz+1\ll_A U(\log x)^{-A}.
\]

Finally,

\[
\omega(k)\le\tau(k)
\]

for every \(k\ge1\). Consequently,

\[
\boxed{
\left|
\sum_{\substack{n\equiv b(q)\\(n,k)=1}}\alpha(n)
-\frac1{\varphi(q)}
\sum_{(n,kq)=1}\alpha(n)
\right|
\le C_A U\tau(k)(\log x)^{-A}.
}
\]

The exponent is exactly

\[
\boxed{C_0=1,}
\]

independently of \(A\).

---

# 6. Edge cases

1. **A prime power in \(w\).**  
   If \(p\mid\ell\) and \(p^e\mid v\), the identity
   \[
   \sum_{j=0}^{e}\mu(p^{e-j})=0\qquad(e\ge1)
   \]
   shows that the unrestricted prime powers in \(w\) are essential. The Euler products in the tail estimate include all of them.

2. **\(q\) shares a factor with \(\ell\) or \(\ell w\).**  
   If \((D,q)>1\), then \(Dm\equiv b\pmod q\) has no solution when \((b,q)=1\), and \((Dm,q)>1\) for every \(m\). Both the absolute primitive residue term and normalized coprime term vanish exactly.

3. **Arbitrarily short \(I\).**  
   No estimate uses a lower bound on \(|I|\). Counting arguments use \(U/d+1\), Green–Tao is applied by subtracting two prefix bounds, and the large-\(q\) estimate includes the endpoint \(1\).

4. **\(k\) with many or very large prime factors.**  
   Roughness eliminates all \(p\mid k\) with \(p\le z\). For \(p>z\), the estimate uses only
   \[
   \#\{n\in I:p\mid n\}\le U/p+1.
   \]
   It remains valid even if \(k\) is much larger than \(U\) or has many prime factors. The only dependence is through \(\omega(k)\le\tau(k)\).

---

# 7. Audit classification

- **Exact displayed source bound:** proved, with \(C_0=1\).
- **Claimed intermediate rates:** recovered. No repaired power or logarithmic rate is required.
- **Strict/non-strict cutoff:** using \(p\le z\) is exact; using \(p<z\) adds only \(U/z+1\), which is harmless.
- **Principal component versus coprime mean:** these are not identical. The required implication is supplied by inclusion-exclusion over \(d\mid q\).
- **Conditional input:** the Möbius branch uses the supplied Green–Tao theorem. Without that input, the elementary estimates listed do not by themselves furnish the unrough Möbius saving. No GRH is involved.
- **Failure:** none under the stated bounded-variation condition. A merely bounded, arithmetically oscillatory \(g\) is not covered by this proof and is not licensed by the source hypothesis.
- **Effectivity:** the \(e=1\) branch is effective; the \(\mu\)-branch inherits the ineffective Green–Tao constant.

The conclusion enters the medium-slot convolution only at the point where the local factor's progression sum is replaced by its normalized coprime mean, with the convolution modulus and auxiliary modulus supplied by the surrounding arithmetic decomposition. A later global residue such as \(a=N\) may determine the primitive local class \(b\) by CRT, but it does not enter the local proof or its constant.

This verifies only the local auxiliary-coprimality lemma; no new Goldbach exponent follows from it alone.
