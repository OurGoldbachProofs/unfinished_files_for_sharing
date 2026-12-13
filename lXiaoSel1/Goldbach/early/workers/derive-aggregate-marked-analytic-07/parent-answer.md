## Decision

Under the GRH clause of ABL Theorem 2.1, the marked estimate (S) is provable. The essential point is to apply ABL only after the physical divisor \(q\mid h\) has been split as
\[
q=e q',\qquad p\mid e\Longrightarrow p\mid d,\qquad (q',d)=1,
\]
and to keep \(d'=\operatorname{lcm}(d,e)\) as the fixed ABL modulus. The power-size of \(d'\) is paid by the GRH version of Theorem 2.1, not by the logarithmic-modulus unconditional version.

The exact Vaughan identity then closes (AM), apart from an elementary rough-inclusion tail. No arbitrary Type II estimate is used.

The unconditional logarithmic-modulus form of Theorem 2.1 alone would leave the first unpaid step at the estimate for power-sized \(d'\). Thus the GRH clause is quantitatively essential here.

---

# 1. Fixed parameters

Let
\[
\Delta=\min\{\delta,\delta',1/20\},
\qquad
\eta=\rho=\nu=\frac{\Delta}{100}.
\]
For (AM), fix
\[
\kappa=\frac{\eta}{4},\qquad \epsilon=\frac{\eta}{4},
\]
so that
\[
2\kappa+\epsilon=\frac{3\eta}{4}<\eta.
\]

Choose \(L\) sufficiently large after the desired \(A,C_0\), and then choose a mesh exponent \(H_0\) sufficiently large after \(L\). All fixed-divisor-moment logarithms have exponents of the form \(2^j-1\); in particular, choosing
\[
L>A+2^{C_0+4}+O(1)
\]
is more than sufficient for the \(j>Q\) tail, while \(H_0\) is chosen larger than \(A+L+2^{C_0+4}+O(1)\). The remaining finite-interval errors have fixed power savings and therefore absorb these polylogarithms.

We use the elementary bound
\[
2^{\omega(N)}\le \tau(N)\ll_\nu x^\nu,
\qquad
\frac N{\phi(N)}\ll \log\log x.
\]
Thus no unquantified \(N^{o(1)}\) is being used.

---

# 2. Physical nonunit cases

If \((h,N)>1\), then \(b_h=0\), so
\[
w_h=\Lambda(N-h).
\]
Choose \(p\mid(h,N)\). Then \(p\mid N-h\). Hence \(\Lambda(N-h)\neq0\) implies
\[
N-h=p^a
\]
for that same prime \(p\mid N\). Since
\[
h\in(x/2,x],\qquad N=2x,
\]
we have
\[
N-h\in[x,3x/2),
\]
which contains at most one power of any fixed prime. Therefore the total number of such \(h\) is at most \(\omega(N)\ll W\).

For each such \(h\),
\[
\tau(h)\sum_{\substack{d\mid h\\d\le x^\eta}}\tau(d)^{C_0}
\le \tau(h)^{C_0+2}
\ll_{\nu'}x^{\nu'}
\]
with, say, \(\nu'=\nu\). Hence the complete nonunit contribution is
\[
\ll W^{L+3}x^\nu\ll_A \frac{x}{W^A}.
\]
This also handles every physical pair with
\[
(d'q',N)>1:
\]
then \(b_h=0\), and the same prime-power summation applies. No large-modulus main term is introduced.

---

# 3. Truncating the \(d\)-supported part of \(q\)

Let
\[
t^2=\prod_p p^{2\lfloor v_p(h)/2\rfloor}
\]
be the largest square divisor of \(h\). For a physical divisor \(q\mid h\), define
\[
e=\prod_{p\mid d}p^{v_p(q)},\qquad q'=q/e.
\]
Thus \(e\) is the full \(d\)-supported part of \(q\), not merely \((q,d)\), and
\[
(q',d)=1.
\]
For \(p\mid d\), write \(b=v_p(q)\), \(m=v_p(h)\). Since \(q\mid h\),
\[
b\le m\le 2\lfloor m/2\rfloor+1.
\]
Consequently
\[
e\le \operatorname{rad}(d)t^2.
\]
If
\[
t^2\le x^\rho,
\]
then
\[
e\le \operatorname{rad}(d)x^\rho
   \le d x^\rho
   \le x^{\eta+\rho},
\]
and therefore
\[
d'=\operatorname{lcm}(d,e)
   \le de
   \le x^{2\eta+\rho}.
\]
This remains valid for squareful \(d\); no squarefreeness of \(d\) is used.

The exceptional set \(t^2>x^\rho\) is negligible. Put \(K=C_0+3\). Since
\[
\sum_{\substack{d\mid h\\d\le x^\eta}}\tau(d)^{C_0}
\le \tau(h)^{C_0+1},
\]
the exceptional contribution is at most
\[
W^{L+2}
\sum_{\substack{h\in I\\t^2>x^\rho}}\tau(h)^K.
\]
If \(t^2\mid h\) with \(t>x^{\rho/2}\), write \(h=t^2m\). Then
\[
\tau(t^2m)^K\le \tau(t^2)^K\tau(m)^K
             \le \tau(t)^{2K}\tau(m)^K.
\]
The fixed divisor-moment estimate and partial summation give
\[
\sum_{t>x^{\rho/2}}
 \frac{\tau(t)^{2K}}{t^2}
 \ll_K x^{-\rho/2}W^{O_K}.
\]
Thus
\[
E_{\mathrm{sqpart}}
\ll W^{L+O_{C_0}}x^{1-\rho/2}
\ll_A \frac{x}{W^A}.
\]

---

# 4. The moving hyperbola

Partition \(I\) into intervals \(J=(\alpha,\beta]\) of length
\[
\Delta_0\asymp \frac{x}{W^{H_0}}.
\]
For \(h\in J\),
\[
\tau(h)
=
2\sum_{\substack{q\mid h\\q\le\sqrt{\alpha}}}1
+
2\sum_{\substack{q\mid h\\\sqrt{\alpha}<q\le\sqrt h}}1
-\mathbf 1_{h\text{ square}}.
\]

For a boundary divisor,
\[
q^2\le h<q^2+\Delta_0.
\]
For fixed physical \(d,q\), every such \(h\) is a multiple of
\[
\operatorname{lcm}(d,q),
\]
so the number of possible \(h\) is at most
\[
1+\frac{\Delta_0}{\operatorname{lcm}(d,q)}.
\]
Hence the total moving-boundary error is bounded by
\[
W^{L+2}
\sum_{d\le x^\eta}\tau(d)^{C_0}
\sum_{q\le\sqrt x}
\left(1+\frac{\Delta_0}{\operatorname{lcm}(d,q)}\right).
\]
Using
\[
\frac1{\operatorname{lcm}(d,q)}
=\frac{(d,q)}{dq}
=\sum_{r\mid(d,q)}\frac{\phi(r)}{dq},
\]
and \(\tau(rm)\le\tau(r)\tau(m)\), one obtains
\[
\sum_{d\le x^\eta}\sum_{q\le\sqrt x}
\frac{\tau(d)^{C_0}}{\operatorname{lcm}(d,q)}
\ll_{C_0}W^{O_{C_0}}.
\]
Also, by the fixed moment estimate, or by Cauchy from the \(2C_0\)-moment,
\[
\sum_{d\le x^\eta}\tau(d)^{C_0}
\ll_{C_0}x^\eta W^{O_{C_0}}.
\]
Therefore
\[
E_{\mathrm{move}}
\ll
W^{L+O_{C_0}}
\left(\frac{x}{W^{H_0}}+x^{1/2+\eta}\right)
\ll_A\frac{x}{W^A}.
\]
This is an actual count of multiples of \(\operatorname{lcm}(d,q)\); no pointwise \(N^{o(1)}\) estimate is being asked to absorb the logarithmic mesh loss.

The square correction is even simpler:
\[
\sum_{d\le x^\eta}\tau(d)^{C_0}
\sum_{\substack{h=m^2\in I\\d\mid h}}|w_h|
\ll
W^{L+2}\sum_{m\asymp\sqrt x}\tau(m^2)^{C_0+1}
\ll \sqrt x\,W^{L+O_{C_0}}.
\]

---

# 5. ABL at the actual aggregation

Fix a mesh interval \(J\), a unit physical \(d\le x^\eta\), and an allowed \(e\). Set
\[
d'=\operatorname{lcm}(d,e).
\]
For a divisor \(q=e q'\), the conditions \(d\mid h\) and \(q\mid h\) are equivalent to
\[
d'q'\mid h,
\]
because \((q',d')=1\). Moreover,
\[
\operatorname{lcm}(d,q)=d'q'.
\]

For fixed \(d,e\), the admissible \(q'\)'s satisfy
\[
(q',d')=1,\qquad (q',N)=1,\qquad q'\le \frac{\sqrt x}{e}.
\]
Partition them into unit residue classes
\[
q'\equiv c_0\pmod{d'}.
\]

In ABL notation choose
\[
c=d',\qquad d=d',\qquad c_0\equiv q'\pmod{d'},
\qquad d_0\equiv N\pmod{d'},
\]
and
\[
a_1=N,\qquad a_2=1.
\]
Then:

- \(d'\mid c^\infty\), since \(c=d'\);
- \(c_0\) is a unit modulo \(d'\);
- \(d_0=N\) is a unit modulo \(d'\);
- \((q',N)=1\);
- \(d'q'\mid h\) gives
  \[
  N-h\equiv N\pmod{q'},\qquad N-h\equiv N\pmod{d'};
  \]
- \(a_1=N\le X^{1+\delta}\) for every prime-side endpoint \(X\asymp x\);
- \(q'\le\sqrt x\le X^{1/2+\delta}\);
- and
  \[
  d'\le x^{2\eta+\rho}<X^{\delta'}.
  \]

Thus the GRH form of Theorem 2.1 applies exactly to the unweighted aggregate over the moduli \(q'\) in one unit class. No arbitrary signed \(q'\)-coefficient is present.

The number of ABL applications is bounded as follows:

- \(d\le x^\eta\): exponent \(\eta\);
- \(e\le x^{\eta+\rho}\): exponent \(\eta+\rho\);
- unit classes modulo \(d'\):
  \[
  \phi(d')\le d'\le x^{2\eta+\rho};
  \]
- mesh intervals: \(O(W^{H_0})\);
- two endpoints per interval.

The fixed weight \(\tau(d)^{C_0}\) costs only a fixed power of \(W\). Therefore
\[
E_{\mathrm{ABL}}
\ll
W^{H_0+O_{C_0}}
x^{\,1-\delta'+4\eta+2\rho}.
\]
With the chosen parameters,
\[
4\eta+2\rho=\frac{6\Delta}{100}<\delta',
\]
so this is \(O(x^{1-c_1})\) for a fixed \(c_1>0\).

The factor \(\phi(d')\) is paid here because the theorem is invoked separately for each unit class. It will not be paid again in the main-term comparison: after summing over the classes, each admissible \(q'\) occurs exactly once.

---

# 6. Exact comparison with \(b_h\)

Let
\[
l=d'q'=\operatorname{lcm}(d,q),\qquad (l,N)=1.
\]
For an interval \(J\) and \(h=lm\), the exact cutoff in \(b_h\) gives
\[
\sum_{\substack{h\in J\\l\mid h}}b_h
=
\frac N{\phi(N)}
\sum_{\substack{j\le Q\\(j,N)=1}}\frac{\mu(j)}{\phi(j)}
\sum_{\substack{m\in J/l\\(m,N)=1}}c_j(N-lm).
\]

Use
\[
c_j(v)=\sum_{a\mid(j,v)}a\,\mu(j/a)
\]
and
\[
\mathbf 1_{(m,N)=1}
=\sum_{\substack{r\mid N\\r\mid m}}\mu(r).
\]
Writing \(m=rn\), the congruence
\[
a\mid N-lrn
\]
is soluble precisely when \((a,l)=1\). Indeed \((r,a)=1\), and every prime in \((l,a)\) is absent from \(N\). When soluble, it gives one class modulo \(a\). Thus
\[
\#\{n:lrn\in J,\;lrn\equiv N\pmod a\}
=
\frac{|J|}{lra}+O(1).
\]
The main contribution contains
\[
\sum_{r\mid N}\frac{\mu(r)}r=\frac{\phi(N)}N
\]
and
\[
\sum_{\substack{a\mid j\\(a,l)=1}}\mu(j/a)
=
\begin{cases}
\mu(j),&j\mid l,\\
0,&j\nmid l.
\end{cases}
\]
The factor \(\mu(j)\) outside therefore gives \(\mu(j)^2\). Hence
\[
\boxed{
\sum_{\substack{h\in J\\l\mid h}}b_h
=
\frac{|J|}{l}
\sum_{\substack{j\mid l\\j\le Q}}
\frac{\mu(j)^2}{\phi(j)}
+
O\!\left(
\frac N{\phi(N)}2^{\omega(N)}
\sum_{j\le Q}\frac{\sigma(j)}{\phi(j)}
\right).
}
\]
Since
\[
\frac{\sigma(j)}{\phi(j)}
\ll (\log\log j)^2,
\]
the finite-interval error is
\[
O\!\left(
\frac N{\phi(N)}2^{\omega(N)}
Q(\log\log Q)^2
\right),
\]
uniformly in \(l\) and \(J\).

For fixed \(l\), the multiplicity of physical pairs \((d,q)\) is at most \(\tau(l)^2\): both \(d\) and \(q\) divide \(l\), and \(e\) is then determined. Moreover
\[
l\le x^{1/2+2\eta+\rho}.
\]
Thus the aggregate finite-interval error is
\[
E_{b,\mathrm{fin}}
\ll
W^{H_0}
\frac N{\phi(N)}2^{\omega(N)}
Q(\log\log Q)^2
\sum_{l\le x^{1/2+2\eta+\rho}}
\tau(l)^{C_0+2}.
\]
Consequently
\[
E_{b,\mathrm{fin}}
\ll
x^{1/2+2\eta+\rho+\nu}
W^{H_0+L+O_{C_0}},
\]
which has a fixed power saving.

---

# 7. Conversion of the ABL coprime main sum

For
\[
P_l(X)=\sum_{\substack{n\le X\\(n,l)=1}}\Lambda(n),
\]
the coprimality restriction removes only prime powers whose prime divides \(l\). Therefore, exactly,
\[
P_l(X)
=
\psi(X)
-
\sum_{p\mid l}\sum_{\substack{a\ge1\\p^a\le X}}\log p.
\]
Under GRH,
\[
\psi(X)=X+O(\sqrt X\,W^2),
\]
and
\[
\sum_{p\mid l}\sum_{p^a\le X}\log p
\ll \omega(l)W\ll W^2.
\]
Hence
\[
\frac{P_l(X)}{\phi(l)}
=
\frac X{\phi(l)}
+
O\!\left(
\frac{\sqrt X\,W^2+\omega(l)W}{\phi(l)}
\right).
\]
Differencing the two reflected endpoints gives
\[
\frac{|J|}{\phi(l)}
+
O\!\left(\frac{\sqrt x\,W^2}{\phi(l)}\right).
\]
Summing over the physical multiplicities costs
\[
\sum_{l\le x^{1/2+2\eta+\rho}}
\frac{\tau(l)^{C_0+2}}{\phi(l)}
\ll_{C_0}W^{O_{C_0}},
\]
so the total PNT-conversion error is
\[
E_{\mathrm{PNT}}
\ll \sqrt x\,W^{H_0+O_{C_0}}.
\]

No positive-prime-density input is used here.

---

# 8. The \(j>Q\) tail

The complete divisor identity is
\[
\sum_{j\mid l}\frac{\mu(j)^2}{\phi(j)}
=\frac l{\phi(l)}.
\]
Thus the difference between the ABL main term and the exact truncated \(b_h\)-main term is
\[
\frac{|J|}{l}
\sum_{\substack{j\mid l\\j>Q}}
\frac{\mu(j)^2}{\phi(j)}.
\]
Using
\[
\frac1{\phi(j)}
\ll \frac{\log\log x}{j}
\]
and \(1/j\le 1/Q\) for \(j>Q\),
\[
\sum_{\substack{j\mid l\\j>Q}}\frac{\mu(j)^2}{\phi(j)}
\ll
\frac{\log\log x}{Q}\tau(l).
\]
For fixed \(l\), the physical multiplicity is at most \(\tau(l)^2\), and
\[
\sum_{l\le x^{1/2+2\eta+\rho}}
\frac{\tau(l)^{C_0+3}}l
\ll_{C_0}W^{O_{C_0}}.
\]
The interval lengths are summed before estimating the tail:
\[
\sum_J |J|\le x.
\]
Thus no factor \(W^{H_0}\) is paid on this length-proportional error. The aggregate tail is
\[
E_Q\ll
\frac{x}{Q}W^{O_{C_0}}
=
xW^{-L+O_{C_0}}.
\]
Choosing \(L>A+O_{C_0}\) closes it.

This proves, for every fixed \(C_0,A\),
\[
\boxed{
\sum_{d\le x^\eta}\tau(d)^{C_0}
\sup_{H\subset I}
\left|
\sum_{\substack{h\in H\\d\mid h}}w_h\tau(h)
\right|
\ll_{A,C_0}\frac{x}{W^A}.
}
\tag{S}
\]

---

# 9. Error ledger for (S)

With
\[
\eta=\rho=\nu=\Delta/100,
\]
the largest power exponents are:

| Error | Bound |
|---|---:|
| Physical \((h,N)>1\) cases | \(x^\nu W^{O(1)}\) |
| Large square divisor \(t^2>x^\rho\) | \(x^{1-\rho/2}W^{O(1)}\) |
| Moving hyperbola boundary | \(x^{1/2+\eta}W^{O(1)}+xW^{-H_0+O(1)}\) |
| Square correction | \(x^{1/2}W^{O(1)}\) |
| ABL applications | \(x^{1-\delta'+4\eta+2\rho}W^{H_0+O(1)}\) |
| Exact \(b_h\) finite intervals | \(x^{1/2+2\eta+\rho+\nu}W^{H_0+L+O(1)}\) |
| Coprime-\(\Lambda\) PNT conversion | \(x^{1/2}W^{H_0+O(1)}\) |
| \(j>Q\) tail | \(xW^{-L+O(1)}\) |

Numerically,
\[
4\eta+2\rho=\frac{6\Delta}{100}<\delta',
\]
and
\[
\frac12+2\eta+\rho+\nu
=
\frac12+\frac{4\Delta}{100}
<\frac12+\frac1{500}.
\]
Every error therefore has a fixed positive power margin or is killed by \(Q=W^L\) or the mesh \(x/W^{H_0}\).

---

# 10. From (S) to the marked Vaughan correlation

Set
\[
M(h)=\frac{\tau(h)-2}{2}.
\]
Since \(\eta<1/20<0.49\), (S) and the allowed existing Type I estimate imply, for every fixed \(C,A\),
\[
\sum_{d\le x^\eta}\tau(d)^C
\sup_{J\subset I}
\left|
\sum_{\substack{h\in J\\d\mid h}}w_hM(h)
\right|
\ll_{A,C}\frac{x}{W^A}.
\tag{T}
\]
Indeed, the \(\tau(h)\)-part is (S), and the constant part is the existing Type I estimate.

The exact identity is now substituted before taking any absolute values:
\[
WB_k
=
\Lambda-\mu_{\le v}*\log
+\mu_{\le v}*\Lambda_{\le v}*1
-\Lambda_{\le v}.
\]

## 10.1 The \(\Lambda\)-term

If \(\Lambda(h)\neq0\), then \(h=p^a\). For \(a=1\),
\[
M(p)=0.
\]
For \(a\ge2\), the number of possible prime powers in \(I\) is
\[
\ll \sum_{a\ge2}x^{1/a}\ll \sqrt x\,\log x.
\]
No prime-density estimate is needed; counting possible integer bases suffices. Therefore
\[
\frac1W
\sum_{\substack{h\in I\\P^-(h)>z}}
w_h\Lambda(h)M(h)
\ll
\sqrt x\,W^{L+O(1)}.
\]

## 10.2 The \(\Lambda_{\le v}\)-term

Here truncation is by the argument:
\[
\Lambda_{\le v}(h)=\Lambda(h)\mathbf 1_{h\le v}.
\]
Since \(h>x/2\) and \(v=x^\kappa=o(x)\),
\[
\Lambda_{\le v}(h)=0
\]
throughout \(I\) for large \(x\).

## 10.3 Rough inclusion-exclusion

Exactly,
\[
\mathbf 1_{P^-(h)>z}
=
\sum_{\substack{s\mid h\\s\ {\rm squarefree}\\P^+(s)\le z}}\mu(s).
\]
Let
\[
k=\lceil K\log\log x\rceil.
\]
Split this as
\[
\sum_{\substack{s\mid h\\P^+(s)\le z\\\omega(s)\le k}}\mu(s)
+
R_k(h),
\]
where \(R_k\) contains the terms with \(\omega(s)>k\).

For the first sum,
\[
s\le z^k
\le x^\epsilon
\]
once \(c>0\) is chosen sufficiently small. Indeed
\[
z^k
=
x^{ck/\log\log x}
\le
x^{cK+O(c/\log\log x)}.
\]
Choose \(K\) first and then
\[
c\le \frac{\epsilon}{2K}.
\]
This is the required order: \(c\) is chosen after \(A,L,K\).

## 10.4 The term \(\mu_{\le v}*\log\)

Its contribution is
\[
-\frac1W
\sum_h w_hM(h)
\sum_{\substack{s\mid h\\\omega(s)\le k\\P^+(s)\le z}}
\mu(s)
\sum_{\substack{a\mid h\\a\le v}}
\mu(a)\log(h/a).
\]
For fixed \(s,a\), put
\[
d=\operatorname{lcm}(s,a).
\]
Then
\[
d\le sa\le x^{\epsilon+\kappa}<x^\eta.
\]
For fixed \(d\), both \(s\) and \(a\) divide \(d\), so the number of pairs is at most \(\tau(d)^2\).

For fixed \(a,d\), partial summation gives
\[
\left|
\sum_{\substack{h\in I\\d\mid h}}
w_hM(h)\log(h/a)
\right|
\ll
W\sup_{J\subset I}
\left|
\sum_{\substack{h\in J\\d\mid h}}w_hM(h)
\right|.
\]
The factor \(W\) is exactly cancelled by the \(1/W\) in \(WB_k\). Applying (T) with a larger fixed divisor exponent closes this term.

## 10.5 The two-short-factor term

The contribution is
\[
\frac1W
\sum_h w_hM(h)
\sum_{\substack{s\mid h\\\omega(s)\le k\\P^+(s)\le z}}
\mu(s)
\sum_{\substack{a,b\le v\\ab\mid h}}
\mu(a)\Lambda(b).
\]
Put
\[
d=\operatorname{lcm}(s,ab).
\]
Then
\[
d\le sab\le x^{\epsilon+2\kappa}<x^\eta.
\]
For fixed \(d\), the number of triples \((s,a,b)\) is at most a fixed power of \(\tau(d)\), and
\[
|\Lambda(b)|\le W.
\]
Again the normalization \(1/W\) absorbs this logarithmic factor, and (T) applies.

The signs in the convolution have been retained up to this grouping; no estimate of the form
\[
|\mu_{>v}*\Lambda_{>v}*1|
\]
has been substituted.

## 10.6 The rough-inclusion tail

For fixed \(r\),
\[
\sum_{\substack{P^+(s)\le z\\\omega(s)>k}}
\frac{\tau(s)^r}{s}
=
\sum_{m>k}
\sum_{\substack{P^+(s)\le z\\\omega(s)=m}}
\frac{2^{rm}}s.
\]
The elementary symmetric-sum bound gives
\[
\sum_{\substack{P^+(s)\le z\\\omega(s)=m}}
\frac{2^{rm}}s
\le
\frac{\left(2^r\sum_{p\le z}1/p\right)^m}{m!}.
\]
Since
\[
\sum_{p\le z}\frac1p\le\log\log z+O(1)
\le\log\log x+O(1),
\]
choosing \(K\) larger than a fixed constant depending only on \(r\) gives
\[
\sum_{\substack{P^+(s)\le z\\\omega(s)>k}}
\frac{\tau(s)^r}{s}
\ll_r W^{-B}
\]
for any prescribed fixed \(B\).

The convolution tails are bounded using the lcm sums
\[
\sum_{n\le y}\frac{\tau(n)^r}{\operatorname{lcm}(s,n)}
\ll_r
W^{O_r}\frac{\tau(s)^{O_r}}s,
\]
and the analogous \(\Lambda\)-weighted estimate. These follow from
\[
\frac1{\operatorname{lcm}(s,n)}
=\frac{(s,n)}{sn}
\]
and the divisor expansion of \((s,n)\). For the triple convolution one uses, for squarefree \(s\),
\[
(s,ab)\le(s,a)(s,b).
\]
The constants in the divisor-moment estimates depend only on the fixed exponent \(r\), not on the growing \(k\).

Thus the rough tail is
\[
\ll xW^{L+O(1)-B}.
\]
Choosing \(B>A+L+O(1)\) closes it.

Therefore
\[
\boxed{
\sum_{\substack{h\in I\\P^-(h)>z}}
w_hB_k(h)M(h)
\ll_A\frac{x}{W^A}.
}
\tag{AM}
\]

---

# 11. Self-audit

1. **No arbitrary Type II input.**  
   ABL is used only in its stated absolute aggregate over moduli. The physical divisor decomposition produces unit classes, and the theorem is applied with the exact unweighted \(q'\)-sum.

2. **No positive prime density.**  
   The only prime-power estimates count integer bases. The reciprocal-prime estimate is used solely for the permitted rough inclusion-exclusion tail.

3. **Correct physical gcd split.**  
   \(e\) is the full prime-power part of \(q\) supported on primes dividing \(d\), and
   \[
   d'=\operatorname{lcm}(d,e),\qquad
   \operatorname{lcm}(d,q)=d'q'.
   \]
   This remains correct for squareful \(d\).

4. **Correct ABL mapping.**  
   The ABL moduli are \(c=d=d'\), with \(q=q'\), \(d_0=N\), \(a_1=N\), \(a_2=1\). All unit restrictions are satisfied.

5. **Correct signs and main terms.**  
   The Ramanujan expansion gives
   \[
   \sum_{j\mid l}\frac{\mu(j)^2}{\phi(j)}
   \]
   for the exact truncated \(b_h\), and the complete sum is \(l/\phi(l)\). The ABL main term is converted to length \(/\phi(l)\) from the exact coprime \(\Lambda\)-sum.

6. **No repeated mesh loss on proportional errors.**  
   The \(j>Q\) tail is summed over interval lengths first, giving total length \(O(x)\), not \(W^{H_0}x\).

7. **Subpower versus polylog.**  
   The true power parameters are
   \[
   e\le x^{\eta+\rho},\qquad
   d'\le x^{2\eta+\rho},\qquad
   s\le x^\epsilon.
   \]
   By contrast, \(Q=W^L\) and the mesh \(x/W^{H_0}\) are polylogarithmic. The large-square and moving-hyperbola estimates do not use an unspecified \(N^{o(1)}\) to absorb logarithmic losses.

8. **What remains.**  
   With the stated GRH-ABL input, neither (S) nor (AM) has an unpaid analytic step. In the surrounding Goldbach/Vaughan argument, any higher-factor signed rough residual not represented by this marked correlation remains to be treated separately. This argument gives no new unmarked rough-total estimate and no new bound for a function \(G(a)\).
