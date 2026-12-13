## Verdict: PASS for (S), after three mandatory repairs

The GRH clause of ABL Theorem 2.1 is quantitatively sufficient for (S). There is no missing analytic hypothesis. The candidate is not correct verbatim, however, for the following reasons:

1. **Wrong ABL range in §5.**  
   On a mesh cell \(J=(\alpha,\beta]\), the fixed hyperbola sum has
   \[
   q=e q'\le \sqrt{\alpha},
   \qquad\text{so}\qquad q'\le \frac{\sqrt{\alpha}}e,
   \]
   not \(q'\le \sqrt{x}/e\). An ABL estimate for the larger aggregate does not by itself estimate the smaller one. One must invoke Theorem 2.1 with
   \[
   R=\frac{\sqrt{\alpha}}e.
   \]

2. **The exceptional indicators must be removed before ABL.**  
   After removing the large-square-divisor and nonunit \(h\)'s, one may not ask ABL to retain either condition. Instead, for each bounded admissible \(e\), apply ABL to the complete arithmetic progression \(d'q'\mid h\), compare its complete \(b_h\)-sum, and then subtract the exceptional/nonunit contributions. Those contributions were already bounded by fixed divisor moments. This is the required “remove, enlarge to full progressions, then restore” argument.

3. **The \(\tau(d)^{C_0}\) cost in §5 must be a sum moment.**  
   The phrase that it “costs only a fixed power of \(W\)” is not valid as a pointwise assertion. The needed estimate is
   \[
   \sum_{d\le x^\eta}\tau(d)^{C_0}\ll_{C_0}x^\eta W^{O_{C_0}},
   \]
   followed by the uniform bounds on the numbers of \(e\)'s and residue classes. No pointwise polylog bound for \(\tau(d)\) is used.

The sup over arbitrary intervals also needs the partial-cell argument stated below. These are complete repairs, not new inputs.

---

# 1. ABL premise actually used

Use Assing–Blomer–Li, *Uniform Titchmarsh divisor problems*, arXiv:2005.13915v1, Theorem 2.1, Adv. Math. **393** (2021), 108076, DOI \(10.1016/j.aim.2021.108076\).

In the precise form supplied in the task, under GRH there is a fixed \(\delta'>0\) such that, for \(X\ge2\), with
\[
d\mid c^\infty,\qquad c,d\le X^{\delta'},
\]
unit classes \(c_0\bmod c\), \(d_0\bmod d\), positive
\[
a_1\le X^{1+\delta},\qquad a_2\le X^\delta,\qquad
R\le X^{1/2+\delta},
\]
one has
\[
\left|
\sum_{\substack{q\le R\\(q,a_1a_2)=1\\q\equiv c_0\pmod c}}
\left(
\sum_{\substack{n\le X\\n\equiv a_1a_2^{-1}\pmod q\\n\equiv d_0\pmod d}}
\Lambda(n)
-
\frac1{\phi(qd)}
\sum_{\substack{n\le X\\(n,qd)=1}}\Lambda(n)
\right)
\right|
\ll X^{1-\delta'}.
\]
The absolute value is outside the entire unweighted \(q\)-sum. No coefficient depending on \(q\) is inserted.

Let
\[
\vartheta=\min\{\delta,\delta',1/20\},\qquad
\eta=\rho=\nu=\frac{\vartheta}{100}.
\]
Then
\[
2\eta+\rho=3\eta<\delta',
\qquad
4\eta+2\rho=6\eta<\delta'.
\]

Fix \(A,C_0\). Choose \(L\) sufficiently large in terms of \(A,C_0\), and then choose the mesh exponent \(H_0\) sufficiently large in terms of \(A,C_0,L\).

We use throughout the fixed-moment estimates
\[
\sum_{n\le y}\tau(n)^r\ll_r y(1+\log y)^{2^r-1},
\qquad
\sum_{n\le y}\frac{\tau(n)^r}{n}
\ll_r(1+\log y)^{2^r}.
\]

---

# 2. Physical nonunit cases

Let
\[
\mathcal E_N=\{h\in I:(h,N)>1\}.
\]
For \(h\in\mathcal E_N\), the mask in \(b_h\) gives \(b_h=0\). If \(p\mid(h,N)\), then \(p\mid N-h\). Thus \(\Lambda(N-h)\ne0\) implies
\[
N-h=p^a
\]
for that same \(p\mid N\).

Since
\[
N-h\in[x,3x/2),
\]
there is at most one power of each fixed prime in this interval. Hence
\[
\#\{h\in\mathcal E_N:w_h\ne0\}\le \omega(N)\ll W.
\]
Also
\[
\sum_{\substack{d\mid h\\d\le x^\eta}}\tau(d)^{C_0}
\le \tau(h)^{C_0+1}.
\]
Using the elementary pointwise subpower estimate
\[
\tau(h)^{C_0+2}\ll_{C_0,\nu}x^\nu,
\]
we obtain
\[
\sum_{h\in\mathcal E_N}|w_h|\tau(h)
\sum_{\substack{d\mid h\\d\le x^\eta}}\tau(d)^{C_0}
\ll x^\nu W^{O_{C_0}(1)}
\ll_A \frac{x}{W^A}.
\tag{2.1}
\]

Consequently, after this removal, every physical \(d\mid h\) and every physical divisor \(q\mid h\) is coprime to \(N\).

---

# 3. Removing the large square divisor

Let
\[
t(h)^2=\prod_p p^{2\lfloor v_p(h)/2\rfloor}
\]
be the largest square divisor of \(h\), and put
\[
\mathcal E_{\rm sq}=\{h\in I:t(h)^2>x^\rho\}.
\]
Let \(K=C_0+3\). Then
\[
\begin{aligned}
&\sum_{h\in\mathcal E_{\rm sq}}
|w_h|\tau(h)
\sum_{\substack{d\mid h\\d\le x^\eta}}\tau(d)^{C_0}\\
&\qquad\ll
W^{L+2}\sum_{h\in\mathcal E_{\rm sq}}\tau(h)^K.
\end{aligned}
\]
Writing \(h=t^2m\), and overcounting by all \(t>x^{\rho/2}\), \(m\le x\), gives
\[
\tau(t^2m)^K\le \tau(t)^{2K}\tau(m)^K.
\]
Therefore
\[
\sum_{h\in\mathcal E_{\rm sq}}\tau(h)^K
\ll
\left(\sum_{m\le x}\tau(m)^K\right)
\left(\sum_{t>x^{\rho/2}}\frac{\tau(t)^{2K}}{t^2}\right).
\]
Partial summation from the fixed divisor moment yields
\[
\sum_{t>x^{\rho/2}}\frac{\tau(t)^{2K}}{t^2}
\ll_K x^{-\rho/2}W^{O_K(1)}.
\]
Thus
\[
E_{\rm sq}\ll
x^{1-\rho/2}W^{L+O_{C_0}(1)}
\ll_A\frac{x}{W^A}.
\tag{3.1}
\]

Now suppose \(h\notin\mathcal E_{\rm sq}\), \(d\mid h\), and \(q\mid h\). Define
\[
e=\prod_{p\mid d}p^{v_p(q)},\qquad q'=q/e.
\]
Then \(e\) is the full \(d\)-supported prime-power part of \(q\), and
\[
(q',d)=1.
\]
If \(m=v_p(h)\), then
\[
v_p(q)\le m\le 2\lfloor m/2\rfloor+1,
\]
so
\[
e\le \operatorname{rad}(d)t(h)^2
\le d x^\rho
\le x^{\eta+\rho}.
\]
Set
\[
d'=\operatorname{lcm}(d,e).
\]
Then
\[
d'\le de\le x^{2\eta+\rho},
\qquad
(q',d')=1,
\qquad
\operatorname{lcm}(d,q)=d'q'.
\tag{3.2}
\]
This holds equally for squareful \(d\).

---

# 4. Uniform mesh and the moving hyperbola

Choose integer mesh points
\[
x/2=a_0<a_1<\cdots<a_M\asymp x
\]
such that
\[
a_{j+1}-a_j\le \Delta_0:=x/W^{H_0}+1,
\qquad M=O(W^{H_0}).
\]
Write \(J=(a_j,a_{j+1}]\).

For an arbitrary subinterval \(H\subset I\), each nonempty
\[
K=H\cap J
\]
is an integer interval. Thus \(H\) is the disjoint union of at most \(M\) such pieces, with only the two end pieces partial. All estimates below are uniform in \(K\), so this proves the required sup estimate.

For \(h\in J\), with \(\alpha=a_j\),
\[
\tau(h)
=
2\sum_{\substack{q\mid h\\q\le\sqrt{\alpha}}}1
+
2\sum_{\substack{q\mid h\\\sqrt{\alpha}<q\le\sqrt h}}1
-\mathbf 1_{h\text{ square}}.
\tag{4.1}
\]

For the second sum,
\[
q^2\le h<q^2+\Delta_0.
\]
For fixed physical \(d,q\), every such \(h\) is a multiple of
\[
\operatorname{lcm}(d,q),
\]
so the number of such \(h\), counted over the whole band rather than separately over mesh cells, is at most
\[
1+\frac{\Delta_0}{\operatorname{lcm}(d,q)}.
\]
This pays the moving boundary only once.

Moreover,
\[
\frac1{\operatorname{lcm}(d,q)}
=\frac{(d,q)}{dq}
=\sum_{r\mid(d,q)}\frac{\phi(r)}{dq}.
\]
Using \(\tau(ra)\le\tau(r)\tau(a)\) and the fixed moments,
\[
\sum_{d\le x^\eta}\tau(d)^{C_0}
\sum_{q\le\sqrt x}\frac1{\operatorname{lcm}(d,q)}
\ll_{C_0}W^{O_{C_0}(1)}.
\]
Also
\[
\sum_{d\le x^\eta}\tau(d)^{C_0}
\sum_{q\le\sqrt x}1
\ll_{C_0}x^{1/2+\eta}W^{O_{C_0}(1)}.
\]
Hence
\[
E_{\rm move}
\ll
W^{L+O_{C_0}(1)}
\left(
\frac{x}{W^{H_0}}+x^{1/2+\eta}
\right)
\ll_A\frac{x}{W^A}.
\tag{4.2}
\]

The square correction is
\[
\begin{aligned}
E_{\square}
&\ll
W^{L+2}
\sum_{m\asymp\sqrt x}
\sum_{\substack{d\mid m^2\\d\le x^\eta}}\tau(d)^{C_0}\\
&\ll
W^{L+2}\sum_{m\ll\sqrt x}\tau(m^2)^{C_0+1}\\
&\ll \sqrt x\,W^{L+O_{C_0}(1)}
\ll_A\frac{x}{W^A}.
\end{aligned}
\tag{4.3}
\]

---

# 5. Correct ABL consumer for the fixed hyperbola part

Fix a mesh cell \(J=(\alpha,\beta]\), an integer subpiece \(K=H\cap J\), and a unit \(d\le x^\eta\). Define the bounded admissible set
\[
\mathcal E_d=
\left\{
e\ge1:
p\mid e\Rightarrow p\mid d,\quad
e\le d x^\rho
\right\}.
\]
For \(e\in\mathcal E_d\), set
\[
d'=\operatorname{lcm}(d,e).
\]
The corrected range is
\[
q'\le R_{e,J}:=\frac{\sqrt{\alpha}}e.
\]
The full progression aggregate is
\[
\mathcal F_{d,J,K}
=
\sum_{e\in\mathcal E_d}
\sum_{\substack{q'\le R_{e,J}\\(q',d'N)=1}}
\sum_{\substack{h\in K\\d'q'\mid h}}w_h.
\tag{5.1}
\]
For a nonunit or large-square-divisor \(h\), this full aggregate may contain extra terms. For a remaining \(h\), every physical \(q\mid h\), \(q\le\sqrt\alpha\), occurs exactly once, by the unique decomposition \(q=e q'\). Thus the difference between (5.1) and the desired fixed-hyperbola sum is bounded by the already established global errors (2.1) and (3.1). No square-divisor condition remains inside an ABL sum.

For fixed \(d,e\), partition the \(q'\)'s into the unit classes
\[
q'\equiv c_0\pmod{d'}.
\]
In ABL notation take
\[
c=d',\qquad d=d',\qquad
d_0\equiv N\pmod{d'},\qquad
a_1=N,\qquad a_2=1.
\]
All source conditions hold:

- \(d'\mid(d')^\infty\);
- \((c_0,d')=1\);
- \((N,d')=1\), since \(d'\) came from a remaining unit \(d\);
- \((q',N)=1\);
- \(d'q'\mid h\) gives
  \[
  N-h\equiv N\pmod{q'},\qquad
  N-h\equiv N\pmod{d'};
  \]
- for every reflected prime endpoint \(X\asymp x\),
  \[
  N=2x\le X^{1+\delta}
  \]
  for sufficiently large \(x\);
- \(q'\le\sqrt{x}\le X^{1/2+\delta}\);
- and
  \[
  d'\le x^{2\eta+\rho}<X^{\delta'}.
  \]

If \(K\) consists of integers \(h_1\le h\le h_2\), then
\[
\sum_{h\in K}\Lambda(N-h)
=
\sum_{n\le N-h_1}\Lambda(n)
-
\sum_{n\le N-h_2-1}\Lambda(n),
\]
with the appropriate ABL congruences at both endpoints. Both reflected endpoints are \(\asymp x\), so the endpoint signs cause no loss.

The theorem is therefore applied to one unweighted \(q'\)-aggregate at each of two endpoints, in one unit class modulo \(d'\). No coefficient depending on \(q'\) is present.

The number of applications is bounded by
\[
\begin{aligned}
&\sum_{d\le x^\eta}\tau(d)^{C_0}
\cdot \#\mathcal E_d
\cdot \phi(d')
\cdot O(W^{H_0})\\
&\qquad\ll
W^{H_0}
x^{\eta+\rho}x^{2\eta+\rho}
\sum_{d\le x^\eta}\tau(d)^{C_0}\\
&\qquad\ll
x^{4\eta+2\rho}W^{H_0+O_{C_0}(1)}.
\end{aligned}
\]
Here the last line uses the divisor sum moment, not a pointwise polylog bound for \(\tau(d)\). Consequently
\[
E_{\rm ABL}
\ll
x^{1-\delta'+4\eta+2\rho}
W^{H_0+O_{C_0}(1)}
\ll_A\frac{x}{W^A}.
\tag{5.2}
\]

---

# 6. Exact comparison with \(b_h\)

Let
\[
l=d'q'=\operatorname{lcm}(d,q).
\]
In the ABL aggregate, \((l,N)=1\). For an integer interval \(K\), write \(h=lm\). Since \(l\) is coprime to \(N\),
\[
\mathbf 1_{(h,N)=1}=\mathbf 1_{(m,N)=1}
=\sum_{\substack{r\mid N\\r\mid m}}\mu(r).
\]
Writing \(m=rn\) and using
\[
c_j(v)=\sum_{a\mid(j,v)}a\,\mu(j/a),
\]
one obtains
\[
\sum_{\substack{h\in K\\l\mid h}}b_h
=
\frac N{\phi(N)}
\sum_{\substack{j\le Q\\(j,N)=1}}
\frac{\mu(j)}{\phi(j)}
\sum_{r\mid N}\mu(r)
\sum_{a\mid j}a\mu(j/a)
\#\{n:lrn\in K,\;lrn\equiv N\pmod a\}.
\]
Because \((r,a)=1\), \((l,N)=1\), and \(a\mid j\) with \((j,N)=1\), the congruence is soluble exactly when \((a,l)=1\). In that case,
\[
\#\{n:lrn\in K,\;lrn\equiv N\pmod a\}
=
\frac{|K|_{\mathbb Z}}{lra}+O(1),
\]
where \(|K|_{\mathbb Z}\) is the number of consecutive integer positions in \(K\).

The main term contains
\[
\sum_{r\mid N}\frac{\mu(r)}r=\frac{\phi(N)}N.
\]
For squarefree \(j\),
\[
\sum_{\substack{a\mid j\\(a,l)=1}}\mu(j/a)
=
\mu(j)\mathbf 1_{j\mid l}.
\]
The external \(\mu(j)\) makes nonsquarefree \(j\) vanish, so this is all that is needed. The exact main term is therefore
\[
\frac{|K|_{\mathbb Z}}l
\sum_{\substack{j\mid l\\j\le Q}}
\frac{\mu(j)^2}{\phi(j)}.
\]

The finite-interval error is
\[
\ll
\frac N{\phi(N)}2^{\omega(N)}
\sum_{j\le Q}\frac{\sigma(j)}{\phi(j)}
\ll
\frac N{\phi(N)}2^{\omega(N)}
Q(\log\log Q)^2.
\tag{6.1}
\]
This retains the actual \(N/\phi(N)\), the actual \((h,N)=1\) mask, and the same cutoff \(Q=W^L\).

For fixed \(l\), the number of physical pairs \((d,q)\) producing it is at most \(\tau(l)^2\), and
\[
\tau(d)^{C_0}\le \tau(l)^{C_0}.
\]
Also
\[
l=\operatorname{lcm}(d,q)\le dq\le x^{1/2+\eta}.
\]
Thus the aggregate finite-interval error is
\[
\begin{aligned}
E_{b,\mathrm{fin}}
&\ll
W^{H_0}
\frac N{\phi(N)}2^{\omega(N)}
Q(\log\log Q)^2
\sum_{l\le x^{1/2+\eta}}\tau(l)^{C_0+2}\\
&\ll
x^{1/2+\eta+\nu}
W^{H_0+L+O_{C_0}(1)}
\ll_A\frac{x}{W^A}.
\end{aligned}
\tag{6.2}
\]

---

# 7. ABL coprime main sum

For
\[
P_l(X)=\sum_{\substack{n\le X\\(n,l)=1}}\Lambda(n),
\]
one has exactly
\[
P_l(X)
=
\psi(X)
-
\sum_{p\mid l}\sum_{\substack{a\ge1\\p^a\le X}}\log p.
\]
Under the allowed GRH PNT,
\[
\psi(X)=X+O(\sqrt X\,W^2),
\]
and
\[
\sum_{p\mid l}\sum_{p^a\le X}\log p
\ll \omega(l)W\ll W^2.
\]
Therefore
\[
\frac{P_l(X)}{\phi(l)}
=
\frac X{\phi(l)}
+
O\left(
\frac{\sqrt x\,W^2+\omega(l)W}{\phi(l)}
\right).
\]
Differencing the two reflected endpoints gives the ABL main contribution
\[
\frac{|K|_{\mathbb Z}}{\phi(l)}
\]
and an error whose aggregate is bounded using
\[
\sum_{l\le x^{1/2+\eta}}
\frac{\tau(l)^{C_0+2}}{\phi(l)}
\ll_{C_0}W^{O_{C_0}(1)}.
\]
Hence
\[
E_{\rm PNT}
\ll
\sqrt x\,W^{H_0+O_{C_0}(1)}
\ll_A\frac{x}{W^A}.
\tag{7.1}
\]

---

# 8. The \(j>Q\) tail

The complete squarefree divisor identity is
\[
\sum_{j\mid l}\frac{\mu(j)^2}{\phi(j)}
=\frac l{\phi(l)}.
\]
Thus the difference between the ABL main term and the truncated \(b_h\)-main term is
\[
\frac{|K|_{\mathbb Z}}l
\sum_{\substack{j\mid l\\j>Q}}
\frac{\mu(j)^2}{\phi(j)}.
\]
Using
\[
\frac1{\phi(j)}\ll\frac{\log\log x}{j}
\]
and \(j>Q\),
\[
\sum_{\substack{j\mid l\\j>Q}}
\frac{\mu(j)^2}{\phi(j)}
\ll
\frac{\log\log x}{Q}\tau(l).
\]
The physical multiplicity contributes at most \(\tau(l)^2\), and
\[
\sum_{l\le x^{1/2+\eta}}
\frac{\tau(l)^{C_0+3}}l
\ll_{C_0}W^{O_{C_0}(1)}.
\]
The interval lengths are summed before estimating this length-proportional term:
\[
\sum_K |K|_{\mathbb Z}\le x.
\]
Thus no \(W^{H_0}\) factor is paid here, and
\[
E_Q
\ll
\frac{x}{Q}W^{O_{C_0}(1)}
=
xW^{-L+O_{C_0}(1)}
\ll_A\frac{x}{W^A}.
\tag{8.1}
\]

---

# 9. Final error ledger and conclusion

With
\[
\eta=\rho=\nu=\frac{\min(\delta,\delta',1/20)}{100},
\]
the repaired ledger is:

| Error | Bound |
|---|---:|
| Nonunit physical cases | \(x^\nu W^{O_{C_0}(1)}\) |
| Large square divisor | \(x^{1-\rho/2}W^{L+O_{C_0}(1)}\) |
| Moving hyperbola | \(x^{1/2+\eta}W^{L+O_{C_0}(1)}+xW^{L-H_0+O_{C_0}(1)}\) |
| Square correction | \(x^{1/2}W^{L+O_{C_0}(1)}\) |
| ABL applications | \(x^{1-\delta'+4\eta+2\rho}W^{H_0+O_{C_0}(1)}\) |
| Exact \(b_h\) finite intervals | \(x^{1/2+\eta+\nu}W^{H_0+L+O_{C_0}(1)}\) |
| Coprime-\(\Lambda\) PNT conversion | \(x^{1/2}W^{H_0+O_{C_0}(1)}\) |
| \(j>Q\) tail | \(xW^{-L+O_{C_0}(1)}\) |

The largest ABL power is
\[
4\eta+2\rho
=\frac{6}{100}\min(\delta,\delta',1/20)
<\delta'.
\]
Choose first
\[
L>A+2^{C_0+4}+O_{C_0}(1),
\]
and then
\[
H_0>A+L+2^{C_0+4}+O_{C_0}(1).
\]
All constants and exponents are then fixed before \(x\to\infty\).

Combining (2.1), (3.1), (4.2), (4.3), (5.2), (6.2), (7.1), and (8.1), uniformly over every interval \(H\subset I\), gives
\[
\boxed{
\sum_{d\le x^\eta}\tau(d)^{C_0}
\sup_{\substack{H\subset I\\H\text{ an interval}}}
\left|
\sum_{\substack{h\in H\\d\mid h}}w_h\tau(h)
\right|
\ll_{A,C_0}\frac{x}{(\log x)^A}.
}
\]

Thus the corrected Sections 1–9 prove (S) from the stated GRH clause of ABL Theorem 2.1. No arbitrary \(q\)-coefficient, Type II estimate, positive-prime-density substitute, or new numerical Goldbach parameter is used.
