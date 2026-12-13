## Step-2 verdict: **PASS with local repairs**

Starting from the frozen \(W_{\rm bare}\) interface, the transition to a positive \(W_4\) is valid at fixed \(d\), fixed coprime class, fixed decomposition labels, and genuinely unequal dyads:
\[
\boxed{
|W_{\rm bare}|
\ll x^{o(1)}
\frac{U}{Q\sqrt{dR_1R_2}\,S_1\sqrt{S_2}}\,
\sup_{\xi}W_4(\xi)^{1/2}.
}
\]
Here
\[
B\asymp UR_1,\qquad C_0\asymp UR_2S_2,
\]
and the inner variable is \(s=s_1\sim S_1\).

The candidate’s Section 1 objection is not part of this audit and is discarded: it attacks a residual phase different from the frozen one. No phase identity is rechecked below.

Two repairs are needed in the candidate’s actual Step 2:

1. Its displayed definition
   \[
   \lambda'_s=S_1\lambda_s\frac{e(s\xi)}s
   \]
   is correct, but the subsequent prose equality must be
   \[
   \boxed{\frac{\lambda_s e(s\xi)}s=\frac{\lambda'_s}{S_1},}
   \]
   not \(\lambda_s/s=\lambda'_s/S_1\). This is a local equality error, not a loss of a factor.

2. The two independent \(\Lambda_d\)-decompositions must be denoted by separate coefficient families
   \[
   \gamma_1,\lambda_1\quad\text{and}\quad \gamma_2,\lambda_2,
   \]
   rather than suggesting \(\lambda_1=\lambda_2\). Their divisor-decomposition labels are fixed before Cauchy or paid by \(x^{o(1)}\).

No Step 3 multiplicity statement or spectral endpoint is used.

---

## 1. Exact inner \(s_1\)-restriction

Write
\[
w_1=r_1s_1,\qquad w_2=r_2s_2.
\]
The original arithmetic conditions give:

- From \((w_1,aw_2)=1\):
  \[
  (s_1,a r_2s_2)=1.
  \]
- From \((w_2,a q d w_1)=1\):
  \[
  (s_1,r_2s_2)=1,
  \]
  already contained in the preceding condition.
- From \((n_1,n_2qd w_1)=1\):
  \[
  (s_1,n_1)=1.
  \]

No other listed condition contains \(s_1\) on the relevant side of a coprimality relation. In particular, it does not imply \((s_1,qd)=1\), \((s_1,n_2)=1\), or \((s_1,n_2qd)=1\). Thus the complete inner arithmetic restriction is
\[
\boxed{(s_1,a n_1r_2s_2)=1.}
\]
After setting
\[
c=n_1r_2s_2,
\]
this is exactly
\[
\boxed{(s_1,ac)=1.}
\]

All other arithmetic restrictions are outer. The congruence
\[
n_1\equiv n_2\pmod{qd}
\]
and the separation condition are outer. The class indicator is also outer because the ordered pair is
\[
(n_1w_2,n_2)=(c,n_2),
\]
which is independent of \(s_1,h\). The pair is coprime by
\[
(n_2,n_1qdw_2)=1.
\]
The supplied Maynard partition therefore applies to the rough pair \((c,n_2)\), but no representation
\[
\mathcal C=A\times B
\]
is used. The class remains a set of ordered pairs, and its contribution is only
\[
\exp(O((\log\log x)^4))=x^{o(1)}.
\]

---

## 2. Product interval separation

Only the first product cutoff needs to be separated, because \(s_1\) is inner. The second product restriction involving \(r_2s_2\) is outer and may be discarded later when the nonnegative square is formed.

For an endpoint \(X\), define
\[
D_{r,X}(\xi)
=
\sum_{1\le j\le \lfloor X/r\rfloor}e(-j\xi).
\]
Then
\[
\mathbf 1_{s\le X/r}
=
\int_0^1D_{r,X}(\xi)e(s\xi)\,d\xi.
\]
Thus a two-sided product interval \(A_1<r_1s_1\le B_1\) is represented by the difference of the two endpoint integrals, with exact floor conventions.

Choose one positive common majorant \(L(\xi)\) for all \(r_1\) in the dyadic block and both endpoints. For example, a constant multiple of
\[
\min\!\left(x^{O(1)},\,\|\xi\|^{-1}\right)
\]
suffices, so
\[
|D_{r_1,X}(\xi)|\le L(\xi),\qquad
\int_0^1L(\xi)\,d\xi\ll\log x.
\]
Consequently
\[
\frac{D_{r_1,X}(\xi)}{L(\xi)}
\]
is an outer, \(O(1)\)-bounded coefficient depending on \(r_1,X,\xi\), but not on \(s_1\) or \(h\).

The exact inner coefficient is
\[
\lambda'_s(\xi)
=
S_1\lambda_{1,s}\frac{e(s\xi)}s,
\qquad s\sim S_1,
\]
so
\[
|\lambda'_s(\xi)|\ll1
\]
and, exactly,
\[
\lambda_{1,s}\frac{e(s\xi)}s
=
\frac{\lambda'_s(\xi)}{S_1}.
\]
Therefore the original \(1/s_1\) contributes the outer factor \(S_1^{-1}\), while the exponential remains in \(\lambda'_s\). No variable-dependent \(h\)-cutoff is introduced. Empty product intervals give \(D_{r,X}=0\).

For the two endpoint terms, apply Cauchy separately under the integral. The common factor \(L\) is then charged once through
\[
\int_0^1L(\xi)\,d\xi\ll\log x=x^{o(1)}.
\]

---

## 3. Independent decomposition coefficients

For each occurrence of \(\Lambda_d\), expand its divisor decomposition. The two decompositions are independent. Write the resulting one-bounded factors schematically as
\[
\gamma_1(r_1)\lambda_1(s_1)
\quad\text{and}\quad
\gamma_2(r_2)\lambda_2(s_2).
\]
They may depend on their respective fixed decomposition labels, but not on \(q\), and no equality between the two families is assumed.

There are at most \(\tau(d)\) choices of \(s_0t_0=d\) in each \(\Lambda_d\), hence at most \(\tau(d)^2\) paired labels, up to the fixed dyadic-support partitions. Since \(d\le y^2\) and all relevant integers are polynomially bounded, this is \(x^{o(1)}\). One may either include these labels among the outer Cauchy variables or sum over them by the triangle inequality. The inner coefficient in \(W_4\) is always \(\lambda'_1\); \(\lambda_2(s_2)\) remains an outer bounded factor.

---

## 4. The \(f,q,n_1,n_2\) count

The congruence gives
\[
n_1-n_2=qdf,\qquad f\ne0.
\]
For fixed \(d,n_1,n_2,f\),
\[
q=q_f=\frac{n_1-n_2}{df}
\]
is determined. Thus the map
\[
(q,n_1,n_2)\longleftrightarrow(f,n_1,n_2)
\]
is bijective on the support, with the \(q\)-indicator retained as an outer zero-extension. There is no additional \(q\)-sum.

For fixed nonzero signed \(f\), the number of pairs in the individual \(U\)-interval satisfying
\[
n_1\equiv n_2\pmod{d|f|}
\]
is
\[
O\!\left(\frac{U^2}{d|f|}+U\right).
\]
Hence, for \(F\le |f|<2F\),
\[
N_{d,F}
\ll
\frac{U^2}{d}+UF.
\]
The actual \(q\)-support gives the sharper bound
\[
dF q_0\le |n_1-n_2|\ll U,
\]
and \(q_0\asymp Q\), so
\[
\boxed{F\ll\frac{U}{dQ}.}
\]
Therefore
\[
N_{d,F}\ll\frac{U^2}{d}.
\]
This is the actual \(F\)-range; the frozen target’s \(F\ll U/Q\) is weaker.

There is no \(Q\)-cardinality to pay. The factor \(1/q\) is bounded using \(q\asymp Q\), while the smooth \(q\)-weight is \(O(1)\).

---

## 5. Outer Cauchy norm

After the Fourier cutoff rewrite, the magnitude of the outer coefficient is bounded by
\[
\frac{1}{S_1q\,r_1r_2s_2},
\]
apart from the bounded factors
\[
\gamma_1(r_1)\overline{\gamma_2(r_2)}
\,\overline{\lambda_2(s_2)}
\,\alpha(n_1)\overline{\alpha(n_2)}
\]
and the bounded \(D_{r_1,X}/L\) factor.

For fixed decomposition labels and class, the outer squared norm is therefore
\[
\begin{aligned}
\sum_{\rm outer}|A_{\rm outer}|^2
&\ll
\frac1{S_1^2Q^2}
\left(\sum_{r_1\sim R_1}\frac1{r_1^2}\right)
\left(\sum_{r_2\sim R_2}\frac1{r_2^2}\right)
\left(\sum_{s_2\sim S_2}\frac1{s_2^2}\right)
N_{d,F}
\\
&\ll
\frac{U^2}
{dQ^2R_1R_2S_1^2S_2}.
\end{aligned}
\]
Here
\[
\sum_{r\sim R}r^{-2}\ll R^{-1},
\qquad
\sum_{s\sim S}s^{-2}\ll S^{-1}.
\]
Thus the reciprocal weights, rather than a crude \(O(R_1R_2S_2)\) cardinality, give
\[
R_1^{-1/2}R_2^{-1/2}S_2^{-1/2}
\]
after taking the square root.

The factor \(d^{-1/2}\) comes from the congruence count. The external \(1/d\) in
\[
E_2=\sum_d\frac{E_3(d)}d
\]
has not been used and remains solely in \(E_2\).

---

## 6. Mapping to the positive square

After Cauchy, the second factor is a sum of complete squares. Only now map
\[
b=n_2r_1,\qquad c=n_1r_2s_2.
\]

The original restrictions imply:

- \((n_2,c)=1\), from \((n_2,n_1qdw_2)=1\);
- \((r_1,n_1)=1\), from \((n_1,n_2qdw_1)=1\);
- \((r_1,r_2s_2)=1\), from \((w_1,w_2)=1\).

Hence
\[
\boxed{(b,c)=1.}
\]
Together with \((s_1,ac)=1\), this ensures that \(\overline{bs_1}\) is defined modulo \(c\).

The retained phase supplied by the frozen interface is
\[
e\!\left(ahf\,\frac{\overline{n_2r_1s_1}}{n_1r_2s_2}\right)
=
e\!\left(ahf\,\frac{\overline{bs_1}}c\right).
\]

For fixed \(b\),
\[
b=n_2r_1
\]
has at most \(\tau(b)\) ordered factorizations. For fixed \(c\),
\[
c=n_1r_2s_2
\]
has at most \(\tau_3(c)\) ordered factorizations. These are the only new mapping multiplicities. Since \(b,c\) are polynomially bounded,
\[
\tau(b)\tau_3(c)\ll_\varepsilon x^\varepsilon.
\]

All remaining outer restrictions—including the non-Cartesian class indicator, the \(q\)-support, the congruence, the second product cutoff, and other coprimality conditions—may now be discarded because the second Cauchy factor is nonnegative. No pointwise modulus was taken before forming these squares.

Choose positive compact majorants at the actual ranges
\[
B\asymp UR_1,\qquad C_0\asymp UR_2S_2.
\]
Then, up to the mapping multiplicity,
\[
\begin{aligned}
W_4(\xi)
=
\sum_{(b,c)=1}
\psi(b/B)\psi(c/C_0)
\sum_{\substack{f\sim F\\ f\ne0}}
\left|
\sum_{\substack{s\sim S_1\\(s,ac)=1}}
\lambda'_s(\xi)
\sum_{0<|h|\le H}
\omega_h\,
e\!\left(ahf\,\frac{\overline{bs}}c\right)
\right|^2.
\end{aligned}
\]
The same \(\omega_h\) occurs in every factorization copy. The coefficient \(\lambda'_s\) depends only on \(s,\xi\) and the fixed decomposition label, not on \(b,c,f\), or any later Poisson frequency.

If the downstream notation requires \(f>0\), split \(f>0\) and \(f<0\). The negative block is the same positive square with \(a\) replaced by \(-a\); the bound is uniform in the sign of \(a\).

Combining the two Cauchy factors gives
\[
\boxed{
|W_{\rm bare}|
\ll x^{o(1)}
\frac{U}{Q\sqrt{dR_1R_2}\,S_1\sqrt{S_2}}\,
\sup_\xi W_4(\xi)^{1/2}.
}
\]

If the four scales actually coincide, this specializes to
\[
|W_{\rm bare}|
\ll x^{o(1)}
\frac{U}{\sqrt d\,QRS^{3/2}}
\sup W_4^{1/2}.
\]
Since \(d\le y^2=x^{o(1)}\), this implies the frozen equal-scale target
\[
|W_{\rm bare}|
\ll_\varepsilon x^\varepsilon
\frac{U}{QRS^{3/2}}\sup W_4^{1/2}.
\]

---

## 7. Unequal scales and the common-scale interface

The proof above does not assume
\[
R_1=R_2\quad\text{or}\quad S_1=S_2.
\]

In the source decomposition
\[
q_2=u_0s_0,\qquad q_3=v_0t_0,
\]
the smooth factors satisfy
\[
1\le s_0,t_0\le y,\qquad y=x^{1/\log\log x}=x^{o(1)}.
\]
For two independent decompositions, the corresponding rough-factor dyadic lengths are shifted by factors such as \(s_0/s_0'\) or \(t_0/t_0'\). Hence their ratios are at most \(O(y)\) up to fixed dyadic endpoint constants. Thus the possible relative dyads are subpower-separated.

This does not justify silently setting the scales equal. If a downstream theorem is available only at a common scale, the least explicit repair is:

- partition the actual supports into their finitely many dyads;
- zero-extend coefficients on each support;
- sum over the \(O(\log y)\) relative dyadic choices; or
- use a broad smooth envelope equal to \(1\) on the union of the supports, whose normalized derivative cost is at most \(y^{O(1)}=x^{o(1)}\).

Neither operation changes the arithmetic support. It is not a consequence of the word “polarization.”

Accordingly, the unconditional result established here is the unequal-scale inequality. Any downstream common-scale spectral scalar remains conditional on explicitly making this finite-dyad/enlargement reduction and on the separately supplied spectral input.

---

## Independence and cost ledger

| Item | Where paid |
|---|---|
| \(1/q\) | \(q=q_f\) is determined; \(q\asymp Q\), so \(q^{-2}\) gives \(Q^{-2}\) in the squared outer norm |
| No \(q\)-cardinality | The \((q,n_1,n_2)\leftrightarrow(f,n_1,n_2)\) parametrization is bijective on support |
| \(f,n_1,n_2\) | \(\sum_f O(U^2/(d|f|)+U)\ll U^2/d\) per dyadic block |
| Actual \(F\)-range | \(F\ll U/(dQ)\) |
| \(1/r_1,1/r_2\) | Reciprocal-square sums give \(R_1^{-1/2}R_2^{-1/2}\) |
| \(1/s_1\) | Exact Fourier rewrite gives \(\lambda'_s/S_1\), hence \(S_1^{-1}\) |
| \(1/s_2\) | Reciprocal-square sum gives \(S_2^{-1/2}\) |
| \(h\) | No outer cardinality; \(\omega_h\) remains the common fixed coefficient inside the square |
| Product cutoff | \(D_{r_1,X}/L\) is outer and \(O(1)\); \(\int L\ll\log x\) |
| Class partition | \(\exp(O((\log\log x)^4))=x^{o(1)}\), with no Cartesianization |
| Independent \(d\)-decompositions | At most divisor-bounded \(x^{o(1)}\) labels; \(\lambda_1,\lambda_2\) are not identified |
| Mapping multiplicity | Exactly bounded by \(\tau(b)\tau_3(c)\) |
| \(1/d\) | Not in \(W_{\rm bare}\); remains only in \(E_2=\sum_dE_3(d)/d\) |
| Sign of \(f\) | Signed \(f\) may be retained, or split into \(a\) and \(-a\) blocks |
| Future Poisson frequency | None appears; \(\lambda'_s,\omega_h\) are independent of it |

**Final status:** the candidate’s actual \(W_{\rm bare}\Rightarrow W_4\) Cauchy transition passes after correcting the exponential equality, distinguishing the two independent coefficient families, and explicitly charging their divisor labels. The unequal-scale theorem is proved; no common-scale spectral conclusion is claimed.
