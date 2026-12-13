## Verdict

**Incompatible as stated, conditional on the supplied uniform GRH input.**  
The rowwise prime principal term is not the comparator’s all-column principal term. For a good row \(m\), the unit-group Fourier expansion excludes the single column

\[
n\equiv a_m:=Nm^{-1}\pmod\ell ,
\]

because this is exactly \(N-mn\equiv0\pmod\ell\). The comparator has no \(\ell\)-periodic arithmetic factor, since \(\ell>Q\), and therefore averages over all \(\ell\) columns.

The same exponent range does, however, prove the repaired formula

\[
\boxed{
S=
\sum_{\substack{M<m\le 2M\\(m,N\ell)=1}}
\xi_m L_m
\left(
\frac m{\varphi(m)}\widetilde K_m
-
A_Q(m)\overline K
\right)
+O\!\left(\frac{x}{(\log x)^A}\right)
}
\tag{1}
\]

after choosing one fixed \(L=L(A,B,\delta,u,\lambda)\), where

\[
A_Q(m)=\sum_{\substack{d\mid m\\d\le Q}}\frac{\mu^2(d)}{\varphi(d)},
\]

\[
\overline K=\frac1\ell\sum_{r\bmod\ell}K(r),
\qquad
\widetilde K_m=
\frac1{\ell-1}\sum_{\substack{r\bmod\ell\\r\ne a_m}}K(r),
\]

and \(L_m\) is the length of the actual \(n\)-interval in row \(m\). Consequently,

\[
|S|
\ll
\frac{x}{(\log x)^A}
+
\frac{x(\log x)^{C_B}}{\ell}.
\tag{2}
\]

The second term is \(x^{1-\lambda+o(1)}\), so it cannot be absorbed into \(x/(\log x)^A\). A concrete admissible choice of parameters and weights gives a lower obstruction of order \(x/(\ell\log\log x)\).

### Range table

Here \(M\asymp x^u\), \(\ell\asymp x^\lambda\), and \(Q=(\log x)^L\).

| Contribution | Bound | Exponent/status |
|---|---:|---|
| Modulus condition \(m\ell\le x\) | \(x^{u+\lambda+o(1)}\) | \(u+\lambda\le 1-u-2\delta\le .76-2\delta\) |
| Nonprincipal/principal character errors | \(M\sqrt{x\ell}\log^{O(1)}x\) | \(x^{1/2+u+\lambda/2}\le x^{1-\delta}\) |
| Comparator period errors | \(M\ell Q^2N^{o(1)}\) | \(x^{u+\lambda+o(1)}\), polynomial saving |
| Cutoff tail in \(A_Q(m)\) | \(x\log^{O_B}x/Q\) | choose one fixed large \(L\) |
| Rows \((m,N)>1\) | \(x^{u+o(1)}\) | harmless |
| Rows \(\ell\mid m\) | \(x^{1-\lambda+o(1)}+x^{1-u+o(1)}\) | harmless for fixed \(\lambda,u>0\) |
| Excluded-column defect | \(x\log^{O_B}x/\ell\) | \(x^{1-\lambda+o(1)}\), fatal |

No unrestricted Type II or Goldbach conclusion is used or claimed.

---

## 1. Good rows and the unit-group Fourier expansion

Put

\[
\mathcal J_m
=
J\cap \left(\frac{x}{2m},\frac{x}{m}\right],
\qquad
L_m=\operatorname{length}(\mathcal J_m).
\]

Thus \(L_m\le x/(2m)\). Under \(p=N-mn\),

\[
mn\in I=(x/2,x]
\quad\Longleftrightarrow\quad
p\in[x,3x/2),
\]

and the corresponding \(p\)-interval has length \(mL_m\).

A row is called good if

\[
(m,N)=1,\qquad \ell\nmid m.
\]

Since \(\ell\nmid N\), also \((m,\ell)=1\). Let

\[
G=(\mathbf Z/m\ell\mathbf Z)^\times
\simeq
(\mathbf Z/m\mathbf Z)^\times
\times
(\mathbf Z/\ell\mathbf Z)^\times .
\]

For \(b\in G\), define

\[
W_m(b)
=
\mathbf 1_{b\equiv N\pmod m}
K\!\left((N-b)m^{-1}\bmod\ell\right).
\tag{3}
\]

The possible nonzero set has cardinality

\[
\varphi(m)(\ell-1)=|G|.
\]

Indeed, one fixes the unit residue \(N\bmod m\), while the residue modulo \(\ell\) ranges over all \(\ell-1\) nonzero classes. The corresponding \(K\)-arguments range over

\[
\mathbf Z/\ell\mathbf Z\setminus\{a_m\},
\qquad
a_m\equiv Nm^{-1}\pmod\ell.
\tag{4}
\]

Notice that \(a_m\ne0\), because \(\ell\nmid N\). Thus \(K(0)\) is included; the missing column is not the zero column.

Use normalized coefficients

\[
\widehat W(\chi)
=
\frac1{|G|}
\sum_{b\in G}W(b)\overline{\chi(b)}.
\]

Under the CRT factorization \(\chi=\chi_m\chi_\ell\),

\[
W_m=F_mH_{m,\ell},
\]

where

\[
F_m(b_m)=\mathbf 1_{b_m=N\bmod m},
\]

and

\[
H_{m,\ell}(b_\ell)
=
K\!\left((N-b_\ell)m^{-1}\bmod\ell\right).
\]

Hence

\[
\widehat W(\chi_m\chi_\ell)
=
\widehat F_m(\chi_m)\widehat H_{m,\ell}(\chi_\ell).
\]

For every character modulo \(m\),

\[
\widehat F_m(\chi_m)
=
\frac{\overline{\chi_m(N)}}{\varphi(m)},
\]

so

\[
\sum_{\chi_m}|\widehat F_m(\chi_m)|=1.
\tag{5}
\]

For \(H_{m,\ell}\), Parseval gives

\[
\sum_{\chi_\ell}
|\widehat H_{m,\ell}(\chi_\ell)|^2
=
\frac1{\ell-1}
\sum_{b_\ell\ne0}|H_{m,\ell}(b_\ell)|^2
\le1.
\]

Therefore Cauchy–Schwarz yields

\[
\sum_{\chi_\ell}
|\widehat H_{m,\ell}(\chi_\ell)|
\le\sqrt{\ell-1}.
\tag{6}
\]

Combining (5) and (6),

\[
\boxed{
\sum_{\chi\bmod m\ell}|\widehat W_m(\chi)|
\le\sqrt{\ell-1}.
}
\tag{7}
\]

There is no \(\sqrt{\varphi(m)}\) or \(\ell\) factor.

The principal coefficient is

\[
\widehat W_m(\chi_0)
=
\frac1{\varphi(m)}
\widetilde K_m,
\tag{8}
\]

where

\[
\widetilde K_m
=
\frac1{\ell-1}
\sum_{\substack{r\bmod\ell\\r\ne a_m}}K(r).
\tag{9}
\]

The conjugation convention is consistent with the inversion formula

\[
W_m(b)=\sum_{\chi}\widehat W_m(\chi)\chi(b).
\]

---

## 2. Prime side for a good row

For a prime-power argument \(p=N-mn\), if its prime base \(q\) divides \(m\), then

\[
q\mid N-mn,\qquad q\mid mn,
\]

so \(q\mid N\), contradicting \((m,N)=1\). Thus no prime power in a good row is non-coprime to \(m\).

The only possible non-unit arguments modulo \(m\ell\) are therefore \(\ell^a\). In addition, arguments \(q^a\) with \(q\mid N\) are precisely the finite exceptional terms corresponding to \((n,N)>1\), which the comparator mask excludes.

For each fixed prime \(q\), the interval \([x,3x/2)\) contains at most one power \(q^a\), because consecutive powers differ by a factor at least \(2\). Thus, in a good row, deleting the terms with base \(q\mid N\) or \(q=\ell\) costs at most

\[
(\omega(N)+1)\log x.
\tag{10}
\]

This uses the true weight \(\Lambda(q^a)=\log q\).

For the remaining terms, extend \(W_m\) by zero off \(G\). If \(\mathcal P_m\) is the \(p\)-interval corresponding to \(\mathcal J_m\), then

\[
\sum_{n\in\mathcal J_m}
K(n\bmod\ell)\Lambda(N-mn)
\]

differs from

\[
\sum_{p\in\mathcal P_m}\Lambda(p)W_m(p)
\]

only by the terms in (10). Fourier inversion gives

\[
\sum_{p\in\mathcal P_m}\Lambda(p)W_m(p)
=
\sum_{\chi\bmod m\ell}
\widehat W_m(\chi)
\bigl(\psi(y_2,\chi)-\psi(y_1,\chi)\bigr),
\]

with \(x\le y_1<y_2\le3x/2\).

The modulus satisfies

\[
m\ell\ll x^{u+\lambda}.
\]

From \(u+\lambda/2\le1/2-\delta\),

\[
u+\lambda\le1-u-2\delta\le .76-2\delta<1,
\]

so \(m\ell\le x\) eventually. The supplied uniform GRH consequence therefore applies:

\[
\psi(y,\chi)
=
\delta_\chi y
+
O\!\left(\sqrt y\,\log^2(m\ell y)\right).
\]

The two endpoint errors have the same order. By (7), the total nonprincipal and principal-error contribution is

\[
O\!\left(\sqrt{x\ell}\log^2x\right).
\tag{11}
\]

The principal character has main term \(y\), not \((\varphi(m\ell)/(m\ell))y\): the principal character removes only the finitely many primes dividing \(m\ell\), and the residue restriction modulo \(m\) is already carried by the Fourier delta factor. Thus

\[
\boxed{
P_m^\circ
=
\frac{mL_m}{\varphi(m)}\widetilde K_m
+
O\!\left(\sqrt{x\ell}\log^2x\right)
}
\tag{12}
\]

for a good row, apart from the finite prime-power exceptions in (10).

Summing over \(m\), using

\[
\sum_{M<m\le2M}\tau(m)^B
\ll_B M(\log x)^{C_B},
\]

gives the character-error total

\[
M\sqrt{x\ell}\log^{O_B}x
=
x^{1/2+u+\lambda/2}\log^{O_B}x
\le x^{1-\delta}\log^{O_B}x
\ll \frac{x}{(\log x)^A}.
\tag{13}
\]

---

## 3. Comparator main term for the same row

For a good row, \((m,N)=1\), so

\[
\mathbf 1_{(mn,N)=1}=\mathbf 1_{(n,N)=1}.
\]

Let \(R=\operatorname{rad}(N)\). Then

\[
\mathbf 1_{(n,N)=1}
=
\sum_{\substack{r\mid R\\r\mid n}}\mu(r).
\]

After writing \(n=rj\),

\[
\begin{aligned}
B_m
&=
\sum_{n\in\mathcal J_m}K(n\bmod\ell)b^*_{mn}\\
&=
\frac N{\varphi(N)}
\sum_{r\mid R}\mu(r)
\sum_{\substack{d\le Q\\(d,N)=1}}
\frac{\mu(d)}{\varphi(d)}
\sum_{rj\in\mathcal J_m}
K(rj\bmod\ell)c_d(N-mrj).
\end{aligned}
\tag{14}
\]

Because \((r,d)=1\), \(d\) is squarefree whenever \(\mu(d)\ne0\), and \((N,d)=1\), put

\[
g=(m,d),\qquad h=d/g.
\]

Then \((g,h)=1\), and \(mr/g\) is invertible modulo \(h\). Moreover,

\[
N-mrj\equiv N\pmod g,
\]

while \(N-mrj\) ranges through every residue modulo \(h\). By multiplicativity of Ramanujan sums,

\[
c_d(N-mrj)
=
c_g(N)c_h(N-mrj)
=
\mu(g)c_h(N-mrj).
\]

The complete-period mean is therefore

\[
\frac1h\sum_{j\bmod h}c_d(N-mrj)
=
\begin{cases}
\mu(d),&h=1,\ d\mid m,\\
0,&h>1.
\end{cases}
\tag{15}
\]

Since \(\ell>Q\ge d\), the periods \(h\) and \(\ell\) are coprime. Also \((r,\ell)=1\), so \(j\mapsto K(rj\bmod\ell)\) has mean \(\overline K\). Thus the complete-period mean of the summand in (14) is

\[
\mathbf 1_{d\mid m}\mu(d)\overline K.
\]

The \(j\)-interval has length \(L_m/r\). Therefore the main term is

\[
\frac N{\varphi(N)}
L_m\overline K
\sum_{r\mid R}\frac{\mu(r)}r
\sum_{\substack{d\mid m\\d\le Q}}
\frac{\mu^2(d)}{\varphi(d)}.
\]

Since

\[
\sum_{r\mid R}\frac{\mu(r)}r
=
\prod_{p\mid N}\left(1-\frac1p\right)
=
\frac{\varphi(N)}N,
\]

the factors \(N/\varphi(N)\) and \(\varphi(N)/N\) cancel exactly:

\[
\boxed{
B_m^{\rm main}
=
L_m A_Q(m)\overline K.
}
\tag{16}
\]

### Period-discrepancy bound

For fixed \(r,d\), the sequence

\[
j\mapsto K(rj\bmod\ell)c_d(N-mrj)
\]

has period dividing \(h\ell\le d\ell\), and

\[
|c_d(k)|\le\varphi(d).
\]

A partial-period discrepancy is therefore at most

\[
O(d\ell\varphi(d)).
\]

After the factor \(\varphi(d)^{-1}\) in (14), this is \(O(d\ell)\). Summing over \(d\le Q\) and \(r\mid R\) gives

\[
\boxed{
B_m
=
L_mA_Q(m)\overline K
+
O\!\left(
\frac N{\varphi(N)}
2^{\omega(N)}
\ell Q^2
\right).
}
\tag{17}
\]

This remains valid when:

- the interval is shorter than a period;
- \(r>x/m\), in which case the corresponding \(j\)-interval is empty;
- \(J\) is an arbitrary subinterval.

Also,

\[
\frac N{\varphi(N)}2^{\omega(N)}=N^{o(1)}.
\]

Summing (17) over \(m\asymp x^u\) gives

\[
x^{u+\lambda+o(1)}.
\tag{18}
\]

The range condition gives

\[
1-u-\lambda\ge u+2\delta>0,
\]

so this is polynomially smaller than \(x\).

---

## 4. Exceptional rows

Partition the rows into three disjoint sets:

1. \((m,N)=1\) and \(\ell\nmid m\): good rows;
2. \((m,N)>1\) and \(\ell\nmid m\);
3. \(\ell\mid m\), including any overlap with \((m,N)>1\).

### Rows with \((m,N)>1\), \(\ell\nmid m\)

The comparator mask is zero. If \(q\mid(m,N)\) and

\[
N-mn=r^a,\qquad \Lambda(r^a)\ne0,
\]

then \(q\mid r^a\), hence \(r=q\). Thus every nonzero physical remainder is a power of a prime common to \(m\) and \(N\).

For each common prime \(q\), at most one \(q^a\) lies in \([x,3x/2)\), and for fixed \(m,q^a\) the value of \(n\) is unique. There is no double counting across primes. Hence the total contribution is at most

\[
\ll
\sum_{m\asymp M}\tau(m)^B\omega(N)\log x
\ll
M\omega(N)\log^{O_B}x
=
x^{u+o(1)}.
\tag{19}
\]

### Rows with \(\ell\mid m\)

Here no character expansion is used. Since

\[
|T_{N,Q}(k)|
\le
\sum_{d\le Q}\frac{|c_d(k)|}{\varphi(d)}
\le Q,
\]

the comparator contribution is at most

\[
\frac N{\varphi(N)}Q
\sum_{\substack{m\asymp M\\\ell\mid m}}
\tau(m)^B\left(\frac{x}{m}+1\right).
\]

Using \(\tau(m)^B=x^{o(1)}\) and the number of multiples of \(\ell\) in the row band,

\[
\sum_{\substack{m\asymp M\\\ell\mid m}}\frac1m
\ll \frac1\ell+\frac1M,
\]

this is

\[
x^{o(1)}Q\left(\frac{x}{\ell}+\frac{x}{M}\right).
\tag{20}
\]

For the \(\Lambda\)-part, simply use \(0\le\Lambda(k)\le\log(3x/2)\) and count the possible \(n\)'s:

\[
\sum_{\substack{m\asymp M\\\ell\mid m}}
\tau(m)^B
\left(\frac{x}{m}+1\right)\log x
\ll
x^{o(1)}
\left(\frac{x}{\ell}+\frac{x}{M}\right)\log x.
\tag{21}
\]

Because \(\ell\asymp x^\lambda\) with fixed \(\lambda>0\), \(M\asymp x^u\), and \(u\le1/2\), both (20) and (21) are \(o(x)\), and in fact are absorbed into \(x/(\log x)^A\).

---

## 5. The one-column defect and the cutoff tail

The two principal means satisfy

\[
\widetilde K_m
=
\frac{\ell\overline K-K(a_m)}{\ell-1},
\]

hence

\[
\boxed{
\widetilde K_m-\overline K
=
\frac{\overline K-K(a_m)}{\ell-1}.
}
\tag{22}
\]

Thus rowwise,

\[
\left|\widetilde K_m-\overline K\right|
\le \frac2{\ell-1}.
\tag{23}
\]

The identity

\[
\frac m{\varphi(m)}
=
\sum_{d\mid m}\frac{\mu^2(d)}{\varphi(d)}
\tag{24}
\]

gives

\[
\frac m{\varphi(m)}-A_Q(m)
=
\sum_{\substack{d\mid m\\d>Q}}
\frac{\mu^2(d)}{\varphi(d)}
=:E_Q(m).
\tag{25}
\]

No uniform pointwise smallness of \(E_Q(m)\) is asserted.

### Divisor-weighted cutoff tail

Using \(L_m\ll x/m\),

\[
\begin{aligned}
\sum_{m\asymp M}\tau(m)^B\frac{E_Q(m)}m
&=
\sum_{m\asymp M}\frac{\tau(m)^B}{m}
\sum_{\substack{d\mid m\\d>Q}}
\frac{\mu^2(d)}{\varphi(d)}\\
&\le
\sum_{d>Q}
\frac{\tau(d)^B}{d\varphi(d)}
\sum_{e\le 2M/d}\frac{\tau(e)^B}{e}.
\end{aligned}
\]

Here \(\tau(de)^B\le\tau(d)^B\tau(e)^B\). The inner harmonic divisor sum is \(O_B(\log^{C_B}x)\). Also

\[
\frac1{\varphi(d)}
\le\frac{\tau(d)}d,
\]

so

\[
\sum_{d>Q}\frac{\tau(d)^B}{d\varphi(d)}
\le
\sum_{d>Q}\frac{\tau(d)^{B+1}}{d^2}
\ll_B
\frac{\log^{C_B}x}{Q}.
\]

Therefore

\[
\boxed{
\sum_{m\asymp M}
\tau(m)^B L_m E_Q(m)
\ll_B
\frac{x\log^{C_B}x}{Q}.
}
\tag{26}
\]

Choose the same fixed \(L\) large enough that the right side is \(O(x/\log^A x)\). No \(\ell\)-dependent cutoff is introduced.

### Column defect after summing over \(m\)

Using \(L_m\ll x/m\), (23), and \(m/\varphi(m)\le\tau(m)\),

\[
\begin{aligned}
\sum_{m\asymp M}
\tau(m)^B L_m\frac m{\varphi(m)}
|\widetilde K_m-\overline K|
&\ll
\frac{x}{\ell}
\sum_{m\asymp M}\frac{\tau(m)^B}{\varphi(m)}\\
&\ll
\frac{x}{\ell}
\sum_{m\asymp M}\frac{\tau(m)^{B+1}}m\\
&\ll_B
\frac{x\log^{C_B}x}{\ell}.
\end{aligned}
\tag{27}
\]

Combining (12), (17), (19)–(21), (26), and (27) proves (1) and then (2).

---

## 6. Explicit falsifier for the supplied \(x/\log^A x\) bound

Take, for example,

\[
u=\frac14,\qquad
\lambda=\frac1{20},\qquad
\delta=\frac1{10}.
\]

Then

\[
u+\frac{\lambda}{2}
=
\frac14+\frac1{40}
=.275
\le .4=.5-\delta.
\]

Let \(M=x^{1/4}\), and choose a prime

\[
\ell\asymp x^{1/20},\qquad \ell\nmid N.
\]

Then \(M\gg\ell\).

Choose a set \(S\subset(\mathbf Z/\ell\mathbf Z)^\times\) of size

\[
s=\frac{\ell-1}{2}.
\]

Define

\[
K(r)=
\begin{cases}
1,&r\in S,\\[2mm]
-\dfrac{s}{\ell-s}
=-\dfrac{\ell-1}{\ell+1},&r\notin S.
\end{cases}
\tag{28}
\]

Then \(|K|\le1\) and

\[
\sum_{r\bmod\ell}K(r)=0,
\qquad \overline K=0.
\tag{29}
\]

In particular, \(K(0)=-(\ell-1)/(\ell+1)\), so the \(t=0\) class is explicitly used.

For a good \(m\), define

\[
\xi_m=
\begin{cases}
1,&(m,N)=1\ \text{and}\ a_m=Nm^{-1}\bmod\ell\in S,\\
0,&\text{otherwise}.
\end{cases}
\tag{30}
\]

This satisfies \(|\xi_m|\le1\le\tau(m)^B\). Take \(J\) so that the full row interval is used, e.g. \(J=(0,x]\). Then \(mL_m=x/2\).

For every selected row, \(K(a_m)=1\), and by (29),

\[
\widetilde K_m
=
\frac{\sum_{r\ne a_m}K(r)}{\ell-1}
=
-\frac1{\ell-1}.
\tag{31}
\]

The comparator principal term is zero because \(\overline K=0\). Hence the principal contribution is

\[
-\frac{x}{2(\ell-1)}
\sum_{\substack{M<m\le2M\\(m,N)=1\\a_m\in S}}
\frac1{\varphi(m)}.
\tag{32}
\]

For a fixed nonzero residue \(r\bmod\ell\), inclusion-exclusion over \(R=\operatorname{rad}(N)\) gives

\[
\#\{m\in(M,2M]:m\equiv r\pmod\ell,\ (m,N)=1\}
=
\frac M\ell\frac{\varphi(N)}N
+
O(2^{\omega(N)}).
\]

Summing over the \((ell-1)/2\) residues corresponding to \(a_m\in S\) gives

\[
\#\{m:\xi_m=1\}
\gg
M\frac{\varphi(N)}N,
\]

because \(M\gg\ell\) and \(2^{\omega(N)}=x^{o(1)}\). Since \(m\le2M\),

\[
\sum_{\xi_m=1}\frac1{\varphi(m)}
\ge
\frac{\#\{m:\xi_m=1\}}{2M}
\gg
\frac{\varphi(N)}N
\gg
\frac1{\log\log x}.
\]

Thus (32) has magnitude

\[
\gg \frac{x}{\ell\log\log x}
\asymp
\frac{x^{19/20}}{\log\log x}.
\tag{33}
\]

The errors are much smaller:

\[
M\sqrt{x\ell}\log^{O(1)}x
=
x^{31/40}\log^{O(1)}x
=
x^{.775+o(1)},
\]

while the comparator period error is

\[
M\ell Q^2N^{o(1)}
=
x^{3/10+o(1)}.
\]

Prime-power exceptions are \(x^{1/4+o(1)}\). Therefore, for every fixed \(L\),

\[
|S|
\gg
\frac{x}{\ell\log\log x}
\gg
\frac{x}{(\log x)^A}.
\]

This contradicts the proposed estimate.

---

## 7. Internal self-audit

- **Principal versus nonprincipal:** The principal character contributes the main term. Nonprincipal characters enter only through the \(\ell^1\) norm (7). The principal \(\psi\)-main term is \(y\), not \(\varphi(m\ell)y/(m\ell)\); the mod-\(m\) residue density comes from the normalized delta coefficient \(1/\varphi(m)\).

- **Unit-group support:** The support carrier has size \(\varphi(m)(\ell-1)=|G|\). The factorization through CRT is what removes the \(\varphi(m)\) factor from the \(\ell^1\) norm.

- **Excluded class:** The omitted class is \(a_m=Nm^{-1}\ne0\). \(K(0)\) is included. This is visible in (4), (9), and the falsifier (28).

- **Complex conjugation:** With the stated normalization, the inversion formula uses \(\widehat W(\chi)\chi(b)\); the mod-\(m\) coefficient is \(\overline{\chi_m(N)}/\varphi(m)\), whose absolute value is \(1/\varphi(m)\).

- **Long versus short intervals:** The maximum row length is \(x/(2m)\), and the range implies
  \[
  1-u-\lambda\ge u+2\delta>0,
  \]
  so the full row contains many \(\ell\)-periods. The proof nevertheless does not assume this: the discrepancy bound (17) covers intervals shorter than \(d\ell\), including empty intervals.

- **Imprimitive characters and prime powers:** The proof uses only the supplied uniform GRH consequence, which already includes imprimitive characters and prime-power corrections. It does not use Lee’s fixed-\(q\) numerical constants in a nonuniform way.

- **Endpoints:** Both \(\psi\)-endpoints lie in \([x,3x/2]\), and two endpoint errors are included in (11). Comparator endpoints are included in the periodic discrepancy.

- **True divisor weights:** All row sums use
  \[
  \sum_{m\le2M}\tau(m)^B\ll_B M\log^{C_B}x,
  \]
  rather than a false pointwise replacement by a fixed power of \(\log x\).

- **Cutoff:** The tail is estimated only after divisor-weighted summation, via (26). No uniform bound \(E_Q(m)\ll\log^{-A}x\) is claimed.

- **Exceptional rows:** Rows with \((m,N)>1\) and rows with \(\ell\mid m\) are partitioned disjointly, so overlaps are not charged twice. The former use the common-prime-power structure; the latter use the unconditional bounds (20)–(21).

- **Free indices:** Bounds are uniform in \(J\), \(K\), \(\xi\), and the admissible prime \(\ell\). Constants depend only on the fixed parameters and the selected \(L\).

- **Dependence on \(\ell\):** The proof uses \(\ell\asymp x^\lambda\) with fixed \(\lambda>0\). It is not silently extended to arbitrary \(\ell\) merely above \((\log x)^L\).

- **Why \(u=1/2\) fails:** The hypotheses already exclude \(u=1/2\) when \(\lambda,\delta>0\). At the limiting boundary, the character-error exponent is
  \[
  \frac12+u+\frac\lambda2=1+\frac\lambda2,
  \]
  so the \(\sqrt\ell\) Fourier cost no longer gives a saving.

- **Why arbitrary nonperiodic \(K\) fails:** There is no finite unit group on which to Fourier-expand \(K\), no \(\sqrt\ell\) norm, no complete-period mean \(\overline K\), and no single excluded residue class. The proof is specific to prime-periodic column weights.

## Decision card

- **Status:** **Incompatible as written.**
- **Verified same-range replacement:** equation (1), yielding (2).
- **Fatal term:** 
  \[
  \frac{x}{\ell}\log^{O_B}x
  =
  x^{1-\lambda+o(1)}.
  \]
- **Concrete obstruction:** \(u=1/4,\lambda=1/20,\delta=1/10\), with \(K\) and \(\xi\) as in (28)–(30), gives a main term of size \(x/(\ell\log\log x)\).
- **Possible repairs:** retain the explicit defect in (1), impose a normalization such as \(\overline K=K(a_m)\) on all weighted rows, or modify the comparator to include an \(\ell\)-dependent arithmetic factor. A logarithmic choice of \(Q\) cannot do this because \(\ell>Q\).
