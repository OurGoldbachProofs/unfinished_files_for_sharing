## Verdict

The candidate is **not an exact pass as written**. Its intended endpoint box is usable, but the center is mislabeled, the lower bound for \(M\) is wrong, the midpoint value of \(U_5\) is incorrectly frozen on the box, the density bound consequently uses the wrong upper cap, one displayed inequality chain is false, and the purported \(Q_i\) are capacity bounds rather than actual dyadic group lengths.

The corrected result is a conditional local pass under the explicit premise
\[
L_{\rm lower}:=\frac{19}{32}\le L(t)\le U_5(t)\qquad(t\in B).
\]
No rank-four/five admission is inferred.

## 1. Correct box, \(U_5\), and rank-six margins

Use the displayed endpoints
\[
B=\prod_{i=1}^6[t_i^-,t_i^+],
\]
where
\[
t^-=\frac{(1529,1349,609,309,229,209)}{8000},\qquad
t^+=\frac{(1531,1351,611,311,231,211)}{8000}.
\]
Its center is
\[
\frac{(1530,1350,610,310,230,210)}{8000}
=\frac{(153,135,61,31,23,21)}{800},
\]
not the candidate’s stated vector. Each side has length \(1/4000\), so
\[
\operatorname{vol}(B)=4000^{-6}.
\]

At the published first-five midpoint, write the three planes as
\[
P_+(b)=\frac{1+b}{2},\quad
P_-(b)=\frac{57}{64}-\frac{3b}{2},\quad
P_0=\frac{153}{256}.
\]
They meet at \(b=25/128\); \(P_+\) is smallest below this point and \(P_-\) above it. Direct enumeration of the 31 midpoint subset sums gives largest below \(153/800\) and smallest above \(158/800\), with no equality. Thus the frozen plane choices are \(P_+\) below and \(P_-\) above.

These choices remain fixed, but \(U_5(t)\) does not. On \(B\), enumeration also shows:

- the largest \(P_+\)-plane is \(J=\{1\}\), at \(t_1^+\):
  \[
  P_+(1531/8000)=\frac{9531}{16000};
  \]
- the largest \(P_-\)-plane is \(J=\{2,5\}\), at \(t_2^-+t_5^-=1578/8000\):
  \[
  P_-(1578/8000)=\frac{9516}{16000};
  \]
- the \(W(t_3)\)-plane is maximized at \(t_3^-\):
  \[
  \frac{153}{256}-\frac38\frac{609}{8000}
  =\frac{36423}{64000}.
  \]

Therefore the actual whole-box vertex maximum is
\[
\boxed{\overline U_5=\max_{t\in B}U_5(t)=\frac{9531}{16000}}.
\]
It is attained by the \(J=\{1\}\) plane at a box vertex.

For \(I=\{2,6\}\),
\[
\frac{779}{4000}\le t_2+t_6\le\frac{781}{4000}<\frac{25}{128}.
\]
Since the first branch of \(v\) is increasing there,
\[
M(t)=v(t_2+t_6)\ge \frac{1+779/4000}{2}
=\frac{4779}{8000}.
\]
This corrects the candidate’s use of the upper endpoint for a lower bound. With
\[
\lambda_6=\frac{1909}{3200}=\frac{9545}{16000},
\]
one has
\[
\lambda_6-\overline U_5=\frac7{8000},\qquad
M-\lambda_6\ge\frac{13}{16000}.
\]

Using upper endpoints,
\[
G_{\rm full}\le\frac{4457}{8000},\qquad
G_{\{2,6\}}\le\frac{4624}{8000},
\]
so
\[
\max\!\left(\frac12,G_{\rm full},G_{\{2,6\}}\right)
\le\frac{4624}{8000}
<\lambda_6,
\]
with margin \(297/16000\).

Finally,
\[
\frac{1531}{8000}<\frac{19}{96}
\quad\text{and}\quad
\frac{1531}{8000}<\frac{25}{128}
\]
by direct cross-multiplication. The candidate’s chain
\(19/96<25/128\) is false.

## 2. Explicit ancestry premise

On the full coarse first-three rectangle, the candidate’s branch \(J_3=\{1\}\), \(\lambda_3=19/32\), is arithmetically valid:
\[
G_{\rm full},G_{\{1\}}\le\frac{213}{400},\qquad
v(t_1)\ge v(76/400)=\frac{119}{200}.
\]
For \(e=1/10000\), \(\chi=1/200000<e/10\),
\[
\lambda_3+4e+6\chi
=\frac{19}{32}+\frac{43}{100000}
<\frac{119}{200}.
\]
This does **not** by itself rebuild the rank-four/five parents.

For the remainder, assume explicitly
\[
\boxed{\frac{19}{32}\le L(t)\le U_5(t)\le\frac{9531}{16000}}.
\]
Then the two relevant odd expressions satisfy
\[
S_2+3t_3\le\frac{4715}{8000}<\frac{19}{32},
\]
\[
S_4+3t_5\le\frac{4497}{8000}<\frac{19}{32}.
\]
Thus they pass conditionally on the stated lower premise. The row fields \(ds=1024\) and \(R_o=R_n=7552/(256\cdot400)\) are not cap values. Missing parent data are an evidence gap, not proof that no constructive ancestry exists.

## 3. Correct conditional density bound

On \(B\),
\[
\frac{4234}{8000}\le S_6\le\frac{4246}{8000},\qquad
\frac{209}{8000}\le t_6\le\frac{211}{8000}.
\]
Hence
\[
\frac{L-S_6}{t_6}\ge\frac{504}{211}>1,
\qquad
\frac{\lambda_6-S_6}{t_6}
\le\frac{1077}{418}<3.
\]
Since \(L\le\overline U_5<\lambda_6\), this proves the required regime.

For fixed \(S,\lambda\), the factor
\[
\frac{\lambda-L}{L-S}
\]
decreases with \(L\). The full expression increases with \(S\), because both positive denominators decrease, and decreases with each \(t_i\), because their product is in the denominator. Therefore
\[
\Delta_{\rm raw}\ge
\frac{4(\lambda_6-\overline U_5)}
 {(\overline U_5-4234/8000)
  (\lambda_6-4234/8000)\prod_i t_i^+}.
\]
Using
\[
\overline U_5-\frac{4234}{8000}=\frac{1063}{16000},
\qquad
\lambda_6-\frac{4234}{8000}=\frac{1077}{16000},
\]
gives
\[
\Delta_{\rm raw}\ge
\frac{896000\,8000^6}
{1063\cdot1077\cdot1531\cdot1351\cdot611\cdot311\cdot231\cdot211}.
\]
Multiplication by the box volume yields the positive local integral bound
\[
\boxed{
\int_B\Delta_{\rm raw}\,dt\ge
\frac{57344000}
{1063\cdot1077\cdot1531\cdot1351\cdot611\cdot311\cdot231\cdot211}
}.
\]
This is only a contribution from \(B\), not the published whole-cube floor.

## 4. Correct medium exponents and actual \(Q_i\)

Take
\[
\ell=\frac{1911}{3200},\quad
\zeta=\frac1{8000},\quad
\sigma=\frac1{16000000}.
\]
Then
\[
\Theta_{\rm cov}=\frac{9559}{16000},\qquad
v_0=\frac{1559}{8000},
\]
and
\[
u_0=\min\!\left(\frac{139199}{544000},\frac{4691}{24000}\right)
=\frac{4691}{24000}.
\]
Thus
\[
v_0<\frac{781}{4000}<u_0.
\]
Also
\[
G_{\rm full}^{\rm upper}=\frac{4457}{8000}<\ell,\qquad
G_I^{\rm upper}=\frac{4624}{8000}<\ell.
\]
The residue modulus is \(N\), \(x=N\), \(q_0=\alpha_0=1\), and \(U=x^{1/4}\).

The capacity exponents are
\[
A=x^{1999/8000},\quad
B=x^{781/4000},\quad
C=x^{2433/16000},\quad
D=x^{1911/3200},
\]
with \(ABC=D\). These are capacity bounds, not the actual group lengths.

For the disjoint groups
\[
G_1=\{1\},\quad G_2=\{2,6\},\quad G_3=\{3,4,5\},
\]
the actual endpoint bounds are
\[
s_1=\frac{1531}{8000},\qquad
s_2=\frac{781}{4000},\qquad
s_3=\frac{1153}{8000}.
\]
Attach \(\beta\)-support \(m\le x^\rho\), with
\[
\rho=\frac1{16000},
\]
to group 3, so its effective support exponent is
\[
s_3+\rho=\frac{2307}{16000}<C\text{’s exponent}.
\]

Let \(\eta=1/64000000\). If \(\widehat Q_i\) is the next power of two above \(x^{s_i}\) (with \(s_3\) replaced by \(s_3+\rho\)), and the mesh contributes at most another factor \(2\), set \(Q_i=2\widehat Q_i\). Then
\[
Q_i\le4x^{s_i}\le x^{s_i+\eta}
\]
for \(x\ge2^{128000000}\). Thus the precise exponent charges are
\[
q_1=\frac{1531}{8000}+\eta,\quad
q_2=\frac{781}{4000}+\eta,\quad
q_3=\frac{2307}{16000}+\eta.
\]

The four right-minus-left exponent margins are respectively
\[
\frac{3751995}{64000000},\qquad
\frac{1047965}{64000000},\qquad
\frac{4815932}{64000000},\qquad
\frac{13245682}{64000000}.
\]
All are positive. The candidate’s displayed margins are instead capacity-based calculations; they are not margins for actual dyadic \(Q_i\).

## 5. Coefficients, scope, and audit

For the fixed squarefree gated coefficients \(b^\pm\), every nonzero coefficient has modulus \(1\). Disjoint small/rough prime supports give, by unique factorization,
\[
|(\gamma_3*b^+)(q_3)|\le1.
\]
However, \(|\beta_m|\le\tau(m)^B\) supplies no convolution modulus norm; choosing a small support exponent does not repair that missing clause. The other modulus weights, residue-unit restrictions, and the global squarefree-removal theorem remain separate. The six labels here are disjoint, so no repeated-label factorial factor exceeds \(1\).

Thus the corrected box passes the exact branch arithmetic and medium exponent budgets conditionally on the explicit \(L_{\rm lower}\) premise. The first unresolved source input is the rank-four/five inherited cap consumer; coefficient-norm clauses are a further analytic gap. None of this certifies the full published floor or any later continuation.
