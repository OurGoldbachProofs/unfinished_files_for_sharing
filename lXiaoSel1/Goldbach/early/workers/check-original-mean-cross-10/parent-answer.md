## Independent check

The author’s proof is not valid as written, but the proposed replacement for the bad-\((m,s)\) removal works, conditionally on the stated translated mixed divisor estimate. No source or external result is being claimed.

### 1. Cauchy bookkeeping and equality deletion

The \(d\)-sum must remain outside the inner \(r\)-sum because \(\eta_r=\Lambda_d(r)\) depends on \(d\). Keeping the actual \(d\)-support, the number of \(d\)'s, including possible \(s_0t_0\) representations, is at most \(D(\log x)^C\). Thus the positive Cauchy majorant is bounded by
\[
\sum_{q,d,m}\psi(q/Q)\psi(m/V)\ll QDV(\log x)^C
=VY(\log x)^C.
\]
One may retain \((q,a)=1\) by using
\[
\psi(q/Q)\mathbf 1_{q\text{ supported}}\mathbf 1_{(q,a)=1}
\]
as the positive \(q\)-majorant. The support of \(\eta_r\) supplies \((dr,a)=1\).

The author’s assertion that the original equality contribution vanishes is false. If \(mn=a\), then \((a,\ell r)=1\), so the bracket equals
\[
1-\frac1{\varphi(\ell r)},
\]
not \(1-1\). The safe deletion estimate is nevertheless
\[
\ll \tau(|a|)
 \sum_{q\asymp Q}\sum_{d\asymp D}\sum_{r\asymp R}\tau(dr)
\ll YR\,x^{o(1)}.
\]
For \(a<0\) this contribution is zero; for \(a>0\), \(\tau(a)=x^{o(1)}\). This is the single physical first-moment deletion, distinct from the later restoration in \(S_2'\).

### 2. The \(S_1\) principal term

Put \(f=\ell r\), \(g=\ell s\), and \(L=\operatorname{lcm}(f,g)\). Then
\[
\sum_m\psi(m/V)\mathbf 1_{(m,L)=1}
=Vh_0\frac{\varphi(L)}L+O(2^{\omega(L)}).
\]
No coprimality among \(q,d,r,s\) is required. Since \(L\) and \(\ell rs=qdrs\) have the same prime divisors,
\[
\frac{\varphi(L)}L=\frac{\varphi(\ell rs)}{\ell rs},
\]
and hence
\[
\frac{\varphi(\ell rs)}
{\ell rs\,\varphi(\ell r)\varphi(\ell s)}
=c_\ell(r,s).
\]
This gives exactly the stated \(M\).

For the error, use
\[
2^{\omega(\ell rs)}
 \le \tau(q)\tau(d)\tau(r)\tau(s),
\quad
|\eta_r|\le\tau(dr),\quad |\eta_s|\le\tau(ds),
\]
and \(1/\varphi(n)\ll(\log\log x)/n\). Fixed-power divisor means give
\[
\sum_{q\asymp Q}\frac{\psi(q/Q)\tau(q)^C}{q^2}\ll\frac{(\log x)^C}{Q},
\quad
\sum_{d\asymp D}\frac{\tau(d)^C}{d^2}\ll\frac{(\log x)^C}{D},
\]
while the \(r,s\) sums with weights \(1/r,1/s\) are logarithmic. Therefore
\[
S_1=M+O\!\left(\frac{U^2(\log x)^C}{Y}\right).
\]
The same calculation, without the smooth-counting factor, gives the absolute bound needed later:
\[
\sum_{q,d,r,s}\psi(q/Q)|\eta_r\eta_s|
 |B_rB_s|c_\ell(r,s)
\ll \frac{U^2(\log x)^C}{Y}.
\]

### 3. Correct removal of the bad \((m,s)\) atoms

Let \(v=mn_1\), \(f=\ell r=qdr\), and \(w=v-a\). The physical congruence gives \(f\mid w\). Since \((a,f)=1\), it also gives
\[
(v,f)=1,\qquad (m,f)=1.
\]
Thus a prime dividing both \(m\) and \(\ell s\) cannot divide \(q,d\), or \(r\); it must divide \(s\setminus f\). Since \(s\) is \(z\)-rough, such a prime satisfies \(p>z\). Also \((a,s)=1\), so \(p\nmid a\). Consequently \(v=a\) cannot occur on a bad atom, because \(p\mid v\) but \(p\nmid a\).

Let \(\mathcal E_{\rm bad}\) be the absolute bad contribution. Bound the conjugated \(B_s\) by \(U\), remove the \(n_1\)-coprimality filters, and apply a union bound over \(p\mid s\), \(p\mid m\). Using
\[
\frac1{\varphi(\ell s)}\ll\frac{(\log x)^C}{qds},
\qquad
|\eta_r|\le\tau(dr),\qquad |\eta_s|\le\tau(ds),
\]
one obtains
\[
\begin{aligned}
\mathcal E_{\rm bad}
\ll U(\log x)^C
\sum_{v\in I}\tau(v)
\sum_{\substack{q,d,r\\qdr\mid v-a}}
\frac{\tau(dr)\tau(d)^C}{qd}
\sum_{s\asymp R}\frac{\tau(s)}s
\sum_{\substack{p\mid s\\p\mid v}}1 .
\end{aligned}
\]
Here \(I\subset[x/2,5x]\), because \(n_1\in[U,2U]\) and \(m\in[V/2,5V/2]\). The factor \(\tau(v)\) pays for all factorizations \(v=mn_1\).

For fixed \(p\), writing \(s=pt\), including the possibility \(p\mid t\),
\[
\sum_{\substack{s\asymp R\\p\mid s}}\frac{\tau(s)}s
\le \frac{2}{p}\sum_{t\ll R/p}\frac{\tau(t)}t
\ll\frac{(\log x)^C}{p}.
\]
This is the first reciprocal \(p\).

For fixed nonzero \(w\), shared prime powers cause no difficulty. If \(w=\prod p^e\), the conditions \(qdr\mid w\) are counted locally by exponent triples \(i+j+k\le e\). Consequently,
\[
\sum_{\substack{q,d,r\\qdr\mid w}}
\tau(dr)\tau(d)^C
\ll \tau(|w|)^C.
\]
Any \(s_0t_0\)-representation multiplicity is absorbed into the additional power of \(\tau(d)\). Since \(qd=\ell\asymp Y\),
\[
\sum_{\substack{q,d,r\\qdr\mid w}}
\frac{\tau(dr)\tau(d)^C}{qd}
\ll \frac{\tau(|w|)^C}{Y}.
\]
Thus
\[
\mathcal E_{\rm bad}
\ll \frac{U(\log x)^C}{Y}
\sum_{\substack{z<p\ll V\\p\nmid a}}\frac1p
\sum_{\substack{v\in I\\p\mid v\\v\ne a}}
\tau(v)^C\tau(|v-a|)^C.
\]
The second reciprocal \(p\) comes from the translated mixed divisor premise, not from a periodic \(O(1)\) summation error.

The range is valid: \(p\mid m\) gives \(p\ll V\), and \(U\ge x^\delta\) gives \(V\le x^{1-\delta}\). Taking the interval length \(L_0\asymp x\) and \(\delta'=\delta/2\), one has \(p\le L_0x^{-\delta/2}\). Both \(v\) and \(v-a\) lie in a fixed polynomial-size interval; negative values of \(v-a\) are covered by the premise’s \(\tau(|v-a|)\). The mixed estimate therefore gives
\[
\sum_{\substack{v\in I\\p\mid v\\v\ne a}}
\tau(v)^C\tau(|v-a|)^C
\ll \frac{x}{p}(\log x)^C,
\]
because \(\tau(p)^C=O_C(1)\). Hence
\[
\mathcal E_{\rm bad}
\ll \frac{xU(\log x)^C}{Y}
\sum_{p>z}\frac1{p^2}
\ll \frac{xU(\log x)^C}{Yz}
=\frac{VU^2(\log x)^C}{Yz}.
\]
This avoids entirely the invalid translated-divisor treatment of the periodic \(O(1)\) term. The factor \(1/Y\) is the genuine \(1/\ell\) inherited from \(1/\varphi(\ell s)\); no external \(1/d\) is inserted.

### 4. Restoration, Poisson, and the zero frequency

After removing the bad atoms, restore \(v=a\). For \(a<0\) there are no positive factor pairs. For \(a>0\), there are at most \(\tau(a)\) pairs, while \(|B_s|\ll U\). Therefore
\[
E_{v=a}
\ll \tau(a)U
\sum_{q,d,r,s}\psi(q/Q)
\frac{\tau(dr)\tau(ds)}{\varphi(qds)}
\ll RU\,x^{o(1)}.
\]
Here the \(q,d,s\) harmonic sums are logarithmic, whereas the \(r\)-sum has length \(R\).

For \(f=\ell r\) and \((n_1,f)=1\), write \(b=a\overline{n_1}\pmod f\). With
\[
\widehat\psi(t)=\int\psi(u)e(-tu)\,du,
\]
Poisson summation gives
\[
\sum_m\psi(m/V)\mathbf1_{m\equiv b(f)}
=\frac Vf\sum_{h\in\mathbb Z}
 \widehat\psi(hV/f)e(hb/f).
\]
Indeed, the residue-class Fourier sum produces Poisson frequencies \(kf-h\); reindexing by that integer gives the displayed positive phase. Thus the nonzero frequencies are exactly the stated \(VE_1\), with coefficient
\[
\frac1{\ell r\,\varphi(\ell s)}
\]
and no extra \(1/d\). The supplied smooth tail truncates at
\[
H_1\asymp\frac{YR}{V}(\log x)^5.
\]
If \(H_1<1\), the truncated nonzero sum defining \(E_1\) is empty; the full nonzero tail is still covered by the stated smooth estimate.

For the zero coefficient,
\[
\rho_\ell(r,s)
=\frac{1/(\ell r\varphi(\ell s))}{c_\ell(r,s)}
=\frac{s\varphi(\ell r)}{\varphi(\ell rs)}.
\]
Prime by prime, this is a local multiplicative factor, not a \(p\)-adic valuation:
\[
\rho_\ell(r,s)
=\prod_{\substack{p\mid s\\p\nmid\ell r}}
\left(1-\frac1p\right)^{-1}.
\]
If \(p\mid\ell r\), its factor is \(1\), regardless of exponents; for \(s=1\) the product is empty. Hence
\[
|\rho_\ell(r,s)-1|
\ll\frac{\omega(s)}z
\ll\frac{(\log\log x)^3}{z}.
\]
Using the absolute \(M\)-majorant above, before invoking any logarithmic saving,
\[
|Z-M|
\ll \frac{VU^2(\log x)^C}{Yz}.
\]
This is admissible as \(O_A(VU^2/(Y(\log x)^A))\).

Therefore, conditionally on the explicit translated mixed divisor premise,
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
The separate physical deletion cost remains \(O(YR\,x^{o(1)})\). No estimate for \(E_1\), \(S_3'\), or the principal variance follows from this check.
