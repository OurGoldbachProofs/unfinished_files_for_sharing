## Raw-side theorem

Let \(D_N^{\rm raw}(\pi)\) denote the raw count produced by a causal policy \(\pi\), normalized by \(C_N/\log N\) along even \(N\). I take as premises exactly the finite cell certificates, directed enclosures, strict physical tests, and compact-input Rosser convergence theorem stated in the question. No numerical integral is re-evaluated below.

The result is:

> For every \(u>0\), there is one finite causal buffered raw policy \(\pi_u\), chosen independently of \(N\), such that
> \[
> \limsup_{\substack{N\to\infty\\2\mid N}}
> D_N^{\rm raw}(\pi_u)\le E_{20}+u.
> \]

The separate physical compiler is not proved here.

---

## 1. Arithmetic target and the role of \(G_4\)

The definition
\[
E=U_0-\sum_{j=1}^{22}G_j,\qquad
E_{20}=E+G_{21}+G_{22}
\]
gives
\[
E_{20}=U_0-\sum_{j=1}^{20}G_j.
\]
Thus \(G_{21},G_{22}\) are used only to identify \(E_{20}\); they are not additional savings in the policy constructed here.

In particular, \(G_4\) occurs exactly once. If
\[
q=G_{21}+G_{22}
=\frac{279366614689654856703}
{39614081257132168796771975168},
\]
then
\[
E+G_4=E_{20}-q+G_4,
\]
and hence
\[
K-(E+G_4)-2u
=(K-E_{20}-2u)+q-G_4.
\]
The supplied inequalities give
\[
K-E_{20}-2u>8.947\cdot10^{-8}
\]
but
\[
K-(E+G_4)-2u<-0.00096271.
\]
Therefore replacing \(E_{20}\) by \(E+G_4\), or failing to retain \(G_4\), cannot prove the target. The two extra valuations do not compensate for omitting \(G_4\).

---

## 2. Finite-buffer and compact-approximation lemma

### 2.1 Affine slack lemma

Let \(P\) be a full-dimensional polytope and let \(\ell\) be affine.

- If \(\ell(v)\ge0\) at every vertex of \(P\), and \(\ell(v)>0\) at at least one vertex, then \(\ell>0\) on the relative interior of \(P\).
- If \(\ell(v)\le0\) at every vertex, then \(\ell\le0\) on \(P\).

Indeed, in the first case the zero set is a proper face, which is disjoint from the relative interior.

This applies directly to all reported vertex slacks. Since there are finitely many cells and finitely many affine gates, after trimming proper boundary faces one may choose a common positive buffer smaller than every positive slack.

### 2.2 Compact raw approximation

Consider a finite licensed rank-\(j\) cell \(P\) in the ordered chamber
\[
t_1>\cdots>t_j>0.
\]
Impose a positive cutoff \(t_j\ge\delta_P\). Ordering then gives
\[
t_i\ge\delta_P\qquad(1\le i\le j).
\]
The physical decompositions are finite halfspace polytopes, so after adding the certified residual and square buffers, the retained cell is compact.

The raw difference kernel is a finite combination of the literal Rosser factors and coordinate/residual factors. On a retained compact piece:

- every coordinate denominator is bounded by \(\delta_P^{-1}\);
- every certified positive affine residual is bounded away from zero;
- \(\bar F(s)=1/s\) on \(1<s\le3\) is bounded there;
- the clipped lower factor is zero for \(s\le2\);
- any logarithmic factor occurring in a finite directed enclosure is bounded on the compact piece.

Thus the retained kernels have an integrable absolute majorant. Dominated convergence, together with the supplied uniform compact-input theorem for ordinary raw Rosser densities, implies that compact subpieces can be chosen so that the omitted part of each directed gain is less than any prescribed positive number. No wall integral or new coefficient list is required.

At a finite union of clipping or tie faces, use the literal tie convention and retain only proper boundary strips. Such strips do not remove any positive-volume interior.

### 2.3 The fifth lower-parity threshold

There are two distinct thresholds here and they must not be conflated.

1. The Rosser lower-parity kernel is clipped at
   \[
   \bar f(s)=0\quad(s\le2).
   \]
   Its actual support starts at \(2^+\), not at \(1\) and not at \(3\). This is the reason the relevant full and complementary square tests contain \(2t_5\). At equality \(s=2\), the literal value is zero.

2. The physical fifth witnesses have the separate license
   \[
   t_5\ge\frac1{50}.
   \]
   Below that physical cutoff the inherited rule is retained. Thus no changed fifth self-membership term is placed in a \(t_5\downarrow0\) tail.

An odd fifth modification can change its own membership, but that signed term is included before freezing rank five. Its lower-parity factor vanishes on the own-cube side \(s\le2\), and its equality convention is fixed by the literal clipping. The finite boundary is harmless for the compact-input theorem.

---

## 3. Freezing the first-stop reference

Choose positive error budgets
\[
\eta_3,\eta_{\rm fb},\eta_1,\ldots,\eta_{20}>0
\]
whose sum, together with the small buffer losses below, is less than \(u\).

### 3.1 The improper third tail

For
\[
\rho_0=\frac{19}{96},
\]
the lost third-tail contribution at \(t_3<h\) is bounded by
\[
B_3(h)=
\frac{18h\left[
(\log(\rho_0/h))^2+2\log(\rho_0/h)+2
\right]}
{(\rho_0/2-h)^2}.
\]
For \(0<h<\rho_0/2\),
\[
B_3(h)\longrightarrow0\qquad(h\downarrow0),
\]
because \(h(\log(1/h))^2\to0\). Choose a rational \(h>0\) so small that
\[
B_3(h)<\eta_3/2.
\]

This \(h\) is chosen simultaneously over the finite list of projections of all later physical and eighth cells. It is fixed before any descendant rule is chosen.

On compact ordered prefixes, take the source third coarse rule. If its certified loss is
\[
4\varepsilon_3+6\chi,\qquad \chi<\varepsilon_3/10,
\]
and the \(W\)-box auxiliary-cover overshoot is at most \(\varepsilon_3\) in the worst of the two stated cases, choose \(\varepsilon_3\) so that
\[
4\varepsilon_3+6\chi+\varepsilon_3<\eta_3/2.
\]
Then the complete third correction is below \(\eta_3\).

The reference includes the whole-box \(W\) candidate. Below \(t_1=\mu\), it is
\[
L_3=\max\!\left(
V(t_1),V(t_1+t_2),V(t_1+t_3),V(t_2+t_3),V(S_3),W
\right).
\]
No pair or endpoint cap is activated merely because a pattern ID suggests it; only the reported true strict gates are used. The stated gate reserve \(3/256\) is included in the common positive buffer.

Fix the equality convention
\[
t_1=\mu\quad\hbox{belongs to the below-}\mu\hbox{ branch}.
\]
This is compatible with the \(G_4\) license \(t_1\le\mu\), while the fallback cells have \(t_1>\mu\).

### 3.2 The \(G_5,G_6\) fallbacks

The fallback pieces are installed as part of the frozen first-stop rule on their strict \(t_1>\mu\) domains.

For \(G_5\), retain
\[
a(x)<y<x,\qquad y\ge\frac3{16},
\]
with endpoint \(V(y)\).

For \(G_6\),
\[
a(x)<y+z<x,\qquad
z=\frac{(y+z)v}{2},\qquad
\frac59\le v<1,\qquad y<\frac3{16},
\]
with endpoint \(V(y+z)\). Since \(y,z>0\),
\[
v=\frac{2z}{y+z}.
\]
Therefore
\[
v\ge\frac59\iff 13z\ge5y,
\qquad
v<1\iff z<y.
\]
Thus the stated fallback region has a finite halfspace description after eliminating \(v\), so strict buffers can be chosen directly.

At \(y=3/16\), assign the equality to the \(G_5\) side, as indicated by \(y\ge3/16\); at \(v=1\), use the inherited rule. Trim proper switching faces. On every omitted strip, retain the actual source baseline and its old small-third limit. A positive last-coordinate cutoff makes each changed fallback piece compact.

The explicit \(B_3(h)\) estimate is not reused for these fallback or switching tails. Their omitted regions carry the inherited source rule, while their changed parts are controlled by the supplied directed enclosures and compact domination.

After these choices, \(\lambda_3\) is frozen.

---

## 4. Rank-four and rank-five joins

### 4.1 \(G_1\)

The \(3{,}699{,}127\) fourth-rank boxes have
\[
t_4>\frac3{200},\qquad
t_1<\frac{39}{200}<\mu.
\]
Choose a compact subpiece with
\[
t_4\ge\frac3{200}+\delta_1.
\]
Ordering then bounds all four coordinates away from zero. Buffers preserve the strict fourth-rank licenses. Outside the retained boxes use the inherited source rule.

The first-coordinate inequality separates these boxes from the \(G_5,G_6\) fallback branch.

### 4.2 \(G_2,G_3\)

Use exactly the witness-restricted fifth valuation:

- \(292{,}633\) original parent boxes with the best whole-parent value, including its complete 64-child sum;
- \(43{,}236\) additional coarse keys;
- \(1{,}720{,}184\) additional fine keys, projected to the coarse keys so that the adopted projection is disjoint.

No childwise replacement of a whole-parent valuation is made.

All changed fifth pieces have \(t_5\ge1/50\). After a positive buffer above that cutoff, ordering bounds all preceding coordinates away from zero. The old \(H_3\) history is retained.

The possible odd self-membership change is treated exactly as in §2.3: it is included in the signed fifth kernel, its \(\bar f\)-factor is zero through the Rosser threshold \(2\), and equality uses the literal clipped value. The physical \(t_5=1/50\) boundary is buffered separately.

The fifth rank is then frozen, including the certified chain
\[
\lambda_3\le\lambda_4\le\lambda_5\le R_5
\]
on retained paths.

---

## 5. The sixth-rank \(G_4\) action

The \(632{,}104\) sixth-dimensional boxes have
\[
r=t_6\ge\frac1{50},\qquad t_1\le\mu.
\]
They are separated from all 32 short physical sixth interiors, which satisfy
\[
r<\frac1{50}.
\]
Choose compatible buffers on the two sides. Ordering and the positive \(r\)-cutoff make the retained \(G_4\) pieces compact.

The old \(H_3,H_5<L_3\) margins are preserved by reducing the common \(\lambda_3\)-buffer if necessary. The original sixth node is retained.

On a licensed new-\(M\) piece, the saving integrand is exactly
\[
\Delta_4=(M-U_5)_+,
\]
with
\[
M>U_5\ge R_5.
\]
The positive part is taken before the signed vertex-Jensen estimate. This matters: Jensen is applied only on the finite positive affine pieces of the decomposition.

On an open inherited region where the chosen value is \(M=U_5\), one has
\[
(M-U_5)_+=0
\]
exactly. It is not replaced by a Jensen estimate of a signed quantity and is not counted as an additional gain. On the equality face use the inherited rule; on strict \(M>U_5\) pieces use a positive buffer.

The new ordinary upper subtree may change the later odd tests \(7,9,\ldots\), as stated. It does not change the already frozen rank-five stop decisions.

---

## 6. Physical sixth cells \(G_7\)–\(G_{14}\)

Write
\[
\epsilon_{\rm phys}=10^{-6},\quad
R_0=A(x),\quad
C=S_5+4r-\epsilon_{\rm phys},
\]
and
\[
A_{33}=A(x+r),\quad A_{34}=A(y+r),\quad
A_{50}=A(y+p+r),
\]
with the analogous \(D\)-values.

The identity
\[
H_5-S_6=(S_4+3p)-(S_4+p+r)=2p-r
\]
and \(p>r\) give
\[
H_5-S_6>r.
\]
Thus the stated sixth-side strictness is structural, not an inferred cap.

Whenever
\[
1<
\frac{L-S_j}{t_j}
\le
\frac{R-S_j}{t_j}
<
\frac{M-S_j}{t_j}
\le3,
\]
the directed saving is
\[
k_j(R,M)=
\frac{4\big((R-S_j)^{-1}-(M-S_j)^{-1}\big)}
{\prod_{i=1}^{6}t_i}.
\]
Because \(R<M\), this is positive. All full-square, complementary-square, and selected-tent licenses are affine on the finite decompositions, so the buffer lemma preserves them.

### 6.1 \(G_7,G_8\)

Use exactly the reported final valuations:

- \(G_7\): eleven cells, consisting of the six \(R_0\)-clips on masks \(33/34/50\), the two pair17–33 clips from
  \[
  R_{17}=D(x+p)>R_0,
  \]
  the pair12 clip from \(A(z+w)>R_0\), and the two ascending33 clips from \(R_0\).
- \(G_8\): the two descending33 clips from \(R_0\).

The clean tents satisfy \(C>A_{33}\) and have their reported failed-clip/active-branch gates. No additional clip is inferred from a mask label.

### 6.2 \(G_9,G_{10}\) and \(G_{11},G_{12}\)

For \(G_9/G_{10}\), use
\[
R_5=L_3=R_0,\qquad C>A_{33},\qquad
M=V(y+r)-\epsilon_{\rm phys}>
\max(R_0,D_{33}).
\]
The fixed clip \(C\) is unavailable, the earlier ascending33 branch is impossible, and an earlier descending33 branch is used only where its reported strict gate is actually active.

For \(G_{11}/G_{12}\), use
\[
R_0<C<A_{33},\qquad
M=V(y+r)-\epsilon_{\rm phys}\le C,
\]
together with the reported failures
\[
C>D_{33},\qquad C>V(y+r).
\]
These leave the old \(\lambda_5\le R_0\) on the specified upper and lower tent sides. No cap inferred from the pattern IDs is used.

### 6.3 \(G_{13}\)

For the 0693 part, add only
\[
k_6(R_0,D_{33})
\]
on the earlier 34 chart. The final \(M\) is unchanged because the earlier descending33 gate
\[
x+y+z+r+2w<D_{33}
\]
actually fails.

The other adopted pieces are exactly:

- the two 0698/1867 mask33 subcells;
- the four 0706 mask50 cells;
- the single 0702/1371 mask33 cell with
  \[
  D_{33}-\epsilon_{\rm phys}>
  \max(R_0,A_{34}).
  \]

For every old first-five subset value \(b\), the supplied dichotomy
\[
b\le x
\quad\text{or}\quad
b\ge\frac{25}{96}-\frac{x}{3}
\]
holds. Together with the lower \(C\)-predicates and the old subset branches, this rules out the old clipped masks and every prior 34 cap except the recorded 1371 comparison. Diagnostic full bounds are not counted.

Since
\[
A(v)-D(v)=2v-\frac{25}{64}=2(v-\mu),
\]
the active half changes at \(\mu\). On 0702/1371,
\[
x+r-\mu\in
\left[0,\frac{9997}{2000000}\right],
\]
so the named \(D_{33}\) half is indeed the active one. At equality \(x+r=\mu\), \(A_{33}=D_{33}\); use the literal equality and a proper buffer. The reported full/complement square slacks pass the affine interior test.

### 6.4 The exact \(G_{13}/G_{14}\) separation

Because \(R_0=A(x)\),
\[
\begin{aligned}
F
&=D(x+p)-R_0\\
&=\left(\frac{57}{64}-\frac32(x+p)\right)
 -\frac{1+x}{2}\\
&=\frac{25}{64}-2x-\frac32p.
\end{aligned}
\]

For \(G_{13}\), \(R_5=R_0\) and \(A(x+p)>R_0\). Since \(R_5\) includes the candidate \(V(x+p)\), having \(V(x+p)\le R_0\) forces
\[
D(x+p)\le R_0,
\]
i.e. \(F\le0\). The exact vertex maxima confirm this:

- on the two 0706/1355 charts:
  \[
  \max F=-\frac{204443}{4000000},
  \qquad
  \max F=-\frac{36911}{1000000};
  \]
- on the two 0698/1867 charts:
  \[
  \max F=0,
  \qquad
  \max F=-\frac{11389701}{1240000000}.
  \]

For \(G_{14}\), the true descending pair17 winner gives
\[
R_{17}=D(x+p)>R_0,
\]
hence \(F>0\) in the interiors. The exact slacks show that all vertex values are nonnegative and some are positive in every cell, so the affine slack lemma gives strict positivity in every relative interior.

The closed 1867 faces can share \(F=0\) vertices. Fix the source order \(G_{13}\) then \(G_{14}\), and use the following single tie rule:

- \(G_{14}\) is installed only on its strict interior with \(F>0\);
- \(F=0\) is not assigned to \(G_{14}\);
- it is assigned to \(G_{13}\) only if all other strict \(G_{13}\) licenses hold there, and otherwise to the inherited rule.

Trim only the resulting proper equality faces. No positive-volume cell is deleted and the adopted \(G_{13}/G_{14}\) order is not reversed.

### 6.5 \(G_{14}\) and the original 0723 cells

On the four physical 0712 cells,
\[
x+p-\mu\ge\frac1{1500000},
\]
so \(D(x+p)\) is strictly on its active side. Moreover,
\[
M=V(x+r)-\epsilon_{\rm phys}>R_{17},
\]
and \(M-R_{17}\) is affine on the selected half, nonnegative at all vertices, and positive at some vertex in each cell. Hence
\[
M-R_{17}>0
\]
on every interior. The ten reported full/complement square slacks satisfy the same affine criterion.

The original \(G_7\) pair17 cells require
\[
C\le A_{33}\quad\text{and}\quad C\le D_{33}.
\]
The \(G_{14}\) interiors require
\[
C>\min(A_{33},D_{33}).
\]
These conditions are incompatible. Therefore the original 0723 log valuations stand, and no adopted \(G_7\) value is deleted or reversed.

---

## 7. The 87 eighth cells \(G_{15}\)–\(G_{20}\)

The count is
\[
30+15+13+29=87.
\]
All 87 positive-volume interiors are retained.

The active-half identity
\[
V(v)=
\begin{cases}
A(v),&v<\mu,\\
A(v)=D(v),&v=\mu,\\
D(v),&v>\mu
\end{cases}
\]
explains the reported choices:

1. **Thirty cells:** \(d>\mu\), so
   \[
   R_6=L_3=B_3=D(d),
   \quad
   M=V(t_1+h)-\epsilon_{\rm phys}.
   \]

2. **Fifteen cells:** thirteen winner9 cells with
   \[
   R_6=A(e)>L_3,\qquad B_3=D(d),
   \]
   one cell with
   \[
   R_6=A(t_2+t_5+t_6),\qquad B_3=A(d),
   \]
   and one with
   \[
   R_6=D(t_2+t_5+t_6),\qquad B_3=A(t_1).
   \]

3. **Thirteen cells:** \(d,e<\mu\), so
   \[
   R_6=A(e),\qquad B_3=A(d).
   \]

4. **Twenty-nine cells:** \(d>\mu,e<\mu\), so
   \[
   R_6=A(e),\qquad B_3=A(t_1).
   \]
   They split as \(12+7+10\) according to the first failure of the previous sufficient \(D(d)\) test at \(j=3,5,7\). In each case all earlier \(H_i<D(d)\), the named \(H_j>D(d)\), and every relevant \(H_i<B_3\).

The strict conditions
\[
H_1,H_3,H_5,H_7<B_3,\qquad
M>R_6,\qquad
M-S_8<3h
\]
and all full/complement square and active-tent licenses hold on the interiors. Since
\[
h=t_8>\frac{53}{13824},
\]
ordering already gives a positive last-coordinate cutoff.

### 7.1 Actual eighth-parent support

For a retained eighth parent, the current history supplies
\[
\lambda_3\le\lambda_6^{\rm current}\le R_6,
\qquad
H_7<\lambda_3.
\]
Since \(H_7=S_6+3t_7\) and \(S_8=S_6+t_7+h\),
\[
\begin{aligned}
\lambda_6^{\rm current}-S_8
&>H_7-S_8\\
&=(S_6+3t_7)-(S_6+t_7+h)\\
&=2t_7-h.
\end{aligned}
\]
Ordering gives \(t_7>t_8=h\), hence
\[
2t_7-h>h.
\]
Therefore
\[
1<
\frac{\lambda_6^{\rm current}-S_8}{h}.
\]
Also
\[
M>R_6\ge\lambda_6^{\rm current},
\qquad
M-S_8<3h,
\]
so
\[
1<
\frac{\lambda_6^{\rm current}-S_8}{h}
<
\frac{M-S_8}{h}
<3.
\]
This is the required literal eighth-rank support.

### 7.2 Same-rank separation

The reported same-rank predicates give:

- strict \(L_3=R_6\) versus \(L_3<R_6\);
- distinct tent halves;
- complete old-subset assignments with a positive gap;
- the strict mask9 upper bound on both winner50 cells;
- the first-failure histories in the 29-cell family.

The numerical certificates have the expected combinatorial sizes:
\[
\binom{15}{2}=105,\qquad
\binom{13}{2}=78,\qquad
\binom{29}{2}=406,
\]
and
\[
13\cdot45=13(30+15),\qquad
29\cdot58=29(30+15+13).
\]
Together with the positive-volume decomposition of the 30-cell family, these give same-rank separation.

Disjointness of projections of different ranks is not required. These eighth cells improve the valuation of kernels already present in the current policy; they are not added as independent lower-rank integrals.

---

## 8. Causality and absence of retrospective restoration

Construct the final policy in rank order:

1. freeze the common third cap and the complete first-stop rule, including the \(G_5,G_6\) fallback pieces;
2. install the fourth-rank \(G_1\) pieces;
3. install and freeze the fifth-rank \(G_2,G_3\) pieces, including their certified self-membership term;
4. install the sixth-rank \(G_4\) and physical \(G_7\)–\(G_{14}\) actions in their source order;
5. install the eighth-rank \(G_{15}\)–\(G_{20}\) actions on their retained descendants.

At each rank, choose the buffer smaller than the minimum of the finitely many positive old/new slacks and then freeze the resulting \(\lambda_r\). A later rank may alter only descendants of an already retained prefix. It cannot alter an earlier stop indicator or an earlier \(\lambda_r\).

The two apparent exceptions are already accounted for:

- the odd fifth change can alter its own fifth membership, and that signed term is installed before freezing rank five;
- the new sixth upper subtree can alter the later odd tests \(7,9,\ldots\), which is precisely its stated function.

Neither can retrospectively restore a previously stopped lower-rank odd prefix. On every omitted tie, support, switching, or buffer strip, the policy reverts to the licensed inherited rule.

All choices are finite and depend only on \(u\) and the supplied finite data, not on \(N\). Hence the policy is frozen before the limiting argument.

---

## 9. Global raw bound

For each \(j=1,\ldots,20\), choose the compact buffered subpieces so that the directed gain retained by the policy is at least
\[
G_j-\eta_j.
\]
The third-tail and third-coarse losses are below \(\eta_3\). The fallback/switching losses are included in \(\eta_{\rm fb}\), and all compact-cell losses are included in the corresponding \(\eta_j\).

Because the union of all adopted cells and buffer faces is finite, these choices define one finite policy \(\pi_u\). The supplied compact-input theorem applies to every changed compact piece, while the unchanged source part retains its supplied raw valuation. Therefore
\[
\begin{aligned}
\limsup_{\substack{N\to\infty\\2\mid N}}
D_N^{\rm raw}(\pi_u)
&\le
U_0-\sum_{j=1}^{20}(G_j-\eta_j)
+\eta_3+\eta_{\rm fb}\\
&\le
U_0-\sum_{j=1}^{20}G_j+u\\
&=E_{20}+u.
\end{aligned}
\]

This is an existence proof; it does not require replaying any quadrature or producing a common numerical coefficient list.

---

## 10. Implication for the separate compiler

If, separately, the physical compiler theorem proves that this same policy loses at most another \(u\), then
\[
\limsup D_N^{\rm compiled}
\le E_{20}+2u.
\]
For the specified \(u\),
\[
K-E_{20}-2u>8.947\cdot10^{-8}>0,
\]
and consequently
\[
E_{20}+2u<K.
\]
That final implication is conditional on the separate compiler proof and is not asserted as part of this raw-side argument.

---

## Separate adversarial check

1. **Was \(G_4\) omitted or double-counted?**  
   No. \(E_{20}=U_0-\sum_{1}^{20}G_j\) contains \(G_4\) once. The supplied negative comparison for \(E+G_4\) confirms that omitting it is fatal.

2. **Were \(G_{21},G_{22}\) used as extra raw savings?**  
   No. They only convert the supplied \(E\) into \(E_{20}\). All 87 eighth interiors remain.

3. **Can \(G_4\) overlap the physical short-sixth actions?**  
   No. \(G_4\) has \(r\ge1/50\), while every selected physical short interior has \(r<1/50\).

4. **Can \(G_5,G_6\) overlap later below-\(\mu\) actions?**  
   No. They have \(t_1=x>\mu\); the later families have \(t_1<\mu\), and \(G_4\) has \(t_1\le\mu\).

5. **Was the fifth lower-parity threshold misidentified?**  
   No. The Rosser clipping threshold is exactly \(s=2\), with literal value zero at equality. The physical witness cutoff \(t_5=1/50\) is separate.

6. **Was the positive part in \(G_4\) taken after Jensen?**  
   No. It is taken first. Open inherited regions with \(M=U_5\) contribute exactly zero.

7. **Were \(G_9/G_{10}\) or \(G_{11}/G_{12}\) caps inferred from pattern IDs?**  
   No. Only the reported strict inactive/active tests are used.

8. **Does the 0693 part of \(G_{13}\) accidentally impose a descending33 cap?**  
   No. Its descending33 gate fails, so the final \(M\) is unchanged; only \(k_6(R_0,D_{33})\) is added.

9. **Do \(G_{13}\) and \(G_{14}\) overlap on the 1867 faces?**  
   Their interiors do not: \(F\le0\) on the \(G_{13}\) charts and \(F>0\) on \(G_{14}\) interiors. A single equality rule and proper-face trimming remove the shared closed-face ambiguity without reversing their adopted order.

10. **Does \(G_{14}\) erase either original 0723 valuation?**  
    No. The 0723 conditions imply \(C\le\min(A_{33},D_{33})\), while \(G_{14}\) requires the strict reverse inequality.

11. **Can an eighth cell be inactive despite its stated bounds?**  
    No. The chain
    \[
    \lambda_6^{\rm current}-S_8>2t_7-h>h
    \]
    gives the strict lower Rosser support, while \(M-S_8<3h\) gives the upper support.

12. **Can a later buffer restore a stopped odd prefix?**  
    No. Earlier rank values and stop indicators are frozen. The certified fifth self-change and the intended post-sixth changes at \(7,9,\ldots\) are installed at their own ranks, not retrospectively.

13. **Was the third-tail estimate improperly reused for fallback tails?**  
    No. The explicit \(B_3(h)\) estimate is used only for the common third correction. Fallback/switching strips revert to the source baseline and use their own directed compact approximations.

14. **Was the later physical compiler assumed?**  
    No. It is the only external conditional step.

---

## Ledger and decision

### Supplied finite facts
- Exact rational target, \(G_4\), and \(G_{21}+G_{22}\).
- Named convex-cell halfspaces and positive-volume decompositions.
- Directed integral enclosures and strict physical licenses.
- Counts of all adopted boxes and the 87 eighth cells.
- Exact vertex slacks for \(F\), \(M-R_{17}\), and the relevant square tests.
- Source third-tail estimate and third-coarse approximation losses.
- Uniform compact-input convergence of ordinary raw Rosser densities.

### Derived actual joins
- \(E_{20}=U_0-\sum_{1}^{20}G_j\).
- \(V\) changes active branch at \(\mu\).
- The \(G_5/G_6\) fallback relation has a finite halfspace form.
- The fifth Rosser threshold is \(2\), distinct from \(t_5=1/50\).
- \(G_4\) is separated from the physical short-sixth cells.
- \(F\le0\) on the adopted \(G_{13}\) charts and \(F>0\) on \(G_{14}\) interiors.
- The 0723 and \(G_{14}\) actions are disjoint.
- The actual eighth support follows from \(H_7<\lambda_3\le\lambda_6^{\rm current}\le R_6<M\).
- The same-rank eighth certificate counts are \(105,78,406\) and \(13\cdot45,29\cdot58\).

### Global approximation
- A common third cap is frozen before descendants.
- Positive last-coordinate cutoffs make every changed finite cell compact.
- Finite affine buffers preserve all old and new strict licenses.
- Dominated convergence and the supplied compact-input theorem realize all twenty directed gains within one preassigned raw error budget.
- No retrospective restoration of an odd prefix occurs.

### External compiler
- Not proved here.
- If separately proved with loss \(u\), the supplied exact margin gives \(E_{20}+2u<K\).

**Decision: PASS for the raw twenty-term assertion under the expressly supplied finite certificates. CONDITIONAL only for the final compiled \(K\)-bound, pending the separate physical compiler.**
