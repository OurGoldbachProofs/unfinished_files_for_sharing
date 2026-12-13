## Verdict

With the definitions in the question, the clean CRT expansion does re-extend to the full \(M+P\), and the equality removal can be restored at the stated scale. I find no failure at the required total scale. The literal clean-only identity is false, but the failure is repaired by the exact-product terms below.

The two points that must not be conflated are:

1. \(M+P\) is exactly the unrestricted zero-frequency congruence kernel, not the zero mode of the cleaned kernel.
2. One must retain \(mn_i\ne a\) while estimating dirty tuples. Expanding the two exclusions and bounding the resulting “both equalities” square separately is the wrong route.

Throughout, constants denoted \(C\) are fixed and come only from the factorized coefficient and divisor estimates.

---

## 1. Entry normalization

Use
\[
\widehat\psi(t)=\int_{\mathbb R}\psi(u)e(-tu)\,du,
\qquad h_0=\widehat\psi(0).
\]
For \(L\ge1\),
\[
\sum_{m\equiv b\pmod L}\psi(m/V)
=
\frac{V}{L}\sum_{h\in\mathbb Z}
\widehat\psi\!\left(\frac{hV}{L}\right)e\!\left(\frac{hb}{L}\right).
\]
Thus the zero frequency contributes \(Vh_0/L\), with no missing \(V\), \(h_0\), or support normalization.

Also,
\[
\sum_{b\bmod \ell}^{*}A_r(b)=B_r,
\]
because the union of the reduced residue classes modulo \(\ell\) counts precisely the integers coprime to \(\ell r\). Hence
\[
\begin{aligned}
\sum_{b\bmod\ell}^{*}D_r(b)\overline{D_s(b)}
&=
\sum_b^{*}A_r(b)\overline{A_s(b)}
-\frac{B_r\overline{B_s}}{\phi(\ell)}.
\end{aligned}
\]
Consequently,
\[
\boxed{
M+P
=
Vh_0\sum_{q,d,r,s}
\psi(q/Q)\eta_d(r)\overline{\eta_d(s)}
\,\phi(\ell)c_\ell(r,s)
\sum_{b\bmod\ell}^{*}A_r(b)\overline{A_s(b)}.}
\tag{1}
\]
This is an exact algebraic identity. No estimate on \(P\) is used.

Moreover, prime-power comparison of the four \(\phi\)-factors gives
\[
\phi(\ell)c_\ell(r,s)
=
\frac1{\ell rs}
\prod_{\substack{p\mid(r,s)\\p\nmid\ell}}
\left(1-\frac1p\right)^{-1}.
\tag{2}
\]
Since every prime dividing \(r,s\) is \(>z\),
\[
\phi(\ell)c_\ell(r,s)
\ll \frac{(\log x)^C}{\ell rs}.
\tag{3}
\]
On clean tuples, the product in (2) is empty and
\[
\phi(\ell)c_\ell(r,s)=\frac1{\ell rs}.
\]

---

## 2. Factorized coefficient bounds

The factorization
\[
\eta_d(r)=
\sum_{\substack{s_0t_0=d\\u_0v_0=r}}
\gamma_2(u_0s_0)\gamma_3(v_0t_0)
\]
is enough to sum \(r\) with the CRT weight. Expanding absolutely and using only
\(|\gamma_2|,|\gamma_3|\le1\), the fixed interval supports, and divisor bounds gives, for fixed \(C\),
\[
\sum_{r\sim R}\frac{|\eta_d(r)|}{r}
\ll \tau(d)^C(\log x)^C,
\tag{4}
\]
and, for a prime power \(p^k\),
\[
\sum_{\substack{r\sim R\\p^k\mid r}}\frac{|\eta_d(r)|}{r}
\ll
\frac{\tau(d)^C\tau(p^k)^C(\log x)^C}{p^k}.
\tag{5}
\]
The same argument gives
\[
\sum_{r\sim R}|\eta_d(r)|
\ll R\,\tau(d)^C(\log x)^C,
\tag{6}
\]
and
\[
\sum_{r\sim R}\frac{(m,r)|\eta_d(r)|}{r}
\ll \tau(dm)^C(\log x)^C.
\tag{7}
\]
For (7), write
\[
(m,r)=\sum_{h\mid(m,r)}\phi(h)
\]
and apply (5), then sum over \(h\mid m\).

The corresponding \(d\)-sums retain every divisor of \(\ell=qd\); no assumption \((q,d)=1\) is made. In particular,
\[
\sum_{d\sim D}\frac{\tau(d)^C}{d}\ll(\log x)^C,
\qquad
\sum_{d\sim D}\tau(d)^C\ll D(\log x)^C.
\tag{8}
\]
The conditions \(p^k\mid qd\) are split into \(p^k\mid q\) and \(p^k\mid d\); the latter is inserted into the \(s_0t_0=d\) factorization. This is where all modulus divisors \(d\mid\ell\) remain present.

---

## 3. Re-extension of the clean zero mode to full \(M+P\)

For the original interval supports,
\[
|A_r(b)|\ll \frac U\ell+1,
\]
and therefore
\[
\sum_{b\bmod\ell}^{*}|A_r(b)\overline{A_s(b)}|
\ll \frac{U^2}{\ell}+U.
\tag{9}
\]

### 3.1. Dirty \((r,s)\) and \((s,\ell)\)

If \((r,s)>1\), choose \(p\mid(r,s)\), \(p>z\). Formula (3), followed by (5) in both \(r\) and \(s\), contributes \(p^{-2}\). If \((s,\ell)>1\), choose \(p\mid(s,\ell)\). The factor \(1/\ell\) supplies one \(p^{-1}\), and the factor \(1/s\) supplies another. The cases \(p\mid q\) and \(p\mid d\) are both retained as above.

Thus
\[
\sum_{p>z}\frac{\tau(p)^C}{p^2}\ll \frac1z.
\]
Using (9),
\[
\begin{aligned}
&\sum_{\substack{q,d,r,s\\(r,s)>1\ \text{or}\ (s,\ell)>1}}
\psi(q/Q)|\eta_d(r)\eta_d(s)|
\phi(\ell)c_\ell(r,s)
\sum_b^*|A_r(b)A_s(b)| \\
&\qquad\ll
\frac{(\log x)^C}{z}
\sum_{q\sim Q,d\sim D}
\left(\frac{U^2}{(qd)^2}+\frac{U}{qd}\right) \\
&\qquad\ll
(\log x)^C\left(\frac{U^2}{Yz}+U\right).
\end{aligned}
\tag{10}
\]
Multiplication by \(Vh_0\) gives
\[
\ll
\frac{VU^2(\log x)^C}{Yz}+x(\log x)^C.
\tag{11}
\]

There is no exclusion of \((r,\ell)\); it is not needed.

### 3.2. Dirty \((n_1,n_2)\)

On clean \(r,s\), the kernel is \(1/(\ell rs)\). Since \(n_1,n_2\) are \(z\)-rough and coprime to \(\ell\), a common prime \(p\mid(n_1,n_2)\) satisfies \(p\nmid\ell\). Writing \(n_i=pk_i\), the congruence becomes
\[
k_1\equiv k_2\pmod\ell.
\]
The number of pairs is at most
\[
\frac{U^2}{p^2\ell}+\frac{U}{p}.
\]
Therefore
\[
\sum_{p>z}
\left(\frac{U^2}{p^2\ell}+\frac{U}{p}\right)
\ll
\frac{U^2}{\ell z}+U(\log x)^C.
\tag{12}
\]
After (4), the \(q,d,r,s\) sums give
\[
\ll
\frac{VU^2(\log x)^C}{Yz}+x(\log x)^C.
\tag{13}
\]
Every diagonal \(n_1=n_2\) is included here: since \(U\ge x^\delta\), a supported rough integer is not \(1\), and hence has a prime divisor \(>z\).

### 3.3. Close pairs

Put
\[
L_{\rm sep}=\frac{U}{(\log x)^{C_{\rm sep}}}.
\]
For fixed \(\ell\),
\[
\#\{n_1,n_2\sim U:
n_1\equiv n_2\pmod\ell,\ 0<|n_1-n_2|\le L_{\rm sep}\}
\ll
\frac{U^2}{\ell(\log x)^{C_{\rm sep}}}+U.
\tag{14}
\]
Again the weighted \(q,d,r,s\) sum gives
\[
\ll
\frac{VU^2(\log x)^{C-C_{\rm sep}}}{Y}
+x(\log x)^C.
\tag{15}
\]

Combining (11), (13), and (15) proves the quantitative re-extension of the clean zero-frequency count to the full expression (1). In particular, this is not being inferred from an unfiltered Gram-kernel counting identity: the dirty zero-frequency terms themselves have been bounded.

---

## 4. Equality removal and restoration

Write
\[
X_r(m)=
\sum_{\substack{n\\(n,\ell r)=1}}
\alpha_n\,1_{mn\equiv a\pmod{\ell r}}\,1_{mn\ne a}.
\tag{16}
\]
This representation is preferable to expanding \(X=G-E\): if \(mn=a\), the congruence indicator is already \(1\), so the corresponding term vanishes identically.

### 4.1. The stated first-moment normalization

For fixed \(m\), the equality \(mn=a\) determines at most one \(n\). The number of admissible \(m\) is at most \(\tau(|a|)^C=x^{o(1)}\). Using (6) and (8),
\[
\sum_{q,d,m,r}
\psi(q/Q)\psi(m/V)|\eta_d(r)|
\,1_{mn=a}
\ll
QD\,R\,x^{o(1)}
=
YR\,x^{o(1)}.
\tag{17}
\]
Thus the claimed first-moment cost has the correct normalization.

### 4.2. Restoring one exact product in the clean zero count

Suppose equality occurs in the \(r\)-factor:
\[
mn_1=a.
\]
The other factor is periodic. Since \((a,qds)=1\) on the \(s\)-support and \(m\mid a\),
\[
(m,\ell)=1.
\]
The remaining congruence is
\[
mn_2\equiv a=mn_1\pmod{\ell s},
\]
or
\[
\frac{\ell s}{(m,s)}\mid n_2-n_1.
\tag{18}
\]
On clean tuples \(n_2\ne n_1\). This is essential: the number of nonzero differences in the interval is
\[
\ll \frac{U(m,s)}{\ell s},
\tag{19}
\]
with no \(+1\) term. The would-be \(+1\) is precisely \(n_2=n_1\), which would make both exact products hold.

Using (7) for the \(s\)-sum, (6) for the unweighted \(r\)-sum, and (8),
\[
\begin{aligned}
\text{one-equality contribution}
&\ll
x^{o(1)}
\sum_{q\sim Q,d\sim D}
\frac1{qd}
\sum_{r\sim R}|\eta_d(r)|
\sum_s\frac{(m,s)|\eta_d(s)|}{s}\,U \\
&\ll RU\,x^{o(1)}.
\end{aligned}
\tag{20}
\]
The symmetric case \(mn_2=a\) is identical. Both equalities imply \(n_1=n_2\), and therefore do not occur after the \((n_1,n_2)=1\) cleaning.

This also explains the normalization: in the linear estimate there is no \(1/\ell\) CRT factor, giving \(YR\); in the zero-mode restoration, (19) supplies \(1/\ell\), reducing the \(q,d\) sum to a logarithm.

---

## 5. Dirty tuples in the original \(S_3'\)

For two periodic congruences, put
\[
L=\operatorname{lcm}(\ell r,\ell s)
=\ell\,\operatorname{lcm}(r,s).
\]
For a compatible pair,
\[
\sum_m\psi(m/V)
1_{mn_1\equiv a\pmod{\ell r}}
1_{mn_2\equiv a\pmod{\ell s}}
=
\frac{V}{L}+\text{boundary}.
\tag{21}
\]
The equality exclusions are kept in the boundary term; they are not expanded into a separate square.

After expanding \(\eta_d\), the boundary is handled by the quoted shifted-divisor estimate. The relevant length/modulus checks are as follows.

### Close pairs

Here the shifted variable has length
\[
L_0=\frac{U}{(\log x)^{C_{\rm sep}}},
\]
and the common modulus is \(\ell\). Since
\[
\ell\le Y\le Ux^{-\delta},
\]
we have, for any fixed \(\delta'<\delta\) and sufficiently large \(x\),
\[
\ell\le L_0x^{-\delta'}.
\tag{22}
\]

### Common rough factor of \(n_1,n_2\)

For \(p\mid(n_1,n_2)\), write \(n_i=pk_i\). The shifted interval has length \(U/p\), while the modulus is \(\ell\). Since \(p>z=x^{1/(\log\log x)^3}\), choose, for example, \(\delta'=\delta/2\). Eventually
\[
\frac1p\le x^{-1/(\log\log x)^3}
\le x^{-\delta/2},
\]
and hence
\[
\ell\le Ux^{-\delta}
\le \frac Up x^{-\delta'}.
\tag{23}
\]

### Common rough factor of \(r,s\)

For a prime power \(p^k\mid(r,s)\), the compatibility modulus may be taken no larger than \(\ell p^k\). Split at
\[
p^k\le x^{\delta/4}.
\]
In the small range,
\[
\ell p^k
\le Ux^{-3\delta/4}
\le Ux^{-\delta/2}.
\tag{24}
\]
For \(p^k>x^{\delta/4}\), the factor is charged directly by its divisor multiplicity; this is a power saving and does not enter a logarithmically sensitive term.

### Common factor of \(s,\ell\)

The same prime-power split applies. The factor \(p^k\mid\ell=qd\) is retained through both the \(q\)-sum and the \(s_0t_0=d\) factorization. No coprimality of \(q,d\) is assumed.

Thus every invocation of the shifted-divisor estimate satisfies
\[
f\le Lx^{-\delta'}
\]
for a fixed \(\delta'>0\). If a factor interval is narrower than the displayed \(L\), it is partitioned into fixed dyadic slices; slice endpoints are charged to the same divisor bound. The mixed Cauchy version is applied only after both factorized marginals have been retained, and the zero shifted value is excluded.

The resulting dirty-tuple bounds are
\[
\frac{VU^2(\log x)^C}{Yz}+x(\log x)^C
\tag{25}
\]
for the rough common-factor cases, and
\[
\frac{VU^2(\log x)^{C-C_{\rm sep}}}{Y}
+x(\log x)^C
\tag{26}
\]
for close pairs. Complex coefficients cause no issue because every factorization estimate above is absolute.

---

## 6. Clean Poisson expansion

For clean tuples,
\[
(r,s)=(s,\ell)=1,
\qquad
(n_1,\ell r)=(n_2,\ell s)=1,
\qquad
(n_1,n_2)=1,
\]
and
\[
n_1\equiv n_2\pmod\ell.
\]
Then
\[
\gcd(\ell r,\ell s)=\ell,
\qquad
\operatorname{lcm}(\ell r,\ell s)=\ell rs=qdrs.
\]
The two congruences are compatible, and their common solution class is represented by
\[
m\equiv a n_1^{-1}\pmod{qdr},
\qquad
m\equiv a n_2^{-1}\pmod{s}.
\]
The inverses in the second displayed modulus are legitimate because
\[
(s,qdr)=1,\qquad (n_2,qdrs)=1.
\]

The zero frequency is exactly \(Vh_0/(\ell rs)\). Since
\[
\frac1{\ell rs}=\phi(\ell)c_\ell(r,s)
\]
on clean tuples, the unrestricted version is precisely \(M+P\) by (1).

For \(h\ne0\), the CRT residue gives
\[
e\!\left(
\frac{ah}{qdrs}
\left[
\frac{\overline{n_1s}}{qdr}
+
\frac{\overline{n_2qdr}}{s}
\right]
\right),
\]
which is the phase stated in the question. With
\[
H\asymp \frac{QDR^2(\log x)^5}{V},
\]
the omitted Fourier tail is
\[
\ll \exp\!\bigl(-c(\log x)^{5/2}\bigr)
\]
times the corresponding divisor factors, and is therefore smaller than any fixed negative power of \(\log x\). This is a genuine logarithmic saving, not an \(x^\varepsilon\) replacement.

Define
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
\frac{ah\,\overline{n_1s}}{qdr}
+
\frac{ah\,\overline{n_2qdr}}s
\right).
\tag{27}
\]
This is exactly the requested stopping point; no reciprocal phase separation is used.

---

## 7. Final identity and error

Choose \(C_{\rm sep}\) after the fixed constants in the factorized divisor estimates and the shifted-divisor estimate. Then
\[
\boxed{
S_3'=M+P+VE_2+\mathcal E
}
\tag{28}
\]
with
\[
\boxed{
\mathcal E
\ll_A
\frac{VU^2}{Y(\log x)^A}
+
RU\,x^{o(1)}
\qquad\text{for every fixed }A>0.
}
\tag{29}
\]

Indeed:

- The terms in (11) are absorbed because
  \[
  z=x^{1/(\log\log x)^3}\gg(\log x)^{A+C}.
  \]
- The close-pair terms are absorbed by choosing \(C_{\rm sep}\) sufficiently large.
- The \(x(\log x)^C\) boundary is absorbed because
  \[
  \frac{VU^2}{Y}=x\frac UY\gg x^{1+\delta}.
  \]
- The exact-product restoration is \(RUx^{o(1)}\) by (20).
- The prime savings are retained as \(1/z\) or fixed power savings; they are never replaced by \(x^\varepsilon\) in a log-sensitive estimate.

Thus the \(r=s=\ell=1\), single-supported-\(\alpha\) example only disproves the uncleaned literal identity. It does not disprove (28): the missing diagonal/exact-product contribution is among the quantitatively restored terms. No estimate of the full positive term \(P\), no spectral input, and no moving-residue reciprocity step is needed.
