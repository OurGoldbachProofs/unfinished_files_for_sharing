## Verdict

The clean CRT/equality bridge can be repaired, but the previous candidate does **not** prove the full \(S_3'\) estimate. The first unresolved quantitative point is the nonzero smooth-periodic boundary in the original dirty \(S_3'\), especially the close-pair class. The displayed one-variable shifted-divisor estimate controls the shifted \(n\)-variable, but after absolute expansion of the factorized \(\eta_d\)'s it leaves a boundary of size
\[
R^2U^2(\log x)^{C-C_{\rm sep}},
\]
and the frozen parameter inequalities do not by themselves turn this into
\[
\frac{VU^2}{Y(\log x)^A}+RUx^{o(1)}.
\]
A genuinely bilinear/factorized boundary estimate is still required.

The false intermediate statements in the previous candidate are repaired below. The final result is therefore an exact conditional lemma, not a PASS.

---

## 1. Entry normalization and equality removal

Use
\[
\widehat\psi(t)=\int_{\mathbb R}\psi(u)e(-tu)\,du,
\qquad h_0=\widehat\psi(0).
\]
For every \(L\ge1\),
\[
\sum_{m\equiv b\pmod L}\psi(m/V)
=
\frac{V}{L}\sum_{h\in\mathbb Z}
\widehat\psi\!\left(\frac{hV}{L}\right)e\!\left(\frac{hb}{L}\right).
\]
Thus the zero coefficient is
\[
\boxed{\frac{Vh_0}{L}},
\]
not \(V/L\). The assumptions on \(\psi\) do not imply \(h_0=1\). Although \(\psi=1\) on \([1,2]\), hence \(h_0\ge1\), its exact value must remain in every zero-mode formula.

Let
\[
E_r(m)=
\sum_{\substack{n\\(n,\ell r)=1}}
\alpha_n\,1_{mn=a}.
\]
Then \(X_r=G_r-E_r\), where \(G_r\) is the same sum without the equality exclusion. For fixed \(m\), the equation \(mn=a\) determines at most one \(n\). Hence, using the factorized bound proved in Section 2,
\[
\begin{aligned}
\sum_{\substack{q\sim Q\\d\sim D}}\sum_m\sum_{r\sim R}
\psi(q/Q)\psi(m/V)|\eta_d(r)|\,|E_r(m)|
&\ll
QD\,R\,(\log x)^C\tau(|a|)^{O(1)}  \\
&=YR\,x^{o(1)}.
\end{aligned}
\tag{1}
\]
There is no factor \(V\) in this first-moment estimate. The \(x^{o(1)}\) here is only the divisor bound for \(|a|\le x^{1+\kappa}\).

---

## 2. Factorized coefficient bounds, including prime powers

Put \(\Lambda=\log x\). Expanding
\[
\eta_d(r)=
\sum_{\substack{s_0t_0=d\\u_0v_0=r}}
\gamma_2(u_0s_0)\gamma_3(v_0t_0)
\]
and using the fixed interval supports and \(|\gamma_2|,|\gamma_3|\le1\) gives, for every fixed \(C\),
\[
\sum_{r\sim R}|\eta_d(r)|
\ll R\,\tau(d)^C\Lambda^C,
\tag{2}
\]
\[
\sum_{r\sim R}\frac{|\eta_d(r)|}{r}
\ll \tau(d)^C\Lambda^C,
\tag{3}
\]
and, for a prime power \(p^k\),
\[
\sum_{\substack{r\sim R\\p^k\mid r}}|\eta_d(r)|
\ll
\frac{R}{p^k}
\tau(d)^C\tau(p^k)^C\Lambda^C,
\tag{4}
\]
\[
\sum_{\substack{r\sim R\\p^k\mid r}}\frac{|\eta_d(r)|}{r}
\ll
\frac{\tau(d)^C\tau(p^k)^C\Lambda^C}{p^k}.
\tag{5}
\]
The same bounds hold with \(\eta_d(s)\).

For completeness, in (4) one distributes the \(p\)-adic valuation of \(p^k\) between the factor variables \(u_0,v_0\). If a factor interval has length shorter than the extracted \(p^i\), it contains at most one relevant multiple; the complementary factor interval then has length \(O(R/p^i)\). Thus the endpoint contribution is still \(O(R/p^k)\), rather than an uncontrolled \(O(R)\). This is the point at which narrower factor slices are partitioned or their endpoints are charged.

The corresponding divisor moments are
\[
\sum_{d\sim D}\frac{\tau(d)^C}{d}\ll\Lambda^C,
\qquad
\sum_{d\sim D}\tau(d)^C\ll D\Lambda^C,
\tag{6}
\]
and, when \(p^k\le 2D\),
\[
\sum_{\substack{d\sim D\\p^k\mid d}}\frac{\tau(d)^C}{d}
\ll \frac{\tau(p^k)^C\Lambda^C}{p^k},
\qquad
\sum_{\substack{d\sim D\\p^k\mid d}}\tau(d)^C
\ll \frac{D\tau(p^k)^C\Lambda^C}{p^k}.
\tag{7}
\]
Analogous elementary bounds hold for \(q\sim Q\). No coprimality of \(q\) and \(d\) is used: a condition \(p^k\mid qd\) is split into \(p^k\mid q\) and \(p^k\mid d\), with the latter retained in the \(s_0t_0=d\) factorization.

---

## 3. Exact \(M+P\) identity

For reduced residues \(b\bmod\ell\),
\[
\sum_{b\bmod\ell}^{*}A_r(b)=B_r,
\qquad
\sum_{b\bmod\ell}^{*}A_s(b)=B_s.
\]
Expanding \(D_r=A_r-B_r/\phi(\ell)\) and \(D_s=A_s-B_s/\phi(\ell)\), the terms involving \(B_r\overline{B_s}\) cancel between \(M\) and \(P\). Thus
\[
\boxed{
M+P
=
Vh_0
\sum_{q,d,r,s}
\psi(q/Q)\eta_d(r)\overline{\eta_d(s)}
\,\phi(\ell)c_\ell(r,s)
\sum_{b\bmod\ell}^{*}A_r(b)\overline{A_s(b)}.}
\tag{8}
\]
This is exact. No estimate on \(P\) is used.

Prime-power evaluation gives
\[
\phi(\ell)c_\ell(r,s)
=
\frac1{\ell rs}
\prod_{\substack{p\mid(r,s)\\p\nmid\ell}}
\left(1-\frac1p\right)^{-1}.
\tag{9}
\]
Since the primes dividing \(r,s\) are \(>z\),
\[
\phi(\ell)c_\ell(r,s)
\ll \frac{\Lambda^C}{\ell rs}.
\tag{10}
\]
On the clean modulus tuples
\[
(r,s)=1,\qquad (s,\ell)=1,
\]
the product in (9) is empty, and therefore
\[
\boxed{\phi(\ell)c_\ell(r,s)=\frac1{\ell rs}.}
\tag{11}
\]
No condition \((r,\ell)=1\) is needed.

---

## 4. Independent re-extension of the clean zero count

Let \(Z_{\rm cl}\) denote the unrestricted clean zero-frequency sum: the kernel is \(1/(\ell rs)\), and the clean \(n\)-restrictions are
\[
(n_1,n_2)=1,\qquad n_1\equiv n_2\pmod\ell,\qquad
|n_1-n_2|\ge L_{\rm sep},
\]
where
\[
L_{\rm sep}=\frac{U}{\Lambda^{C_{\rm sep}}}.
\]
The unrestricted quantities \(A_r,A_s\) include all admissible \(n_1,n_2\).

First,
\[
\sum_{b\bmod\ell}^{*}|A_r(b)\overline{A_s(b)}|
\ll \frac{U^2}{\ell}+U.
\tag{12}
\]
Indeed, this is the number of pairs \(n_1,n_2\) in intervals of length \(O(U)\) lying in the same residue class modulo \(\ell\), counted by Cauchy. It is not obtained by inserting a crude \(\ell\)-term.

### 4.1. Dirty \((r,s)\) or \((s,\ell)\)

If \((r,s)>1\), choose \(p\mid(r,s)\), \(p>z\). The restricted harmonic bounds (5) in both \(r\) and \(s\) supply \(p^{-2}\).

If \((s,\ell)>1\), choose \(p\mid(s,\ell)\), again \(p>z\). One \(p^{-1}\) comes from the restricted \(s\)-sum, and another from the restricted \(q\)- or \(d\)-sum. All divisors of \(\ell=qd\) remain present.

Since
\[
\sum_{p>z}\frac{\tau(p)^C}{p^2}\ll_C\frac1z,
\]
(10), (12), and (6) give
\[
\Delta_{0,\mathrm{mod}}
\ll
V\Lambda^C
\left(\frac{U^2}{Yz}+U\right).
\tag{13}
\]
In fact the second term can be sharpened to \(VU/z\) from the displayed restrictions, but the weaker form is sufficient.

### 4.2. Common rough factor of \(n_1,n_2\)

On clean \(r,s\), if \(p\mid(n_1,n_2)\), then \(p>z\) and \(p\nmid\ell\), because \(n_1\) and \(n_2\) are coprime to \(\ell\). Write \(n_i=pk_i\). Then
\[
k_1\equiv k_2\pmod\ell.
\]
The number of such pairs is at most
\[
\frac{U^2}{p^2\ell}+\frac{U}{p}.
\tag{14}
\]
The second term includes the diagonal \(k_1=k_2\). Summing over \(p>z\), and then over the harmonic \(r,s,q,d\) sums, gives
\[
\Delta_{0,n}
\ll
V\Lambda^C\left(\frac{U^2}{Yz}+U\right).
\tag{15}
\]
Here one may use the sharper Mertens bound
\[
\sum_{z<p\le 2U}\frac1p\ll\log\log\log x,
\tag{16}
\]
because \(U\le x^{1-\delta}\) and
\[
\log\log z=\log\log x-3\log\log\log x.
\]

### 4.3. Close pairs

For nonzero differences, the number of multiples of \(\ell\) in the difference interval is \(O(L_{\rm sep}/\ell)\), with no \(+1\) term: zero is not one of the counted multiples. Hence
\[
\#\left\{
\begin{array}{c}
n_1,n_2\sim U,\\
n_1\equiv n_2\pmod\ell,\\
0<|n_1-n_2|\le L_{\rm sep}
\end{array}
\right\}
\ll \frac{UL_{\rm sep}}{\ell}.
\tag{17}
\]
The clean zero kernel supplies another \(1/\ell\). Therefore
\[
\Delta_{0,\mathrm{close}}
\ll
\frac{VU^2}{Y}\Lambda^{C-C_{\rm sep}}.
\tag{18}
\]
The previous \(+U\) term was unnecessary once the nonzero shifted variable was kept literal.

Combining (13), (15), and (18),
\[
\boxed{
M+P-Z_{\rm cl}
\ll
V\Lambda^C\left(\frac{U^2}{Yz}+U\right)
+
\frac{VU^2}{Y}\Lambda^{C-C_{\rm sep}}.}
\tag{19}
\]
This is an estimate on the algebraic zero-mode difference. It is not an estimate for the dirty nonzero boundary of the original \(S_3'\).

---

## 5. Exact clean equality bridge

For a clean tuple, let
\[
\mathcal I_T(m)
=
1_{mn_1\equiv a\;(\ell r)}
1_{mn_2\equiv a\;(\ell s)}
1_{mn_1\ne a}1_{mn_2\ne a}.
\]
Poisson is applied to the unrestricted periodic product. The equality exclusions are then restored as actual finite corrections; they are not inserted into the Fourier coefficient.

Suppose \(mn_1=a\). The support condition applied to the \(s\)-coefficient gives \((a,qds)=1\). Since \(m\mid a\),
\[
(m,qds)=1.
\]
The remaining congruence becomes
\[
n_2\equiv n_1\pmod{qds}.
\]
On a clean tuple \(n_1\ne n_2\), so the shifted variable is nonzero. The number of possible \(n_2\)'s is therefore
\[
\ll \frac{U}{qds},
\tag{20}
\]
again with no \(+1\) term. The equality fixes at most \(\tau(|a|)^{O(1)}\) choices of \((m,n_1)\). Thus, using the unweighted \(r\)-moment (2), the weighted \(s\)-moment (3), and (6),
\[
\begin{aligned}
\mathcal E_{\mathrm{eq},1}
&\ll
\tau(|a|)^{O(1)}
\sum_{q\sim Q,d\sim D}
\frac1{qd}
\sum_{r\sim R}|\eta_d(r)|
\sum_{s\sim R}\frac{|\eta_d(s)|}{s}\,U \\
&\ll RU\,x^{o(1)}.
\end{aligned}
\tag{21}
\]
The symmetric correction from \(mn_2=a\) has the same bound. Both equalities would imply \(n_1=n_2\), which is excluded from the clean tuples. Therefore
\[
\boxed{\mathcal E_{\rm eq}\ll RU\,x^{o(1)}.}
\tag{22}
\]
No factor \(V\) appears here, because this is an actual one-\(m\) correction, not a zero-mode coefficient.

---

## 6. Clean CRT phase and \(E_3\)

On clean modulus tuples,
\[
\gcd(\ell r,\ell s)=\ell,\qquad
\operatorname{lcm}(\ell r,\ell s)=\ell rs=qdrs.
\]
Compatibility is exactly
\[
n_1\equiv n_2\pmod\ell.
\]
Because \((s,\ell)=1\) and \((r,s)=1\),
\[
(s,qdr)=1.
\]
The first congruence is retained modulo \(qdr\). The second congruence modulo \(qds\) reduces to the \(s\)-component because its \(qd\)-component is already supplied by compatibility.

The two CRT residues are
\[
m\equiv a\,\overline{n_1}^{\,qdr}\pmod{qdr},
\qquad
m\equiv a\,\overline{n_2}^{\,s}\pmod{s}.
\]
The first inverse is legitimate because
\[
(n_1,qdr)=1,\qquad (s,qdr)=1.
\]
For the second inverse, one needs only
\[
(n_2,s)=1,\qquad (qdr,s)=1.
\]
It is not necessary, and is not implied, that \((n_2,qdr)=1\).

Writing the CRT residue as
\[
b\equiv
a\,\overline{n_1s}^{\,qdr}\pmod{qdr},
\qquad
b\equiv
a\,\overline{n_2qdr}^{\,s}\pmod{s},
\]
gives
\[
e\!\left(
\frac{ah\,\overline{n_1s}^{\,qdr}}{qdr}
+
\frac{ah\,\overline{n_2qdr}^{\,s}}{s}
\right).
\tag{23}
\]
There is no additional factor \(1/(qdrs)\).

Consequently the clean nonzero term is exactly
\[
E_2=\sum_{d\sim D}\frac{E_3(d)}d,
\]
where \(E_3(d)\) has summand
\[
\psi(q/Q)\eta_d(r)\overline{\eta_d(s)}
\frac{\alpha_{n_1}\overline{\alpha_{n_2}}}{qrs}
\sum_{0<|h|\le H}
\widehat\psi\!\left(\frac{hV}{qdrs}\right)
e\!\left(
\frac{ah\,\overline{n_1s}^{\,qdr}}{qdr}
+
\frac{ah\,\overline{n_2qdr}^{\,s}}s
\right),
\tag{24}
\]
with
\[
H\asymp \frac{QDR^2\Lambda^5}{V}.
\]
The zero frequency is \(Vh_0/(qdrs)\), and on clean tuples
\[
\frac1{qdrs}=\frac1{\ell rs}=\phi(\ell)c_\ell(r,s).
\]

For \(h>H\), since \(qdrs\ll QDR^2\),
\[
\frac{hV}{qdrs}\gg \Lambda^5.
\]
The Fourier decay therefore gives a total tail bounded by
\[
x^{C_1}\exp\!\bigl(-c\Lambda^{5/2}\bigr),
\]
which is smaller than any fixed power of \(x^{-1}\), and hence smaller than every required logarithmic error. This is a genuine logarithmic saving.

---

## 7. Exact decomposition of the original dirty \(S_3'\)

For a tuple
\[
T=(q,d,r,s,n_1,n_2)
\]
retain the literal equality exclusions by defining
\[
\mathcal I_T
=
\sum_m\psi(m/V)
1_{mn_1\equiv a\;(\ell r)}
1_{mn_2\equiv a\;(\ell s)}
1_{mn_1\ne a}1_{mn_2\ne a}.
\tag{25}
\]
Partition the dirty tuples disjointly as follows:

1. \((r,s)>1\);
2. \((r,s)=1\) but \((s,\ell)>1\);
3. clean moduli, but \((n_1,n_2)>1\);
4. clean moduli and \((n_1,n_2)=1\), but
   \[
   0<|n_1-n_2|<L_{\rm sep}.
   \]

For a compatible tuple put
\[
g=(r,s),\qquad
L_T=\ell\frac{rs}{g}.
\]
Compatibility is
\[
n_1\equiv n_2\pmod{\ell g}.
\tag{26}
\]
Indeed,
\[
\gcd(\ell r,\ell s)=\ell g,
\]
and all inverses needed modulo \(\ell g\) exist from the inherent conditions
\[
(n_1,\ell r)=1,\qquad(n_2,\ell s)=1.
\]

Let \(b_T\) be the resulting residue modulo \(L_T\). Then
\[
\mathcal D
:=
\sum_{T\ {\rm dirty}}
\psi(q/Q)\eta_d(r)\overline{\eta_d(s)}
\alpha_{n_1}\overline{\alpha_{n_2}}\mathcal I_T
=
\mathcal Z_{\mathcal D}+\mathcal B_{\mathcal D},
\tag{27}
\]
where
\[
\mathcal Z_{\mathcal D}
=
Vh_0
\sum_{T\ {\rm dirty}}
\psi(q/Q)\eta_d(r)\overline{\eta_d(s)}
\alpha_{n_1}\overline{\alpha_{n_2}}\frac1{L_T},
\tag{28}
\]
and
\[
\mathcal B_{\mathcal D}
=
\sum_{T\ {\rm dirty}}
\psi(q/Q)\eta_d(r)\overline{\eta_d(s)}
\alpha_{n_1}\overline{\alpha_{n_2}}
\left(\mathcal I_T-\frac{Vh_0}{L_T}\right).
\tag{29}
\]
This is the actual original dirty contribution. It is separate from the algebraic \(M+P-Z_{\rm cl}\) estimate.

The dirty zero part can be bounded by the same divisor decompositions:
\[
\mathcal Z_{\mathcal D}
\ll
V\Lambda^C\left(\frac{U^2}{Yz}+U\right)
+
\frac{VU^2}{Y}\Lambda^{C-C_{\rm sep}}.
\tag{30}
\]
For \((r,s)>1\), one writes \(g\) as a rough common divisor. The nonzero compatibility count contributes
\[
\frac{U^2}{\ell g},
\]
which cancels the factor \(g\) in \(1/L_T=g/(\ell rs)\). The restricted weighted coefficient moments then contain
\[
\sum_{\substack{g>1\\g\ {\rm rough}}}\frac{\tau(g)^C}{g^2}\ll\frac1z,
\]
while the diagonal part is absorbed by \(VU\Lambda^C=x\Lambda^C\). The \((s,\ell)\) case uses the reciprocal \(p^{-1}\) from \(s\) and the reciprocal \(p^{-1}\) from \(q\) or \(d\). No \((q,d)=1\) assumption is made.

---

## 8. Actual boundary estimate and the remaining gap

For a compatible tuple, define
\[
\Delta_\psi(L,b)
=
\sum_m\psi(m/V)1_{m\equiv b\pmod L}
-\frac{Vh_0}{L}.
\]
Poisson and the stated Fourier decay give
\[
|\Delta_\psi(L,b)|
\le
\frac{V}{L}\sum_{h\ne0}
\left|\widehat\psi\!\left(\frac{hV}{L}\right)\right|
\ll 1.
\tag{31}
\]
More precisely, if \(V/L\ge1\), the right side is
\[
\ll \frac{V}{L}e^{-c\sqrt{V/L}},
\]
while for \(V/L<1\) it is \(O(1)\).

Because the scalar sum in (25) is nonnegative and the equality exclusions only remove terms,
\[
0\le\mathcal I_T
\le
\sum_m\psi(m/V)1_{m\equiv b_T\pmod{L_T}}.
\tag{32}
\]
Thus
\[
\left|\mathcal I_T-\frac{Vh_0}{L_T}\right|
\le
\frac{2Vh_0}{L_T}+|\Delta_\psi(L_T,b_T)|.
\tag{33}
\]
This is a valid estimate that keeps the exact-product exclusions literal; it does not expand them into a both-equality square.

Using (2)–(7) and only absolute values after the displayed \(\eta\)-factorization gives the following actual boundary bounds:
\[
\begin{array}{c|c}
\text{dirty class}
&
\text{periodic-boundary contribution}\\ \hline
(r,s)>1
&
\displaystyle
R^2\Lambda^C\frac{U^2+UY}{z}
\\[2mm]
(r,s)=1,\ (s,\ell)>1
&
\displaystyle
R^2\Lambda^C\frac{U^2+UY}{z}
\\[2mm]
(n_1,n_2)>1
&
\displaystyle
R^2\Lambda^C
\left(
\frac{U^2}{z}
+
UY\log\log\log x
\right)
\\[2mm]
0<|n_1-n_2|<L_{\rm sep}
&
\displaystyle
R^2U^2\Lambda^{C-C_{\rm sep}}.
\end{array}
\tag{34}
\]
These are not yet the required target bounds.

For example, the close-pair line is obtained explicitly from
\[
\begin{aligned}
&\sum_{q\sim Q,d\sim D}
\sum_{r,s\sim R}
|\eta_d(r)\eta_d(s)|
\frac{UL_{\rm sep}}{qd} \\
&\qquad\ll
UL_{\rm sep}R^2\Lambda^C
\left(\sum_{q\sim Q}\frac1q\right)
\left(\sum_{d\sim D}\frac{\tau(d)^C}{d}\right)
\ll R^2U^2\Lambda^{C-C_{\rm sep}}.
\end{aligned}
\tag{35}
\]
The one-variable shifted-divisor estimate does not reduce the factor \(R^2\): it estimates the \(n_1-n_2\) progression after \(r,s\) have been fixed. To improve (35), one needs a genuinely factorized or bilinear estimate in the two \(\eta_d\)-expansions. The prompt states that a mixed Cauchy version requires both marginals, but does not supply that quantitative mixed estimate.

### 8.1. Correct small/large prime ranges

The false inference
\[
p>z\Longrightarrow p^{-1}\le x^{-\delta/2}
\]
is not used.

#### Common factor of \(n_1,n_2\)

Choose \(p\mid(n_1,n_2)\), so \(z<p\le2U\) and \(p\nmid\ell\). Write \(n_i=pk_i\). The nonzero shifted variable is \(k_1-k_2\), with length \(O(U/p)\), and modulus \(f=\ell\).

Choose \(\delta'=\delta/2\).

* Small range:
  \[
  z<p\le x^{\delta/2}.
  \]
  Then
  \[
  \ell\le Ux^{-\delta}
  \le \frac{U}{p}x^{-\delta/2}.
  \tag{36}
  \]
  Thus the shifted-divisor hypothesis is satisfied.

* Large range:
  \[
  x^{\delta/2}<p\le2U.
  \]
  No shifted-divisor estimate is invoked. Directly, the nonzero count is
  \[
  \ll\frac{U^2}{p^2\ell},
  \]
  and the diagonal \(k_1=k_2\) contributes \(O(U/p)\).

The \(v=0\) term is not silently included in the shifted-divisor estimate; it is the explicit diagonal \(O(U/p)\). Summing gives
\[
\sum_{p>z}\frac1{p^2}\ll\frac1z,
\qquad
\sum_{z<p\le2U}\frac1p\ll\log\log\log x.
\tag{37}
\]

#### Common prime power of \(r,s\)

Choose \(p^k\mid(r,s)\). Compatibility implies
\[
n_1\equiv n_2\pmod{\ell p^k}.
\]
The shifted variable is \(v=n_1-n_2\), of length \(O(U)\).

* Small range:
  \[
  p^k\le x^{\delta/2}.
  \]
  Then
  \[
  \ell p^k
  \le Ux^{-\delta}p^k
  \le Ux^{-\delta/2}.
  \tag{38}
  \]

* Large range:
  \[
  p^k>x^{\delta/2}.
  \]
  Directly count nonzero multiples:
  \[
  \#\{v\ne0:v\equiv0\pmod{\ell p^k}\}
  \ll\frac{U}{\ell p^k}.
  \]
  The diagonal \(v=0\) is separately \(O(U)\).

After the two factorized coefficient sums, (4) supplies
\[
\frac{\tau(p^k)^C}{p^{2k}}.
\]
Thus the large prime-power contribution contains actual reciprocal factors
\[
\frac{\tau(p^k)^C}{p^{3k}}
\quad\text{for the nonzero part},
\qquad
\frac{\tau(p^k)^C}{p^{2k}}
\quad\text{for the diagonal part}.
\tag{39}
\]
This is the required prime-power check; no phrase “charged by divisor multiplicity” is being used as a substitute for a bound.

#### Common factor of \(s\) and \(\ell\)

In the disjoint case \((r,s)=1\), choose \(p\mid(s,\ell)\). Then the compatibility modulus is still \(\ell\), so
\[
\ell\le Ux^{-\delta}\le Ux^{-\delta/2}.
\]
No prime-power split is needed for the shifted variable. The reciprocal savings are instead:

* \(p^{-1}\) from the restricted \(s\)-factor;
* \(p^{-1}\) from the restricted \(q\)- or \(d\)-sum.

Thus the coefficient factor is \(p^{-2}\), and summing over \(p>z\) gives \(O(1/z)\).

#### Close pairs

Here
\[
f=\ell,\qquad |I'|\le L_{\rm sep}.
\]
Since
\[
\ell\le Ux^{-\delta}
=L_{\rm sep}\Lambda^{C_{\rm sep}}x^{-\delta}
\le L_{\rm sep}x^{-\delta/2}
\]
eventually, the shifted-divisor length condition is valid. Zero is excluded because the close-pair class has \(n_1\ne n_2\). The remaining issue is not this length check; it is the factorized \(r,s\) boundary sum in (35).

#### Equality restoration

No shifted-divisor estimate is needed in (20)–(22). The modulus is \(qds\), and the direct count of nonzero multiples is valid whether or not \(qds\le Ux^{-\delta'}\). This avoids an unjustified short-interval invocation.

---

## 9. Exact conditional lemma

Let
\[
\mathcal E_{\rm known}
=
(M+P-Z_{\rm cl})
+\mathcal E_{\rm eq}
+\mathcal E_{\rm tail}
+\mathcal Z_{\mathcal D}.
\]
From (19), (22), (30), the Fourier-tail estimate, and
\[
Y\le Ux^{-\delta},\qquad U\ge x^\delta,
\]
one obtains
\[
\boxed{
\mathcal E_{\rm known}
\ll_A
\frac{VU^2}{Y\Lambda^A}
+
RU\,x^{o(1)}
\qquad(A>0).}
\tag{40}
\]
Indeed,
\[
\frac{VU^2}{Y}\ge VU x^\delta=x^{1+\delta},
\]
so the \(x\Lambda^C\) terms are absorbed, while
\[
z=x^{1/(\log\log x)^3}\gg \Lambda^{A+C}
\]
absorbs the \(1/z\) terms. The choice of \(C_{\rm sep}\) is made after the fixed constants in the factorized estimates.

The exact identity currently proved is therefore
\[
\boxed{
S_3'
=
M+P+VE_2+\mathcal E_{\rm known}+\mathcal B_{\mathcal D},}
\tag{41}
\]
where \(\mathcal B_{\mathcal D}\) is the literal dirty residual (29), including all \(q,d,r,s,n_1,n_2\) sums, all divisors \(d\mid\ell\), the complex coefficients, and both exact-product exclusions.

A sufficient missing hypothesis is the following.

### Factorized dirty-boundary hypothesis

For every fixed \(A>0\),
\[
\boxed{
|\mathcal B_{\mathcal D}|
\ll_A
\frac{VU^2}{Y\Lambda^A}
+
RU\,x^{o(1)}.}
\tag{42}
\]
Under (42), (41) immediately gives
\[
S_3'=M+P+VE_2+O_A\!\left(
\frac{VU^2}{Y\Lambda^A}+RUx^{o(1)}
\right).
\]

The displayed one-variable estimate does not prove (42). In particular, the close-pair component alone leaves (35), and a mixed Cauchy argument would have to supply both factorized marginals and keep the exact-product exclusions. No such quantitative mixed estimate is present in the frozen input.

---

## 10. Author self-audit

* **Poisson normalization:** every zero mode is \(Vh_0/L\); no intermediate \(V/L\) is used.
* **CRT phase:** equation (23) has no extra \(1/(qdrs)\).
* **Inverses:** only \((n_1s,qdr)=1\) and \((n_2qdr,s)=1\) are asserted. The false claim \((n_2,qdrs)=1\) is not used.
* **CRT compatibility:** the clean congruences are compatible exactly when \(n_1\equiv n_2\pmod\ell\).
* **All modulus divisors:** conditions on \(d\mid\ell=qd\) are split into the \(q\)- and \(d\)-factorizations; no \((q,d)=1\) assumption occurs.
* **Prime ranges:** common \(n\)-factors are split at \(x^{\delta/2}\), not at \(z\); all primes up to \(2U\) are covered. Common \(r,s\)-powers are split at \(p^k=x^{\delta/2}\), and all possible prime powers up to the support are covered by reciprocal estimates.
* **Zero shifted values:** diagonals are explicitly separated whenever the shifted-divisor estimate excludes \(v=0\). Close and equality-restoration arguments use nonzero differences and therefore have no artificial \(+1\).
* **Exact products:** \(mn_i\ne a\) remains in \(\mathcal I_T\). For dirty tuples, (32)–(33) are used instead of expanding both equalities. For clean tuples, the exact equality correction is bounded separately by (20)–(22).
* **Logarithmic versus power savings:** \(1/z\) is retained as \(e^{-\log x/(\log\log x)^3}\), stronger than every logarithmic saving but not replaced by a fictitious fixed power. The large-prime \(p^{-2}\) and prime-power sums are displayed. The \(\sum1/p\) remainder is explicitly \(O(\log\log\log x)\), not \(x^\varepsilon\).
* **\(x^{o(1)}\) usage:** only the divisor count for the exact product \(mn=a\) is written as \(x^{o(1)}\); all log-sensitive estimates retain powers of \(\log x\).
* **No spectral input:** none is used. \(P\) is not estimated, and no moving-residue reciprocity step is performed.

Thus the clean CRT/equality bridge and the algebraic \(M+P\) identity are repaired, but the full original \(S_3'\) cleaning estimate remains conditional on the explicit factorized boundary bound (42).
