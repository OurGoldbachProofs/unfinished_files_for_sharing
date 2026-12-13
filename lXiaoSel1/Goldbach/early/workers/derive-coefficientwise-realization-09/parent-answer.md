## Verdict

Under the stated finite-affine and positive-reserve hypotheses, the proposed coefficient construction works. The key is to refine the logarithmic mesh cells by all branch-label and retained-domain walls. Then every retained odd vector lies in an inner cell, while even outer cells may add only positive coefficients. Thus no retained odd terminal leaf is deleted.

What is proved here is only the finite geometric construction and coefficientwise majorization. The weighted wall estimate, labelled analytic theorem, coefficient factorization, signed distribution estimate, and true numerical density remain conditional.

## 1. Exact finite branch/mesh cells

Let  
\[
\mathcal P_N=\{p:\ p\text{ prime},\ N^{\eta _0}\le p\le N^{\rho _0},\ p\nmid N\},
\qquad \rho _0=\frac{19}{96}.
\]
For a squarefree rough integer
\[
d=p_1\cdots p_r,\qquad p_1>\cdots>p_r,
\]
write
\[
x(d)=(t_1,\ldots,t_r),\qquad t_i=\frac{\log p_i}{\log N}.
\]
The strict order follows from distinct prime factors. Set \(x(1)\) to be the unique rank-zero point.

For each rank \(r\le J\), refine the finitely many original ancestor/branch regions into disjoint Boolean label atoms. If necessary, use the full membership vector of all original labels; this preserves every label and does not merge two identically described but differently labelled regions. Denote the resulting retained labelled domains by
\[
D_{r,\ell}\subseteq
\{ \eta _0\le t_r<\cdots<t_1\le\rho _0\}.
\]

Choose \(\delta>0\) as below and put
\[
K=\left\lceil\frac{\rho _0-\eta _0}{\delta}\right\rceil,\qquad
q_k=\eta _0+k\delta\ (0\le k<K),\qquad q_K=\rho _0.
\]
The coordinate walls are \(t_i=q_k\). Thus mesh endpoints, not merely open intervals, are included. If \(\eta _0\ge\rho _0\), the rough set is empty and only rank zero remains.

Let \(\mathcal F_r\) be the finite list of all affine forms defining:

1. the ambient endpoints and ordering:
   \[
   t_i-\eta _0,\quad \rho _0-t_i,\quad t_i-t_{i+1};
   \]
2. every retained-domain and label Boolean inequality;
3. the support walls \(\sum_i t_i=\theta\) and \(\sum_i t_i=.599\);
4. the mesh walls \(t_i-q_k\);
5. every endpoint and factorization condition listed below.

After removing identically zero forms, or recording them as constant Boolean truths, form the sign strata
\[
C_{\boldsymbol\sigma}
=
\bigcap_{f\in\mathcal F_r}
\{x:\operatorname{sgn}f(x)=\sigma_f\},
\]
intersected with the ambient rank-\(r\) region and with each disjoint label atom. Nonempty strata are convex relative-open polyhedral cells, possibly lower-dimensional. They are pairwise disjoint, cover the ambient region, and each lies in one coordinate mesh box. Coincident hyperplanes may be geometrically deduplicated, but their original form and label incidences are retained.

Every \(D_{r,\ell}\) is constant on each such cell, because all its defining affine forms were included. Consequently,
\[
C\cap D_{r,\ell}\ne\varnothing
\quad\Longrightarrow\quad
C\subseteq D_{r,\ell}.
\tag{1}
\]
This is the boundary-safe property missing from an unrefined inner-box approximation.

Repeated interval or branch labels are therefore treated as labelled occurrences, not collapsed into an unlabelled set. The later tensor input must use the given factorial/order/global-squarefree convention: factorials account for ordered presentations, the decreasing-order mask selects the unique prime ordering, and the global-squarefree mask excludes repeated prime factors. On the arithmetic side, a squarefree \(d\) still has one unique ordered representation, so repeated labels cannot create two values of \(a_N(d)\).

## 2. The finite affine endpoint walls

For a selected branch with cap \(\lambda\), the displayed source licence expands into the following finite strict affine conditions:
\[
\lambda-\frac12>0,
\]
\[
\lambda-\bigl(S_{j-1}+2t_j\bigr)>0
\qquad(1\le j\le r),
\]
and, for each relevant nonempty \(I\),
\[
\lambda-
\left(
b_I+\sum_{\substack{i<j\\i\notin I}}t_i+2t_j
\right)>0
\qquad(j\notin I),
\]
together with
\[
\frac{1+b_I}{2}-\lambda>0,
\qquad
\frac{57}{64}-\frac{3b_I}{2}-\lambda>0.
\]
These are exactly the walls arising from
\[
\max\{1/2,G_{\rm full},G_I\}<\lambda<v(b_I).
\]
The max over an empty set contributes no additional \(G_I\) form; the constant \(1/2\) condition remains.

For the separate three-slot branch, include the walls defining
\[
W=\Lambda_{\rm cap}-\frac{3t_3}{8},\qquad
A=\frac{1+t_1}{2},
\]
the two displayed alternatives
\[
A-\lambda_{\mathscr B}-\frac e2,\qquad
A-\lambda_{\mathscr B}-\frac{11e}{20},
\]
the corresponding \(\ell_{\rm aux}\) choices, the inequalities comparing \(\ell_{\rm aux}\) with the necessary support condition and with \(W\), and the other initialization-square form.

The excerpt does not print the “whole-box factorization conditions of Appendix \(\ref{app:coefficients}\)”. Therefore their affine forms cannot be enumerated from the supplied source. They must be included as a finite supplied set \(\mathcal F_{\rm fact}\). This is an actual limitation, not something that may be silently assumed.

## 3. Choice of \(\delta\) before \(N\)

Write every strict licence as \(f(x)>0\). The positive-reserve hypothesis gives, for each relevant branch and form,
\[
m_f:=\inf_{x\in\overline D_{r,\ell}}f(x)>0.
\]
For a nonconstant affine form put \(L_f=\|\nabla f\|_1\). Constants have \(L_f=0\). Since there are finitely many ranks, labels, subsets \(I\), caps, and factorization forms, choose \(\delta>0\), before \(N\), such that
\[
L_f\delta\le \frac{m_f}{2}
\]
for every licence form, and
\[
J\delta<\frac{.599-\theta}{2}.
\tag{2}
\]
The factorization reserve must be included in the same minimum. All forms and margins are fixed before \(N\), so this choice is independent of the primes.

Define an even outer cell by
\[
\overline C\cap D_{r,\ell}\ne\varnothing,
\]
and an odd inner cell by
\[
C\subseteq D_{r,\ell}.
\]
If an outer cell meets \(D_{r,\ell}\), choose \(x\in\overline C\cap D_{r,\ell}\). Every \(y\in\overline C\) lies in the same coordinate mesh box or on its boundary, so \(|y_i-x_i|\le\delta\). Hence
\[
f(y)\ge f(x)-L_f\delta\ge \frac{m_f}{2}>0.
\]
Also
\[
\sum_i y_i\le\sum_i x_i+r\delta
\le\theta+J\delta<.599.
\]
Thus every selected even outer cell, including its closure, satisfies the support bound and every supplied endpoint/factorization licence. Odd inner cells lie in the retained branch and inherit its reserve.

No generic placement of the mesh is needed: coincident affine walls are retained as labelled equality strata. If the analytic atom theorem additionally requires positive separation from equality walls or prime-order diagonals, that is an extra theorem hypothesis; the given labelled order convention is what is used here.

## 4. Definition and pointwise verification

Let \(\mathcal E_{r,\ell}^{\rm out}\) be the union of the even-rank outer cells and \(\mathcal O_{r,\ell}^{\rm in}\) the union of the odd-rank inner cells. Define
\[
a_N(d)=
\begin{cases}
+1,&r\ \text{even and }x(d)\in\mathcal E_{r,\ell}^{\rm out},\\
-1,&r\ \text{odd and }x(d)\in\mathcal O_{r,\ell}^{\rm in},\\
0,&\text{otherwise}.
\end{cases}
\tag{3}
\]
The label is the unique refined label of \(x(d)\). Rank zero is the unique even rank-zero cell, so
\[
a_N(1)=1.
\]

The coefficient is finite, squarefree, rough, supported on \((d,N)=1\), and satisfies \(|a_N(d)|\le1\). No arithmetic predicate beyond primality, strict prime order, global squarefreeness, and \(\gcd(d,N)=1\) has been introduced; the affine tests are the already-given policy masks.

Now verify \(a_N(d)\ge\lambda_N(d)\):

- **Rank zero:** \(\lambda_N(1)=1=a_N(1)\).
- **Even rank:** \(\lambda_N(d)\in\{0,1\}\). Every selected value is \(1\), and every unselected value is \(0\), so \(a_N(d)\ge\lambda_N(d)\).
- **Retained odd rank:** \(\lambda_N(d)=-1\). By (1), the unique labelled cell containing \(x(d)\) is contained in its retained domain, hence is inner. Thus \(a_N(d)=-1\). This includes every retained odd terminal leaf.
- **Excluded odd descendants:** their full ancestor/branch label is not a retained label. No inner cell with that label can contain them, so \(a_N(d)=0=\lambda_N(d)\).
- **Excluded even descendants:** an outer approximation may select them, but then \(a_N(d)=1>0=\lambda_N(d)\); otherwise both are zero.

Therefore
\[
a_N(d)\ge\lambda_N(d)
\tag{4}
\]
for every squarefree rough integer. If \(M_\lambda(n)\) and \(M_a(n)\) denote their finite divisor sums, then
\[
M_a(n)\ge M_\lambda(n)\ge
\mathbf 1_{(n,\prod_{p\in\mathcal P_N}p)=1}.
\]
Thus the rough-indicator majorant transfers coefficientwise. No first-exit identity is applied to \(a_N\).

## 5. What the source requires

The prefix-tree property is required for the **raw** policy \(\mathcal T\): emptiness, prefix closure, and odd first exits are the hypotheses of the First-exit Lemma. The displayed source does not state that the outer/inner approximation is itself prefix-closed. Its raw coefficient satisfies the lemma, and the approximated coefficient is handled by \(a_N\ge\lambda_N\). Hence prefix closure is not required after approximation for rough majorization.

The source nevertheless requires more than the conditional labelled atom input. The exact additional property is the **coefficient factorization required by Appendix \(\ref{app:coefficients}\)**, especially the whole-box three-slot conditions and auxiliary factorization cover. The source then attaches \(B^+\) to positive coefficients and \(B^-\) to negative coefficients and invokes unique small/rough factorization to obtain its full coefficient. None of that is established by the present construction, and this \(a_N\) is not asserted to equal the source’s previously named coefficient.

## 6. Later density premise and remaining conditions

Take as the explicit later premise
\[
V_N(w)\sum_d\frac{|a_N(d)-\lambda_N(d)|}{\varphi(d)}
\le
\varepsilon\frac{C_N}{\log N}
+o\!\left(\frac{C_N}{\log N}\right).
\tag{5}
\]
This prices the positive even outer-cell additions; there are no odd retained-leaf deletions to price.

Let
\[
D_N^{\rm rough}(c)
=
V_N(z_0)\sum_{d\ {\rm rough}}c(d)g_N(d).
\]
The source’s raw projection gives
\[
D_N^{\rm rough}(\lambda_N)
\le
\sum_{d\ {\rm full}}\lambda_N(d)g_N(d).
\tag{6}
\]
If the parent verifies that its actual density kernel is dominated by the weighted norm in (5), with the required relation between \(w\) and \(z_0\), then
\[
D_N^{\rm rough}(a_N)
\le D_N^{\rm rough}(\lambda_N)
+\varepsilon\frac{C_N}{\log N}
+o\!\left(\frac{C_N}{\log N}\right).
\]
Combining this with (6) gives the raw upper-density comparison. To pass to the source’s full factorized coefficient, the parent must additionally verify the \(B^\pm\) attachment, unique small/rough factorization, and the corresponding beta error. These steps are not present in the excerpt.

Still requiring verification are:

1. that the labelled regions exactly encode the raw prefix policy for every actual prime tuple;
2. the raw policy’s true numerical density and finite-savings estimates;
3. every omitted Appendix-\(\ref{app:coefficients}\) factorization condition;
4. the actual labelled atom/tensor theorem on every resulting atom, including masks and repeated-label conventions;
5. the same-coefficient signed estimate, moment order, complete-scale trim, and strict local inequalities;
6. the precise dual bound connecting the density functional to (5).

**Conditional conclusion.** The finite coefficient and its pointwise majorization are proved from the stated hypotheses. Any claim that it realizes the source’s full \(\rho_N^{\rm up}\), satisfies the signed analytic estimate, or supplies the parent’s numerical upper density remains conditional on (5), the conditional labelled theorem, and the missing source factorization and numerical verifications. No spectral or numerical cell validation was performed.
