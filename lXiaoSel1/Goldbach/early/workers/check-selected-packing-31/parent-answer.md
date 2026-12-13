## Decision abstract

**CLOSES under the stated finite Review24 prefix-license premise.** The repair30 separation is inadmissible: its \(x^{.17}\) factors are not slots of its \((.064,.063,.063)\) prefix; its second full gate is \(.17+2(.17)=.51>.505\); and \(\zeta=.005=50e\) violates the required \(\zeta\ll e\) hierarchy. Finiteness of the strict source licenses supplies positive minima, so no numerical table is missing. The proof derives every basic-third gate, transfers retained cubes and complement gates to all ordered descendants, identifies the exact complement/all-slot lists, and applies deterministic two-capacity greedy packing. Both capacity cases, all monomials, dyadic losses, group-3 inflation, and the noncircular hierarchy close. Scope remains the selected unmarked charts only.

# Numbered proof

## 1. Conditional theorem and imported source premises

Fix any finite actual retained policy satisfying the source premises stated in the task. This includes:

1. the frozen coarse histories, ordered slots, and actually adopted selectors;
2. the robust full envelope in its stated region;
3. the lower-box branch analysis, including source condition (C2), the rescue branch, and the adopted fallback actions;
4. the finite Review24 first-twenty physical construction, including ranks \(4,5,6,8\) and inherited regions;
5. at every ordinary active selected change, the strict base-prefix licence
   \[
   \max\!\left(\frac12,G_{\mathrm{full}},G_I\right)<\lambda<v(b_I);
   \]
6. the stated strict odd-rank and nonstrict even-rank closed-box cube tests.

These are premises only at source prefixes. No all-\(U\) packing assertion is imported. Because the policy and its source-prefix cases are finite, every finite collection of strict source margins has a positive minimum. This is the only use of finiteness; no primitive numerical table is required.

All selectors are frozen before fine refinement. No selector, physical cap, or coarse coefficient will depend on an arithmetic tuple, discrepancy, or \(U\).

For a prefix \(t=(t_1,\ldots,t_m)\), write
\[
S_j=\sum_{i\le j}t_i,\qquad S_0=0,
\]
and
\[
G_{\mathrm{full}}(t)=\max_{1\le j\le m}(S_{j-1}+2t_j).
\]
For a selected set \(I\), put
\[
b_I=\sum_{i\in I}t_i
\]
and
\[
G_I(t)=
\max_{j\notin I}
\left(
b_I+\sum_{\substack{i<j\\i\notin I}}t_i+2t_j
\right).
\]

## 2. Audit of the proposed separation example

The repair30 example does not satisfy the interface of the theorem.

Its proposed prefix is
\[
(t_1,t_2,t_3)=(.064,.063,.063).
\]
The only subset of these three positive numbers whose sum is \(b_I=.190\) is the full set
\[
I=\{1,2,3\}.
\]
Thus there are no unselected slots in that prefix. In the \(C<1\) replay, however, the list must consist of all actual slots, not six unrelated factors
\[
x^{.17},x^{.17},x^{.17},1,1,1.
\]
Those factors are neither the proposed prefix slots nor its remaining complement.

Moreover, if three actual slots were \(x^{.17},x^{.17},x^{.17}\), the second full-square gate would be
\[
x^{.17}(x^{.17})^2=x^{.51}.
\]
But the example takes
\[
D=x^{101/200}=x^{.505},
\]
so the required inequality would be
\[
.51\le .505,
\]
which is false.

Finally, the example takes
\[
e=10^{-4},\qquad \zeta=\frac1{200}=.005=50e,
\]
whereas the compatible hierarchy requires \(\zeta\ll e\), followed by
\[
\sigma=\frac{\zeta}{2000},\qquad (J+2)\tau\ll\sigma.
\]
Thus the example is not an admissible counterexample.

## 3. Analytic constants and lower-box reserves

Set
\[
\rho_0=\frac{19}{96},\qquad
\mu=\frac{25}{128},\qquad
\Lambda=\frac{153}{256},\qquad
\Theta=\frac{299}{500}.
\]
The two branches of
\[
v(t)=\min\left(\frac{1+t}{2},\frac{57}{64}-\frac{3t}{2}\right)
\]
meet at \(t=\mu\), since
\[
\frac{1+\mu}{2}
=\frac{57}{64}-\frac{3\mu}{2}
=\Lambda.
\]

For \(0\le t\le\mu\),
\[
v(t)-3t=\frac{1-5t}{2}
\ge \frac{1-5\mu}{2}
=\frac3{256}=:g_0.
\]
For \(\mu\le t\le\rho_0-4e\),
\[
v(t)-3t
=\frac{57}{64}-\frac92t
\ge18e.
\]
Also,
\[
\nu-3(\rho_0-4e)
=\Theta-2e-3\rho_0+12e
=\frac{17}{4000}+10e.
\]

Choose
\[
0<e<\frac{g_0}{100},
\qquad
0<\chi<
\min\left(\frac e{10},\frac{g_0}{28},\chi_*\right),
\]
where \(\chi_*\) is chosen from the finite strict source reserves. Then
\[
\Theta-\Lambda=\frac{11}{32000},
\qquad
2e<\frac{11}{32000},
\]
so
\[
\nu=\Theta-2e>\Lambda.
\]

Every source candidate is at most \(\Lambda\): ordinary candidates are values of \(v\); \(W(z)\le\Lambda\); and in the exceptional rescue case \(x_1<\mu\), hence
\[
A_1=\frac{1+x_1}{2}<\Lambda.
\]
Therefore, with
\[
\Gamma_B=\max(\text{branch infima}),
\qquad
\lambda_B=\min(\nu,\Gamma_B-2e),
\]
one has
\[
\Gamma_B\le\Lambda<\nu,
\]
and consequently
\[
\lambda_B=\Gamma_B-2e.
\]

### 3.1. First-cube reserve

Let the first-coordinate interval be
\[
[\underline x_1,\overline x_1],
\qquad
\overline x_1-\underline x_1\le\chi.
\]
Since \(v(x_1)\) is one of the ordinary candidates,
\[
\Gamma_B\ge \inf_Bv(x_1).
\]

If \(\overline x_1\le\mu\), then \(v\) is increasing there, and
\[
\begin{aligned}
\Gamma_B-3\overline x_1
&\ge v(\underline x_1)-3\overline x_1\\
&=\frac{1+\underline x_1}{2}-3\overline x_1\\
&\ge \frac{1+\overline x_1-\chi}{2}-3\overline x_1\\
&\ge g_0-\frac{\chi}{2}>17e.
\end{aligned}
\]

If \(\underline x_1\ge\mu\), then \(v\) is decreasing there, and
\[
\Gamma_B-3\overline x_1
\ge v(\overline x_1)-3\overline x_1
\ge18e.
\]

If the interval crosses \(\mu\), the minimum of \(v\) is at one of its endpoints. At the upper endpoint,
\[
v(\overline x_1)-3\overline x_1\ge18e.
\]
At the lower endpoint,
\[
\begin{aligned}
v(\underline x_1)-3\overline x_1
&=\frac{1+\underline x_1}{2}-3\overline x_1\\
&\ge\frac{1+\overline x_1-\chi}{2}-3\overline x_1\\
&\ge \frac1{192}+10e-\frac{\chi}{2}>17e.
\end{aligned}
\]
Thus in all cases
\[
\Gamma_B-3\overline x_1>17e,
\qquad
\lambda_B-3\overline x_1>15e.
\]
This proves the physical first-cube reserve without using it to infer the separate third-cube inequality.

### 3.2. The source (C2) reserve

For an admitted nonleading pair
\[
(s,r)=(x_1+z,y)
\quad\text{or}\quad
(s,r)=(y+z,x_1),
\]
the stated closed-box extension of source (C2) is
\[
\inf_Bv(s)-\sup_B(s+2r)\ge g_0-7\chi.
\]
Since \(v(s)\) is a source branch candidate,
\[
\Gamma_B\ge\inf_Bv(s).
\]
Therefore
\[
\lambda_B-(s+2r)
\ge g_0-7\chi-2e
>\frac{73g_0}{100}
=\frac{219}{25600}>0
\]
throughout the closed box. At the source-prescribed
\[
\ell=\lambda_B+\frac e4,
\]
one even has
\[
\ell-(s+2r)>0.
\]
This is the required square allowance, not merely the \(e\)-threshold used to admit the branch.

### 3.3. Rescue branch and the upper cap

If the exceptional rescue branch is active and
\[
\inf_BA_1\ge\lambda_B+\frac e2,
\qquad
A_1=\frac{1+x_1}{2},
\]
the source selects slot \(1\) at
\[
\ell=\lambda_B+\frac e4.
\]
Then
\[
\ell<\inf_BA_1\le A_1(t)=v(x_1),
\]
because \(x_1<\mu\) in this case.

For an ordinary maximizing branch, let its candidate be \(v(b_I)\). Since that branch attains the maximum of branch infima,
\[
\Gamma_B=\inf_Bv(b_I).
\]
Hence
\[
\ell=\lambda_B+\frac e4
=\Gamma_B-\frac{7e}{4}
<\Gamma_B
\le v(b_I)
\]
throughout the box.

The source also gives \(\lambda>1/2\) at ordinary active changes. In the lower-box construction this follows from the stated \(1/2\)-margin or from the rescue candidate
\[
W(z)=\Lambda-\frac{3z}{8}
\ge \Lambda-\frac{3\rho_0}{8}
=\frac{67}{128}>\frac12
\]
when that branch is present. Thus every selected source cap can be chosen with
\[
\frac12<\lambda<\ell<v(b_I)\le\Lambda<\frac58.
\]

## 4. Initial gates for every basic-third source action

Write the lower ordered triple as
\[
(t_1,t_2,t_3)=(x_1,y,z),
\qquad x_1\ge y\ge z.
\]
The three full-square forms are
\[
F_1=2x_1,\qquad
F_2=x_1+2y,\qquad
F_3=x_1+y+2z.
\]

The relevant source actions are:

\[
\begin{array}{c|c|c|c}
\text{source candidate/action}&I&b_I&
\text{nontrivial complement forms}\\ \hline
v(x_1)&\{1\}&x_1&x_1+2y,\ x_1+y+2z\\
v(x_1+y)&\{1,2\}&x_1+y&x_1+y+2z\\
v(x_1+z)&\{1,3\}&x_1+z&x_1+z+2y\\
v(y+z)&\{2,3\}&y+z&2x_1+y+z\\
v(x_1+y+z)&\{1,2,3\}&x_1+y+z&\text{none}\\
\text{rescue}&\{1\}&x_1&x_1+2y,\ x_1+y+2z\\
\text{above-}\mu\text{ fallback}&\{2\}&y&
2x_1+y,\ x_1+y+2z
\end{array}
\]

The full forms \(F_1,F_2,F_3\) must also be checked for every source action.

### 4.1. Full gates

The first-cube reserve gives
\[
F_1=2x_1<3x_1<\lambda_B
\]
and, since \(y\le x_1\),
\[
F_2=x_1+2y\le3x_1<\lambda_B.
\]

No inference from \(3x_1\) is made for \(F_3\). Its source licence is obtained as follows:

1. In the robust low-third region, the explicitly stated robust full envelope licenses \(F_3\).
2. In inherited or ordinary source regions, the actual retained full-support premise licenses \(F_3\).
3. For the adopted third pair \(I=\{2,3\}\), put \(b=y+z<x_1\). Then
   \[
   F_3=x_1+y+2z=x_1+b+z\le x_1+2b<3x_1<\lambda_B.
   \]
   The stated old third cube is even stronger:
   \[
   x_1+b+2z\le x_1+2b<3x_1.
   \]
4. For a first-slot-only history, one uses the source prefix at which \(F_3\) is genuinely licensed and thereafter retains that odd cube. One does not replace this by the unsupported claim \(x_1+y+2z\le3x_1\).

Thus the only expression not supplied by the first cube is discharged by the stated robust/full-support or retained-cube licence.

### 4.2. Leading and singleton selectors

For \(I=\{1\}\),
\[
G_I=\max(F_2,F_3).
\]
For \(I=\{1,2\}\),
\[
G_I=F_3.
\]
Thus both are licensed by the full-support gates above.

For \(I=\{1,3\}\),
\[
G_I=x_1+z+2y.
\]
This is exactly the nonleading source pair
\[
(s,r)=(x_1+z,y),
\]
so §3.2 gives
\[
G_I<\lambda_B<\ell.
\]

For \(I=\{2,3\}\),
\[
G_I=2x_1+y+z.
\]
When this is the ordinary nonleading branch, it is the second C2 pair
\[
(s,r)=(y+z,x_1),
\]
and §3.2 applies. When it is the specially adopted third pair, the source gives
\[
2x_1+y+z=2x_1+b<3x_1<\lambda_B.
\]

For \(I=\{1,2,3\}\), there is no complement gate; only the full gates remain.

### 4.3. Rescue selector

The rescue action is \(I=\{1\}\), so its complement gates are again
\[
F_2,\qquad F_3.
\]
They come from the retained full-support licence. The rescue condition supplies the upper cap
\[
\ell<\inf_BA_1\le v(x_1).
\]
No new selector or cap is introduced.

### 4.4. Above-\(\mu\) fallback

For the adopted fallback \(I=\{2\}\), with
\[
\mu<x_1<\rho_0,\qquad 2v(x_1)-1<y<x_1,
\]
the first complement gate is
\[
2x_1+y<3x_1<\lambda_B.
\]
The other complement gate is
\[
x_1+y+2z=F_3,
\]
which is licensed by the actual retained full-support premise. Likewise, \(F_1\) and \(F_2\) follow from the first-cube reserve, while \(F_3\) is not inferred from it.

The source condition also gives
\[
v(y)>v(x_1),
\]
and the adopted source action supplies the finite positive upper-cap margin
\[
\lambda<\ell<v(y).
\]
Thus the fallback has both its gates and its upper cap from the same frozen source prefix.

### 4.5. Inherited and later active actions

If a nonleading branch is everywhere dominated, the source uses its baseline action and the old inherited selector. Its gates are precisely the finite compact-prefix licences from Review24. No new selector is chosen.

At every later ordinary active selected change, the source premise is evaluated on the entire retained prefix:
\[
\max\left(\frac12,G_{\mathrm{full}},G_I\right)<\lambda<v(b_I).
\]
Consequently, all earlier full cubes and every earlier slot that is unselected under the final selector are re-licensed at that active prefix. This also covers ranks \(4,5,6,8\) and inherited regions. No coarse or fine box can restore \(x_1=\rho_0\), because survival requires the closed upper endpoint to be at most \(\rho_0-4e\).

There is therefore no unlicensed basic-third case under the stated premises. If a purported policy omitted the retained full-support licence for \(F_3\), its first failure would be at the singleton/leading/fallback rows above; such a policy is outside the stated Review24-admissible class.

## 5. Finite margins and transfer to all descendants

Fix one frozen source history and its last active selected prefix. Let \(t^0\) denote its source-admissible ordered endpoint vector. The source gives a fixed admissible cap
\[
\ell>\lambda
\]
below the actual upper licence. For the basic source case this may be the prescribed \(\lambda+e/4\); for an ordinary active change choose
\[
\ell=\lambda+\varepsilon
\]
with \(\varepsilon>0\) sufficiently small.

Because there are finitely many strict gates, there is a positive number
\[
\delta_{\mathrm{gate}}
=
\min_L\bigl(\ell-L(t^0)\bigr)>0,
\]
where \(L\) ranges over all strict full, selected-complement, and retained odd-cube forms required at the frozen prefix. Let
\[
\delta_v=v(b_I^0)-\ell>0.
\]
Taking the minimum over the finite policy gives uniform positive constants if desired.

Let \(t^+\) be the ordered upper endpoints of a fine descendant refining the frozen history, with
\[
|t_i^+-t_i^0|\le\tau.
\]
For a full form,
\[
\left|
S_{j-1}(t^+)+2t_j^+
-\bigl(S_{j-1}(t^0)+2t_j^0\bigr)
\right|
\le(j+1)\tau
\le(J+2)\tau.
\]
For a selected-complement form, the selected sum, earlier unselected sum, and two copies of the current coordinate give
\[
\left|G_I(t^+)-G_I(t^0)\right|
\le(J+2)\tau.
\]
For the selected sum,
\[
|b_I^+-b_I^0|\le |I|\tau.
\]
Since the two slopes of \(v\) have absolute value at most \(3/2\),
\[
|v(b_I^+)-v(b_I^0)|
\le\frac32|I|\tau.
\]

Choose \(\tau\) so that
\[
(J+2)\tau<\frac{\delta_{\mathrm{gate}}}{2}
\]
and
\[
\frac32|I|\tau<\frac{\delta_v}{2}.
\]
Then every strict source gate remains strict at the ordered upper endpoints, and
\[
\ell<v(b_I^+).
\]

For a final even rank, the source test is nonstrict at the lower corner:
\[
L(t^-)\le\lambda.
\]
The upper-corner form satisfies
\[
L(t^+)\le L(t^-)+(J+2)\tau
\le\lambda+(J+2)\tau
<\lambda+\varepsilon
=\ell.
\]
Thus the buffer \(\ell-\lambda\) absorbs the even-rank endpoint perturbation. For an odd rank, the source upper-corner test is strict and is included in \(\delta_{\mathrm{gate}}\).

These are closed-box analytic inequalities. They do not assert that an arithmetic tuple exists inside an even fine box. Hence the transfer applies to all descendant ranks through \(J\), including empty fine boxes.

Historical odd cubes remain attached to their source-licensed cap. At a later active change, the new source premise \(G_{\mathrm{full}}<\lambda\) re-licenses every retained full cube on the enlarged prefix. After the last active prefix, its \(\lambda\) and the fixed \(\ell>\lambda\) above are used.

## 6. Upper-endpoint exponent bounds

Fix one transferred history and write
\[
b=b_I^+,\qquad
\delta=v(b)-\ell>0.
\]
Because the source history set is finite and \(\tau\) was chosen uniformly, \(\delta\) has a positive uniform lower bound.

For every complete \(x,N,U\) in the stated range, put
\[
q_0=\log_xN,\qquad
\alpha\ge q_0,\qquad
\alpha\le1+K_\alpha\kappa
\]
for the fixed constant implicit in \(\alpha=1+O(\kappa)\). For sufficiently large \(x\),
\[
1-\kappa\le q_0\le1+\kappa.
\]
The lower bound follows from \(c_0x\le N\); the upper bound is \(N\le x^{1+\kappa}\).

Set
\[
T=q_0\ell+2\zeta,\qquad
g=\frac7{32}.
\]
Since
\[
\frac12<\ell<\Lambda<\frac58,
\]
choosing \(\kappa,\zeta\) sufficiently small gives
\[
\frac12<T<\frac58.
\]
Also
\[
A=Ux^{-\zeta}
\]
satisfies
\[
x^\zeta\le A\le x^{1/3-\zeta/2}.
\]
Finally,
\[
D=x^{T-2\zeta}=x^{q_0\ell}.
\]

Define
\[
B=x^{q_0b}.
\]
We prove
\[
x^{v_0}\le B\le x^{u_0},
\]
where
\[
v_0=2T-1
\]
and
\[
u_0=
\min\left\{
\frac{2-(2+2g)T}{3-4g},
\frac{2-2T-\alpha g}{3}
\right\}.
\]

### 6.1. The exact envelope comparison

Define
\[
h_0(b)=b-(2v(b)-1).
\]
For \(b\le\mu\),
\[
2v(b)-1=b,
\]
so \(h_0(b)=0\). For \(b\ge\mu\),
\[
2v(b)-1=\frac{25}{32}-3b,
\]
so
\[
h_0(b)=4b-\frac{25}{32}\ge0.
\]

For the first upper constraint, put
\[
L(b)=\frac{32-34b}{39}.
\]
If \(b\le\mu\), then
\[
L(b)-v(b)
=\frac{25-107b}{78}
\ge\frac{25-107\mu}{78}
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
Thus
\[
L(b)-v(b)\ge\frac{175}{3328}
\]
for every \(b\ge0\).

Since
\[
3-4g=\frac{17}{8},
\qquad
2+2g=\frac{39}{16},
\]
define
\[
h_1(b)
=
2-\frac{17}{8}b-\frac{39}{16}v(b).
\]
The preceding comparison gives
\[
h_1(b)
\ge
\frac{39}{16}\cdot\frac{175}{3328}
=\frac{525}{4096}>0.
\]

For the second upper constraint define
\[
h_2(b)=2-\bigl(3b+2v(b)+g\bigr).
\]
For \(b\le\mu\),
\[
h_2(b)=\frac{25}{32}-4b\ge0,
\]
while for \(b\ge\mu\),
\[
h_2(b)=0.
\]

### 6.2. Lower bound

Using \(v(b)=\ell+\delta\),
\[
\begin{aligned}
q_0b-v_0
&=q_0b-2(q_0\ell+2\zeta)+1\\
&=q_0h_0(b)+2q_0\delta+1-q_0-4\zeta.
\end{aligned}
\]
Therefore
\[
q_0b-v_0
\ge
2(1-\kappa)\delta-\kappa-4\zeta.
\]
This is positive when
\[
2(1-\kappa)\delta>\kappa+4\zeta.
\]

### 6.3. First upper bound

The deficit in
\[
(3-4g)q_0b+(2+2g)T\le2
\]
is
\[
\begin{aligned}
E_1
&=2-(3-4g)q_0b-(2+2g)(q_0\ell+2\zeta)\\
&=2(1-q_0)+q_0h_1(b)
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
-\frac{39}{8}\zeta>0
\]
for sufficiently small \(\kappa,\zeta\).

### 6.4. Second upper bound

The deficit in
\[
3q_0b+2T+\alpha g\le2
\]
is
\[
\begin{aligned}
E_2
&=2-3q_0b-2(q_0\ell+2\zeta)-\alpha g\\
&=2(1-q_0)+q_0h_2(b)+2q_0\delta
+g(q_0-\alpha)-4\zeta.
\end{aligned}
\]
Since
\[
0\le\alpha-q_0\le(K_\alpha+1)\kappa,
\]
we obtain
\[
E_2
\ge
2(1-\kappa)\delta
-\bigl(2+g(K_\alpha+1)\bigr)\kappa
-4\zeta>0
\]
for sufficiently small \(\kappa,\zeta\).

Thus both upper constraints hold, and
\[
x^{v_0}\le B\le x^{u_0}.
\]

## 7. Exact endpoint lists and two-capacity packing

Let the actual ordered upper endpoints through the retained rank be
\[
P_j=N^{t_j^+}=x^{q_0t_j^+}.
\]
Let \(I\) be the frozen selected set, and put
\[
B=\prod_{i\in I}P_i=x^{q_0b_I^+}.
\]

### 7.1. Two-capacity lemma

Let \(r_1\ge\cdots\ge r_m\ge1\), and let initial capacities be \(P,Q\ge1\). Suppose
\[
r_k^2\le P_{k-1}Q_{k-1}
\]
before the \(k\)-th insertion. Then at least one remaining capacity is at least \(r_k\); otherwise both would be \(<r_k\), contradicting the displayed inequality. Assign \(r_k\) to such a capacity and divide that capacity by \(r_k\). Both capacities remain at least \(1\), and
\[
P_kQ_k=\frac{P_{k-1}Q_{k-1}}{r_k}.
\]
Induction gives products bounded by \(P,Q\). Equivalently,
\[
r_k^2\prod_{i<k}r_i\le PQ
\]
is the required insertion condition.

The assignment can be made deterministic, for example by assigning to the first capacity whenever it can hold the factor and otherwise to the second. It depends only on the ordered endpoint list and capacities, never on an underlying tuple or discrepancy.

### 7.2. Case \(C\ge1\)

Set
\[
C=\frac{D}{AB}\ge1.
\]
Fix group 2 to be the selected group, whose endpoint product is exactly \(B\). The remaining insertion list is precisely the descending subsequence
\[
r_k=P_{j_k},\qquad
\{j_1,\ldots,j_s\}=\{1,\ldots,m\}\setminus I.
\]
For \(j=j_k\), the transferred selected-complement gate is
\[
b_I^+
+\sum_{\substack{i<j\\i\notin I}}t_i^+
+2t_j^+
\le\ell.
\]
Multiplying by \(q_0\) in the exponent gives
\[
B
\left(\prod_{\substack{i<j\\i\notin I}}P_i\right)
P_j^2
\le x^{q_0\ell}
=D.
\]
Since the earlier unselected factors are exactly
\[
\prod_{i<k}r_i,
\]
this becomes
\[
r_k^2\prod_{i<k}r_i
\le\frac DB
=AC.
\]
The two-capacity lemma therefore assigns the unselected slots greedily to capacities \(A,C\), giving endpoint-product bounds
\[
B_1\le A,\qquad B_2\le B,\qquad B_3\le C.
\]
No independently preassigned colors for groups \(1\) and \(3\) are needed.

### 7.3. Case \(C<1\)

Now
\[
C=\frac{D}{AB}<1.
\]
The insertion list is all actual slots
\[
r_k=P_k
\]
in descending order. The transferred full gate at slot \(j\) is
\[
\sum_{i<j}t_i^++2t_j^+\le\ell.
\]
Therefore
\[
\left(\prod_{i<j}P_i\right)P_j^2
\le x^{q_0\ell}
=D,
\]
or
\[
r_j^2\prod_{i<j}r_i\le D.
\]
Use capacities
\[
A,\qquad \frac DA,
\]
whose product is \(D\). The lemma gives
\[
B_1\le A,\qquad B_2\le\frac DA,\qquad B_3=1.
\]

The remaining required capacity comparisons are immediate. Since
\[
A\le x^{1/3-\zeta/2},
\qquad
D>x^{1/2-2\zeta},
\]
we have
\[
\frac DA>x^{1/6-3\zeta/2}>1
\]
for \(\zeta<1/9\). Also
\[
C<1
\iff
\frac DA<B.
\]
Thus both capacities are legal, and the full list—not a source-table substitute—is packed.

## 8. The three pre-\(\beta\) monomials

Write
\[
a=\log_xA,\qquad
d=\log_xD=T-2\zeta,\qquad
b_x=\log_xB.
\]
Then
\[
\zeta\le a\le\frac13-\frac{\zeta}{2},
\qquad
d<\frac58-2\zeta.
\]

### 8.1. Case \(C\ge1\)

Using
\[
B_1\le A,\qquad B_2\le B,\qquad B_3\le\frac{D}{AB},
\]
the first monomial satisfies
\[
A^2B_2B_3^2
\le
A^2B\left(\frac{D}{AB}\right)^2
=\frac{D^2}{B}.
\]
Since \(b_x\ge2T-1\),
\[
2d-b_x
\le2(T-2\zeta)-(2T-1)
=1-4\zeta.
\]
Hence
\[
A^2B_2B_3^2\le x^{1-4\zeta}.
\]

For the second monomial, \(N^g\le x^{\alpha g}\), so
\[
\begin{aligned}
N^gAB_1B_2^5B_3^2
&\le
x^{\alpha g}A^2B^5
\left(\frac{D}{AB}\right)^2\\
&=x^{\alpha g}D^2B^3.
\end{aligned}
\]
The second upper constraint gives
\[
3b_x+2T+\alpha g\le2,
\]
and hence
\[
\alpha g+2d+3b_x
\le2-4\zeta.
\]
Therefore
\[
N^gAB_1B_2^5B_3^2
\le x^{2-4\zeta}.
\]

For the third monomial,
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
(3-4g)b_x+(2+2g)T\le2,
\]
so
\[
(2+2g)d+(3-4g)b_x
\le2-(4+4g)\zeta.
\]
Thus
\[
A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}
\le x^{2-(4+4g)\zeta}.
\]

### 8.2. Case \(C<1\)

Now
\[
B_1\le A,\qquad B_2\le\frac DA,\qquad B_3=1.
\]
Therefore
\[
A^2B_2B_3^2\le AD.
\]
Using the bounds on \(a,d\),
\[
a+d
<
\frac13-\frac{\zeta}{2}
+\frac58-2\zeta
=\frac{23}{24}-\frac{5\zeta}{2}.
\]
Hence
\[
A^2B_2B_3^2
\le x^{23/24-5\zeta/2}.
\]

For the second monomial,
\[
N^gAB_1B_2^5B_3^2
\le x^{\alpha g}\frac{D^5}{A^3}.
\]
Since \(C<1\),
\[
d-a-b_x<0,
\qquad a>d-b_x.
\]
Thus
\[
5d-3a<5d-3(d-b_x)=2d+3b_x.
\]
Consequently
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
Since \(3-4g=17/8>0\) and \(a>d-b_x\),
\[
(5-2g)d-(3-4g)a
<
(2+2g)d+(3-4g)b_x.
\]
The first upper constraint therefore gives
\[
A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}
\le x^{2-(4+4g)\zeta}.
\]

The exponents actually obtained are
\[
\begin{array}{c|c|c|c}
& A^2B_2B_3^2
&N^gAB_1B_2^5B_3^2
&A^{1+2g}B_1B_2^{5-2g}B_3^{2+2g}\\ \hline
C\ge1
&1-4\zeta
&2-4\zeta
&2-(4+4g)\zeta\\[1mm]
C<1
&\frac{23}{24}-\frac52\zeta
&2-4\zeta
&2-(4+4g)\zeta.
\end{array}
\]

## 9. Dyadic endpoint factors, group-3 inflation, and final inequalities

Let the dyadic endpoint multipliers attached to the three endpoint groups be
\[
E_1,\qquad E_2,\qquad E_3.
\]
Because there are at most \(J\) slots and the source endpoint convention has a fixed finite binary rounding bound, there is a finite fixed \(K_{\mathrm{dy}}\) such that
\[
E_i\le2^{K_{\mathrm{dy}}}.
\]
This bound is uniform even if the greedy assignment changes with \(U\): every group contains at most \(J\) slot factors, each bounded by the fixed source convention. Choose \(x\) sufficiently large that
\[
K_{\mathrm{dy}}\log_x2<\frac{\sigma}{100}.
\]
Then
\[
\Delta_1=\log_xE_1<\frac{\sigma}{10},
\]
\[
\Delta_2=\log_x(E_2E_3^2)<\frac{\sigma}{10},
\]
\[
\Delta_3=\log_x(E_1E_2^5E_3^2)<\frac{\sigma}{10},
\]
and, because
\[
(1+2g)+(5-2g)+(2+2g)=8+2g=\frac{135}{16},
\]
also
\[
\Delta_4
=\log_x\!\left(
E_1^{1+2g}E_2^{5-2g}E_3^{2+2g}
\right)
<\frac{\sigma}{10}.
\]
Thus no individual numerical dyadic constants are required.

Multiply only group 3 by
\[
N^{\ell_\beta}=x^{q_0\ell_\beta}.
\]
Choose the parameters so that
\[
q_0\ell_\beta<\frac{\zeta}{100}.
\]
Then
\[
Q_1\le E_1B_1,\qquad
Q_2\le E_2B_2,\qquad
Q_3\le E_3B_3N^{\ell_\beta}.
\]
Empty or point-mass groups are retained as unit products. The exponent
\[
5-2g=5-\frac7{16}=\frac{73}{16}>0
\]
is positive, so the \(Q_2\)-power estimates remain monotone.

Since \(U=Ax^\zeta\),
\[
Q_1\le E_1A
=E_1Ux^{-\zeta}
<Ux^{-\sigma}.
\]

For the second final inequality, in the \(C\ge1\) case,
\[
\begin{aligned}
\log_x(U^2Q_2Q_3^2)
&\le
1-4\zeta+2\zeta
+2q_0\ell_\beta+\Delta_2\\
&<
1-2\zeta+\frac{\zeta}{50}+\frac{\sigma}{10}\\
&<1-8\sigma.
\end{aligned}
\]
In the \(C<1\) case,
\[
\begin{aligned}
\log_x(U^2Q_2Q_3^2)
&\le
\frac{23}{24}-\frac{5\zeta}{2}
+2\zeta+2q_0\ell_\beta+\Delta_2\\
&<
\frac{23}{24}-\frac{\zeta}{2}
+\frac{\zeta}{50}+\frac{\sigma}{10}\\
&<1-8\sigma,
\end{aligned}
\]
where \(\zeta<1/36\) suffices.

For the third final inequality,
\[
\begin{aligned}
\log_x(N^gUQ_1Q_2^5Q_3^2)
&\le
2-4\zeta+\zeta
+2q_0\ell_\beta+\Delta_3\\
&<
2-3\zeta+\frac{\zeta}{50}+\frac{\sigma}{10}\\
&<2-15\sigma.
\end{aligned}
\]

Finally,
\[
4+4g-(1+2g)=3+2g=\frac{55}{16},
\qquad
2+2g=\frac{39}{16}.
\]
Therefore
\[
\begin{aligned}
\log_x\!\left(
U^{1+2g}Q_1Q_2^{5-2g}Q_3^{2+2g}
\right)
&\le
2-(4+4g)\zeta+(1+2g)\zeta\\
&\qquad +(2+2g)q_0\ell_\beta+\Delta_4\\
&<
2-\frac{55}{16}\zeta
+\frac{39}{1600}\zeta
+\frac{\sigma}{10}\\
&<2-15\sigma.
\end{aligned}
\]

Thus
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

## 10. Noncircular compatible parameter order

The choices can be made in the following order.

1. Choose \(e,\chi\) from the analytic source reserves, and freeze the finite coarse policy, selectors, physical caps, and outer prime cutoff \(a_*>0\).

2. Take the positive minimum of all finite strict source margins. Choose the fixed source-admissible \(\ell\) for each frozen history, with
   \[
   \lambda<\ell<v(b_I).
   \]
   No choice here depends on \(U\).

3. Choose \(\zeta>0\) sufficiently small that
   \[
   \zeta<\min\left\{\frac e{1000},\frac1{36},\frac1{9}\right\},
   \]
   and so small that the source-margin inequalities in §6 admit a later positive \(\kappa\). Set
   \[
   \sigma=\frac{\zeta}{2000}.
   \]

4. Fix the allowed reference \(\nu_0>0\). Choose \(\eta>0\) and the fixed group-3 parameters so that
   \[
   \beta\ell_\beta=\nu_0\eta,
   \qquad
   \omega=\nu_0\eta^2,
   \]
   and
   \[
   \ell_\beta<\frac{\zeta}{200}.
   \]
   Since eventually \(q_0<2\), this implies
   \[
   q_0\ell_\beta<\frac{\zeta}{100}.
   \]

5. Choose an integer
   \[
   J>\frac{\Theta}{\omega}+2.
   \]
   This fixes \(J\) before any logarithmic, Fourier, or divisor moment order is chosen. In particular, \(J\) is not replaced by \(20\); the first-twenty construction counts valuations.

6. Choose the fine tolerance \(\tau>0\) so that
   \[
   (J+2)\tau<
   \min\left\{
   \frac{\delta_{\mathrm{gate}}}{2},
   \frac{\sigma}{100}
   \right\},
   \]
   and
   \[
   \frac32J\tau<\frac{\delta_v}{2}.
   \]
   This also preserves the selected-sum upper cap.

7. Fix all logarithmic, Fourier, and divisor moment orders after \(J\), obtaining a fixed constant \(K_{\mathrm{mom}}\).

8. Choose
   \[
   \kappa\le
   \min\left\{
   \kappa_*,
   \frac{\sigma}{200},
   \frac1{2K_{\mathrm{mom}}}
   \right\},
   \]
   where \(\kappa_*\) also enforces the \(T\)-range, the \(\alpha=1+O(\kappa)\) reserve, and the three exponent-deficit inequalities in §6.

9. Choose
   \[
   \kappa_0<
   \min\left\{
   \omega,\,
   \frac{\kappa}{4(1+\kappa)},\,
   \frac1{1199}
   \right\}.
   \]
   The last bound is exactly equivalent to
   \[
   \frac{0.599}{1-\kappa_0}<\frac{1199}{2000},
   \]
   because
   \[
   \frac{599}{1000(1-\kappa_0)}
   <\frac{1199}{2000}
   \iff
   \kappa_0<\frac1{1199}.
   \]

10. Finally choose the lower threshold for \(x\) so that:
    - \(c_0x\le N\) gives \(q_0\ge1-\kappa\);
    - all dyadic losses satisfy §9;
    - every fixed logarithmic, Fourier, and divisor loss chosen after \(J\) is below its assigned fraction of \(\sigma\).

This order is noncircular. The physical selector, \(\ell\), coarse coefficient, and \(a_*\) are frozen before \(U\) is considered. The endpoint greedy allocation may vary with the capacities \(A,D/A\) or \(A,C\), but it is deterministic and never inspects an underlying tuple or discrepancy.

## 11. High-rank boundary and conclusion

The common presieve boundary is
\[
w=N^\omega.
\]
Use the actual source boundary convention. If the prime at \(w\) is excluded, no slot is added. If it is retained or explicitly charged at the boundary, append its actual endpoint
\[
P=N^\omega
\]
to the ordered slot list. Its full or selected-complement gate is one of the stated closed-box boundary licences and is transferred by §5 exactly like every other slot. It is neither silently omitted nor assigned an invented color.

The resulting proof is uniform in every required
\[
U\in[x^{2\zeta},x^{1/3+\zeta/2}],
\]
and in every complete \(x,N\) in the stated range. It proves the selected endpoint packing and the four final dyadic inequalities while preserving the Review24 selectors and coefficient.

The scope ends here: selected unmarked charts only. No W initialization, full PP, density estimate, \(G(a)\), GRH input, Lean verification, or downstream signed-HB proof is claimed.

## Self-audit

- **Premises:** Only the stated finite Review24 source-prefix licences are imported. Finiteness is used solely to take positive minima; no numerical source table is demanded.
- **Initial source cases:** The full gates, singleton/leading selectors, both C2 pairs, rescue, fallback, adopted third pair, full triple, and inherited actions are all explicitly covered.
- **First versus third cube:** The proof never infers \(x_1+y+2z\le3x_1\) from the first-cube reserve. The first possible use of the separate \(F_3\) licence is in §4.1.
- **C2:** It is used in its closed-box uniform form, including the \(7\chi\) loss, not merely as an \(e\)-admission threshold.
- **Descendants:** Full, complement, selected-sum, odd-rank, and even-rank perturbations are bounded. Empty even fine boxes are handled analytically.
- **Capacity identities:** In \(C\ge1\), the insertion list is exactly the descending unselected complement; in \(C<1\), it is exactly all actual slots. No source slot table is substituted for these identities.
- **Grouping:** Group 2 is frozen only in \(C\ge1\). All other colors are defined by deterministic endpoint greedy allocation and do not depend on a tuple or discrepancy.
- **Exponent algebra:** The \(175/3328\) comparison, \(525/4096\) reserve, both upper constraints, and all six pre-\(\beta\) estimates were checked.
- **Dyadic factors:** A finite uniform bound is proved from the fixed endpoint convention and absorbed by the final \(x\)-threshold.
- **Inflation:** Only group 3 receives \(N^{\ell_\beta}\); unit groups are retained, and \(5-2g>0\).
- **Hierarchy:** The order is source margins \(\to\zeta,\sigma\to\eta,\omega,J\to\tau\to\) moments \(\to\kappa,\kappa_0\to x_0\), with no circular dependence.
- **Separation example:** Its unrelated replacement factors, violated second full gate, and reversed \(e,\zeta\) hierarchy independently invalidate it.
- **Scope:** No credit is taken for W, full PP, density, \(G(a)\), GRH, Lean, or the downstream signed-HB theorem.
