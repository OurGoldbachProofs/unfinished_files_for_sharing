Assume the stated translated divisor estimate; it is the only non-elementary input. All sums below retain the original dyadic supports and coprimality restrictions.

### 1. Cauchy bookkeeping and the exact-product deletion

Keep \(d\) in the outer Cauchy index. This is important because \(\eta_r=\Lambda_d(r)\) depends on \(d\), so \(d\) cannot be moved through the \(r\)-sum. The number of admissible \(d=s_0t_0\asymp D\), even if represented by pairs, is at most \(D(\log x)^C\). Hence the joint \(q,d,m\) majorant has size
\[
\sum_{q,d,m}\psi(q/Q)\psi(m/V)\ll QDV(\log x)^C=VY(\log x)^C.
\]
Thus the Cauchy multiplier is \(VY(\log x)^C\), with the \(d\)-sum included before the positive square.

The \(q\)-majorant can retain \((q,a)=1\): replace \(|\gamma_1(q)|\) by
\[
\psi(q/Q)\mathbf 1_{q\text{ supported}}\mathbf 1_{(q,a)=1},
\]
not by the unrestricted majorant. Likewise \((d,a)=1\) follows from the support of \(\eta_r\). Consequently every modulus \(qdr\) and \(qds\) occurring below is coprime to \(a\).

For positive \(m,n\), equality \(mn=a\) is possible only when \(a>0\). Its absolute mass before Cauchy is
\[
\ll \tau(|a|)\sum_{q\asymp Q}\sum_{d\asymp D}
 \sum_{r\asymp R}\tau(dr)
\ll YR\,x^{o(1)}.
\]
This is the single \(YR\,x^{o(1)}\) deletion estimate. In fact, in the original discrepancy the equality contribution is exactly zero: if \(mn=a\), then
\[
(mn,qdr)=1,\qquad mn\equiv a\pmod{qdr},
\]
so the two indicators coincide. Thus \(YR\,x^{o(1)}\) is a safe absolute bookkeeping bound, and can be replaced by zero at the original-discrepancy level. The later \(RU\,x^{o(1)}\) term is a different restoration inside \(S_2'\).

### 2. The \(S_1\) principal term

Put \(f=qdr\) and \(g=qds\). Expanding the square gives
\[
S_1=\sum_{q,d,r,s}\psi(q/Q)
 \eta_r\overline{\eta_s}\frac{B_r\overline{B_s}}{\varphi(f)\varphi(g)}
 \sum_m\psi(m/V)\mathbf 1_{(m,f)=1}\mathbf 1_{(m,g)=1}.
\]
Let \(L=\operatorname{lcm}(f,g)\). Möbius inversion and smooth summation give
\[
\sum_m\psi(m/V)\mathbf 1_{(m,L)=1}
 =Vh_0\frac{\varphi(L)}L+O\!\left(2^{\omega(L)}\right).
\]
No coprimality among \(q,d,r,s\) is needed. Since \(L\) and \(qdrs\) have the same prime divisors,
\[
\frac{\varphi(L)}L=\frac{\varphi(qdrs)}{qdrs},
\]
and therefore
\[
\frac{\varphi(qdrs)}{qdrs\,\varphi(qdr)\varphi(qds)}
 =c_\ell(r,s).
\]
This proves the main term \(M\).

For the error, use
\[
2^{\omega(qdrs)}\le \tau(q)\tau(d)\tau(r)\tau(s),
\quad
|\eta_r|\le\tau(dr),\quad |\eta_s|\le\tau(ds),
\quad |B_r|,|B_s|\ll U,
\]
and \(1/\varphi(n)\ll(\log\log x)/n\). Fixed-power divisor means then give
\[
\sum_{q\asymp Q}\frac{\psi(q/Q)\tau(q)^J}{q^2}\ll\frac{(\log x)^{O_J(1)}}Q,
\qquad
\sum_{d\asymp D}\frac{\tau(d)^J}{d^2}
 \ll\frac{(\log x)^{O_J(1)}}D,
\]
while the \(r,s\) sums are logarithmic. Hence
\[
S_1=M+O\!\left(\frac{U^2(\log x)^C}{Y}\right).
\]

### 3. Removing the \((m,qds)=1\) condition in \(S_2'\)

With all conjugations explicit,
\[
S_2'=\sum_{q,d,r,s,m}\psi(q/Q)\psi(m/V)
 \eta_r\overline{\eta_s}\,
 X_r(m)\mathbf 1_{(m,qds)=1}
 \frac{\overline{B_s}}{\varphi(qds)}.
\]
Write \(v=mn_1\), \(f=qdr\). The physical congruence gives \(f\mid v-a\). Since \((a,f)=1\), it also gives
\[
(v,f)=1,\qquad (m,f)=1.
\]
Thus the units at \(q,d,r\) are automatic. If \((m,qds)>1\), there is therefore a prime \(p\mid m,qds\) with \(p\nmid f\). Such a prime cannot divide \(q\) or \(d\), so \(p\mid s\). Since \(s\) is \(z\)-rough, \(p>z\). Also \((a,qds)=1\), so \(mn_1=a\) is impossible when \(p\mid m,s\); hence the deleted equality does not interfere with these bad atoms.

For \(p\mid s\), \(p\nmid f\), the two conditions
\[
mn_1\equiv a\pmod f,\qquad m\equiv0\pmod p
\]
form one progression modulo \(fp\). Euler summation gives uniformly
\[
\sum_m\psi(m/V)\mathbf 1_{f\mid mn_1-a}\mathbf 1_{p\mid m}
 =\frac{Vh_0}{fp}+O(1).
\]
The main part has one \(1/p\) from this progression. The weighted \(s\)-sum supplies another:
\[
\sum_{s\asymp R}\frac{\tau(ds)}s\sum_{p\mid s}\frac1p
 \ll \frac{\tau(d)(\log x)^C}{z}.
\]
Indeed, write \(s=pt\) and use \(\tau(pt)\ll\tau(t)\) and
\(\sum_{t\asymp R/p}\tau(t)/t\ll(\log x)^2\).

For the \(O(1)\) part, use the nonzero translated number
\[
w=mn_1-a.
\]
The genuine modulus is exactly \(f=qdr\): the product \(qdr\), not the lcm of \(q,d,r\), divides \(w\), irrespective of shared primes. For fixed \(n_1\), \(w\) ranges over an interval of length \(L_{n_1}\asymp n_1V\). Since \(UV=x\),
\[
f\asymp YR\le x^{1-\delta}\le L_{n_1}x^{-\delta/2}
\]
for large \(x\). The shifted interval lies in \([-x^2,x^2]\), because \(|a|\le x^{1+\kappa}\). The supplied divisor estimate therefore applies with \(\delta'=\delta/2\), giving
\[
\sum_{n_1,m}\mathbf 1_{f\mid mn_1-a}
 \ll \frac{VU^2}{f}\tau(f)^J(\log x)^{O_J(1)}.
\]
If divisor weights are introduced on both \(w\) and \(w-a\), the supplied mixed version gives the same form.

Here \(\tau(dr)\) remains on the \(r\)-side and is combined with \(\tau(qdr)^J\); \(\tau(ds)\) remains in the \(s\)-sum. Both are bounded by fixed powers of \(\tau(q),\tau(d),\tau(r),\tau(s)\), so logarithmic divisor means suffice. Combining
\[
\frac1f\frac1{\varphi(qds)}
 \ll\frac{(\log\log x)}{q^2d^2rs}
\]
with the \(1/z\) from the bad-prime sum gives
\[
E_{\rm bad}\ll
\frac{VU^2(\log x)^C}{Yz}.
\]
The smooth main part is even smaller, with \(z^{-2}\). No external \(1/d\) has been inserted.

### 4. Restoration, Poisson, and the zero frequency

After the bad atoms have been removed, restore \(mn_1=a\). If \(a<0\), this contribution is zero. If \(a>0\), the number of possible factor pairs is at most \(\tau(a)=x^{o(1)}\), and all required coprimalities are automatic from \((a,qdr)=(a,qds)=1\). Using \(1/\varphi(qds)\ll(\log\log x)/(qds)\),
\[
E_{v=a}\ll
\tau(a)U
\sum_{q,d}\frac{\psi(q/Q)\tau(d)^C}{qd}
\sum_{r\asymp R}\tau(dr)
\sum_{s\asymp R}\frac{\tau(ds)}s
\ll RU\,x^{o(1)}.
\]

For the completed progression, with \(f=qdr\) and \((n_1,f)=1\), primitive Poisson summation gives
\[
\sum_m\psi(m/V)\mathbf 1_{mn_1\equiv a\pmod f}
 =\frac Vf\sum_{h\in\mathbb Z}
 \widehat\psi\!\left(\frac{hV}{f}\right)
 e\!\left(\frac{ah\overline{n_1}}f\right),
\]
where \(\widehat\psi(t)=\int\psi(u)e(-tu)\,du\). Thus the nonzero frequencies are exactly \(VE_1\) as stated, including every \(d\) and with no additional \(1/d\). The supplied tail bound truncates at
\[
H_1\asymp \frac{YR}{V}(\log x)^5
\]
after choosing its fixed implied constant sufficiently large. If \(H_1<1\), the nonzero sum is empty and the stated bound applies to all \(h\ne0\).

The zero coefficient is
\[
\frac{1}{qdr\,\varphi(qds)}.
\]
Its ratio to \(c_\ell(r,s)\) is
\[
\rho_\ell(r,s)
 =\frac{s\,\varphi(qdr)}{\varphi(qdrs)}.
\]
For \(p\mid s\),
\[
v_p(\rho_\ell(r,s))=
\begin{cases}
p/(p-1),&p\nmid qdr,\\
1,&p\mid qdr.
\end{cases}
\]
Hence
\[
\rho_\ell(r,s)
 =\prod_{\substack{p\mid s\\p\nmid qdr}}\left(1-\frac1p\right)^{-1},
\]
with the empty product equal to \(1\) when \(s=1\). Shared rough primes of \(r,s\), and primes shared with composite \(d\) or \(q\), contribute nothing.

Since every prime of \(s\) exceeds \(z\),
\[
\rho_\ell(r,s)-1\ll\frac{\omega(s)}z
 \ll\frac{(\log\log x)^3}{z}.
\]
To convert this into an absolute error, use
\[
\sum_{q,d,r,s}\psi(q/Q)
 |\eta_r\eta_s|\,|B_rB_s|\,c_\ell(r,s)
 \ll \frac{U^2(\log x)^C}{Y},
\]
which follows from the same two-denominator divisor calculation as for \(S_1\). Therefore the signed coefficients cause no difficulty:
\[
Z-M\ll\frac{VU^2(\log x)^C}{Yz}.
\]
Since \(z^{-1}\ll_A(\log x)^{-A}\) for every fixed \(A\), this is an admissible logarithmic error.

Consequently,
\[
\boxed{S_1=M+O\!\left(\frac{U^2(\log x)^C}{Y}\right)}
\]
and
\[
\boxed{
S_2'=M+VE_1+
 O_A\!\left(\frac{VU^2}{Y(\log x)^A}\right)
 +O\!\left(RU\,x^{o(1)}\right).
}
\]
The separate first-moment/Cauchy bookkeeping error is \(O(YR\,x^{o(1)})\), and is not the \(RU\) restoration inside \(S_2'\). This proves only these two comparisons, conditionally on the supplied translated divisor estimate; it gives no estimate for \(E_1\), the principal variance, or any parent theorem.
