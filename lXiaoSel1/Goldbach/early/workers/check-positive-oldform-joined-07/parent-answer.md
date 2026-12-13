## Verdict

The corrected joined packet is valid in the stated specialization. Both candidates misread the same displayed definition in ABL Lemma 3.1:

\[
L=\frac{(s,d)Q/s}{(dQ_1,Q/s)},\qquad   
K=(L,n^\infty),
\]

where the \(n\) in \(K\) is the **first** variable in Lemma 3.1. With \(Q=z\), \(s=1\), and the source substitution
\[
n_{\rm source}=a\nu,\qquad m_{\rm source}=n_{\rm new},
\]
one has
\[
L_d=\frac{z}{(dQ_1,z)}=\frac{z}{dQ_1},
\]
but
\[
K_{d,\nu}=(L_d,(a\nu)^\infty)=1
\]
for every \(d\mid z/Q_1\), because \(\nu\mid a^\infty\) and \((a,z)=1\). Thus no dilation is deleted and no outer \(K\)-sum remains in this specialization.

The first candidate reaches the correct final \(K=1\) identity only by an invalid support argument; the second candidate puts the indicator on the wrong variable and consequently introduces a spurious \(K\)-sum. Neither formula \(K=z/(dQ_1)\) is a paper error: it is the candidates’ misreading of \(L\) as \(K\).

---

# 1. Exact source correction

For \(s=1\), write \(M=Q/s=z\). The proof of Lemma 3.1 defines
\[
d_1=(d,s)=1,\qquad d_2=d,
\]
and
\[
P_1=(dQ_1,1)=1,\qquad P_2=dQ_1.
\]
It then sets
\[
L=\frac{(s,d)M}{(dQ_1,M)}
  =\frac{z}{dQ_1}.
\]
The lemma itself does **not** set \(K=L\). It sets
\[
\boxed{K=(L,n^\infty).}
\]

Apply the lemma with
\[
(n,m)\longleftarrow(a\nu,n_{\rm new}),
\qquad \nu\mid a^\infty,\qquad (n_{\rm new},a)=1.
\]
Then \((a\nu,n_{\rm new})=1\), and
\[
K_{d,\nu}
 =\left(\frac{z}{dQ_1},(a\nu)^\infty\right)=1.
\]
Indeed, every prime dividing \(a\nu\) divides \(a\), while every prime dividing \(L_d\) divides \(z\).

The source indicator is therefore
\[
\delta_{K_{d,\nu}\mid a\nu}
 =\delta_{1\mid a\nu}=1,
\]
not \(\delta_{L_d\mid a\nu}\) and not \(\delta_{L_d\mid n_{\rm new}}\).

Lemma 3.1 becomes, for every oldform dilation \(F_d\),
\[
\boxed{
R_{F_d,1}(\sigma a\nu n)
=
\lambda_{F,d}(a\nu)
e\!\left(\sigma\frac{n(a\nu-1)}{z}\right)
R_{F_d,1}(\sigma n),
}
\tag{1}
\]
where
\[
R_{u,1}(\sigma m):=\sqrt m\,\rho_{u,1}(\sigma m),
\qquad m>0,\quad \sigma\in\{\pm1\}.
\]
The source gives
\[
|\lambda_{F,d}(a\nu)|
 \ll_{\varepsilon_0}(a\nu)^{\theta+\varepsilon_0},
\qquad \theta=\frac7{64},
\tag{2}
\]
uniformly in the relevant \(F,d,\nu\); no independence of \(d\) is asserted.

The test \(a=\nu=1\) is decisive. The correct indicator is
\[
\delta_{(L_d,1^\infty)\mid1}=\delta_{1\mid1}=1
\]
for every \(d\). Replacing \(K\) by \(L_d\) would instead give \(\delta_{L_d\mid1}\), deleting precisely the non-maximal dilations.

---

# 2. Corrected cuspidal Maaß statement

Let \(x\ge2\), let \(C>0\) be fixed, and suppose
\[
a,z,Y\ll x^C,\qquad (a,z)=1.
\]
Fix \(\sigma\in\{\pm1\}\). Let \(\beta(\sigma y,z)\) be finitely supported in \(Y\le y\le2Y\), and define
\[
A_u
=
\sum_{y\ge1}
\beta(\sigma y,z)
e\!\left(-\sigma\frac{ay}{z}\right)
R_{u,1}(\sigma ay).
\tag{3}
\]

Every \(y\ge1\) has a unique decomposition
\[
y=\nu n,\qquad \nu\mid a^\infty,\qquad (n,a)=1.
\]
Set
\[
\mathcal S_a(Y)
=
\{\nu\le2Y:\nu\mid a^\infty\}.
\]
Define
\[
\boxed{
\beta_\nu(\sigma n,z)
=
\mathbf 1_{(n,a)=1}
\beta(\sigma\nu n,z)
e\!\left(-\sigma\frac nz\right).
}
\tag{4}
\]
Thus the two signs are explicitly
\[
\beta_\nu(n,z)
=
\mathbf 1_{(n,a)=1}\beta(\nu n,z)e(-n/z),
\]
and
\[
\beta_\nu(-n,z)
=
\mathbf 1_{(n,a)=1}\beta(-\nu n,z)e(+n/z).
\]

Let \(\mathcal B_{\rm cusp}(z)\) be the full orthonormal Hecke eigenbasis of cuspidal Maaß forms of level \(z\) and trivial character, assembled from the ABL newform/oldform bases. Then, for every \(\varepsilon>0\) and every nonnegative weight \(w_f\) constant on each oldspace block,
\[
\boxed{
\sum_{f\in\mathcal B_{\rm cusp}(z)}
w_f|A_f|^2
\ll_{C,\varepsilon}
x^\varepsilon
\sum_{\nu\in\mathcal S_a(Y)}
(a\nu)^{2\theta}
\sum_{f\in\mathcal B_{\rm cusp}(z)}
w_f
\left|
\sum_{n\ge1}
\beta_\nu(\sigma n,z)R_{f,1}(\sigma n)
\right|^2,
}
\tag{5}
\]
with \(\theta=7/64\).

In particular, if \(w_f=w(t_f)\), this is exactly
\[
\boxed{
\sum_f w(t_f)|A_f|^2
\ll_{C,\varepsilon}x^\varepsilon
\sum_{\substack{\nu\mid a^\infty\\ \nu\le2Y}}
(a\nu)^{2\theta}
\sum_f w(t_f)
\left|
\sum_n\beta_\nu(\sigma n,z)R_{f,1}(\sigma n)
\right|^2.
}
\tag{6}
\]

There is no \(K\)-sum in (5)–(6).

---

# 3. Per-dilation coefficient identity

From (1),
\[
\begin{aligned}
A_{F_d}
&=
\sum_{\nu\in\mathcal S_a(Y)}
\sum_{(n,a)=1}
\beta(\sigma\nu n,z)
e\!\left(-\sigma\frac{a\nu n}{z}\right)
R_{F_d,1}(\sigma a\nu n)\\
&=
\sum_{\nu\in\mathcal S_a(Y)}
\lambda_{F,d}(a\nu)
\sum_{n\ge1}
\beta_\nu(\sigma n,z)R_{F_d,1}(\sigma n),
\end{aligned}
\tag{7}
\]
because
\[
e\!\left(-\sigma\frac{a\nu n}{z}\right)
e\!\left(\sigma\frac{n(a\nu-1)}{z}\right)
=
e\!\left(-\sigma\frac nz\right).
\tag{8}
\]

Define the linear functional
\[
\ell_\nu(u)
=
\sum_{n\ge1}\beta_\nu(\sigma n,z)R_{u,1}(\sigma n).
\tag{9}
\]
Then (7) says
\[
A(F_d)
=
\sum_{\nu\in\mathcal S_a(Y)}
\lambda_{F,d}(a\nu)\ell_\nu(F_d).
\tag{10}
\]
This identity is only asserted for the individual normalized dilates \(F_d\), not directly for the orthonormal oldspace vector \(F^{(g)}\). The multiplier remains inside the sum over \(d\).

---

# 4. Independent check of the finite Hilbert-space lemma

Let \(H\) be a finite-dimensional positive-definite Hilbert space. Let \(\{v_d:d\in D\}\) be unit vectors, not necessarily orthogonal, and let \(\{e_j\}\) be an orthonormal basis with
\[
e_j=\sum_{d\in D_j}\xi_j(d)v_d.
\]
Set
\[
\mathcal F=\sum_j\sum_{d\in D_j}|\xi_j(d)|^2.
\]
Suppose
\[
A(v_d)=\sum_{\nu\in S}\lambda_{d,\nu}\ell_\nu(v_d).
\]
Then, for every scalar \(W\ge0\),
\[
\boxed{
\sum_jW|A(e_j)|^2
\le
W\,\mathcal F\,|D|\,|S|
\sum_{\nu\in S}
\left(\max_{d\in D}|\lambda_{d,\nu}|^2\right)
\sum_j|\ell_\nu(e_j)|^2.
}
\tag{11}
\]

Indeed,
\[
|A(e_j)|^2
\le
\left(\sum_{d\in D_j}|\xi_j(d)|^2\right)
\sum_{d\in D_j}|A(v_d)|^2.
\]
Summing over \(j\) gives
\[
\sum_j|A(e_j)|^2
\le
\mathcal F\sum_{d\in D}|A(v_d)|^2.
\]
For each \(d\),
\[
|A(v_d)|^2
\le
|S|\sum_\nu|\lambda_{d,\nu}|^2|\ell_\nu(v_d)|^2.
\]
Since \(v_d\) is unit, it can be completed to an orthonormal basis of \(H\), and Bessel gives
\[
|\ell_\nu(v_d)|^2
\le
\|\ell_\nu\|_{H^*}^2
=
\sum_j|\ell_\nu(e_j)|^2.
\]
This proves (11). The candidate’s finite Hilbert lemma is valid.

For a fixed \(\nu\)-slice, \(S=\{\nu\}\), so the factor \(|S|\) disappears.

---

# 5. Oldspace divisor and Frobenius costs

Fix a newform \(F\) of source level \(Q_1\mid z\), and put
\[
N_F=\frac{z}{Q_1}.
\]
The source basis is
\[
F^{(g)}
=
\sum_{d\mid g}\xi_g(d)F_d,
\qquad g\mid N_F,
\]
with
\[
|\xi_g(d)|
\ll_{\varepsilon_0}
\left(\frac gd\right)^{\theta-\frac12+\varepsilon_0}.
\]
Choose \(\varepsilon_0<1/2-\theta\). Then the exponent is negative, and in particular \(|\xi_g(d)|\ll1\). Hence
\[
\begin{aligned}
\mathcal F_F
&=
\sum_{g\mid N_F}\sum_{d\mid g}|\xi_g(d)|^2\\
&\ll
\sum_{g\mid N_F}\tau(g)
=
\tau_3(N_F)
\ll_{\varepsilon_0}N_F^{\varepsilon_0}.
\end{aligned}
\tag{12}
\]
Also
\[
|D_F|=\dim H_F=\tau(N_F)\ll_{\varepsilon_0}N_F^{\varepsilon_0}.
\tag{13}
\]
Thus the oldbasis Cauchy and positivity-completion losses are divisor-sized. There is no power of \(z\).

Applying (11) blockwise, summing over the disjoint oldspaces, and using (2), (12), and (13) gives
\[
\begin{aligned}
\sum_f w_f|A_f|^2
&\ll_{\varepsilon_0}
z^{O(\varepsilon_0)}
|\mathcal S_a(Y)|
\sum_{\nu\in\mathcal S_a(Y)}
(a\nu)^{2\theta+2\varepsilon_0}
\sum_f w_f|\ell_\nu(f)|^2.
\end{aligned}
\tag{14}
\]
The weight factors because it is constant on each block. In particular, all vectors in the oldspace generated by a fixed newform have the same spectral parameter.

---

# 6. Uniform count of \(\nu\) with a moving prime set

For every \(\eta>0\), Rankin’s inequality gives
\[
\begin{aligned}
|\mathcal S_a(Y)|
&\le
\sum_{\nu\mid a^\infty}
\left(\frac{2Y}{\nu}\right)^\eta\\
&=
(2Y)^\eta
\prod_{p\mid a}(1-p^{-\eta})^{-1}.
\end{aligned}
\tag{15}
\]
No fixed set of prime divisors of \(a\) is assumed.

Given a target \(\delta>0\), choose
\[
\eta=\min\left(1,\frac{\delta}{4C}\right),
\]
and then choose a fixed \(P=P(C,\delta)\) sufficiently large that
\[
\frac{C}{(1-2^{-\eta})P^\eta\log P}
\le \frac{\delta}{4}.
\]
The product over primes \(p\le P\) is bounded by a fixed constant. For \(p>P\), if \(r\) distinct such primes divide \(a\), then
\[
r\log P\le\log a\le C\log x.
\]
Consequently,
\[
\begin{aligned}
\log\prod_{\substack{p\mid a\\p>P}}(1-p^{-\eta})^{-1}
&\le
\frac1{1-2^{-\eta}}
\sum_{\substack{p\mid a\\p>P}}p^{-\eta}\\
&\le
\frac{r}{(1-2^{-\eta})P^\eta}\\
&\le
\frac{C}{(1-2^{-\eta})P^\eta\log P}\log x
\le \frac{\delta}{4}\log x.
\end{aligned}
\]
Together with \((2Y)^\eta\ll_Cx^{\delta/4}\), this gives
\[
|\mathcal S_a(Y)|\ll_{C,\delta}x^{\delta/2}.
\tag{16}
\]
Thus the \(\nu\)-count is uniformly \(x^\varepsilon\) for every fixed \(\varepsilon>0\). The finite candidate’s Rankin argument is valid.

Using \(a,z,Y\ll x^C\) and \(\nu\le2Y\), all remaining \(\varepsilon_0\)-losses in (14) are absorbed into \(x^\varepsilon\), proving (5).

---

# 7. Holomorphic forms

The source uses the normalized dilation
\[
F_d(z)=d^{k/2}F(dz),
\]
which is an isometry for the Petersson norm at the common level. The same oldspace expansion and Hilbert-space positivity argument apply.

Deligne’s bound permits \(\theta=0\), and the source explicitly states that the \(a^{2\theta}\) and \(\nu^{2\theta}\) factors may be removed. Thus the holomorphic version is stronger:
\[
\sum_f w_f|A_f|^2
\ll_{C,\varepsilon}x^\varepsilon
\sum_{\nu\in\mathcal S_a(Y)}
\sum_f w_f|\ell_\nu(f)|^2.
\tag{17}
\]
The weight must be constant on each holomorphic oldspace; in particular, any nonnegative \(w(k)\) is allowed.

Since
\[
1\le(a\nu)^{2\cdot 7/64},
\]
(17) also implies the same weaker bound (5).

---

# 8. Continuous spectrum

## 8.1 What the completed ABL paragraph supplies

The newly supplied text gives the following source inputs:

1. Eisenstein series \(E_{\chi_1,\chi_2}(z,s)\) are Hecke eigenfunctions.
2. Their dilates span the relevant level-\(Q\) Eisenstein space.
3. Young §8.5 gives an orthogonal basis indexed by primitive character pairs and oldform dilations:
   \[
   \bigsqcup_{Q_1\mid Q}
   \bigsqcup_{\substack{\chi_i\ {\rm primitive}\\q_1q_2=Q_1\\\chi_1\chi_2^{-1}=\chi}}
   \left\{
   E_{\chi_1,\chi_2}^{(g)}(z,s):g\mid Q/Q_1
   \right\}.
   \]
4. Equation `(0new)` holds with
   \[
   \theta=\left|\Re(s)-\frac12\right|.
   \]
5. The proof of Lemma 3.1 uses only matrix manipulations and Atkin–Lehner pseudo-eigenfunctions, and Young §9.1 supplies the latter for these Eisenstein series.
6. ABL explicitly concludes that the continuous contribution is handled “exactly as the Maaß form contribution.”

Thus the complete source paragraph supplies the block decomposition, the oldbasis coefficient estimate, and the Eisenstein analogue of the per-dilation coefficient identity. Candidate 2’s broad claim that all of these ingredients are absent is no longer tenable.

On the spectral line
\[
s=\frac12+it,
\]
the oldbasis exponent is \(\theta=0\). The source also states that the \(a^{2\theta}\) and \(\nu^{2\theta}\) factors can be removed in the Eisenstein case. Hence the pointwise block argument gives, with the positive normalized spectral measure,
\[
\boxed{
\begin{aligned}
&\int W(t)
\sum_{\mathfrak b,g}
\left|A_{E_{\mathfrak b}^{(g)}(1/2+it)}\right|^2\,d\mu(t)\\
&\qquad\ll_{C,\varepsilon}x^\varepsilon
\sum_{\nu\in\mathcal S_a(Y)}
\int W(t)
\sum_{\mathfrak b,g}
\left|
\ell_\nu\!\left(E_{\mathfrak b}^{(g)}(1/2+it)\right)
\right|^2\,d\mu(t).
\end{aligned}
}
\tag{18}
\]
Here \(W(t)\ge0\) is arbitrary measurable, with the inequality interpreted after truncation or in the extended nonnegative sense. Since \(1\le(a\nu)^{2\theta}\), (18) is also bounded by the same weaker \(\theta=7/64\) right-hand side.

The source’s continuous spectral display omits a final \(dt\); this is a typographical omission. The factor
\[
\frac{(1+|t|)^{\pm\kappa}}{\cosh(\pi t)}
\]
is positive for real \(t\). There is no negative spectral measure.

## 8.2 Positive normalization point

The word “orthogonal” is not accompanied in the quoted paragraph by a separate formula for the positive Hermitian normalization. The precise normalization datum, if one wants to spell it out, is:

> For almost every real \(t\), each finite Eisenstein oldspace block has a positive-definite Hermitian form for which the chosen \(E_{\mathfrak b}^{(g)}(1/2+it)\) are normalized orthogonally, the normalized dilates occurring in `(0new)` have norm one, and Bessel’s inequality holds; the continuous spectral measure is positive and the basis is measurable in \(t\).

ABL’s phrase “an orthogonal basis as above,” followed by the statement that the preceding argument applies “line by line” and that the continuous contribution is handled “exactly” as in the Maaß case, is naturally read as invoking this standard Young/ABL positive spectral normalization. Under that published-theorem reading, no additional analytic premise such as candidate 2’s condition (C) remains.

If one refuses to import that normalization convention from ABL/Young, then the arbitrary-weight continuous corollary is conditional precisely on the positive block-normalization/Bessel statement above. It is not conditional on any missing \(K\)-formula, Atkin–Lehner result, or Hecke-factor estimate.

Thus the distinction is:

- **Quoted theorem input:** the Young/ABL orthogonal Eisenstein block construction, `(0new)`, the Eisenstein Lemma 3.1 analogue, and the positive spectral normalization convention.
- **New consequence here:** multiplication by an arbitrary nonnegative \(W(t)\) and pointwise integration over \(t\).

---

# 9. Legal bilinear Cauchy use

Let
\[
M_f
=
\sum_{m\in I}e(m\omega)R_{f,\infty}(m)
\tag{19}
\]
be the original common infinity-cusp functional. The interval \(I\) and parameter \(\omega\) are left exactly as given.

For
\[
\mathcal B=\sum_f H(t_f)A_f\overline{M_f},
\]
and a positive spectral weight \(W(t)\), ordinary Cauchy–Schwarz gives
\[
|\mathcal B|^2
\le
\left(\sum_f W(t_f)|A_f|^2\right)
\left(
\sum_f
\frac{|H(t_f)|^2}{W(t_f)}
|M_f|^2
\right).
\tag{20}
\]
Applying (6) to the first factor is legal. No Hecke eigenvalue is moved through \(M_f\), and there is no identity relating the cusp-\(1\) functional \(A_f\) to the cusp-\(\infty\) functional \(M_f\).

If \(W\) is allowed to vanish, (20) is applied on its support; equivalently, the bilinear expression must already be supported there. This is the usual indicator-weight caveat.

## 9.1 \(\nu\)-dependent exceptional weights

If the exceptional argument requires a weight \(W_\nu(t)\) depending on \(\nu\), the original functional must be split **before** applying Cauchy:
\[
A_f
=
\sum_{\nu\in\mathcal S_a(Y)}A_f^{[\nu]},
\]
where
\[
A_f^{[\nu]}
=
\sum_{\substack{n\ge1\\(n,a)=1}}
\beta(\sigma\nu n,z)
e\!\left(-\sigma\frac{a\nu n}{z}\right)
R_{f,1}(\sigma a\nu n).
\tag{21}
\]
For each fixed \(\nu\),
\[
A^{[\nu]}(F_d)
=
\lambda_{F,d}(a\nu)\ell_\nu(F_d).
\]
Thus the single-slice Hilbert argument gives
\[
\boxed{
\sum_f W_\nu(t_f)|A_f^{[\nu]}|^2
\ll_{C,\varepsilon}x^\varepsilon
(a\nu)^{2\theta}
\sum_f W_\nu(t_f)|\ell_\nu(f)|^2.
}
\tag{22}
\]
There is no \(\nu\)-count inside (22).

Set
\[
\mathcal B_\nu
=
\sum_f H(t_f)A_f^{[\nu]}\overline{M_f}.
\]
Then
\[
|\mathcal B|^2
\le
|\mathcal S_a(Y)|\sum_\nu|\mathcal B_\nu|^2,
\]
and, for each \(\nu\),
\[
|\mathcal B_\nu|^2
\le
\left(\sum_f W_\nu(t_f)|A_f^{[\nu]}|^2\right)
\left(
\sum_f
\frac{|H(t_f)|^2}{W_\nu(t_f)}
|M_f|^2
\right).
\]
Using (22),
\[
\boxed{
\begin{aligned}
|\mathcal B|^2
&\ll_{C,\varepsilon}
x^\varepsilon|\mathcal S_a(Y)|
\sum_{\nu\in\mathcal S_a(Y)}
(a\nu)^{2\theta}\\
&\quad\times
\left(\sum_f W_\nu(t_f)|\ell_\nu(f)|^2\right)
\left(
\sum_f\frac{|H(t_f)|^2}{W_\nu(t_f)}|M_f|^2
\right).
\end{aligned}
}
\tag{23}
\]
The additional factor \(|\mathcal S_a(Y)|\) is subpower by (16). Again, zero weights require the corresponding support restriction.

The coefficients \(\beta_\nu\) contain no later \(\omega\) and no \(I\). The parameter \(\omega\) remains exclusively in the unchanged \(M_f\) or in any separately chosen spectral weight.

---

# 10. Audit of the two candidates

## Finite candidate

Reusable after independent checking:

- The finite-dimensional Hilbert lemma is correct.
- The oldbasis Frobenius estimate
  \[
  \sum_{g\mid N}\tau(g)=\tau_3(N)
  \]
  and dimension cost \(\tau(N)\) are correct.
- The uniform Rankin count of \(\nu\) is correct.
- The phase calculation, once the correct per-dilation identity is supplied, is correct.
- The block-constant weighting and the \(\nu\)-slice bilinear strategy are correct.

Rejected:

- Its assertion that raw Lemma 3.1 gives \(K=z/(dQ_1)\) is false; that quotient is \(L\).
- Its statement that the support condition “forces \(K=1\)” is invalid: one cannot replace a fixed \(K=L\) by \(1\) because the indicator vanishes.
- With its false formula, \(a=\nu=1\) would delete every non-maximal dilation. Its final \(K=1\) identity happens to be the correct identity, but not for the reason it gives.
- Its “source-fidelity correction” language must be reversed: the source already contains the gcd.

## Continuous/bilinear candidate

Rejected:

- Its formulas \(K=z/(dQ_1)\) and \(\delta_{K\mid n_{\rm new}}\) are both wrong.
- Its transformed coefficients \(\beta_{\nu,K}\) and mandatory outer \(K\mid z\) sum are artifacts of that misread.
- Its claim that the source-correct packet necessarily retains a nontrivial \(K\)-sum is false in the present coprime specialization.
- Its broad continuous-spectrum condition (C) overstates what is missing. The completed ABL paragraph directly supplies the primitive-character/dilation blocks, `(0new)`, and the Atkin–Lehner input, and explicitly states that the Maaß proof carries over.

Reusable:

- Its uniform \(\nu\)-count is valid.
- Its holomorphic block observation is essentially correct.
- Its weighted Cauchy and \(\nu\)-slice framework is valid after deleting the spurious \(K\)-dependence.
- Its warning about zero indicator weights is correct.

---

## Final authenticated boundary

Under the requested reading of the complete ABL/Young argument as theorem input:

- the cuspidal Maaß packet (6) is authenticated;
- the holomorphic version is authenticated with \(\theta=0\);
- the continuous version is authenticated with \(\theta=0\), hence also by the weaker \((a\nu)^{2\theta}\) factor;
- the bilinear consumer is legal, with \(M_f\) and its common \(I,\omega\) untouched;
- \(\nu\)-dependent exceptional weights require slicing before Cauchy and cost only the uniform subpower \(\nu\)-count.

The only normalization datum not printed as a separate formula in the supplied paragraph is the positive normalization/Bessel convention for the orthogonal Eisenstein blocks. ABL’s “as above” and “line by line” assertions invoke that convention. If one declines to treat it as part of the cited theorem input, then only the arbitrary-weight continuous corollary is conditional on precisely that positive normalization statement. No cuspidal or holomorphic sector remains conditional.

This authenticates only the positive oldform packet and its Cauchy consumer; it gives no full Chan/spectral-scalar/Goldbach proof and no numerical value of \(a\).
