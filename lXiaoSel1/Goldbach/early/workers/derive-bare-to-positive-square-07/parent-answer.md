## Verdict

The printed Step 1 factorization is false. This is the earliest unsupported implication after the assumed clean \(E_3(d)\). The error is not harmless: the omitted factor is exactly the factor needed both for the modular identity and for the stated five-variable variation bound.

There is a one-factor repair. With that repair, the Step 2 transition to a positive \(W_4\) can be carried out, including unequal dyadic scales. I give that bounded calculation below. I do not rederive Step 3 or the spectral endpoint.

---

## 1. First obstruction: the reciprocity identity

Let
\[
M=qdw_1,\qquad c=n_1w_2.
\]
The supplied support conditions imply
\[
(n_1w_2,M)=1,\qquad (n_2M,w_2)=1,\qquad (n_2M,n_1w_2)=1,
\]
so every inverse below is defined.

Put
\[
t=\overline{n_2M}_{\,c}.
\]
Reciprocity gives
\[
\frac{\overline{n_1w_2}_M}{M}
\equiv
\frac1{Mn_1w_2}-\frac{\overline M_{\,n_1w_2}}{n_1w_2}
\pmod 1.
\]
Since
\[
t\equiv \overline{n_2M}_{\,w_2}\pmod{w_2}
\]
and
\[
n_2t\equiv \overline M_{\,n_1w_2}\pmod{n_1w_2},
\]
we obtain
\[
\frac{\overline{n_1w_2}_M}{M}
+
\frac{\overline{n_2M}_{w_2}}{w_2}
\equiv
\frac{(n_1-n_2)t}{n_1w_2}
+
\frac1{qdw_1n_1w_2}
\pmod 1. \tag{1}
\]

Thus the correct factorization is
\[
e\!\left(
\frac{ah(n_1-n_2)\overline{n_2qdw_1}}{n_1w_2}
+
\frac{ah}{qdw_1w_2n_1}
\right), \tag{2}
\]
not the printed expression with \(ah/(qdw_1n_1)\).

The discrepancy between the printed and correct right-hand sides is
\[
\frac1{qdw_1n_1}-\frac1{qdw_1w_2n_1}
=
\frac{w_2-1}{qdw_1w_2n_1},
\]
which is not generally integral.

### Explicit modular counterexample

Take
\[
a=h=1,\quad q=3,\quad d=w_1=1,\quad w_2=5,\quad n_1=14,\quad n_2=11.
\]
Then \(n_1\equiv n_2\pmod 3\), and all the listed coprimality conditions hold:
\[
(14,11\cdot3)=1,\qquad (11,14\cdot3\cdot5)=1.
\]
The original exponent is
\[
\frac{\overline{70}_3}{3}+\frac{\overline{33}_5}{5}
=
\frac13+\frac25=\frac{11}{15}.
\]
Since \(\overline{33}_{70}=17\), the printed factorization gives
\[
\frac{3\cdot17}{70}+\frac1{3\cdot14}
=
\frac{51}{70}+\frac1{42}
=
\frac{79}{105},
\]
whereas
\[
\frac{11}{15}=\frac{77}{105}.
\]
The corrected residual \(1/(3\cdot14\cdot5)=1/210\) gives
\[
\frac{51}{70}+\frac1{210}=\frac{11}{15}.
\]

### Quantitative consequence for partial summation

Write \(\mathcal R=\mathcal R_{\rm cal}\) and normalize
\[
q\asymp q_0,\quad w_1,w_2\asymp\mathcal R,\quad n_1\asymp U,\quad |h|\le H.
\]
For the corrected residual phase,
\[
\frac{|a|H}{q_0d\mathcal R^2U}
\asymp
\frac{|a|}{x}\frac{Q}{q_0}\frac{D}{d}(\log x)^5,
\]
using
\[
H\asymp\frac{QD\mathcal R^2}{V}(\log x)^5,\qquad x=UV.
\]
This is exactly the variation scale stated in the brief.

For the printed residual, however,
\[
\frac{|a|H}{q_0d\mathcal R U}
\asymp
\mathcal R\,
\frac{|a|}{x}\frac{Q}{q_0}\frac{D}{d}(\log x)^5.
\]
Thus the printed formula loses a potentially polynomial factor \(\mathcal R\). It also makes the residual independent of \(w_2\), whereas the stated “five-variable” partial summation requires \(w_2\).

**Least repair:** insert \(w_2\) in the second denominator. No sign or inverse needs changing.

---

## 2. Retained phase and fixed \(h\)-coefficient

Assume henceforth the corrected identity (2). Set
\[
f=\frac{n_1-n_2}{dq}\ne0,\qquad
q_f=\frac{n_1-n_2}{df}.
\]
Since \(n_1-n_2=qdf\) and \((qd,c)=1\),
\[
qd\,\overline{n_2qdr_1s_1}_{\,c}
\equiv
\overline{n_2r_1s_1}_{\,c}\pmod c.
\]
Hence the retained phase is exactly
\[
e\!\left(
ahf\,\frac{\overline{n_2r_1s_1}}{n_1r_2s_2}
\right)
=
e\!\left(
ahf\,\frac{\overline{bs}}{c}
\right),
\]
where
\[
b=n_2r_1,\qquad c=n_1r_2s_2,\qquad s=s_1.
\]

For the corrected residual, the normalized phase amplitude is
\[
A_2\ll
\frac{|a|}{x}\frac{Q}{q_0}\frac{D}{d}(\log x)^5
\ll x^{\kappa+o(1)}.
\]
Partial summation in the five normalized variables
\[
q,\ w_1,\ w_2,\ n_1,\ h
\]
therefore has total mixed variation
\[
(1+A_2)^5x^{o(1)}\ll x^{5\kappa+o(1)}.
\]

The Poisson weight
\[
\widehat\psi\!\left(\frac{hV}{qdw_1w_2}\right)
\]
has argument \(O((\log x)^5)\) on the source range. Its normalized derivatives are logarithmically bounded by the supplied decay/derivative assumptions. On each signed dyadic \(h\)-block, take a uniform envelope over the anchored rectangles. This produces one coefficient \(\omega_h\), depending only on the fixed signed \(h\)-block, not on \(q,w_1,w_2,n_1,r_i,s_i\). No Poisson frequency \(m\) is introduced at this stage.

If instead \(\widehat\psi\) were simply discarded or replaced by an \(h\)-dependent cutoff varying with the raw variables, that would be unsupported. The uniform-envelope construction above is the required justification.

---

## 3. Exact restrictions on \(s_1\)

Write
\[
w_1=r_1s_1,\qquad w_2=r_2s_2.
\]
From the supplied \(E_3\) restrictions:

- \((w_1,aw_2)=1\) gives
  \[
  (s_1,ar_2s_2)=1;
  \]
- \((w_2,aqdw_1)=1\) gives \((s_1,w_2)=1\), already contained in the preceding condition;
- \((n_1,n_2qdw_1)=1\) gives
  \[
  (n_1,s_1)=1.
  \]

No other listed \(E_3\) condition gives an \(s_1\)-restriction. In particular, one must not incorrectly read \((w_2,aqdw_1)=1\) as \((s_1,aqd)=1\), or \((n_1,n_2qdw_1)=1\) as \((s_1,n_2qd)=1\).

Thus the complete arithmetic restriction on \(s_1\) is
\[
(s_1,a\,n_1r_2s_2)=1,
\]
or, after setting \(c=n_1r_2s_2\),
\[
\boxed{(s_1,ac)=1.} \tag{3}
\]
This is exactly the restriction in \(W_4\). The product cutoff on \(r_1s_1\) is handled separately below.

---

## 4. The non-Cartesian class

The pair
\[
(n_1w_2,n_2)=(c,n_2)
\]
is ordered and coprime because
\[
(n_2,n_1qdw_2)=1.
\]
Under the supplied rough-factor decomposition, its entries are polynomial-size and have \(O((\log\log x)^3)\) prime factors. Hence the Maynard partition applies.

The class condition is only
\[
(c,n_2)\in C.
\]
It is an outer condition: at fixed
\[
(n_1,n_2,r_1,r_2,s_2,f),
\]
it is independent of \(s_1\) and \(h\). No representation of \(C\) as a Cartesian product is used. After the complete inner sum has been formed and squared, the class indicator can be discarded because it is a nonnegative outer restriction. The number of classes is
\[
\exp(O((\log\log x)^4))=x^{o(1)}.
\]

There is therefore no hidden \(s_1\)- or \(h\)-dependence from the class.

---

## 5. Product cutoff and the outer \(D_{r_1}\)-coefficient

Let the actual first-factor scales be
\[
r_1\sim R_1,\qquad s_1\sim S_1.
\]
If the product support is
\[
A_1<r_1s_1\le B_1,
\]
then, for fixed \(r_1\), its indicator is the difference of the two upper-cutoff indicators
\[
\mathbf 1_{s_1\le B_1/r_1}
-
\mathbf 1_{s_1\le A_1/r_1},
\]
with floors at the endpoints.

For \(X\ge1\), define
\[
D_{r,X}(\xi)
=
\sum_{1\le j\le \lfloor X/r\rfloor}e(-j\xi).
\]
Then
\[
\mathbf 1_{s\le X/r}
=
\int_0^1D_{r,X}(\xi)e(s\xi)\,d\xi. \tag{4}
\]
Choose one positive common majorant \(L(\xi)\) for all \(r_1\) in the fixed dyadic interval and both endpoints, for example using the usual Dirichlet-kernel bound. It may be chosen so that
\[
|D_{r_1,X}(\xi)|\le L(\xi),\qquad
\int_0^1L(\xi)\,d\xi\ll\log x.
\]
Write
\[
D_{r_1,X}(\xi)=L(\xi)\frac{D_{r_1,X}(\xi)}{L(\xi)}.
\]
The second factor is bounded by one and remains an outer coefficient depending on \(r_1,\xi\), not on the inner variable \(s_1\).

Define
\[
\lambda'_s(\xi)
=
S_1\lambda_s\frac{e(s\xi)}s.
\]
On \(s\sim S_1\),
\[
|\lambda'_s(\xi)|\ll1.
\]
Since
\[
\frac{\lambda_s}{s}=\frac{\lambda'_s(\xi)}{S_1},
\]
the normalization contributes an explicit outer factor \(S_1^{-1}\). The coefficient \(\lambda'_s\) is independent of \(b,c,f\) and of all future spectral frequencies. Its only parameter is the integration variable \(\xi\), which is handled by a supremum after the linear cutoff representation.

Empty product intervals give \(D_{r,X}=0\) and cause no issue.

---

## 6. Cauchy transition, including unequal dyadic scales

Let
\[
r_1\sim R_1,\quad r_2\sim R_2,\quad
s_1\sim S_1,\quad s_2\sim S_2.
\]
The independent decompositions of the two \(\Lambda_d\)-factors need not have the same scales. Any remaining internal decompositions of \(d\) are absorbed into the supplied divisor-bounded, one-bounded coefficients \(\gamma,\lambda\).

After (4), the outer coefficient has size bounded by
\[
\frac{1}{S_1\,q\,r_1r_2s_2},
\]
up to the bounded factors
\[
\gamma(r_1)\overline{\gamma(r_2)}\,
\overline{\lambda(s_2)}\,
\alpha(n_1)\overline{\alpha(n_2)}
\]
and the bounded \(D_{r_1}/L\) factor.

For fixed nonzero signed \(f\), \(q=q_f\) is determined by \(n_1,n_2,d,f\); there is no additional \(q\)-sum. Dropping the \(q\)-support in the counting argument is harmless because the actual coefficient is extended by zero outside that support, while \(q\asymp Q\) is still used in its denominator.

For a signed dyadic block \(|f|\sim F\), the number of possible \((n_1,n_2)\) is bounded by
\[
\sum_{|f|\sim F}
O\!\left(\frac{U^2}{d|f|}+U\right)
\ll
\frac{U^2}{d}+UF.
\]
The actual relation \(n_1-n_2=dfq\), \(q\asymp Q\), gives
\[
F\le \frac{U}{dQ},
\]
so
\[
N_{d,F}\ll \frac{U^2}{d}.
\]
Summing all dyadic \(f\)-blocks instead adds only a logarithm.

The square of the outer Cauchy norm is therefore
\[
\begin{aligned}
\sum_{\text{outer}}|A_{\text{outer}}|^2
&\ll
\frac1{S_1^2Q^2}
\left(\sum_{r_1\sim R_1}\frac1{r_1^2}\right)
\left(\sum_{r_2\sim R_2}\frac1{r_2^2}\right)
\left(\sum_{s_2\sim S_2}\frac1{s_2^2}\right)
N_{d,F}  \\
&\ll
\frac{U^2}{dQ^2R_1R_2S_1^2S_2}.
\end{aligned} \tag{5}
\]
Thus the unequal-scale Cauchy factor is
\[
\frac{U}{\sqrt d\,Q\sqrt{R_1R_2}\,S_1\sqrt{S_2}}. \tag{6}
\]

The integration over \(L(\xi)\), the finite dyadic subdivisions, and the finite class partition contribute only \(x^{o(1)}\).

---

## 7. Mapping to the positive square

For the second Cauchy factor, map
\[
b=n_2r_1,\qquad c=n_1r_2s_2.
\]
The original restrictions imply
\[
(n_2,n_1r_2s_2)=1,\qquad
(r_1,n_1r_2s_2)=1,
\]
because
\[
(n_2,n_1qdw_2)=1,\qquad
(n_1,n_2qdw_1)=1,\qquad
(w_1,w_2)=1.
\]
Hence
\[
(b,c)=1.
\]
Together with (3), this also gives
\[
(bs,c)=1,
\]
so the inverse in the retained phase is legitimate.

For fixed \(b\),
\[
n_2r_1=b
\]
has at most \(\tau(b)\) ordered factorizations. For fixed \(c\),
\[
n_1r_2s_2=c
\]
has at most \(\tau_3(c)\) ordered factorizations. All original outer restrictions can only reduce these multiplicities. Since \(b,c\) are polynomially bounded,
\[
\tau(b)\tau_3(c)\ll_\varepsilon x^\varepsilon.
\]

The outer restrictions, including the non-Cartesian class indicator, may now be discarded because the second Cauchy factor is a sum of complete nonnegative squares. No pointwise modulus is taken before forming those squares. Complex conjugation remains in the usual form: the square contains
\[
\lambda'_{s'}\overline{\lambda'_s}\,
\omega_{h'}\overline{\omega_h}.
\]

Consequently, up to the smooth majorants and the above multiplicities,
\[
\begin{aligned}
W_4(\xi)
=
\sum_{(b,c)=1}
\psi(b/B)\psi(c/C_0)
\sum_{f\sim F}
\left|
\sum_{\substack{s\sim S_1\\(s,ac)=1}}
\lambda'_s(\xi)
\sum_{0<|h|\le H}
\omega_h
e\!\left(ahf\,\frac{\overline{bs}}c\right)
\right|^2,
\end{aligned} \tag{7}
\]
where one may take
\[
B\asymp UR_1,\qquad C_0\asymp UR_2S_2.
\]
Empty factor dyads give zero and can simply be omitted.

Combining (5)–(7) gives the usable unequal-scale inequality
\[
\boxed{
|W_{\rm bare}|
\ll
x^{o(1)}
\frac{U}{\sqrt d\,Q\sqrt{R_1R_2}\,S_1\sqrt{S_2}}
\sup_\xi W_4(\xi)^{1/2}.
} \tag{8}
\]
Here \(d\le y^2=x^{o(1)}\), so \(d^{-1/2}=x^{o(1)}\) is absorbable. In the equal-scale case
\[
R_1=R_2=R,\qquad S_1=S_2=S,
\]
this becomes
\[
\boxed{
|W_{\rm bare}|
\ll_\varepsilon
x^\varepsilon
\frac{U}{QRS^{3/2}}
\sup W_4^{1/2}.
} \tag{9}
\]
Thus the claimed \(S^{-3/2}\) is correct: one factor \(S^{-1}\) comes from normalizing
\(\lambda'_s=S\lambda_s e(s\xi)/s\), and the additional \(S^{-1/2}\) comes from
\(\sum_{s_2\sim S}s_2^{-2}\ll S^{-1}\).

The sign of \(f\) can be handled by splitting \(f>0\) and \(f<0\), replacing \(a\) by \(\pm a\). The estimates are uniform in the moving \(a\) because only \(|a|\) and the fixed source restrictions occur.

---

## 8. Step 3 interface only

The coefficients supplied by (7) have the required structural independence:

- \(\lambda'_s\) depends only on \(s,\xi\) and the fixed dyadic decomposition;
- \(\omega_h\) depends only on the fixed signed \(h\)-block;
- neither depends on \(b,c\) or on a future nonzero Poisson frequency;
- the restriction \((s,ac)=1\) in each square copy gives \((z,a)=1\) for the product \(z=ss'\);
- complex conjugation is preserved.

Using the independently supplied Step 3 multiplicity statement—not rederiving it—the corresponding admissible coefficient bounds are
\[
B_\nu^2
\ll_\varepsilon
x^\varepsilon
\left(1+\frac{H}{S}\right)(HS)^2\frac{F}{\nu}, \tag{10}
\]
and, from the \(\nu=1\) case,
\[
B_{\rm coef}^2
\ll_\varepsilon
x^\varepsilon
\left(1+\frac{H}{S}\right)(HS)^2F. \tag{11}
\]
For standard dyadic endpoints \(s\le2S\), \(|h|\le H\), \(|f|\le2F\),
\[
|y|
=
|f(h_1s_1-h_2s_2)|
\le 8FHS,
\]
so the stated zero support for \(\nu\ge8FHS\) is consistent; other endpoint conventions change only the absolute constant. The factor \(\nu^{-1}\) is on the squared norm \(B_\nu^2\), not on the amplitude \(\beta\).

The supplied source-scale condition
\[
\frac HS\le x^{o(1)}\frac QU D_0<1,
\qquad
D_0=\frac{U^2R^2S}{x},
\]
is compatible with the given \(H\) after using \(\mathcal R_{\rm cal}\asymp RS\) and \(D\le y^2=x^{o(1)}\). No spectral endpoint is inferred here.

---

## Self-audit

### Status of the chain

1. **Assumed, not certified:** the reduction to the displayed clean \(E_3(d)\).
2. **First unsupported edge:** the printed reciprocity factorization omits \(w_2\) in the residual denominator. Explicit counterexample above.
3. **Least repair:** replace
   \[
   \frac{ah}{qdw_1n_1}
   \quad\text{by}\quad
   \frac{ah}{qdw_1w_2n_1}.
   \]
   This restores both the exact modular identity and the stated variation scale.
4. **After that repair:** the \(s_1\)-restriction, non-Cartesian class handling, product-cutoff integral, unequal-scale Cauchy norm, and positive-square mapping all pass as above.
5. **Not rederived:** Step 3 divisor/multiplicity analysis and the conditional spectral endpoint.

### Fixed versus summed variables in Step 2

- Fixed or parameter variables: \(a,d\), the chosen dyadic blocks, the class \(C\), and the cutoff-integration parameter \(\xi\).
- Outer summed variables: \(f,n_1,n_2,r_1,r_2,s_2\), together with any divisor-bounded internal decomposition indices.
- Determined, not independently summed: \(q=q_f\).
- Inner summed variables: \(s_1,h\).
- The square introduces a second copy of the inner \(s_1,h\) variables; this should not be confused with the original outer \(s_2\).
- No Poisson frequency \(m\) occurs in this step.

### Factors explicitly charged

- \(1/q\): squared in the outer Cauchy norm, giving \(Q^{-2}\) before the square root.
- \(1/r_1,1/r_2\): reciprocal-square sums give \(R_1^{-1/2}R_2^{-1/2}\).
- \(1/s_1\): absorbed as \(\lambda'_s/S_1\), giving \(S_1^{-1}\).
- \(1/s_2\): reciprocal-square sum gives \(S_2^{-1/2}\).
- \(f\)-sum and congruence: \(O(U^2/d)\) per dyadic block, or an additional logarithm over all blocks.
- \(d\): appears in the phase, the congruence count, and the factor \(d^{-1/2}\) in (8). The external \(1/d\) remains solely in \(E_2=\sum_dE_3(d)/d\).
- Mapping multiplicities: \(\tau(b)\tau_3(c)\ll_\varepsilon x^\varepsilon\).
- Class partition: \(\exp(O((\log\log x)^4))=x^{o(1)}\).
- Cutoff majorant: \(\int L\ll\log x=x^{o(1)}\).
- \(\nu^{-1}\): only in the supplied squared Step 3 norm (10).

### Exclusions and uniformity

- \(h=0\) remains excluded.
- \(f=0\) remains excluded by the separation condition.
- No diagonal or off-diagonal packet is rederived here.
- No pointwise modulus is taken before forming the positive square.
- The estimates are uniform in the moving signed integer \(a\); constants do not depend on its particular value.
- No full Chan proposition, spectral endpoint, formal verification, or new numerical value of \(a\) is claimed.

**Final status:** the exact transition as printed is refuted at the reciprocity line. With the single \(w_2\) correction, the bounded Step 2 transition is proved in the unequal-scale form (8), specializing to the requested equal-scale bound (9).
