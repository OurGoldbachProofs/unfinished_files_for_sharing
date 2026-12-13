## Verdict: verified proposal, conditional on the supplied GRH input

The prior “incompatible” verdict is incorrect. Its own upper bound contains
\[
\frac{x(\log x)^{C_B}}{\ell}\ll x^{1-\lambda}(\log x)^{C_B}
=o\!\left(\frac{x}{(\log x)^A}\right)
\]
because \(\lambda>0\) is fixed. Thus no alteration of the comparator is necessary. The proposed lower example \(x/(\ell\log\log x)\) is likewise smaller than the requested target and is not a falsifier.

The restricted periodic-column estimate is therefore valid in the stated range, using one fixed logarithmic cutoff. This does not prove unrestricted Type II or any Goldbach statement.

### Error/range table

Write \(M\asymp x^u\), \(\ell\asymp x^\lambda\), and \(Q=(\log x)^L\). The hypotheses imply
\[
u+\frac{\lambda}{2}\le \frac12-\delta,
\qquad
u+\lambda\le 1-u-2\delta<1.
\]

| Contribution | Bound after summing over rows | Exponent/status |
|---|---:|---|
| Fourier modulus | \(m\ell\ll x^{u+\lambda}\le x^{1-u-2\delta}\) | GRH applies at \(y\asymp x\) |
| Character/GRH error | \(x^{1/2+u+\lambda/2}\log^{O_B}x\) | \(\le x^{1-\delta}\log^{O_B}x\) |
| Complete-period comparator error | \(x^{u+\lambda+o(1)}\) | margin \(1-u-\lambda\ge u+2\delta\) |
| Prime-power and endpoint exceptions | \(x^{u+o(1)}\) | polynomial saving |
| Rows \((m,N)>1\) | \(x^{u+o(1)}\) | polynomial saving |
| Rows \(\ell\mid m\) | \(x^{o(1)}(Q+\log x)(x/\ell+x/M)\) | exponent \(\max(1-\lambda,1-u)+o(1)\) |
| Cutoff tail in \(A_Q(m)\) | \(x\log^{C(B)}x/Q\) | choose one fixed \(L\) |
| Excluded-column defect | \(x\log^{C(B)}x/\ell\) | exponent \(1-\lambda+o(1)\) |

For definiteness, put \(k=\lceil B\rceil+1\) and \(C(B)=2^k\). The standard integer divisor-moment estimate
\[
\sum_{n\le X}\tau(n)^k\ll_k X(\log X)^{2^k-1}
\]
suffices for every divisor-weight bound below. Choose one integer
\[
L>A+C(B)+1.
\]
Any larger fixed \(L\) is also acceptable; the period error remains polynomially smaller than \(x\).

---

## Corrected theorem

Let
\[
\mathcal M_x=(M,2M]\cap\bigl((x/2)^{.24},x^{.76}\bigr],
\qquad
\mathcal J_m=J\cap\left(\frac{x}{2m},\frac{x}{m}\right],
\]
and let \(L_m\) be the real length of \(\mathcal J_m\). Thus
\[
0\le L_m\le \frac{x}{2m}.
\]

For a good row \((m,N)=1,\ \ell\nmid m\), define
\[
a_m\equiv Nm^{-1}\pmod\ell,
\qquad
\widetilde K_m=\frac1{\ell-1}
\sum_{\substack{r\bmod\ell\\r\ne a_m}}K(r),
\qquad
\overline K=\frac1\ell\sum_{r\bmod\ell}K(r),
\]
and
\[
A_Q(m)=\sum_{\substack{d\mid m\\d\le Q}}\frac{\mu^2(d)}{\varphi(d)}.
\]

Then, with the original comparator \(b_h^*\) unchanged,
\[
\boxed{
\begin{aligned}
S
={}&
\sum_{\substack{m\in\mathcal M_x\\(m,N)=1,\ \ell\nmid m}}
\xi_m L_m
\left(
\frac m{\varphi(m)}\widetilde K_m
-
A_Q(m)\overline K
\right)\\
&\quad+
O_{A,B,\delta,u,\lambda}\!\left(\frac{x}{(\log x)^A}\right).
\end{aligned}}
\tag{1}
\]
Consequently,
\[
\boxed{
|S|\ll_{A,B,\delta,u,\lambda}\frac{x}{(\log x)^A}.
}
\tag{2}
\]

The implied constant is uniform in admissible \(J,K,\xi,\ell\), and in the fixed multiplicative constants implicit in \(M\asymp x^u\) and \(\ell\asymp x^\lambda\). It is not uniform as \(\lambda\downarrow0\).

---

## 1. Good rows: unit-group norm and prime principal term

Fix a row with \((m,N)=1\) and \(\ell\nmid m\). Since \(\ell\nmid N\), also \((m,\ell)=1\). Put
\[
G=(\mathbf Z/m\ell\mathbf Z)^\times.
\]
For \(b\in G\), define
\[
W_m(b)=
\mathbf 1_{b\equiv N\pmod m}
K\!\left((N-b)m^{-1}\bmod\ell\right).
\]

Under CRT,
\[
G\simeq(\mathbf Z/m\mathbf Z)^\times
\times(\mathbf Z/\ell\mathbf Z)^\times.
\]
Writing \(b=(b_m,b_\ell)\), one has
\[
W_m(b)=F_m(b_m)H_{m,\ell}(b_\ell),
\]
where
\[
F_m(b_m)=\mathbf1_{b_m=N\bmod m},
\qquad
H_{m,\ell}(b_\ell)
=K\!\left((N-b_\ell)m^{-1}\bmod\ell\right).
\]
The possible support has size at most
\[
\varphi(m)(\ell-1)=|G|.
\]

Use normalized Fourier coefficients
\[
\widehat W(\chi)=\frac1{|G|}
\sum_{b\in G}W(b)\overline{\chi(b)}.
\]
Then
\[
\widehat W(\chi_m\chi_\ell)
=\widehat F_m(\chi_m)\widehat H_{m,\ell}(\chi_\ell).
\]
Since \(N\) is a unit modulo \(m\),
\[
\widehat F_m(\chi_m)
=\frac{\overline{\chi_m(N)}}{\varphi(m)},
\qquad
\sum_{\chi_m}|\widehat F_m(\chi_m)|=1.
\]
Parseval on \((\mathbf Z/\ell\mathbf Z)^\times\) gives
\[
\sum_{\chi_\ell}
|\widehat H_{m,\ell}(\chi_\ell)|^2
=
\frac1{\ell-1}
\sum_{b_\ell\ne0}|H_{m,\ell}(b_\ell)|^2
\le1.
\]
Hence Cauchy–Schwarz gives
\[
\boxed{
\sum_{\chi\bmod m\ell}|\widehat W_m(\chi)|
\le \sqrt{\ell-1}.
}
\tag{3}
\]
There is no \(\sqrt{\varphi(m)}\) or \(\ell\) factor.

As \(b_\ell\) runs through the nonzero residues modulo \(\ell\), the argument
\[
(N-b_\ell)m^{-1}
\]
runs through every residue except
\[
a_m=Nm^{-1}\pmod\ell.
\]
Moreover \(a_m\ne0\), since \(\ell\nmid N\). Thus \(K(0)\) is included, and
\[
\widehat W_m(\chi_0)
=
\frac1{\varphi(m)}\widetilde K_m.
\tag{4}
\]

### Prime-power exceptions

Under \(p=N-mn\), the condition \(mn\in(x/2,x]\) gives
\[
p\in[x,3x/2).
\]
If \(p=q^a\) and \(q\mid m\), then
\[
q\mid N-mn,\qquad q\mid mn,
\]
so \(q\mid N\), contradicting \((m,N)=1\). Hence no prime power based on a prime divisor of \(m\) occurs.

The only nonunit prime-power arguments modulo \(m\ell\) are powers of \(\ell\). In addition, powers \(q^a\) with \(q\mid N\) correspond to rows where \((n,N)>1\), so the comparator mask vanishes. It is convenient to remove both types. For each fixed prime \(q\), the interval \([x,3x/2)\) contains at most one power \(q^a\), because consecutive powers differ by a factor at least \(2\). Their total cost in a row is therefore
\[
O((\omega(N)+1)\log x).
\tag{5}
\]
This uses the actual weight \(\Lambda(q^a)=\log q\).

Extending \(W_m\) by zero off \(G\), Fourier inversion gives
\[
\sum_p\Lambda(p)W_m(p)
=
\sum_{\chi\bmod m\ell}\widehat W_m(\chi)
\bigl(\psi(y_2,\chi)-\psi(y_1,\chi)\bigr),
\]
where \(x\le y_1<y_2<3x/2\). Endpoint conventions change the sum by \(O(\log x)\).

The modulus satisfies
\[
m\ell\ll x^{u+\lambda}<x,
\]
so the supplied uniform GRH input applies:
\[
\psi(y,\chi)
=\delta_\chi y+O\!\left(\sqrt y\log^2(m\ell y)\right).
\]
Using (3), the two endpoints, and (4), the total character error in a row is
\[
O\!\left(\sqrt{x\ell}\log^2x\right).
\]
The principal main term is \(y_2-y_1=mL_m\), not a factor \(\varphi(m\ell)/(m\ell)\) times that length. Therefore
\[
\boxed{
P_m=
\frac{mL_m}{\varphi(m)}\widetilde K_m
+
O\!\left(
\sqrt{x\ell}\log^2x+
(\omega(N)+1)\log x
\right).
}
\tag{6}
\]

Summing over rows with \(|\xi_m|\le\tau(m)^B\) gives
\[
\sum_m\tau(m)^B\sqrt{x\ell}\log^2x
\ll_B
x^{1/2+u+\lambda/2}\log^{O_B}x
\ll x^{1-\delta}\log^{O_B}x.
\tag{7}
\]

---

## 2. Exact comparator mean and full-period error

For a good row, \((m,N)=1\), so
\[
\mathbf1_{(mn,N)=1}=\mathbf1_{(n,N)=1}.
\]
Let \(R=\operatorname{rad}(N)\). Then
\[
\mathbf1_{(n,N)=1}
=\sum_{\substack{r\mid R\\r\mid n}}\mu(r).
\]
Thus the comparator row is
\[
\begin{aligned}
B_m
={}&\frac N{\varphi(N)}
\sum_{r\mid R}\mu(r)
\sum_{\substack{d\le Q\\(d,N)=1}}
\frac{\mu(d)}{\varphi(d)}\\
&\qquad\qquad\times
\sum_{rj\in\mathcal J_m}
K(rj\bmod\ell)c_d(N-mrj).
\end{aligned}
\tag{8}
\]

Only squarefree \(d\) occur. Put
\[
g=(m,d),\qquad h=d/g.
\]
Then \((g,h)=1\), \(g\mid m\), and
\[
c_d(N-mrj)=c_g(N)c_h(N-mrj).
\]
Because \(g\mid m\), \((m,N)=1\), and \(g\) is squarefree,
\[
c_g(N)=\mu(g).
\]
Also \(mr/g\) is invertible modulo \(h\): every common prime of \(m\) and \(d\) was removed in \(g\), while \((r,d)=1\). Hence
\[
\frac1h\sum_{j\bmod h}c_h(N-mrj)
=
\begin{cases}
1,&h=1,\\
0,&h>1.
\end{cases}
\]
Consequently,
\[
\frac1h\sum_{j\bmod h}c_d(N-mrj)
=
\begin{cases}
\mu(d),&h=1,\\
0,&h>1.
\end{cases}
\tag{9}
\]
The condition \(h=1\) is exactly \(d\mid m\).

Since \(\ell>Q\ge d\), one has \((h,\ell)=1\). Also \((r,\ell)=1\), so multiplication by \(r\) permutes the residues modulo \(\ell\). The joint period is therefore \(h\ell\), and its exact mean is
\[
\mathbf1_{d\mid m}\mu(d)\overline K.
\tag{10}
\]

For fixed \(r,d\), the summand has period dividing \(h\ell\le d\ell\) and absolute value at most \(\varphi(d)\). Thus, for any interval, including one shorter than a period,
\[
\sum_j K(rj)c_d(N-mrj)
=
(\text{length})\,\mathbf1_{d\mid m}\mu(d)\overline K
+
O(d\ell\varphi(d)).
\tag{11}
\]
After division by \(\varphi(d)\), summation over \(d\le Q\) gives \(O(\ell Q^2)\). Summing over \(r\mid R\) gives
\[
O\!\left(
\frac N{\varphi(N)}2^{\omega(N)}\ell Q^2
\right).
\tag{12}
\]
This remains valid when \(r>x/m\), in which case the corresponding \(j\)-interval is empty, and for arbitrary \(J\).

The main term is
\[
\frac N{\varphi(N)}
L_m\overline K
\left(\sum_{r\mid R}\frac{\mu(r)}r\right)
\sum_{\substack{d\mid m\\d\le Q}}
\frac{\mu^2(d)}{\varphi(d)}.
\]
For a good row, every \(d\mid m\) automatically satisfies \((d,N)=1\). Finally,
\[
\sum_{r\mid R}\frac{\mu(r)}r
=\prod_{q\mid N}\left(1-\frac1q\right)
=\frac{\varphi(N)}N.
\]
Therefore
\[
\boxed{
B_m=L_mA_Q(m)\overline K
+
O\!\left(
\frac N{\varphi(N)}2^{\omega(N)}\ell Q^2
\right).
}
\tag{13}
\]
Here
\[
\frac N{\varphi(N)}2^{\omega(N)}=N^{o(1)}.
\]
After summing over rows, the error is
\[
x^{u+\lambda+o(1)},
\]
and
\[
1-u-\lambda\ge u+2\delta>0.
\]

---

## 3. Exceptional rows

Partition the row set disjointly into:

1. \((m,N)=1,\ \ell\nmid m\);
2. \((m,N)>1,\ \ell\nmid m\);
3. \(\ell\mid m\), including overlaps with \((m,N)>1\).

### Rows with \((m,N)>1,\ \ell\nmid m\)

The comparator is exactly zero. If \(q\mid(m,N)\) and
\[
N-mn=q^a,
\]
then \(q\mid N-mn\), so the base of the prime power must be \(q\). For each common prime \(q\), at most one \(q^a\) lies in \([x,3x/2)\), and for each \(m,q^a\) the value of \(n\) is unique. Hence the total is
\[
\ll
\sum_{m\asymp M}\tau(m)^B\omega(N)\log x
\ll x^{u+o(1)}.
\tag{14}
\]

### Rows with \(\ell\mid m\)

Since
\[
|c_d(k)|\le\varphi(d),
\qquad
|T_{N,Q}(k)|\le Q,
\]
the comparator contribution is at most
\[
\frac N{\varphi(N)}Q
\sum_{\substack{m\asymp M\\\ell\mid m}}
\tau(m)^B\left(\frac{x}{m}+1\right).
\]
The prime contribution is bounded similarly using
\[
0\le\Lambda(N-mn)\le\log(3x/2).
\]
For multiples of \(\ell\),
\[
\sum_{\substack{m\asymp M\\\ell\mid m}}\frac1m
\ll \frac1\ell+\frac1M,
\]
and the number of such rows is \(O(M/\ell+1)\). Therefore both contributions together are
\[
\ll x^{o(1)}(Q+\log x)
\left(\frac{x}{\ell}+\frac{x}{M}\right)
=
x^{\max(1-\lambda,1-u)+o(1)}.
\tag{15}
\]
No overlap with the preceding class is charged twice.

---

## 4. Cutoff tail and the one-column defect

The exact identity
\[
\frac m{\varphi(m)}
=\sum_{d\mid m}\frac{\mu^2(d)}{\varphi(d)}
\]
gives
\[
E_Q(m):=\frac m{\varphi(m)}-A_Q(m)
=\sum_{\substack{d\mid m\\d>Q}}\frac{\mu^2(d)}{\varphi(d)}.
\tag{16}
\]

Using \(L_m\ll x/m\), \(\tau(de)^B\le\tau(d)^B\tau(e)^B\), and
\[
\frac1{\varphi(d)}\le\frac{\tau(d)}d,
\]
one obtains
\[
\begin{aligned}
\sum_{m\le2M}\tau(m)^B L_mE_Q(m)
&\ll
x\sum_{m\le2M}\frac{\tau(m)^B}{m}
\sum_{\substack{d\mid m\\d>Q}}\frac{\mu^2(d)}{\varphi(d)}\\
&\ll
x\sum_{d>Q}\frac{\tau(d)^B}{d\varphi(d)}
\sum_{e\le2M/d}\frac{\tau(e)^B}{e}\\
&\ll_B
x\log^{C(B)}x
\sum_{d>Q}\frac{\tau(d)^{B+1}}{d^2}\\
&\ll_B
\frac{x\log^{C(B)}x}{Q}.
\end{aligned}
\tag{17}
\]
Thus the chosen fixed \(L>A+C(B)+1\) makes this \(O(x/\log^A x)\).

For the principal means,
\[
\widetilde K_m
=\frac{\ell\overline K-K(a_m)}{\ell-1},
\]
so
\[
\boxed{
\widetilde K_m-\overline K
=\frac{\overline K-K(a_m)}{\ell-1},
\qquad
|\widetilde K_m-\overline K|\le\frac2{\ell-1}.
}
\tag{18}
\]
Consequently,
\[
\begin{aligned}
\sum_m\tau(m)^B L_m\frac m{\varphi(m)}
|\widetilde K_m-\overline K|
&\ll
\frac{x}{\ell}\sum_{m\le2M}\frac{\tau(m)^B}{\varphi(m)}\\
&\ll
\frac{x}{\ell}\sum_{m\le2M}\frac{\tau(m)^{B+1}}m\\
&\ll_B
\frac{x\log^{C(B)}x}{\ell}.
\end{aligned}
\tag{19}
\]
Because \(\ell\asymp x^\lambda\) with fixed \(\lambda>0\),
\[
\frac{x\log^{C(B)}x}{\ell}
\ll x^{1-\lambda}\log^{C(B)}x
=o\!\left(\frac{x}{\log^A x}\right).
\tag{20}
\]

Combining (6), (13), (14), (15), (17), and (19) proves (1), hence (2).

---

## Self-audit

- **Principal vs. nonprincipal:** the principal character contributes \(mL_m\widetilde K_m/\varphi(m)\); all character errors, including the principal GRH error, are covered by the \(\sqrt{\ell-1}\) Fourier norm.
- **Unit-group support:** the CRT factorization removes the \(\varphi(m)\) factor from the \(\ell^1\) norm. The missing column is \(a_m=Nm^{-1}\ne0\), so \(K(0)\) remains present.
- **GRH modulus:** \(m\ell<x\) follows from \(u+\lambda\le1-u-2\delta<1\). The proof uses only the supplied uniform consequence, so imprimitive-character and prime-power corrections are included.
- **Interval endpoints:** both \(\psi\)-endpoints are in \([x,3x/2]\); arbitrary endpoint conventions cost \(O(\log x)\) per row. Comparator endpoints are included in the full-period discrepancy.
- **Comparator gcd trace:** \(c_g(N)=\mu(g)\) uses \((m,N)=1\), while the linear variable is invertible modulo \(h=d/g\). The exact surviving condition is \(d\mid m\).
- **N/φ(N):** it cancels exactly in the comparator main term and remains only in \(N^{o(1)}\) error factors.
- **Cutoff:** no pointwise bound for \(E_Q(m)\) is used; the tail is estimated only after divisor-weighted summation.
- **True divisor weights:** all row sums retain \(\tau(m)^B\) until the standard fixed-moment estimate is applied.
- **Bad rows:** rows with \((m,N)>1\) and rows with \(\ell\mid m\) are handled by a disjoint partition.
- **Dependence on \(\ell\):** the proof is uniform over primes \(\ell\asymp x^\lambda\), but does not extend to arbitrary \(\ell\) merely above \(Q\). The saving in (20) is where fixed \(\lambda>0\) is essential.
- **Boundary \(u=1/2\):** it is already excluded by \(\lambda,\delta>0\). Without the stated restriction, the character-error exponent becomes \(1+\lambda/2\).
- **Nonperiodic \(K\):** there is then no finite unit-group Fourier expansion, no \(\sqrt{\ell-1}\) norm, and no complete-period column mean.
- **Scope:** no unrestricted Type II estimate or Goldbach/\(G(a)\) conclusion is asserted.

### Small finite identity checks

Take \(N=14\), \(m=3\), and \(\ell=11\). Since \(3^{-1}\equiv4\pmod{11}\),
\[
\left\{(14-b)3^{-1}\pmod{11}:b\in(\mathbf Z/11\mathbf Z)^\times\right\}
=\mathbf Z/11\mathbf Z\setminus\{1\},
\]
which checks the excluded class \(a_m=14\cdot3^{-1}\equiv1\pmod{11}\); the value \(0\) occurs at \(b=3\).

For the comparator mean, take \(r=2\). For \(d=3\), \(h=1\), and
\[
\frac1{11}\sum_{j=0}^{10}K(2j\bmod11)c_3(14-6j)
=-\overline K,
\]
because \(c_3(14-6j)=c_3(2)=-1\). For \(d=5\), \(h=5\), and CRT over periods \(5\) and \(11\) gives
\[
\frac1{55}\sum_{j=0}^{54}K(2j\bmod11)c_5(14-6j)=0.
\]
These are exactly the two cases of the full-period mean used above.
