## Result

The arithmetic and medium-exponent chart pass on a constructed subbox, but the published row does **not** give an unconditional rank-five cap certificate. The first unresolved requirement is the actual rank-four/rank-five ancestry and previous cap \(L\). Thus this is a localized conditional result, not a certification of the published floor.

### 1. Constructed box and rank-six branch

Use the midpoint-centered box
\[
B=\prod_{i=1}^6\left[\frac{n_i-1}{8000},\frac{n_i+1}{8000}\right],
\qquad
(n_1,\ldots,n_6)=(1531,1351,611,311,231,211).
\]
Thus
\[
t^-\!=\frac1{8000}(1529,1349,609,309,229,209),\qquad
t^+\!=\frac1{8000}(1531,1351,611,311,231,211).
\]
It lies strictly inside the published cube, and
\[
\operatorname{vol}(B)=4000^{-6}.
\]

At the published midpoint, the first-five numerators are
\[
(153,135,61,31,23)/800.
\]
The three planes defining \(v\) meet at \(b=25/128=156.25/800\). The nearest midpoint subset sums below and above this point are respectively
\[
153/800,\qquad 158/800.
\]
Hence the largest selected plane is
\[
\frac{1+153/800}{2}=\frac{953}{1600},
\]
while the nearest upper-side value is
\[
\frac{57}{64}-\frac32\frac{158}{800}=\frac{951}{1600}.
\]
Moreover,
\[
\frac{153}{256}-\frac38\frac{61}{800}=\frac{1821}{3200}<\frac{953}{1600}.
\]
Therefore the frozen midpoint majorant is
\[
U_5=\frac{953}{1600}.
\]
This is a constructed majorant, not a tabulated previous cap.

On \(B\),
\[
\frac{779}{4000}\le t_2+t_6\le\frac{781}{4000}<\frac{25}{128},
\]
so \(v(t_2+t_6)=(1+t_2+t_6)/2\) throughout \(B\), and
\[
M\ge \frac{1+781/4000}{2}=\frac{4781}{8000}.
\]
At the midpoint \(M=239/400\). With
\[
\lambda_6=\frac{1909}{3200},
\]
the exact margins are
\[
\lambda_6-U_5=\frac3{3200},\qquad
M-\lambda_6\ge\frac{17}{16000}.
\]

Using upper endpoints,
\[
G_{\rm full}\le\frac{4457}{8000},\qquad
G_{\{2,6\}}\le\frac{4624}{8000}.
\]
Consequently
\[
\max\!\left(\frac12,G_{\rm full},G_{\{2,6\}}\right)
\le\frac{4624}{8000}
<\frac{1909}{3200},
\]
with margin \(297/16000\). Also
\[
t_1\le\frac{1531}{8000}<\frac{19}{96}<\frac{25}{128}.
\]
Thus the rank-six branch inequality itself holds on all of \(B\).

### 2. Coarse rank-three branch and the cap gap

Choose the licensed support \(J_3=\{1\}\) on the full first-three published rectangle, before refining to \(B\):
\[
t_1\in[76/400,77/400],\quad
t_2\in[67/400,68/400],\quad
t_3\in[30/400,31/400].
\]
Here
\[
G_{\rm full},G_{\{1\}}\le\frac{213}{400}<\frac{19}{32},
\]
and, because \(t_1<25/128\),
\[
v(t_1)\ge v(76/400)=\frac{119}{200}.
\]
Choose
\[
\lambda_3=\frac{19}{32}.
\]
For the stated coarse-loss parameters take
\[
e=\frac1{10000},\qquad \chi=\frac1{200000}<\frac e{10}.
\]
Then
\[
4e+6\chi=\frac{43}{100000},\qquad
\frac{19}{32}+\frac{43}{100000}<\frac{119}{200}.
\]
This verifies the constructed rank-three branch based only on the first three bins.

On the refined box, the two odd ordinary expressions satisfy
\[
S_2+3t_3\le\frac{4715}{8000}<\frac{19}{32},
\]
and
\[
S_4+3t_5\le\frac{4497}{8000}<\frac{19}{32}.
\]
Thus they pass if the source’s actual rank-four/rank-five replacement clauses imply that the realized inherited cap is at least \(\lambda_3\).

That implication cannot be obtained from the supplied row. The row gives no rank-four or rank-five masks, parent levels, or actual previous cap \(L\). The fields \(ds=1024\) and \(R_o=R_n=7552/(256\cdot400)\) are integral-witness fields, not cap values. The needed rank-five admission is
\[
L>S_4+3t_5,
\]
whose worst local right side is \(4497/8000\). The row supplies only the conditional upper bound
\[
L\le R_5\le U_5=\frac{953}{1600};
\]
an upper bound cannot prove the required lower inequality. This is the first quantified evidence gap. One must not infer the missing parents by rebuilding them from the final coordinates.

### 3. Conditional raw saving

Conditionally assuming the missing inheritance clause gives
\[
\frac{19}{32}\le L\le\frac{953}{1600},
\]
the saving is positive. On \(B\),
\[
\frac{4234}{8000}\le S_6\le\frac{4246}{8000},
\qquad
\frac{209}{8000}\le t_6\le\frac{211}{8000}.
\]
Hence
\[
\frac{L-S_6}{t_6}\ge\frac{504}{211}>1,
\qquad
\frac{\lambda_6-S_6}{t_6}\le\frac{1077}{418}<3,
\]
and \(L<\lambda_6\), proving the required regime.

The function
\[
\frac{4(\lambda_6-L)}
 {(L-S_6)(\lambda_6-S_6)\prod_i t_i}
\]
decreases with \(L\). Therefore, uniformly on \(B\),
\[
\begin{aligned}
\Delta_{\rm raw}
&\ge
\frac{4(\lambda_6-U_5)}
 {(U_5-4234/8000)(\lambda_6-4234/8000)
 \prod_i t_i^+}\\
&=
\frac{480000\,8000^6}
{531\cdot1077\cdot1531\cdot1351\cdot611\cdot311\cdot231\cdot211}>0.
\end{aligned}
\]
Multiplying by the box volume gives the explicit positive local contribution
\[
\operatorname{vol}(B)\Delta_{\rm raw}\ge
\frac{30720000}
{531\cdot1077\cdot1531\cdot1351\cdot611\cdot311\cdot231\cdot211}.
\]
This bound belongs only to \(B\), not to the entire published cube. Indeed, the full cube has a negative-gap vertex: at \(t_2+t_6=79/400\),
\[
v(t_2+t_6)=\frac{951}{1600}<U_5.
\]

### 4. Medium chart on one scale

Take
\[
q_0=\alpha_0=1,\qquad U=x^{1/4},\qquad
\vartheta=\frac7{32},\qquad
\ell=\frac{1911}{3200}>\lambda_6,
\]
\[
\zeta=\frac1{8000},\qquad
\sigma=\frac1{16000000}.
\]
Then
\[
\Theta_{\rm cov}=\ell+2\zeta=\frac{9559}{16000},
\qquad
v_0=\frac{1559}{8000}.
\]
For \(I=\{2,6\}\),
\[
b_I^{\rm upper}=\frac{781}{4000}.
\]
The two upper-slot constraints are
\[
G_{\rm full}^{\rm upper}=\frac{4457}{8000}<\ell,\qquad
G_I^{\rm upper}=\frac{4624}{8000}<\ell.
\]
Also
\[
v_0=\frac{1559}{8000}<\frac{1562}{8000}=b_I^{\rm upper},
\]
and
\[
u_0=
\min\!\left(\frac{139199}{544000},\frac{4691}{24000}\right)
=\frac{4691}{24000},
\]
so
\[
b_I^{\rm upper}=\frac{4686}{24000}<u_0.
\]

Thus
\[
A=x^{1999/8000},\qquad
D=x^{1911/3200},\qquad
C=x^{2433/16000}.
\]
The tested partition
\[
G_1=\{1\},\qquad G_2=\{2,6\},\qquad G_3=\{3,4,5\}
\]
is a disjoint whole-slot partition.

Choose mesh loss
\[
\eta=\frac1{64000000}
\]
and attach a permitted small-\(\beta\) support \(m\le x^\rho\) to group 3 with
\[
\rho=\frac1{16000}.
\]
After fixed dyadic constants are absorbed asymptotically, take
\[
Q_1=x^{1999/8000+\eta},\quad
Q_2=x^{781/4000+\eta},\quad
Q_3=x^{2433/16000+\rho+\eta}.
\]
The four exponent margins, right side minus left side, are exactly
\[
\frac{7995}{64000000},\qquad
\frac{31965}{64000000},\qquad
\frac{13983}{16000000},\qquad
\frac{2065858}{16000000}.
\]
All are positive, so the proposed partition passes the exponent chart.

### 5. Coefficient and self-audit

For squarefree gated coefficients,
\[
b^\pm(e)=\mu(e)\mathbf 1_{\text{prefix gate}},
\]
so each nonzero coefficient has modulus \(1\). With disjoint small/rough prime supports, unique factorization leaves at most one nonzero convolution decomposition; hence the stated positive-even choice \(b^+\) gives
\[
|(\gamma_3*b^+)(q_3)|\le1.
\]
This certifies only that modulus weight. The estimate
\[
|\beta_m|\le\tau(m)^B
\]
does not imply any convolution modulus norm. Separate proofs are still required for the other two modulus weights, including residue-unit restrictions and repeated-label factorial factors. The global squarefree-removal step is outside this local test.

**Classification.**

- Published fields: the six intervals, final mask \(I=\{2,6\}\), witness fields, hashes, and stated cube floor.
- Independently constructed: \(B,\lambda_6,U_5,\lambda_3,e,\chi,\ell,\zeta,\sigma,\eta,\rho\), the conditional density bound, and the medium exponents.
- Inherited conditionally: monotonic rank-four/rank-five replacement, the rough-SW property of \(\alpha\), and any global coefficient theorem.
- Missing: actual rank-four/rank-five parents and actual \(L\), followed by the two unproved modulus norms.

Therefore the constructed box has a complete exact arithmetic and exponent pass, but the published row is not fully certified without the missing ancestry/cap consumer and separate coefficient-norm clauses. The published floor \(405228867252561/2^{80}\) is not inferred from this subbox.
