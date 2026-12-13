## Conditional medium-branch result

Fix one specified chart \(U,x\), its fixed licence, and one compact labelled piece on which all of the source’s whole-box tests are assumed to pass: the selected activation inequalities and positive reserve, the full and selected \(\ell_{\rm aux}\)-gates, the three-slot \(A/W\) branch and its initialization/full-square checks, the invoked endpoint \(p_3\le x^{u_0-v_0}\), the conditions \(v_0\le b_I\le u_0\), the greedy or \(W\)-capacity tests, the three monomial reserves, and the prescribed mesh, group-three small-\(\beta\) inflation, \(\kappa\), and trim. This is a per-box premise; none of it follows from the displayed cap inequality. No enclosing-box argument is used here, so no tag is reassigned.

Under that premise and the stated uniform medium estimate, the unmarked physical coefficient on this chart admits the required exact separation for every fixed finite Boolean combination of commensurate affine walls. The estimate below is conditional on the source’s auxiliary SW, divisor-bound, and fixed-polylog-variation hypotheses for \(\alpha,\beta\), and the smooth weights. It does not address the below-half or long branches.

### 1. Exact encoding of one wall

After clearing a fixed rational denominator, write a wall as
\[
c+\sum_{i\le J}k_i t_i<\lambda,\qquad k_i\in\mathbb Z,
\]
where \(c,\lambda\) may be arbitrary fixed reals. Equivalently,
\[
R(\mathbf p):=\prod_{i\le J}p_i^{k_i}
\quad\text{is compared with}\quad
T:=N^{\lambda-c}.
\]
The constant is never quantized.

Put
\[
K=\sum_i|k_i|,\qquad B=\frac{19}{96}K.
\]
Every reduced numerator and denominator of \(R\) is at most \(N^B\). Hence distinct represented rationals satisfy
\[
|\log R-\log R'|\gg N^{-3B}.
\]
This remains true when equal rational values arise from different raw tuples.

Choose, for large \(N\),
\[
H=\left\lceil N^{3B+2}\right\rceil,\qquad
L=\left\lceil N^{3B+4}\right\rceil ,
\]
with harmless enlargements for finitely many small \(N\). Define
\[
s(\mathbf p)=\sum_{i\le J}\left\lfloor Hk_i\log p_i\right\rfloor .
\]
For every tuple representing \(R\),
\[
H\log R-J<s(\mathbf p)\le H\log R.
\]
Thus equal products can have different rounded sums, but their complete score cluster has width at most \(J\). Distinct products have disjoint clusters because the inter-product log gap times \(H\) is at least \(N^2\), up to the fixed implicit constant. The range of \(s\) is \(O(HB\log N)\), so the choice of \(L\) prevents wraparound.

Sort the finitely many attainable rational products exactly and compare them with \(T\). If \(T\) is not attainable, place the cut between the two adjacent score clusters. If \(T=R_0\), place the strict cut immediately below the whole \(R_0\)-cluster and the non-strict cut immediately above it. Thus arbitrary closeness of \(T\) to an attainable value does not change \(H\) or \(L\); it only changes the externally chosen integer cut. Equality is also exact: the \(R_0\)-cluster contains at most \(J+1\) integer scores and can be expanded as a union of that many point intervals.

For an interval \(I\subset\mathbb Z/L\mathbb Z\), its exact cyclic Fourier expansion is
\[
1_I(s)=\sum_{h\bmod L}\widehat 1_I(h)e^{2\pi ihs/L},
\]
where
\[
|\widehat 1_I(0)|\le1,\qquad
|\widehat 1_I(h)|
 \le \frac{1}{L|1-e^{-2\pi ih/L}|}\quad(h\ne0).
\]
Consequently
\[
\sum_h|\widehat 1_I(h)|\ll\log L\ll\log N.
\]
There are \(L=N^{3B+O(1)}\) modes, the largest representative frequency is at most \(L/2\), and the effective logarithmic phase scale is at most \(H=N^{3B+2}\). These are polynomial, not polylogarithmic; the scalar Fourier norm is nevertheless polylogarithmic.

For a finite fixed family, choose a common polynomial \(L\). Products of wall expansions multiply characters, disjunctions use
\[
1_{A\cup B}=1-(1-1_A)(1-1_B),
\]
and equality clusters use point-interval expansions. Hence a fixed policy with \(B_0\) walls and finitely many order/equality projectors has
\[
\sum_\nu |c_\nu|\le (\log N)^{C_{\mathcal P}},
\]
where \(C_{\mathcal P}\) depends only on the fixed policy, not on \(N\) or on the threshold’s Diophantine distance.

### 2. Genuine three-group separation

For each raw provenance assignment and each group \(G_j\), define
\[
s_j(q_j)=
\sum_{\substack{i\in G_j\\p_i\mid q_j}}
\left\lfloor Hk_i\log p_i\right\rfloor .
\]
Unique factorization and the fixed raw assignment make this a function of the modulus \(q_j\) alone. Then
\[
e^{2\pi ihs/L}
=\prod_{j=1}^3
 e^{2\pi ih s_j(q_j)/L}.
\]
Thus every mode lands as three separate one-bounded modulus sequences
\[
\gamma_{h,j}(q_j)=e^{2\pi ih s_j(q_j)/L}.
\]
If a scalar \(c_\nu\) has modulus greater than one, normalize it into one group and retain \(|c_\nu|\) outside; its sign or complex phase remains one-bounded. Different raw assignments may use different labelled \(\gamma\)-sequences, so no occurrence tag is inferred from an unordered product.

Order comparisons are themselves commensurate walls. For example, \(p>q\) is the strict comparison \(p/q>1\), with integer vector \((1,-1)\), and therefore has the same exact Fourier construction.

For the mandatory equal-label test, let distinct \(p,q\) lie in one interval and be allocated to groups one and two. Here
\[
M=2!,\qquad M_1=M_2=1!,\qquad
\frac{M_1M_2M_3}{M}=\frac12.
\]
The raw terms must carry the order projectors:
\[
\frac12\Bigl(
1_{p>q}\,a_1(p)a_2(q)
+
1_{q>p}\,a_1(q)a_2(p)
\Bigr),
\]
with every other source factor understood. Each order indicator has an exact separated Fourier expansion. The factor \(1/2\) is retained; it is not silently replaced by \(1\). For a general repeated interval label, the analogous identity is the sum over raw permutations, with the unique decreasing permutation selected by pairwise order projectors, multiplied by the actual source factor \(\prod_jM_j/M\). Squarefreeness kills \(p=q\), and the \(N\)-coprimality factors remain attached to the physical moduli. No sorted tuple receives both raw orientations.

The construction is made for the unmarked coefficient. A marked claim would require the actual \(M_{\rm res}\), its tag multiplicities, and the corresponding provenance state table; these are not supplied here.

### 3. Source-use audit

The phases depend only on the relevant \(q_j\), the fixed wall, \(N,H,L\), and the fixed raw assignment. They do not depend on the other group moduli, the original \(n,m\), the source test \(W\), or progression outcomes. Although the effective phase exponent can be \(N^{3B+O(1)}\), this is harmless under the explicitly stated medium input: that input is uniform over arbitrary one-bounded modulus sequences. No derivative or Mellin-variation estimate is invoked.

No mode is placed into \(\alpha_n\), \(\beta_m\), or an original smooth test. Such a phase would have polynomial logarithmic variation and would not meet the source’s fixed-polylog-variation range; the construction deliberately avoids that route.

For each mode, the conditional input gives, on the same medium ranges and with \((q_j,N)=1\),
\[
\sum \gamma_{h,1}(q_1)\gamma_{h,2}(q_2)\gamma_{h,3}(q_3)
\Delta_{q_1q_2q_3}
\ll_A \frac{x}{(\log x)^A},
\]
uniformly in the sequences. This uniformity is invoked before summing modes. Choosing \(A=A'+C_{\mathcal P}\) absorbs the scalar norm, giving
\[
\boxed{\;
|\mathcal S_{\rm medium}|
\ll_{A',U,\text{chart},\mathcal P}
\frac{x}{(\log x)^{A'}}
\;}
\]
for every fixed \(A'>0\), assuming the chart’s usual \(\log x\asymp\log N\) relation; otherwise retain the source’s native logarithm. Constants depend on the fixed chart, licence, wall denominators, \(J,K\), Boolean policy, and stated analytic hypotheses, but not on the mode, cut, or threshold distance.

If the source removes repeated-prime/rough-collision terms from the analytic sum, its stated error must be multiplied by the Fourier norm:
\[
(\log N)^{C_{\mathcal P}}(N+D_*)N^{-\eta_0+o(1)}.
\]
The polylog factor is retained explicitly and may be absorbed into the existing \(N^{o(1)}\) only where the source permits.

The small-prime sign is attached before Fourier expansion: if the raw coefficient contains \(\beta^+\) or \(\beta^-\), the group-three factor remains that physical signed \(\beta\), and the Fourier roots multiply it. The divisor-bound \(\beta\) is not incorrectly declared one-bounded. The rank-zero mode is retained, and the unique \(p<w\)/rough decomposition is unchanged. Since the expansion is an exact identity of the fixed masked coefficient, the coefficient multiplying both the congruence term and the exact mean in \(\Delta_l\) is identical. No new odd-terminal deletion is made.

The floor operation is only an encoding; it does not round policy membership. Therefore no changed negative leaves or wall-strip terms arise. The finite-wall density estimate
\[
\varepsilon C_N/\log N+o(C_N/\log N)
\]
is not used and would not supply a discrepancy estimate if membership were changed.

### 4. Conclusions and remaining scope

* **Actual cubic gate on one licensed cell:**  
  \[
  S_{j-1}+3t_j<\lambda
  \]
  has vector \((1,\ldots,1,3,0,\ldots,0)\), so it qualifies. The tie case is handled by the complete equal-product score cluster. The exact medium estimate above follows conditionally.

* **Finite commensurate family:** The displayed full and selected \(\ell_{\rm aux}\)-gates have integer slopes; the activation bounds have slopes \(1/2\) and \(-3/2\); \(A=(1+t_1)/2\) and \(W=153/256-3t_3/8\) have rational slopes. After clearing fixed denominators, all qualify. The same holds for the displayed order comparisons. No claim is made for unspecified \(G_{\rm full}\), \(G_I\), or other policy walls.

* **Entire upper policy:** Not proved. The first decisive additional check is the actual finite policy/state table for every required box and branch: wall slopes and strictness, fixed licences, group partitions, whole-box \(A/W\) checks, the \(p_3\) endpoint, reserves, mesh/\(\kappa\)/trim choices, and marked \(M_{\rm res}\) data. Separate uniform estimates are still required for the below-half and long branches. The raw numerical 22-cell density is not authenticated.

This is a conditional medium-chart result only. It supplies no new numerical \(a\), no general irrational-slope theorem, no manuscript-wide policy verification, and no conditional-to-unconditional promotion.
