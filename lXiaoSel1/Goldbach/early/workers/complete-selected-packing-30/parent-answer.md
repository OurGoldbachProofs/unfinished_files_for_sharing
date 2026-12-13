# Decision: DOES NOT CLOSE from the premises reproduced here.

The numerical envelope comparisons, descendant perturbation estimates, two-capacity lemma, and exponent algebra are compatible, and the claimed \(175/3328\) margin is correct. However, the prompt does not state the actual ordered upper-slot bounds or the finite positive Review24 margins. Those data are indispensable: the capacity alternatives do not by themselves imply the required insertion. I give a separation configuration satisfying the displayed gate/exponent inequalities but whose slots cannot be packed. Thus the old CLOSES paragraph remains unverified; no selected-cover theorem follows.

## 1. Constants and the analytic initial reserves

Put
\[
\rho_0=\frac{19}{96},\qquad
\mu=\frac{25}{128},\qquad
\Lambda=\frac{153}{256},\qquad
\Theta=\frac{299}{500},
\]
and
\[
v(t)=\min\left(\frac{1+t}{2},\frac{57}{64}-\frac{3t}{2}\right).
\]
The two branches meet at
\[
\frac{1+\mu}{2}
=\frac{57}{64}-\frac{3\mu}{2}
=\frac{153}{256}=\Lambda.
\]
Thus \(v\) increases with slope \(1/2\) on \([0,\mu]\), decreases with slope \(-3/2\) on \([\mu,\infty)\), and
\[
\max_{t\ge 0}v(t)=\Lambda.
\]

For \(0\le t\le\mu\),
\[
v(t)-3t=\frac{1-5t}{2}\ge \frac{1-5\mu}{2}
=\frac{3}{256}=:g_0.
\]
For \(\mu\le t\le \rho_0-4e\),
\[
v(t)-3t=\frac{57}{64}-\frac{9t}{2}
\ge \frac{57}{64}-\frac92(\rho_0-4e)=18e.
\]
Also,
\[
\nu-3(\rho_0-4e)
=\Theta-2e-3\rho_0+12e
=\frac{17}{4000}+10e.
\]

Choose
\[
0<e<\frac{3}{25600}=\frac{g_0}{100},
\qquad
0<\chi<\min\left(\frac e{10},\frac{3}{7168}\right)
=\min\left(\frac e{10},\frac{g_0}{28}\right).
\]
Then
\[
g_0-7\chi-2e
>
g_0-\frac{g_0}{4}-\frac{g_0}{50}
=\frac{73g_0}{100}
=\frac{219}{25600}>0.
\]
Moreover,
\[
\Theta-\Lambda
=\frac{299}{500}-\frac{153}{256}
=\frac{11}{32000},
\]
and \(2e<3/12800<11/32000\), so
\[
\nu=\Theta-2e>\Lambda.
\]
Every source candidate is at most \(\Lambda\): ordinary candidates are values of \(v\); the rescue terms satisfy
\[
W(z)=\Lambda-\frac{3z}{8}\le\Lambda,
\]
and in the exceptional \(A_1\)-case \(x_1<\mu\), hence
\[
A_1=\frac{1+x_1}{2}<\Lambda.
\]
Therefore the source premise “every candidate is at most \(\Lambda\)” gives
\[
\Gamma_B\le\Lambda<\nu,
\qquad
\lambda_B=\Gamma_B-2e.
\]

### 1.1. Nonleading-pair gate

For either source nonleading ordered pair
\[
(s,r)=(x_1+z,y)\quad\text{or}\quad(s,r)=(y+z,x_1),
\]
source condition (C2), extended across the box with loss at most \(7\chi\), gives
\[
v(s)-(s+2r)\ge g_0-7\chi.
\]
Because \(\Gamma_B\) is the maximum of branch infima, on a maximizing ordinary branch,
\[
\Gamma_B\ge \inf_Bv(s).
\]
Consequently,
\[
\lambda_B-(s+2r)
\ge g_0-7\chi-2e
>\frac{219}{25600}>0.
\]
At the source-prescribed auxiliary value
\[
\ell=\lambda_B+\frac e4,
\]
one has the stronger strict gate
\[
\ell-(s+2r)
\ge g_0-7\chi-\frac{7e}{4}>0.
\]
This is an analytic gate, not merely the fact that the branch passed an \(e\)-threshold.

### 1.2. Rescue gate

If the lower \(W\)-candidate intersects
\[
A_1=\frac{1+x_1}{2}
\]
and the source hypothesis is
\[
\inf_BA_1\ge\lambda_B+\frac e2,
\]
then the source chooses slot \(1\) at
\[
\ell=\lambda_B+\frac e4,
\]
and therefore
\[
\ell<\inf_BA_1.
\]
No change of selector or cap is made here.

### 1.3. The physical first-cube reserve

Let \(\underline x_1,\bar x_1\) be the lower and upper first coordinates of the coarse box, with
\[
\bar x_1-\underline x_1\le\chi.
\]
The rescue branch contributes
\[
\inf_B\max(A_1,W(z)),
\]
so
\[
\Gamma_B\ge \inf_B A_1
\ge \frac{1+\underline x_1}{2}.
\]

If \(\bar x_1\le\mu\), then
\[
\begin{aligned}
\inf_BA_1-3\bar x_1
&\ge \frac{1+\bar x_1-\chi}{2}-3\bar x_1\\
&=\frac{1-5\bar x_1}{2}-\frac{\chi}{2}\\
&\ge g_0-\frac{\chi}{2}>17e.
\end{aligned}
\]
If \(\mu\le\bar x_1\le\rho_0-4e\), then
\[
\begin{aligned}
\inf_BA_1-3\bar x_1
&\ge \frac{1+\bar x_1-\chi}{2}-3\bar x_1\\
&\ge \frac{1-5(\rho_0-4e)}2-\frac{\chi}{2}\\
&=\frac1{192}+10e-\frac{\chi}{2}>17e.
\end{aligned}
\]
The last inequality follows from \(\chi<e/10\) and \(e<3/25600\). Hence
\[
\Gamma_B-3\bar x_1>17e,
\qquad
\lambda_B-3\bar x_1>15e.
\]
This is the reserve for the **first cube**. It does not by itself prove
\[
x_1+y+2z\le3x_1
\]
or the retained third-cube inequality; those are separate source licences.

## 2. Full and selected-complement prefix gates

For a prefix \(t_1,\dots,t_m\), put
\[
S_j=\sum_{i\le j}t_i,\qquad S_0=0.
\]
The full-prefix gate is
\[
G_{\mathrm{full}}
=\max_j(S_{j-1}+2t_j).
\]
For a selected set \(I\), put
\[
b_I=\sum_{i\in I}t_i.
\]
The selected-complement gate is
\[
G_I
=
\max_{j\notin I}
\left(
b_I+\sum_{\substack{i<j\\i\notin I}}t_i+2t_j
\right).
\]

For the three basic positions, the full terms are exactly
\[
2t_1,\qquad t_1+2t_2,\qquad t_1+t_2+2t_3.
\]
The nonempty proper selectors give:

\[
\begin{array}{c|c|c}
I & b_I & \text{complement-square terms}\\ \hline
\{1\} & t_1 & t_1+2t_2,\quad t_1+t_2+2t_3\\
\{2\} & t_2 & 2t_1+t_2,\quad t_1+t_2+2t_3\\
\{3\} & t_3 & 2t_1+t_3,\quad t_1+2t_2+t_3\\
\{1,2\} & t_1+t_2 & t_1+t_2+2t_3\\
\{1,3\} & t_1+t_3 & t_1+2t_2+t_3\\
\{2,3\} & t_2+t_3 & 2t_1+t_2+t_3.
\end{array}
\]
For \(I=\{1,2,3\}\), there is no complement term; the full-prefix gates remain the relevant square tests.

These formulas do not authorize choosing any of the selectors. The actual source cases are:

1. **First-slot branch:** the source selector is \(\{1\}\). Its complement terms are
   \[
   t_1+2t_2,\qquad t_1+t_2+2t_3.
   \]

2. **Leading-pair branches:** the source immutable label table determines whether the realized leading pair is \(\{1,2\}\) or \(\{1,3\}\). The corresponding complement term is respectively
   \[
   t_1+t_2+2t_3
   \quad\text{or}\quad
   t_1+2t_2+t_3.
   \]

3. **Nonleading-pair branches:** the source uses the ordered variables
   \[
   (s,r)=(x_1+z,y)\quad\text{or}\quad(y+z,x_1),
   \]
   and the analytic gate is the C2 estimate
   \[
   s+2r<\ell.
   \]

4. **Full triple:** the full terms are
   \[
   2t_1,\quad t_1+2t_2,\quad t_1+t_2+2t_3.
   \]
   When all third labels lie wholly below \(\mu-4e\), the source supplies the robust full envelope. Otherwise one must use the actually adopted selected alternative.

5. **Singleton rescue:** this is the exceptional slot-\(1\) action described in §1.2, not a new selector.

6. **Above-\(\mu\) second fallback:** this is permitted only when
   \[
   \mu<t_1<\rho_0,\qquad
   2v(t_1)-1<t_2<t_1,
   \]
   and the source actually adopts selector \(\{2\}\). Then
   \[
   2t_1+t_2<3t_1<v(t_1)<v(t_2).
   \]
   The other complement term and all full terms must come from the same source prefix; they cannot be discarded.

7. **Adopted third pair:** for selector \(\{2,3\}\), set
   \[
   b=t_2+t_3<t_1.
   \]
   Then
   \[
   2t_1+b<3t_1.
   \]
   The retained old third cube is a different expression:
   \[
   t_1+b+2t_3
   \le t_1+2b
   <3t_1.
   \]
   Thus the retained third cube must not be confused with the first cube \(3t_1\).

Everywhere else the old action is inherited. In particular, full-third alternatives and ranks \(4,5,6,8\) use the last selector actually adopted in the frozen prefix. No coarse or fine box can alter that selector, and no even fine box can restore a boundary value \(t_1=\rho_0\).

At the high-rank cap \(w=N^\omega\), one may use the source boundary convention. If the source excludes the prime at \(w\), it must instead be charged explicitly at \(w\). That boundary factor is part of the ordered-slot data; it cannot be silently omitted.

The prompt, however, does not reproduce the immutable Review24 label table or the numerical margins attached to these gates. Therefore the formulas above are checkable, but the assertion that every actual rank/history satisfies them is not independently checkable from the supplied text.

## 3. Descendant transfer

Let a frozen source history have ordered labels \(t_i^0\), cap \(\lambda_h\), and finitely many strict source gates
\[
L_r(t^0)<\lambda_h.
\]
Let
\[
\delta_{\mathrm{gate}}
=
\min_r\bigl(\lambda_h-L_r(t^0)\bigr)>0.
\]
For the ordinary selected-change inequality, put
\[
\delta_v=v(b_I^0)-\lambda_h>0.
\]
These minima are over the actual finite source histories, not over arbitrary tuples.

Choose one fixed auxiliary number satisfying
\[
0<\varepsilon<
\min\left\{
\frac e8,\,
\frac{\delta_{\mathrm{gate}}}{4},\,
\frac{\delta_v}{4},\,
\varepsilon_{\mathrm{lic}}
\right\},
\]
where \(\varepsilon_{\mathrm{lic}}\) is the actual upper licence above \(\lambda_h\), and put
\[
\ell=\lambda_h+\varepsilon.
\]
Then
\[
L_r(t^0)<\lambda_h<\ell,
\qquad
\lambda_h<\ell<v(b_I^0).
\]

Let upper labels in a descendant refine the frozen history coordinatewise, with
\[
0\le t_i-t_i^0\le\tau.
\]
For a full term,
\[
S_{j-1}+2t_j,
\]
the perturbation is at most
\[
(j-1)\tau+2\tau=(j+1)\tau\le(J+2)\tau.
\]
For a selected-complement term, the selected labels in \(b_I\), the earlier unselected labels, and the additional copy of \(t_j\) give at most \(J+2\) copies of \(\tau\). Thus
\[
\left|G_I(t)-G_I(t^0)\right|\le(J+2)\tau.
\]
Because the two slopes of \(v\) are \(1/2\) and \(3/2\),
\[
|v(b_I)-v(b_I^0)|
\le\frac32|b_I-b_I^0|
\le\frac32|I|\tau.
\]
Hence the sufficient descendant allowances are
\[
(J+2)\tau<\frac{\delta_{\mathrm{gate}}}{2},
\qquad
\frac32|I|\tau<\frac{\delta_v}{2}.
\]
They imply all inherited strict gates at the same \(\ell\).

Historical odd cubes remain tested at their then-current source caps. After the final active prefix, descendants use that prefix’s \(\lambda\). A final even-rank cube uses the source’s nonstrict lower-corner test. A final odd-rank cube uses the strict upper-corner test and therefore the preceding perturbation margin. This remains meaningful when no arithmetic tuple lies inside the box: it is an analytic closed-box inequality, not a claim that a tuple exists.

What cannot be supplied numerically from the prompt is \(\delta_{\mathrm{gate}}\) or \(\delta_v\): the underlying finite table of actual tuples and margins is absent.

## 4. The exponent bounds and the \(175/3328\) comparison

Let
\[
T=q_0\ell+2\zeta,\qquad
B=x^{q_0b_I},
\qquad
b_x:=\log_xB=q_0b_I.
\]
Assume the source-selected history supplies
\[
\ell<v(b_I).
\]
Set
\[
\delta:=v(b_I)-\ell>0.
\]

Define
\[
h_0(b):=b-(2v(b)-1).
\]
For \(b\le\mu\),
\[
2v(b)-1=b,
\]
so \(h_0(b)=0\). For \(b\ge\mu\),
\[
2v(b)-1=\frac{25}{32}-3b,
\]
and therefore
\[
h_0(b)=4b-\frac{25}{32}\ge0.
\]

For the first upper constraint, put
\[
L(b):=\frac{32-34b}{39}.
\]
If \(b\le\mu\), then
\[
L(b)-v(b)
=\frac{25-107b}{78}
\ge \frac{25-107\mu}{78}
=\frac{175}{3328}.
\]
If \(b\ge\mu\), then
\[
L(b)-v(b)
=
\frac{175}{3328}
+\frac{49}{78}(b-\mu)
\ge\frac{175}{3328}.
\]
Thus the comparison in the old abstract is correct.

With \(g=7/32\),
\[
3-4g=\frac{17}{8},
\qquad
2+2g=\frac{39}{16}.
\]
Define
\[
h_1(b)
:=
2-\frac{17}{8}b-\frac{39}{16}v(b)
=\frac{32-34b-39v(b)}{16}.
\]
The preceding comparison gives
\[
h_1(b)\ge
\frac{39}{16}\cdot\frac{175}{3328}
=\frac{525}{4096}>0.
\]

For the second upper constraint, define
\[
h_2(b):=2-\bigl(3b+2v(b)+g\bigr).
\]
For \(b\le\mu\),
\[
h_2(b)=\frac{25}{32}-4b\ge0,
\]
and for \(b\ge\mu\),
\[
h_2(b)=0.
\]

Assume, after choosing \(x_0\), that
\[
1-\kappa\le q_0\le1+\kappa,
\qquad
q_0\le\alpha\le1+\kappa.
\]
Then \(\alpha-q_0\le2\kappa\).

### 4.1. Lower bound

Since
\[
v_0=2T-1,
\]
we have
\[
\begin{aligned}
b_x-v_0
&=q_0b_I-2q_0\ell+1-4\zeta\\
&=q_0\bigl(h_0(b_I)-1+2\delta\bigr)+1-4\zeta\\
&=q_0h_0(b_I)+2q_0\delta+1-q_0-4\zeta.
\end{aligned}
\]
Therefore
\[
b_x-v_0
\ge
2(1-\kappa)\delta-\kappa-4\zeta.
\]
Thus \(v_0\le b_x\) whenever
\[
2(1-\kappa)\delta>\kappa+4\zeta.
\]

### 4.2. First upper bound

The first upper constraint is
\[
(3-4g)b_x+(2+2g)T\le2.
\]
Its left-side deficit is
\[
\begin{aligned}
E_1
&=2-(3-4g)q_0b_I-(2+2g)(q_0\ell+2\zeta)\\
&=2-q_0\left((3-4g)b_I+(2+2g)v(b_I)
-(2+2g)\delta\right)-(4+4g)\zeta\\
&=2(1-q_0)+q_0h_1(b_I)
+q_0(2+2g)\delta-(4+4g)\zeta.
\end{aligned}
\]
Hence
\[
E_1
\ge
-2\kappa
+(1-\kappa)\frac{525}{4096}
+(1-\kappa)\frac{39}{16}\delta
-\frac{39}{8}\zeta.
\]
This is positive for sufficiently small \(\kappa,\zeta\).

### 4.3. Second upper bound

The second upper constraint is
\[
3b_x+2T+\alpha g\le2.
\]
Its deficit is
\[
\begin{aligned}
E_2
&=2-3q_0b_I-2(q_0\ell+2\zeta)-\alpha g\\
&=2(1-q_0)+q_0h_2(b_I)+2q_0\delta
+g(q_0-\alpha)-4\zeta.
\end{aligned}
\]
Thus
\[
E_2
\ge
2(1-\kappa)\delta-(2+2g)\kappa-4\zeta.
\]
This is positive for sufficiently small \(\kappa,\zeta\).

Therefore, conditionally on a positive finite source reserve \(\delta\ge\delta_0>0\),
\[
x^{v_0}\le B\le x^{u_0},
\]
where both upper constraints are retained:
\[
u_0=
\min\left\{
\frac{2-(2+2g)T}{3-4g},
\frac{2-2T-\alpha g}{3}
\right\}.
\]
The prompt does not provide a numerical value for \(\delta_0\). Hence the requested “explicit positive source margin” is unavailable for the actual finite histories, although the analytic margin \(525/4096\) and the C2 margin \(219/25600\) are explicit.

## 5. Descending two-capacity insertion lemma

### Lemma

Let \(P,Q\ge1\), and let
\[
r_1\ge r_2\ge\cdots\ge r_m\ge1.
\]
Initialize unused capacities
\[
P_0=P,\qquad Q_0=Q.
\]
Suppose that at every insertion \(k\),
\[
r_k^2\le P_{k-1}Q_{k-1}.
\]
Then the factors can be assigned so that the product of factors assigned to the first capacity is at most \(P\), and the product assigned to the second is at most \(Q\).

#### Proof

If \(r_k^2\le P_{k-1}Q_{k-1}\), then at least one of \(P_{k-1},Q_{k-1}\) is at least \(r_k\). Otherwise both would be \(<r_k\), giving
\[
P_{k-1}Q_{k-1}<r_k^2.
\]
Assign \(r_k\) to a capacity at least \(r_k\), and divide that unused capacity by \(r_k\). The other capacity is unchanged. Both new capacities remain at least \(1\), and
\[
P_kQ_k=\frac{P_{k-1}Q_{k-1}}{r_k}.
\]
Thus the hypothesis can be repeated at every insertion. A unit factor satisfies \(1^2\le P_{k-1}Q_{k-1}\) because both remaining capacities remain at least \(1\). ∎

Equivalently, because the remaining-capacity product is independent of the preceding assignment,
\[
P_{k-1}Q_{k-1}
=
\frac{PQ}{\prod_{i<k}r_i}.
\]
Thus the checkable insertion condition is
\[
r_k^2\prod_{i<k}r_i\le PQ
\qquad(1\le k\le m).
\]

### 5.1. Intended \(C\ge1\) application

Here
\[
A\ge x^\zeta>1,\qquad C=\frac{D}{AB}\ge1.
\]
Fix the group-2 product bound by \(B\). The remaining actual ordered upper-slot factors must be inserted into capacities \(A,C\). If the actual source table verifies the lemma’s inequalities and the source ordering assigns the relevant group-1 factors to \(A\) and group-3 factors to \(C\), one obtains
\[
B_1\le A,\qquad B_2\le B,\qquad B_3\le C.
\]
These are the bounds that yield
\[
A^2B_2B_3^2\le\frac{D^2}{B},
\]
\[
N^gAB_1B_2^5B_3^2
\le x^{\alpha g}D^2B^3,
\]
and
\[
A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}
\le D^{2+2g}B^{3-4g}.
\]

The capacity inequalities \(A,C\ge1\) alone do not prove the insertion. The actual factors \(r_k\), their order, and their group labels are essential.

### 5.2. Intended \(C<1\) application

Write
\[
a=\log_xA,\qquad d=\log_xD=T-2\zeta.
\]
Since
\[
a\le\frac13-\frac{\zeta}{2},
\qquad
d>\frac12-2\zeta,
\]
we have
\[
d-a>\frac16-\frac{3\zeta}{2}.
\]
Thus, for example, \(\zeta<1/9\) gives
\[
\frac DA>1.
\]
The case assumption \(C<1\) is exactly
\[
\frac DA<B.
\]
All non-unit slots must then be inserted into capacities
\[
A,\qquad \frac DA,
\]
with the group-3 bound equal to \(1\). If the actual ordered table permits the insertion with group 1 assigned to \(A\) and group 2 to \(D/A\), then
\[
B_1\le A,\qquad B_2\le\frac DA,\qquad B_3\le1.
\]
In particular,
\[
A^2B_2\le AD.
\]

### 5.3. Separation example showing the missing implication

The following is not asserted to be an unlicensed Review24 source tuple. It shows why the displayed exponent and gate inequalities alone cannot imply the packing.

Take \(q_0=\alpha=1\), \(\zeta=1/200\), and
\[
\ell=\frac{101}{200},\qquad
T=\ell+2\zeta=\frac{103}{200}.
\]
Then
\[
D=x^{101/200}.
\]
Choose
\[
A=x^{8/25}=x^{64/200},
\qquad
B=x^{19/100}=x^{38/200}.
\]
The corresponding \(U=A x^\zeta\) has exponent
\[
\log_xU=\frac{13}{40},
\]
which lies in
\[
\left[\frac1{100},\,\frac13+\frac1{400}\right].
\]
Moreover,
\[
\frac DA=x^{37/200}>1,
\qquad
\frac DA=x^{37/200}<x^{38/200}=B,
\]
and
\[
C=x^{101/200-64/200-38/200}=x^{-1/200}<1.
\]
The exponent tests also hold:
\[
v_0=2T-1=\frac3{100}<\frac{19}{100},
\]
\[
\frac{2-(2+2g)T}{3-4g}
=\frac{2383}{6800}>\frac{19}{100},
\]
and
\[
\frac{2-2T-\alpha g}{3}
=\frac{601}{2400}>\frac{19}{100}.
\]

One may also satisfy the displayed ordinary gate numerically. For example, take
\[
t_1=\frac{64}{1000},\qquad
t_2=t_3=\frac{63}{1000},
\]
so that \(b_I=19/100\), and take
\[
e=\frac1{10000},\qquad
\lambda=\frac{20199}{40000},\qquad
\ell=\lambda+\frac e4=\frac{101}{200}.
\]
Then
\[
\max\left(\frac12,2t_1,t_1+2t_2,t_1+t_2+2t_3\right)
=\frac12<\lambda
\]
and
\[
\lambda<\ell<v(19/100)=\frac{119}{200}.
\]

Now let the six non-group-3 ordered factors be
\[
r_1=r_2=r_3=x^{17/100},
\qquad
r_4=r_5=r_6=1.
\]
The initial unused-capacity product is
\[
A\cdot\frac DA=x^{101/200}.
\]
After inserting the first \(x^{17/100}\), it becomes
\[
x^{101/200-34/200}=x^{67/200}.
\]
But the next factor requires
\[
r_2^2=x^{34/100}=x^{68/200}
\le x^{67/200},
\]
which is false. Directly, the larger capacity \(x^{64/200}\) cannot hold two factors \(x^{34/200}\), while the smaller capacity \(x^{37/200}\) can hold at most one. Hence no assignment exists.

This separation example proves that the actual Review24 slot bounds are indispensable. It does not contradict a possible stronger source table; it shows that the table is not reproduced in the task and cannot be replaced by the capacity conditions alone.

## 6. Conditional pre-\(\beta\) monomial estimates

Assume, conditionally, that the insertion bounds in §5 have been established. Write
\[
a=\log_xA,\qquad
d=\log_xD=T-2\zeta,\qquad
b_x=\log_xB,\qquad
c=d-a-b_x.
\]
Also
\[
\zeta\le a\le\frac13-\frac{\zeta}{2},
\qquad
d<\frac58-2\zeta.
\]

### 6.1. Case \(c\ge0\)

From
\[
B_1\le A,\qquad B_2\le B,\qquad B_3\le C=\frac{D}{AB},
\]
one gets
\[
A^2B_2B_3^2
\le A^2B\left(\frac{D}{AB}\right)^2
=\frac{D^2}{B}.
\]
Using \(b_x\ge2T-1\),
\[
2d-b_x
\le2(T-2\zeta)-(2T-1)
=1-4\zeta.
\]
Thus
\[
A^2B_2B_3^2\le x^{1-4\zeta}.
\]

Similarly,
\[
N^gAB_1B_2^5B_3^2
\le x^{\alpha g}D^2B^3.
\]
The second upper constraint gives
\[
3b_x+2T+\alpha g\le2,
\]
hence
\[
\alpha g+2d+3b_x
\le
\alpha g+2T-4\zeta+2-2T-\alpha g
=2-4\zeta.
\]
Therefore
\[
N^gAB_1B_2^5B_3^2\le x^{2-4\zeta}.
\]

Finally,
\[
\begin{aligned}
A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}
&\le
A^{2+2g}B^{5-2g}
\left(\frac{D}{AB}\right)^{2+2g}\\
&=D^{2+2g}B^{3-4g}.
\end{aligned}
\]
The first upper constraint gives
\[
(3-4g)b_x+(2+2g)T\le2.
\]
Thus
\[
\begin{aligned}
(2+2g)d+(3-4g)b_x
&\le
(2+2g)(T-2\zeta)+(3-4g)b_x\\
&\le2-(4+4g)\zeta.
\end{aligned}
\]
Hence
\[
A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}
\le x^{2-(4+4g)\zeta}.
\]

### 6.2. Case \(c<0\)

Assume
\[
B_1\le A,\qquad B_2\le\frac DA,\qquad B_3\le1.
\]
Then
\[
A^2B_2B_3^2\le A^2\frac DA=AD.
\]
Consequently,
\[
a+d
<
\left(\frac13-\frac{\zeta}{2}\right)
+\left(\frac58-2\zeta\right)
=
\frac{23}{24}-\frac{5\zeta}{2}.
\]
Thus
\[
A^2B_2B_3^2
\le x^{23/24-5\zeta/2}.
\]

For the second monomial,
\[
N^gAB_1B_2^5B_3^2
\le N^g\frac{D^5}{A^3}.
\]
Since \(c<0\),
\[
d-a-b_x<0,
\qquad a>d-b_x.
\]
Therefore
\[
5d-3a<5d-3(d-b_x)=2d+3b_x.
\]
It follows that
\[
N^g\frac{D^5}{A^3}
<
x^{\alpha g}D^2B^3
\le x^{2-4\zeta}.
\]

For the third monomial,
\[
\begin{aligned}
A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}
&\le
A^{2+2g}\left(\frac DA\right)^{5-2g}\\
&=\frac{D^{5-2g}}{A^{3-4g}}.
\end{aligned}
\]
Again using \(a>d-b_x\) and \(3-4g>0\),
\[
(5-2g)d-(3-4g)a
<
(5-2g)d-(3-4g)(d-b_x)
=(2+2g)d+(3-4g)b_x.
\]
Hence
\[
A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}
\le x^{2-(4+4g)\zeta}.
\]

Thus the exponents in the old abstract are conditionally correct:
\[
\begin{array}{c|c|c|c}
& A^2B_2B_3^2
&N^gAB_1B_2^5B_3^2
&A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}\\ \hline
c\ge0
&1-4\zeta
&2-4\zeta
&2-(4+4g)\zeta\\[1mm]
c<0
&\frac{23}{24}-\frac52\zeta
&2-4\zeta
&2-(4+4g)\zeta.
\end{array}
\]
They do not, by themselves, prove the insertion bounds used to obtain them.

## 7. Conditional final inequalities

Let the actual dyadic endpoint multipliers for the three groups be
\[
E_1=2^{k_1},\qquad E_2=2^{k_2},\qquad E_3=2^{k_3}.
\]
The relevant logarithmic losses are
\[
\Delta_1=k_1\log_x2,
\]
\[
\Delta_2=(k_2+2k_3)\log_x2,
\]
\[
\Delta_3=(k_1+5k_2+2k_3)\log_x2,
\]
and
\[
\Delta_4=
\bigl((1+2g)k_1+(5-2g)k_2+(2+2g)k_3\bigr)\log_x2.
\]
Because \(J\) and the moment orders are fixed before \(x_0\) is chosen, one may arrange
\[
\Delta_i<\frac{\sigma}{10}\qquad(i=1,\dots,4).
\]

Let the group-3 inflation be
\[
N^{\ell_\beta}=x^{q_0\ell_\beta}.
\]
Choose
\[
q_0\ell_\beta<\frac{\zeta}{100}.
\]
Since
\[
U=Ax^\zeta,
\]
replacing \(A\) by \(U\) adds:

- \(2\zeta\) to the exponent of \(U^2Q_2Q_3^2\);
- \(\zeta\) to the exponent of \(N^gUQ_1Q_2^5Q_3^2\);
- \((1+2g)\zeta\) to the exponent of
  \[
  U^{1+2g}Q_1Q_2^{5-2g}Q_3^{2+2g}.
  \]

The group-3 inflation adds respectively
\[
2q_0\ell_\beta,\qquad
2q_0\ell_\beta,\qquad
(2+2g)q_0\ell_\beta.
\]

For \(Q_1\), the insertion bound gives
\[
Q_1\le E_1A=E_1Ux^{-\zeta}.
\]
Thus
\[
Q_1<Ux^{-\sigma}
\]
provided
\[
\Delta_1<\zeta-\sigma.
\]

For \(U^2Q_2Q_3^2\), in the \(c\ge0\) case the final exponent is at most
\[
1-4\zeta+2\zeta+2q_0\ell_\beta+\Delta_2
<
1-2\zeta+\frac{\zeta}{50}+\frac{\sigma}{10}.
\]
Since \(\sigma=\zeta/2000\),
\[
1-2\zeta+\frac{\zeta}{50}+\frac{\sigma}{10}
<
1-8\sigma.
\]
In the \(c<0\) case it is at most
\[
\frac{23}{24}-\frac{\zeta}{2}
+\frac{\zeta}{50}+\frac{\sigma}{10}
<
1-8\sigma.
\]

For \(N^gUQ_1Q_2^5Q_3^2\), the final exponent is at most
\[
2-4\zeta+\zeta+2q_0\ell_\beta+\Delta_3
<
2-3\zeta+\frac{\zeta}{50}+\frac{\sigma}{10}
<
2-15\sigma.
\]

Finally, since
\[
4+4g-(1+2g)=3+2g=\frac{55}{16},
\]
the fourth exponent is at most
\[
\begin{aligned}
2-(4+4g)\zeta+(1+2g)\zeta
 +(2+2g)q_0\ell_\beta+\Delta_4
&<
2-\frac{55}{16}\zeta
+\frac{39}{1600}\zeta+\frac{\sigma}{10}\\
&<2-15\sigma.
\end{aligned}
\]

Therefore, conditional on the missing insertion and dyadic-source data, the four requested inequalities are
\[
Q_1<Ux^{-\sigma},
\]
\[
U^2Q_2Q_3^2<x^{1-8\sigma},
\]
\[
N^gUQ_1Q_2^5Q_3^2<x^{2-15\sigma},
\]
and
\[
U^{1+2g}Q_1Q_2^{5-2g}Q_3^{2+2g}
<x^{2-15\sigma}.
\]

## 8. Noncircular parameter order

The compatible order is:

1. Choose \(e,\chi\) as in §1 and freeze the coarse source margins, including the outer prime cutoff \(a_*>0\).

2. Let \(\delta_0>0\) be the minimum positive reserve over the actual finite Review24 prefix licences. This number is not supplied in the prompt. Choose \(\zeta>0\) so that
   \[
   2(1-\kappa)\delta_0>\kappa+4\zeta,
   \]
   \[
   (1-\kappa)\frac{525}{4096}
   +(1-\kappa)\frac{39}{16}\delta_0
   >2\kappa+\frac{39}{8}\zeta,
   \]
   and
   \[
   2(1-\kappa)\delta_0>(2+2g)\kappa+4\zeta,
   \]
   after the later small choice of \(\kappa\), and also require
   \[
   \zeta<\frac19
   \]
   for the \(D/A>1\) estimate. Choose it additionally so that the fixed physical auxiliary \(\ell\) satisfies
   \[
   \frac12<(1-\kappa)\ell+2\zeta
   \le T
   \le(1+\kappa)\ell+2\zeta<\frac58.
   \]

3. Set
   \[
   \sigma=\frac{\zeta}{2000}.
   \]

4. For a fixed allowed \(\nu_0>0\), choose \(\eta>0\) and the group-3 parameters so that
   \[
   \beta\ell_\beta=\nu_0\eta,
   \qquad
   \omega=\nu_0\eta^2,
   \]
   and
   \[
   \ell_\beta<\frac{\zeta}{200}.
   \]
   Then choose an integer
   \[
   J>\frac{\Theta}{\omega}+2.
   \]
   This fixes \(J\) before any divisor, logarithmic, or Fourier moment order is selected.

5. Choose the fine endpoint tolerance \(\tau\) so that
   \[
   (J+2)\tau
   <
   \min\left\{
   \frac{\delta_{\mathrm{gate}}}{4},
   \frac{\sigma}{100}
   \right\},
   \]
   and
   \[
   \frac32J\tau<\frac{\delta_v}{4}.
   \]

6. Fix all moment orders and their constants after \(J\). Let \(K_{\mathrm{mom}}\) be the resulting fixed constant.

7. Choose
   \[
   \kappa\le
   \min\left\{
   \kappa_*,
   \frac{\sigma}{200},
   \frac1{2K_{\mathrm{mom}}}
   \right\},
   \]
   where \(\kappa_*\) is chosen from the finite source margins and the three exponent-deficit inequalities above.

8. Choose
   \[
   \kappa_0<
   \min\left\{
   \omega,\,
   \frac{\kappa}{4(1+\kappa)},\,
   \frac1{1199}
   \right\}.
   \]
   Indeed,
   \[
   \frac{0.599}{1-\kappa_0}<\frac{1199}{2000}
   \]
   is equivalent to
   \[
   \kappa_0<\frac1{1199}.
   \]

9. Finally choose \(x_0\) so that:
   - \(q_0\ge1-\kappa\) using \(c_0x\le N\);
   - all fixed dyadic factors satisfy the losses in §7;
   - all logarithmic, Fourier, and divisor losses fixed after \(J\) are below their assigned fractions of \(\sigma\).

This order is noncircular. It does not use a universal \(\zeta\), and no moment order depends on a not-yet-fixed \(J\). However, it is only a conditional parameter recipe until the actual finite source reserve \(\delta_0\), ordered slot bounds, boundary factor, and dyadic constants are supplied.

## 9. Exact missing premise

The proof cannot close from the mathematical statements reproduced in the task because the following data are absent:

1. The immutable Review24 tuples and the actual last adopted selector for every relevant history, including inherited regions and ranks \(4,5,6,8\).

2. Numerical positive margins for the actual full and selected-complement gates. These are needed to define \(\delta_{\mathrm{gate}}\), \(\delta_v\), and hence the admissible \(\ell\) and \(\tau\).

3. The ordered upper-slot factors \(r_k\), including the factor charged at \(w=N^\omega\), and their group labels.

4. The analytic verification of
   \[
   r_k^2\prod_{i<k}r_i\le AC
   \]
   in the \(C\ge1\) case, or
   \[
   r_k^2\prod_{i<k}r_i\le A\frac DA
   \]
   in the \(C<1\) case, with the required colored assignment yielding
   \[
   B_1\le A,\ B_2\le B,\ B_3\le C
   \]
   or
   \[
   B_1\le A,\ B_2\le D/A,\ B_3\le1.
   \]

5. The actual fixed dyadic endpoint constants \(k_1,k_2,k_3\).

The cited file names, line ranges, and SHA256 values identify source cuts, but they do not state these missing mathematical data in the task. A finite certificate cannot be used as a substitute for the transfer or packing proof. Accordingly, the correct decision is non-closure from the supplied premises, not a conditional claim of closure.

## Self-audit

- **Mathematical hypotheses:** The C2, rescue, first-cube, descendant perturbation, exponent, and capacity-lemma calculations were checked under their stated hypotheses.
- **Quantifiers:** The theorem requires every \(U\) and every actual history. The missing slot table is therefore fatal; one cannot infer an all-\(U\) packing from only \(C\ge1\) or \(C<1\).
- **Actual rank cases:** All basic selector formulas were enumerated. The actual ranks \(4,5,6,8\) cannot be checked because their immutable tuples and inherited selectors are not reproduced.
- **Endpoint ties:** Closed upper endpoints, the first cutoff \(\rho_0-4e\), and the high-rank boundary \(w=N^\omega\) were retained. Charging the boundary prime would have to be included in the missing slot table.
- **Support and signs:** The first cube and retained third cube were kept distinct. No ordering-only inference was used to assert a realized third-product gate.
- **Numerical checks:** The comparison
  \[
  \frac{32-34b}{39}-v(b)\ge\frac{175}{3328}
  \]
  is correct. The pre-\(\beta\) exponents in the old abstract are conditionally correct.
- **Packing:** The two-capacity lemma was proved, but its source hypotheses are not supplied. The separation example is explicitly not claimed to be a Review24 tuple.
- **Parameters:** The proposed order fixes \(\zeta\), then \(\eta,\omega,J\), then \(\tau\) and moment orders, then \(\kappa,\kappa_0,x_0\). No circular dependence on \(J\) remains.
- **Prohibited methods:** No density argument, full signed PP, \(G(a)\), Lean verification, new physical cap, invented selector, or all-\(U\) finite packing premise is used.
- **Final status:** The old abstract is retained only as unverified provenance. The requested selected-cover theorem is not proved.
