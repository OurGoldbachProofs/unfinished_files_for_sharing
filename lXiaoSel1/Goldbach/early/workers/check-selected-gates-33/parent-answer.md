## Abstract

**Decision: the corrected lemma closes conditionally under the pinned finite source-prefix licenses; it is not an ALL-\(U\) theorem.** Replace checker31 §§4–5 wholesale. Rank-3 ordinary support supplies the retained cube, hence the actual third square; the first two squares and every finite base selector are treated separately. At the last active prefix, \(G_{\mathrm{full}}\) and \(G_I\) license squares only. Later complement forms equal full squares; odd ranks use current upper-corner cubes, while even ranks use the preceding odd cube. The rank-5 boundary uses the inherited/preserved rank-6 even node, not an unlicensed fifth cube. Coarse margins are used on closed boxes, never through a coarse-to-\(\tau\) comparison. Only the prescribed lower-corner lift pays \((J+2)\tau\).

# Replacement lemma and proof

## Lemma: finite source-prefix gates and their fine descendants

Fix the finite source policy and its frozen coarse histories. This is a conditional lemma: the source inequalities below are imported only at the reviewed finite source prefixes and are not an all-\(U\) packing assertion.

For an ordered vector \(t=(t_1,\ldots,t_m)\), write
\[
S_j(t)=\sum_{i\le j}t_i,\qquad S_0=0,
\]
and define
\[
Q_j(t)=S_{j-1}(t)+2t_j,\qquad
C_j(t)=S_{j-1}(t)+3t_j.
\]
Thus \(Q_j\) is the full-square form and \(C_j\) the full-cube form.

For \(I\subseteq\{1,\ldots,m\}\), put
\[
b_I(t)=\sum_{i\in I}t_i
\]
and, for \(j\notin I\),
\[
H_{I,j}(t)
=
b_I(t)+
\sum_{\substack{i<j\\i\notin I}}t_i+2t_j.
\]
The source prefix quantities are
\[
G_{\mathrm{full}}(t)=\max_{j\le m}Q_j(t),
\qquad
G_I(t)=\max_{\substack{j\le m\\j\notin I}}H_{I,j}(t),
\]
with the second maximum omitted when \(I=\{1,\ldots,m\}\).

The lemma asserts:

1. Every finite base-third source action has all its required full and selected-complement square gates below its actual source-admissible \(\ell>\lambda_B\).
2. At every later active selected prefix \(r\), the source license
   \[
   \max\!\left(\frac12,G_{\mathrm{full}},G_I\right)<\lambda_r<v(b_I)
   \]
   licenses only the corresponding prefix square forms, uniformly on the relevant closed coarse box.
3. After the last active prefix, every later selected-complement square is the corresponding full square.
4. Every later odd full square follows from the current odd retained cube. Every later even full square follows from the preceding odd cube, except that the rank-5 boundary uses the actual inherited/preserved rank-6 even-node test.
5. Historical cubes remain attached to their then-current caps. They are not re-licensed at the last cap and are not included in any current gate-margin minimum.
6. The transfer uses actual fine lower/upper corners. It never assumes that a fine endpoint is within \(\tau\) of a fixed coarse reference vector.

### Source inputs

For the high-rank class, use the actual convention that the third rough label is at least \(w\). Equality is handled according to the source’s actual half-open inclusion convention; no boundary prime or payment is invented. Cases with fewer than three rough slots belong to the previously reviewed below-half class.

The pinned source supplies:

- \(\lambda_B\) fixed by the first three coarse labels;
- throughout the relevant closed ordered base box,
  \[
  \lambda_B-3t_1>15e;
  \]
- ordinary rank-3 upper support at level \(\lambda_B\), giving the retained third-cube test in the high-rank class;
- the closed-box (C2) estimate for nonleading pairs;
- the finite source eligibility and upper-cap margins for the adopted base actions;
- at every ordinary active selected prefix, fixed positive whole-box margins for
  \[
  \max\!\left(\frac12,G_{\mathrm{full}},G_I\right)<\lambda_r<v(b_I);
  \]
- on refining fine labels, strict upper-corner cube tests at odd final ranks and nonstrict lower-corner cube tests at even final ranks;
- the actual compilation semantics at ranks \(3,4,5,6,8\), including preservation of even nodes and restoration of the inherited rule when an upgrade is reverted.

## Proof

### 1. Full gates at the basic third prefix

Let
\[
t_1\ge t_2\ge t_3\ge0
\]
be any point of the relevant closed ordered base box. The three full-square forms are
\[
Q_1=2t_1,\qquad
Q_2=t_1+2t_2,\qquad
Q_3=t_1+t_2+2t_3.
\]

The first-cube reserve gives
\[
Q_1=2t_1<3t_1<\lambda_B
\]
and
\[
Q_2=t_1+2t_2\le 3t_1<\lambda_B.
\]

For the third square, do not infer it from \(3t_1\). The pinned ordinary rank-3 support supplies the retained cube test
\[
C_3=t_1+t_2+3t_3\le\lambda_B.
\]
Consequently,
\[
Q_3=t_1+t_2+2t_3\le C_3\le\lambda_B<\ell.
\]
This is the actual \(F_3\) licence. It does not invoke a robust-envelope assertion and does not create an additional third cap below \(w\).

The complete finite selector list is therefore handled as follows:

\[
\begin{array}{c|c|c}
I & b_I & \text{nontrivial complement-square forms}\\ \hline
\{1\} & t_1 & t_1+2t_2=Q_2,\quad t_1+t_2+2t_3=Q_3\\
\{1,2\} & t_1+t_2 & t_1+t_2+2t_3=Q_3\\
\{1,3\} & t_1+t_3 & t_1+t_3+2t_2\\
\{2,3\} & t_2+t_3 & 2t_1+t_2+t_3\\
\{1,2,3\} & t_1+t_2+t_3 & \text{none}\\
\{2\} & t_2 & 2t_1+t_2,\quad t_1+t_2+2t_3=Q_3
\end{array}
\]

Thus:

- singleton, first-slot, rescue, leading-pair, and full-triple actions inherit \(Q_1,Q_2,Q_3\);
- the leading pair has only \(Q_3\) as a complement gate;
- the full triple has no complement gate;
- the fallback \(\{2\}\) has the two displayed complement gates;
- the two nonleading-pair rows are discharged by (C2) or by the specially adopted source inequalities.

For the nonleading pair \(I=\{1,3\}\), set
\[
(s,r)=(t_1+t_3,t_2).
\]
For the ordinary nonleading pair \(I=\{2,3\}\), set
\[
(s,r)=(t_2+t_3,t_1).
\]
The closed-box source estimate is
\[
\inf_Bv(s)-\sup_B(s+2r)\ge g_0-7\chi,
\qquad g_0=\frac3{256}.
\]
Since the relevant ordinary candidate contributes to \(\Gamma_B\),
\[
\Gamma_B\ge\inf_Bv(s),
\]
and hence, throughout the closed box,
\[
\lambda_B-(s+2r)
\ge g_0-7\chi-2e>0.
\]
This is the actual square allowance. The separate whole-box inclusion threshold used to admit a nonleading branch is not being mistaken for the gate inequality. If the branch is everywhere dominated, the source adopts its inherited baseline action instead; no new selector is introduced.

For the specially adopted third pair \(I=\{2,3\}\), put \(b=t_2+t_3<t_1\). The source gives
\[
2t_1+b<3t_1<\lambda_B,
\]
which is exactly its complement gate. Its retained old third cube also satisfies
\[
C_3=t_1+b+2t_3\le t_1+2b<3t_1<\lambda_B.
\]

For the adopted above-\(\mu\) fallback \(I=\{2\}\), the source gives
\[
2t_1+t_2<3t_1<\lambda_B,
\]
while its other complement form is \(Q_3\), already licensed above. No claim \(Q_3\le3t_1\) is used.

These inequalities establish square gates only. Eligibility and upper-cap selection remain the source’s separate decisions. For an ordinary maximizing branch,
\[
\ell=\lambda_B+\frac e4
=\Gamma_B-\frac{7e}{4}
<\Gamma_B
=\inf_Bv(b_I)
\le v(b_I)
\]
throughout the box. For the exceptional rescue action,
\[
\inf_B\frac{1+t_1}{2}\ge\lambda_B+\frac e2
\]
and the source chooses slot \(1\) at
\[
\ell=\lambda_B+\frac e4,
\]
so again \(\ell<v(t_1)\). The adopted fallback and inherited actions use their actual finite source upper-cap premises.

This proves every basic-third square gate without inventing a selector or using the first-cube reserve as a third-cube substitute.

### 2. Active-prefix square gates

Fix a frozen coarse history and an active selected prefix \(r\), with selected set
\[
I\subseteq\{1,\ldots,r\}.
\]
Let \(B_r\) be its closed coarse box. The source supplies a positive whole-box margin
\[
m_r:=
\inf_{u\in B_r}
\min\!\left\{
\lambda_r-\frac12,\,
\lambda_r-G_{\mathrm{full}}(u),\,
\lambda_r-G_I(u),\,
v(b_I(u))-\lambda_r
\right\}>0.
\]
No cube form occurs in this minimum.

Choose, before any fine tolerance or descendant rank is chosen,
\[
0<\varepsilon_r<\frac{m_r}{2},
\qquad
\ell_r=\lambda_r+\varepsilon_r.
\]
Then throughout \(B_r\),
\[
G_{\mathrm{full}}(u)<\lambda_r<\ell_r,
\qquad
G_I(u)<\lambda_r<\ell_r,
\qquad
\ell_r<v(b_I(u)).
\]

Every fine label refining this frozen history lies inside \(B_r\). Therefore its actual ordered upper corner \(t^+\) satisfies
\[
Q_j(t^+)<\ell_r\qquad (j\le r)
\]
and
\[
H_{I,j}(t^+)<\ell_r\qquad (j\le r,\ j\notin I),
\]
directly from the whole-box source premise. No comparison with a fixed coarse vector is needed.

In particular, the source statement at a new active prefix rechecks the full and complement **square** forms at its own cap. It does not re-license all historical cubes at that cap.

### 3. Later complement forms are full squares

Let \(j>r\). Since \(I\subseteq\{1,\ldots,r\}\), every selected index is less than \(j\). Hence
\[
\begin{aligned}
H_{I,j}(t)
&=
\sum_{i\in I}t_i+
\sum_{\substack{i<j\\i\notin I}}t_i+2t_j\\
&=\sum_{i<j}t_i+2t_j\\
&=S_{j-1}(t)+2t_j\\
&=Q_j(t).
\end{aligned}
\]
This identity holds at the actual fine corner and does not depend on the selector having changed.

### 4. Later odd ranks

For odd \(j>r\), the source’s current retained-cube test is strict at the actual upper corner:
\[
C_j(t^+)<\lambda_r.
\]
Since \(t_j^+\ge0\),
\[
Q_j(t^+)
=
S_{j-1}(t^+)+2t_j^+
\le
S_{j-1}(t^+)+3t_j^+
=C_j(t^+)
<\lambda_r<\ell_r.
\]
No uniform strict margin for this fine cube test is required: the fixed positive buffer \(\ell_r-\lambda_r\) absorbs its possible approach to \(\lambda_r\).

By the identity above, this also licenses the later selected-complement square at rank \(j\).

### 5. Later even ranks

For even \(j>r\), orderedness of the actual upper endpoints gives
\[
t_{j-1}^+\ge t_j^+.
\]
Therefore
\[
\begin{aligned}
Q_j(t^+)
&=S_{j-2}(t^+)+t_{j-1}^++2t_j^+\\
&\le S_{j-2}(t^+)+3t_{j-1}^+\\
&=C_{j-1}(t^+).
\end{aligned}
\]
If \(j-1>r\), then \(j-1\) is a later odd rank, so the preceding section gives
\[
C_{j-1}(t^+)<\lambda_r<\ell_r.
\]
Thus
\[
Q_j(t^+)<\ell_r.
\]

The only possible exception to “\(j-1>r\)” is
\[
j=r+1,\qquad r\ \text{odd}.
\]
The pinned compilation has the following actual semantics.

#### Rank \(r=3\)

The third decision occurs at rank \(3\), but the pinned extended source also imposes ordinary rank-3 support at \(\lambda_B\). Thus the retained third cube remains an actual source test:
\[
C_3(t^+)\le\lambda_B=\lambda_3.
\]
Consequently,
\[
Q_4(t^+)\le C_3(t^+)\le\lambda_3<\ell_3.
\]

#### Rank \(r=4\)

The fourth upgrade preserves the rank-4 node and changes later odd tests. There is no odd-boundary issue: rank \(5\) is a later odd test under the last active prefix, and subsequent even ranks use the preceding odd cube.

#### Rank \(r=5\)

The fifth upgrade replaces the fifth test itself. Therefore one must not infer
\[
C_5\le\lambda_5
\]
from the prefix square licence. The inherited rank-6 node is an even node, and the source’s last-active-prefix/even-final convention gives its nonstrict lower-corner cube test
\[
C_6(t^-)\le\lambda_5.
\]
Since
\[
C_6(t^+)-C_6(t^-)
=
\sum_{i<6}(t_i^+-t_i^-)+3(t_6^+-t_6^-)
\le8\tau\le(J+2)\tau,
\]
we obtain
\[
C_6(t^+)\le\lambda_5+(J+2)\tau<\ell_5
\]
after choosing \(\tau\) below. Hence
\[
Q_6(t^+)\le C_6(t^+)<\ell_5.
\]
This is the required rank-5 boundary repair.

#### Rank \(r=6\)

The sixth upgrade preserves the rank-6 node and changes only the later odd tests \(7,9,\ldots\). The prefix square licence handles rank \(6\), and later even ranks are bounded by their preceding odd cubes.

#### Rank \(r=8\)

The same preserve-node/future-odd semantics apply. The supplied rank-8 prefix full/complement square licence handles ranks at most \(8\), while ranks \(9,11,\ldots\) use current odd cubes and later even ranks use the preceding odd cube.

If an upgrade is reverted on a boundary, the inherited rule and previous active prefix are restored; no new boundary selector is created.

Thus all allowed odd-boundary cases are covered without treating \(G_{\mathrm{full}}\) as a cube licence.

### 6. Historical cubes and fine endpoint lifting

Let a historical mask test be attached to its then-current source cap \(\lambda_h\), not necessarily to the last cap \(\lambda_r\). Choose a source-admissible auxiliary level
\[
\ell_h>\lambda_h
\]
at that finite source stage. For an odd strict upper-corner test,
\[
C_i(t^+)<\lambda_h<\ell_h
\]
directly. For an even nonstrict lower-corner test,
\[
C_i(t^+)
\le C_i(t^-)+(i+2)\tau
\le\lambda_h+(J+2)\tau
<\ell_h
\]
once \(\tau\) is chosen below.

There are finitely many source caps. Set
\[
\beta_0
=
\min_h(\ell_h-\lambda_h)>0,
\]
where the minimum is over the finite source caps, **not** over expressions
\(\ell_r-C_i\). This is fixed before \(\eta\) and before \(J\). After \(J\) is fixed, choose
\[
(J+2)\tau<\frac{\beta_0}{2}.
\]
Then every lower-corner lift remains below its own auxiliary level. Historical cubes remain valid at their own caps, but no assertion is made that they are below the current \(\lambda_r\) or current \(\ell_r\).

For completeness, the actual fine-corner disturbances satisfy
\[
|Q_j(t^+)-Q_j(t^-)|\le(j+1)\tau\le(J+2)\tau,
\]
\[
|H_{I,j}(t^+)-H_{I,j}(t^-)|\le(J+2)\tau,
\]
and, since both slopes of \(v\) have absolute value at most \(3/2\),
\[
|v(b_I(t^+))-v(b_I(t^-))|
\le\frac32|I|\tau.
\]
The last estimate is the correct one if a cap is stored at a fine lower corner. Here the pinned active-prefix and base-branch upper licences are whole-box statements, so \(\ell_r<v(b_I(t^+))\) follows directly and no coarse-to-fine cap comparison is needed.

Therefore, at the actual ordered upper endpoints,
\[
Q_j(t^+)\le\ell_r,\qquad
H_{I,j}(t^+)\le\ell_r
\]
for every retained rank through \(J\), and
\[
\ell_r<v(b_I(t^+)).
\]
These are closed-box analytic conclusions and do not require an arithmetic tuple to exist in an even fine box. ∎

# Exact replacement instructions

Replace checker31 from the heading

> `## 4. Initial gates for every basic-third source action`

through the end of

> `## 5. Finite margins and transfer to all descendants`

with the lemma above. In particular, the following candidate phrases must not remain:

1. Replace
   > “In the robust low-third region, the explicitly stated robust full envelope licenses \(F_3\).”

   and the subsequent vague full-support alternative by the actual rank-3 implication
   \[
   C_3=t_1+t_2+3t_3\le\lambda_B
   \quad\Longrightarrow\quad
   F_3=t_1+t_2+2t_3\le\lambda_B.
   \]

2. Replace
   > “Consequently, all earlier full cubes and every earlier slot that is unselected under the final selector are re-licensed at that active prefix.”

   by:
   > “The active-prefix premise re-licenses the full and selected-complement square forms on that prefix. Historical cubes remain attached to their then-current caps.”

3. Delete
   > “Let \(t^0\) denote its source-admissible ordered endpoint vector”

   and every use of
   \[
   |t_i^+-t_i^0|\le\tau.
   \]
   A fixed coarse reference can be \(\chi\)-away from a fine endpoint. Use whole-coarse-box margins for prefix gates and actual fine lower/upper corners for cube tests.

4. Delete the definition of \(\delta_{\mathrm{gate}}\) as a minimum over
   > “all strict full, selected-complement, and retained odd-cube forms.”

   Old cube forms may have incomparable caps. The only uniform buffer needed is the finite minimum of the positive cap gaps \(\ell_h-\lambda_h\), not of \(\ell_r-L\).

5. Replace
   > “At a later active change, the new source premise \(G_{\mathrm{full}}<\lambda\) re-licenses every retained full cube on the enlarged prefix.”

   by:
   > “At a later active change, \(G_{\mathrm{full}}\) and \(G_I\) license only the full and selected-complement square forms at the new cap. No historical cube is thereby re-licensed.”

6. In the historical-cube paragraph, retain the statement that old tests remain in the mask at their own caps, but delete any implication that they must be strengthened to the last active cap.

# Self-audit

- **Conditional scope:** Only finite source-prefix licenses are used. No all-\(U\), density, capacity, exponent, W-packing, HB, or parameter-optimization result is imported or proved.
- **Base third gate:** \(F_3\) is obtained from the actual retained rank-3 cube, not from the first-cube reserve or a bare robust-envelope assertion.
- **Base selectors:** Singleton/first-slot/rescue, leading pair, both nonleading pairs, adopted \(\{2,3\}\), fallback \(\{2\}\), full triple, and inherited actions are all covered.
- **Support versus eligibility:** Gate inequalities and branch eligibility are separate. In particular, (C2), not merely its inclusion threshold, supplies the nonleading square gates.
- **Active-prefix licence:** \(G_{\mathrm{full}}\) is used only for square forms. No old cube is placed into a current \(\ell-L\) margin.
- **Complement identity:** For every \(j>r\), the complement expression is exactly \(S_{j-1}+2t_j\).
- **Odd/even transfer:** Later odd ranks use strict actual upper-corner cubes; later even ranks use the ordered inequality with the preceding odd cube. The rank-5 boundary uses the inherited/preserved rank-6 even test.
- **Rank semantics:** Ranks \(3,4,5,6,8\) and boundary reversion were checked. The fifth-upgrade replacement is not silently converted into a fifth-cube licence.
- **Endpoint discipline:** No coarse-to-fine \(\tau\) estimate is assumed. Coarse margins are whole-box; fine cube tests use actual fine corners.
- **Uniformity:** The positive cap-gap minimum is fixed before \(\eta\) and \(J\). After \(J\), only the required \((J+2)\tau\) lower-to-upper lift is paid.
- **Boundary:** The proof assumes the high-rank rough-slot convention. It invents neither a prime at \(w\) nor a boundary payment; one/two-rough-slot cases remain in the previously reviewed below-half class.
- **Exact residual source dependency:** The rank-5 argument uses the source’s inherited/preserved-even-node implication \(C_6(t^-)\le\lambda_5\). If “preserves rank 6” were not intended to include that last-active-cap test, this would be the precise missing premise; \(G_{\mathrm{full}},G_I<\lambda_5\) alone cannot supply it. Under the pinned even-final/last-active-prefix semantics, it is present.
