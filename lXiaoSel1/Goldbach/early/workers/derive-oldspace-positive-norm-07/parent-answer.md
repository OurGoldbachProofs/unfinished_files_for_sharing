## Scope and verdict

Using the supplied extract of Assing–Blomer–Li, arXiv:2005.13915v1, I prove the finite cuspidal Maaß-oldspace statement for fixed level \(z\), trivial character, source cusp \(1/s\) with \(s=1\), \((a,z)=1\), and one Fourier sign at a time. Continuous spectrum, level averaging, the estimation of the resulting spectral sums, and the subsequent bilinear consumer are outside this proof.

**Verdict.** The required positive quadratic inequality is valid, uniformly for \(a,z,Y\ll x^C\), for every nonnegative spectral weight constant on each oldspace. There is one source-fidelity correction: the raw \(K\) in Lemma 3.1 is not identically \(1\) for every dilation. Rather,
\[
K_d=\frac{z}{dQ_1}.
\]
However, its support condition forces \(K_d=1\) in the present application. Thus the effective per-dilation identity is exactly the required one. No multiplier is assumed independent of \(d\), and no multiplier is moved through the \(m\)-functional.

---

## 1. Source specialization and the effective \(K=1\)

Let \(F\) be a newform of level \(Q_1\mid z\), and let
\[
v_d=F_d,\qquad d\mid \frac z{Q_1},
\]
be its unit dilates in the level-\(z\) inner product. Write
\[
R_{F_d,1}(\sigma m)=\sqrt m\,\rho_{F_d,1}(\sigma m),
\qquad m>0,\quad \sigma\in\{+1,-1\}.
\]

The supplied Lemma 3.1 states, with its cusp parameter denoted here by \(s_0\),
\[
K=\frac{(s_0,d)Q/s_0}{(dQ_1,Q/s_0)}
\]
and
\[
\sqrt{nm}\,\rho_{F_d,1/s_0}(\pm nm)
=
\delta_{K\mid n}\lambda\,
e\!\left(\pm\frac{(nm-Km)s_0}{Q/s_0}\right)
\sqrt{Km}\,\rho_{F_d,1/s_0}(\pm Km).
\]

Set \(Q=z\) and \(s_0=1\). Since \(dQ_1\mid z\),
\[
K=K_d=\frac{z}{(dQ_1,z)}=\frac{z}{dQ_1}.
\]
In particular, \(K_d\mid z\), but \(K_d\) need not equal \(1\) before using the support condition.

Now apply the lemma with its two coprime variables equal to
\[
(n,m)=(a\nu,n),
\]
where \(\nu\mid a^\infty\) and \((n,a)=1\). Then \((a\nu,n)=1\), and the source formula gives
\[
R_{F_d,1}(\sigma a\nu n)
=
\delta_{K_d\mid a\nu}\lambda_{F,d}(a\nu)
e\!\left(\sigma\frac{n(a\nu-K_d)}{z}\right)
R_{F_d,1}(\sigma K_dn).
\]
Because \((a,z)=1\) and every prime divisor of \(\nu\) divides \(a\),
\[
(a\nu,z)=1.
\]
Since \(K_d\mid z\), the condition \(K_d\mid a\nu\) forces \(K_d=1\). Hence the effective identity is
\[
\boxed{
R_{F_d,1}(\sigma a\nu n)
=
\lambda_{F,d}(a\nu)
e\!\left(\sigma\frac{n(a\nu-1)}{z}\right)
R_{F_d,1}(\sigma n).
}
\tag{1}
\]
The line immediately following the application of Lemma 3.1 in the supplied source states that the corresponding Hecke eigenvalue is independent of the second variable and satisfies
\[
\boxed{
|\lambda_{F,d}(a\nu)|
\ll_{\varepsilon_0}(a\nu)^{\theta+\varepsilon_0},
\qquad \theta=\frac7{64}.
}
\tag{2}
\]
The source allows the eigenvalue to depend on \(F,d,z\); no common \(\lambda\) is asserted.

### The coefficient split

Every \(y>0\) has a unique decomposition
\[
y=\nu n,\qquad \nu\mid a^\infty,\qquad (n,a)=1,
\]
where \(\nu\) is the full \(a\)-supported part of \(y\). If
\[
\beta(\sigma y,z)
\]
is supported on \(Y\le y\le 2Y\), only \(\nu\le 2Y\) can occur.

Define
\[
\beta_{\nu,\sigma}(n,z)
=
\mathbf 1_{(n,a)=1}\,
\beta(\sigma\nu n,z)\,
e\!\left(-\frac{\sigma n}{z}\right).
\tag{3}
\]
For the original functional
\[
A_u
=
\sum_{y>0}
\beta(\sigma y,z)
e\!\left(-\frac{\sigma ay}{z}\right)
R_{u,1}(\sigma ay),
\tag{4}
\]
the split and (1) give, for a dilation \(v_d=F_d\),
\[
\begin{aligned}
A_{v_d}
&=
\sum_{\substack{\nu\mid a^\infty\\ \nu\le 2Y}}
\sum_{(n,a)=1}
\beta(\sigma\nu n,z)
e\!\left(-\frac{\sigma a\nu n}{z}\right)
R_{v_d,1}(\sigma a\nu n)\\
&=
\sum_{\substack{\nu\mid a^\infty\\ \nu\le 2Y}}
\lambda_{F,d}(a\nu)
\sum_{n\ge1}
\beta_{\nu,\sigma}(n,z)R_{v_d,1}(\sigma n),
\end{aligned}
\tag{5}
\]
because
\[
e\!\left(-\frac{\sigma a\nu n}{z}\right)
e\!\left(\sigma\frac{n(a\nu-1)}{z}\right)
=
e\!\left(-\frac{\sigma n}{z}\right).
\tag{6}
\]
Thus the positive-sign phase is \(e(-n/z)\), and the negative-sign phase is \(e(+n/z)\), as required.

The split is bijective, and the phase in (3) has modulus one, so
\[
\sum_{\nu\mid a^\infty}B_{\nu,z}^2
=
\sum_{y>0}|\beta(\sigma y,z)|^2,
\qquad
B_{\nu,z}^2
=
\sum_{n\ge1}|\beta_{\nu,\sigma}(n,z)|^2.
\tag{7}
\]
In particular, \(\beta_{\nu,\sigma}\) is independent of \(F\), the spectral basis, the later common interval \(I\), and \(\omega\).

---

## 2. New finite-dimensional lemma

Let \(H\) be a finite-dimensional Hilbert space, with orthonormal basis \(\{e_j\}\). Let \(\{v_d\}_{d\in D}\) be unit vectors, and suppose
\[
e_j=\sum_{d\in D_j}\xi_j(d)v_d.
\]
Put
\[
\mathcal F
=
\sum_j\sum_{d\in D_j}|\xi_j(d)|^2.
\tag{8}
\]
Let \(S\) be a finite set, let \(\ell_\nu\in H^*\), and suppose that a linear functional \(A\in H^*\) satisfies
\[
A(v_d)=\sum_{\nu\in S}\lambda_{d,\nu}\ell_\nu(v_d).
\tag{9}
\]
Then, for every scalar \(w\ge0\),
\[
\boxed{
\sum_j w|A(e_j)|^2
\le
w\,\mathcal F\,|D|\,|S|
\sum_{\nu\in S}
\left(\max_{d\in D}|\lambda_{d,\nu}|^2\right)
\sum_j|\ell_\nu(e_j)|^2.
}
\tag{10}
\]

Indeed, for each \(j\), Cauchy–Schwarz over \(d\) gives
\[
|A(e_j)|^2
\le
\left(\sum_{d\in D_j}|\xi_j(d)|^2\right)
\sum_{d\in D_j}|A(v_d)|^2.
\]
Summing over \(j\) and using (8),
\[
\sum_j|A(e_j)|^2
\le
\mathcal F\sum_{d\in D}|A(v_d)|^2.
\tag{11}
\]
For each fixed \(d\), Cauchy–Schwarz over \(\nu\) gives
\[
|A(v_d)|^2
\le
|S|\sum_{\nu\in S}
|\lambda_{d,\nu}|^2|\ell_\nu(v_d)|^2.
\tag{12}
\]
Finally, each unit \(v_d\) may be completed to an orthonormal basis \(\mathcal B_d\) of \(H\). Positivity gives
\[
|\ell_\nu(v_d)|^2
\le
\sum_{h\in\mathcal B_d}|\ell_\nu(h)|^2
=
\|\ell_\nu\|_{H^*}^2
=
\sum_j|\ell_\nu(e_j)|^2.
\tag{13}
\]
The middle equality is basis invariance. Summing (13) over \(d\) gives the factor \(|D|\), and multiplication by the common scalar \(w\) proves (10).

This argument does not assume that the \(v_d\) are orthogonal, and it does not assume that \(\lambda_{d,\nu}\) is independent of \(d\).

---

## 3. Oldspace divisor and dimension costs

For a fixed newform \(F\), put
\[
N_F=\frac z{Q_1}.
\]
The supplied source basis is
\[
e_{F,g}
=
\sum_{d\mid g}\xi_g(d)F_d,
\qquad g\mid N_F,
\]
with
\[
|\xi_g(d)|
\ll_{\varepsilon_0}
\left(\frac gd\right)^{\theta-\frac12+\varepsilon_0}.
\tag{14}
\]
Choose \(\varepsilon_0<1/2-\theta=25/64\). Then
\[
2\theta-1+2\varepsilon_0<0,
\]
so (14) implies
\[
\begin{aligned}
\mathcal F_F
&=
\sum_{g\mid N_F}\sum_{d\mid g}|\xi_g(d)|^2\\
&\ll_{\varepsilon_0}
\sum_{g\mid N_F}\sum_{d\mid g}1
=
\sum_{g\mid N_F}\tau(g)
=
\tau_3(N_F)
\ll_{\varepsilon_0}N_F^{\varepsilon_0}
\le z^{\varepsilon_0}.
\end{aligned}
\tag{15}
\]
Also
\[
\dim H_F=\tau(N_F)\ll_{\varepsilon_0}z^{\varepsilon_0}.
\tag{16}
\]
Thus both the Frobenius and positivity-completion losses are \(z^{\varepsilon_0}\), with no factor \(z\) and no number-of-levels factor.

---

## 4. Uniform count of the relevant \(\nu\)

Let
\[
S(a,Y)
=
\{\nu\le 2Y:\nu\mid a^\infty\}.
\]
For any \(\eta>0\),
\[
\begin{aligned}
|S(a,Y)|
&\le
\sum_{\nu\mid a^\infty}
\left(\frac{2Y}{\nu}\right)^\eta\\
&=
(2Y)^\eta
\prod_{p\mid a}(1-p^{-\eta})^{-1}.
\end{aligned}
\tag{17}
\]

Let \(C_0=\max(C,1)\), and first choose
\[
\eta=\min\left(1,\frac{\varepsilon}{16C_0}\right).
\tag{18}
\]
After \(\eta\) is fixed, choose a fixed \(P=P(C,\varepsilon)\ge2\) so large that
\[
\frac{C_0}{(1-2^{-\eta})P^\eta\log P}
\le \frac{\varepsilon}{8}.
\tag{19}
\]
Split the product in (17) at \(P\). The small-prime part is a fixed constant:
\[
\prod_{\substack{p\mid a\\p\le P}}(1-p^{-\eta})^{-1}
\le
\prod_{p\le P}(1-p^{-\eta})^{-1}
=:K_{\eta,P}.
\tag{20}
\]
For the large primes, if \(r\) distinct primes \(p>P\) divide \(a\), then
\[
r\log P
\le
\sum_{\substack{p\mid a\\p>P}}\log p
\le
\log a
\le C\log x.
\tag{21}
\]
Moreover,
\[
\begin{aligned}
\log
\prod_{\substack{p\mid a\\p>P}}(1-p^{-\eta})^{-1}
&\le
\frac1{1-2^{-\eta}}
\sum_{\substack{p\mid a\\p>P}}p^{-\eta}\\
&\le
\frac{r}{(1-2^{-\eta})P^\eta}\\
&\le
\frac{C_0}{(1-2^{-\eta})P^\eta\log P}\log x
\le \frac{\varepsilon}{8}\log x.
\end{aligned}
\tag{22}
\]
Since \(Y\le x^C\), (18) gives
\[
(2Y)^\eta\le 2^\eta x^{\varepsilon/16}.
\]
The fixed constant \(2^\eta K_{\eta,P}\) is absorbed by \(x^{\varepsilon/8}\) for sufficiently large \(x\), and otherwise by the implied constant. Consequently,
\[
\boxed{
|S(a,Y)|\ll_{C,\varepsilon}x^{\varepsilon/2}.
}
\tag{23}
\]
The cutoff \(P\) is only a fixed proof parameter; the actual prime set varies with \(a\).

---

## 5. The positive quadratic oldspace inequality

Apply the finite-dimensional lemma to one oldspace
\[
H_F=\operatorname{span}\{F_d:d\mid N_F\}.
\]
Set
\[
\ell_{\nu,\sigma}(u)
=
\sum_{n\ge1}
\beta_{\nu,\sigma}(n,z)R_{u,1}(\sigma n).
\tag{24}
\]
Equation (5) says
\[
A_{v_d}
=
\sum_{\nu\in S(a,Y)}
\lambda_{F,d}(a\nu)\ell_{\nu,\sigma}(v_d).
\tag{25}
\]
Thus (10), (2), (15), and (16) give
\[
\begin{aligned}
\sum_g W_F|A_{e_{F,g}}|^2
&\ll_{\varepsilon_0}
W_F\,z^{2\varepsilon_0}|S(a,Y)|\\
&\quad\times
\sum_{\nu\in S(a,Y)}
(a\nu)^{2\theta+2\varepsilon_0}
\sum_g|\ell_{\nu,\sigma}(e_{F,g})|^2,
\end{aligned}
\tag{26}
\]
where \(W_F\ge0\) is any scalar attached to this oldspace.

All vectors in this oldspace have the same spectral parameter \(t_F\). Hence, if \(W(t)\ge0\) depends only on the spectral parameter,
\[
W(t_{e_{F,g}})=W(t_F)=W_F.
\tag{27}
\]
This factors blockwise through every finite-dimensional Cauchy–Schwarz and positivity step, and is reinserted on both sides. It therefore covers regular \(t\)-truncations, exceptional indicators, and arbitrary nonnegative exceptional weights depending only on \(t\).

Choose
\[
\varepsilon_0
=
\min\left(\frac1{100},\frac{\varepsilon}{100C_0}\right).
\]
Since \(a,z,Y\le x^C\) and \(\nu\le2Y\),
\[
(a\nu)^{2\varepsilon_0}
\le
2^{2\varepsilon_0}x^{4C\varepsilon_0}.
\]
Using (23), the prefactor in (26) is bounded by
\[
z^{2\varepsilon_0}|S(a,Y)|(a\nu)^{2\varepsilon_0}
\ll_{C,\varepsilon}
x^{2C\varepsilon_0+\varepsilon/2+4C\varepsilon_0}
\le x^{0.56\varepsilon}
\ll x^\varepsilon.
\tag{28}
\]
Summing (26) over the disjoint oldspaces gives the requested inequality in the original fixed-level spectral basis:
\[
\boxed{
\begin{aligned}
\sum_f W(t_f)|A_f|^2
&\ll_{C,\varepsilon}x^\varepsilon
\sum_{\substack{\nu\mid a^\infty\\ \nu\le2Y}}
(a\nu)^{2\theta}
\sum_f W(t_f)
\left|
\sum_{n\ge1}
\beta_{\nu,\sigma}(n,z)R_{f,1}(\sigma n)
\right|^2.
\end{aligned}
}
\tag{29}
\]
Here the sums over \(f\) are over the same cuspidal level-\(z\) basis on both sides, and \(W\) is any nonnegative function of the shared spectral parameter. No continuous-spectrum terms are included.

The positivity completion in (13) is only used to identify the norm of \(\ell_{\nu,\sigma}\) on the same oldspace. The final right side is written in the supplied basis \(\{e_{F,g}\}\), not in an auxiliary basis.

---

## 6. Valid bilinear use

Let
\[
M_f
=
\sum_{m\in I}e(m\omega)R_{f,\infty}(m)
\tag{30}
\]
be the original common infinity-cusp functional, with the supplied common \(I\) and \(\omega\). Consider
\[
\mathcal B
=
\sum_f H(t_f)A_f\overline{M_f}.
\tag{31}
\]
For any positive spectral weight \(P(t)\), ordinary spectral Cauchy–Schwarz gives
\[
|\mathcal B|^2
\le
\left(\sum_f P(t_f)|A_f|^2\right)
\left(
\sum_f
\frac{|H(t_f)|^2}{P(t_f)}
|M_f|^2
\right).
\tag{32}
\]
Applying (29) with \(W=P\) bounds the first factor. In particular, taking
\[
P(t)=|H(t)|
\]
gives
\[
\boxed{
\begin{aligned}
|\mathcal B|^2
&\ll_{C,\varepsilon}x^\varepsilon
\left[
\sum_{\substack{\nu\mid a^\infty\\\nu\le2Y}}
(a\nu)^{2\theta}
\sum_f |H(t_f)|
\left|
\sum_n\beta_{\nu,\sigma}(n,z)R_{f,1}(\sigma n)
\right|^2
\right]\\
&\qquad\times
\left[
\sum_f |H(t_f)||M_f|^2
\right].
\end{aligned}
}
\tag{33}
\]
If \(H(t)\ge0\), this is the usual allocation \(P=H\). If the regular part has a positive fixed-level normalization depending only on \(t\), that normalization may be used as \(P\). No \(\lambda_{F,d}\) is moved through \(M_f\), and \(M_f\) is not replaced by a basis-dependent functional.

### Exceptional weights depending on \(\nu\)

If the exceptional argument chooses \(P_\nu(t)\) depending on \(\nu\), one cannot first apply a single spectral Cauchy inequality to the total \(A_f\) and afterward assign different weights to the \(\nu\)-summands. One must first decompose
\[
A_f=\sum_{\nu\in S(a,Y)}A_f^{[\nu]},
\tag{34}
\]
where
\[
A_u^{[\nu]}
=
\sum_{(n,a)=1}
\beta(\sigma\nu n,z)
e\!\left(-\frac{\sigma a\nu n}{z}\right)
R_{u,1}(\sigma a\nu n).
\tag{35}
\]
For each fixed \(\nu\), the same block proof has only one \(\nu\)-slice, so
\[
\boxed{
\sum_f P_\nu(t_f)|A_f^{[\nu]}|^2
\ll_{C,\varepsilon}x^\varepsilon
(a\nu)^{2\theta}
\sum_f P_\nu(t_f)
|\ell_{\nu,\sigma}(f)|^2.
}
\tag{36}
\]
No \(\nu\)-count is needed inside (36). Then
\[
\mathcal B
=
\sum_{\nu\in S(a,Y)}
\mathcal B_\nu,
\qquad
\mathcal B_\nu
=
\sum_f H(t_f)A_f^{[\nu]}\overline{M_f},
\]
and
\[
|\mathcal B|^2
\le
|S(a,Y)|\sum_\nu|\mathcal B_\nu|^2.
\tag{37}
\]
For each \(\nu\), use
\[
|\mathcal B_\nu|^2
\le
\left(\sum_f P_\nu(t_f)|A_f^{[\nu]}|^2\right)
\left(
\sum_f
\frac{|H(t_f)|^2}{P_\nu(t_f)}
|M_f|^2
\right),
\tag{38}
\]
followed by (36). The extra cost is \(|S(a,Y)|\), which is \(x^\varepsilon\) by (23). All auxiliary exponents can be chosen at half or quarter of the requested final exponent, so the product of the slice and counting losses is still \(x^\varepsilon\).

The coefficients \(\beta_{\nu,\sigma}\) in (3) contain no \(I\), \(\omega\), or \(M_f\); any later \(\omega\) remains exclusively in the unchanged \(m\)-functional or in a separately chosen spectral Cauchy weight.

---

## Self-audit

1. **Source statement used.** The oldspace basis and coefficient estimate are the supplied ABL (3.3). The per-dilation formula is the supplied Lemma 3.1. The bound on its Hecke eigenvalue is the source’s post-application bound, specialized to \(a\nu\).

2. **Source correction.** The raw Lemma 3.1 value is
   \[
   K_d=\frac{z}{dQ_1},
   \]
   not automatically \(1\). The effective specialization is \(K_d=1\) because \(K_d\mid z\), \((a\nu,z)=1\), and the source formula contains \(\delta_{K_d\mid a\nu}\). This gives exactly (1).

3. **New finite-dimensional consequence.** The blockwise inequality (10), including arbitrary common nonnegative weights, is a new Hilbert-space argument. It uses positivity only to bound the norm of the same linear functional \(\ell_\nu\) on the same oldspace.

4. **Dependence of multipliers.** The proof retains \(\lambda_{F,d}(a\nu)\) inside each dilation and only uses the source bound after Cauchy–Schwarz. It never asserts a common multiplier in \(d\), and it never moves a multiplier through \(M_f\).

5. **Losses accounted for.**
   - Oldbasis Frobenius cost: \(z^{\varepsilon_0}\).
   - Positivity-completion dimension: \(z^{\varepsilon_0}\).
   - \(\nu\)-count: \(x^{\varepsilon/2}\).
   - Extra Hecke-bound exponent: \((a\nu)^{2\varepsilon_0}\ll x^{4C\varepsilon_0}\).
   - No factor \(z\), no number-of-levels factor, and no continuous-spectrum factor.

6. **Exact boundary.** The result covers nonnegative weights depending only on the shared spectral parameter. A weight varying inside one oldspace is not covered. A \(\nu\)-dependent exceptional weight is covered only by first making the \(\nu\)-slice decomposition, as in (34)–(38).

7. **Not claimed.** This does not estimate the right-hand spectral sums in (29), the \(M_f\)-norm in (33), level averaging, continuous spectrum, or Chan’s full scalar. Those require separate inputs. No further obstruction to the finite positive quadratic packet remains.
