## Repair: average over tagged slot assignments

The candidate’s identification
\[
s_j(q_j)=\sum_{\substack{i\in G_j\\p_i\mid q_j}}\cdots
\]
is not defined by \(q_j\) when several tagged slots in \(G_j\) have the same interval label. Unique factorization determines the set of prime divisors, not which divisor occupies which occurrence tag. The correct object is a normalized sum over all compatible internal assignments.

### 1. Exact ordered-mask identity

Let the slot labels be \(I_1,\ldots,I_J\), with occurrence tags \(1,\ldots,J\). Thus equal labels do not merge slots. Put
\[
m_I=\#\{i:I_i=I\},\qquad
m_{I,j}=\#\{i\in G_j:I_i=I\},
\]
\[
M=\prod_I m_I!,\qquad M_j=\prod_I m_{I,j}!.
\]
Let
\[
\mathcal H=\prod_I S_{m_I}
\]
act by permuting entries only among slots carrying the same interval label.

For a raw tuple \(\mathbf p\), define
\[
P_\downarrow(\mathbf p)
 =\prod_I\prod_{\substack{i<k\\I_i=I_k=I}}
 \mathbf 1_{p_i>p_k}.
\]
Because the interval labels are ordered consistently and the primes are distinct, every \(\mathcal H\)-orbit has exactly one strictly decreasing member. The pairwise indicators may be reduced to adjacent comparisons.

Let \(f(\mathbf x)\) be the nonsymmetric ordered-position mask; the physical mask is \(f(\mathbf p^\downarrow)\). Then, for squarefree \(d\),
\[
\boxed{
C_f(d)=
\frac1M\sum_{\sigma\in\mathcal H}
N_J\!\left[P_\downarrow^\sigma f^\sigma\right] (d),
\qquad
P_\downarrow^\sigma(\mathbf p)=P_\downarrow(\mathbf p^\sigma),\quad
f^\sigma(\mathbf p)=f(\mathbf p^\sigma).
}
\tag{1}
\]
Indeed, for each raw tuple, exactly one \(\sigma\) activates \(P_\downarrow\). Conversely, a physical decreasing tuple has exactly \(M\) raw realizations, so the outer \(1/M\) counts it once. Equivalently, by reindexing equal-label slots,
\[
C_f(d)=N_J[P_\downarrow f] (d).
\tag{2}
\]
Thus blindly averaging \(f(\mathbf p)\) over raw assignments is not correct; the strict-order projector is essential. Setting \(f=1\) recovers \(N_J/M\), since the \(M\) order projectors sum to one on each squarefree raw orbit.

A full \(S_J\) symmetrization is also possible if interval-support indicators are retained in every term. Its fixed \(J!\) is harmless, but no permutation term may be discarded.

### 2. Separated characters and the correct \(\gamma_j\)

Invoke the stated arithmetic premise. For each \(\sigma\), expand
\[
P_\downarrow^\sigma f^\sigma
=\sum_\nu c_{\sigma,\nu}
 \prod_{i\le J}\phi_{\sigma,\nu,i}(p_i),
\qquad |\phi_{\sigma,\nu,i}|=1,
\tag{3}
\]
with
\[
\Lambda_N:=\sum_{\sigma,\nu}|c_{\sigma,\nu}|
 \le (\log N)^C.
\]
The fixed factor \(M\) is absorbed into \(C\). This handles arbitrary fixed real constants, strict/non-strict walls, ties, and finite Boolean combinations; no rounding or membership change is made.

For a squarefree \(q\), define \(\mathcal A_j(q)\) to be the set of assignments
\[
(p_i)_{i\in G_j}
\]
such that:

* the \(p_i\) are distinct prime divisors of \(q\);
* \(p_i\in I_i\) for the actual slot label;
* \(\prod_{i\in G_j}p_i=q\).

Then
\[
\boxed{
\gamma_{\sigma,\nu,j}(q)
=
\mathbf 1_{(q,N)=1}\mathbf 1_{\rm sf}(q)
\frac1{M_j}
\sum_{\mathbf p\in\mathcal A_j(q)}
\prod_{i\in G_j}\phi_{\sigma,\nu,i}(p_i).
}
\tag{4}
\]
For an empty group, \(\mathcal A_j(1)\) is the singleton empty assignment, so \(\gamma_j(1)=1\).

For compatible squarefree \(q\), the number of assignments is exactly
\[
|\mathcal A_j(q)|=\prod_I m_{I,j}!=M_j.
\]
Indeed, for each label \(I\), the prime divisors of \(q\) lying in \(I\) can be bijected to the \(m_{I,j}\) tagged slots in \(m_{I,j}!\) ways. Differently labelled intervals are disjoint, so these choices factor and cannot mix. Hence (4) is an average of unit-modulus numbers:
\[
|\gamma_{\sigma,\nu,j}(q)|\le1.
\tag{5}
\]
There is no cross-group distinctness condition in \(\gamma_j\). Cross-group collisions remain in the convolution and are handled by the external physical squarefree mask.

For a separated character, on squarefree \(d\),
\[
N_J\!\left[\prod_i\phi_i(p_i)\right] (d)
=M_1M_2M_3
(\gamma_1*\gamma_2*\gamma_3)(d).
\tag{6}
\]
Every raw tuple determines \(q_j=\prod_{i\in G_j}p_i\); conversely, convolution factorizations and the internal assignments reconstruct all raw tuples. The factors \(M_j\) cancel the normalizations in (4).

Combining (1), (3), and (6) gives the required coefficientwise identity:
\[
\boxed{
C_f(d)=
\frac{M_1M_2M_3}{M}
\sum_{\sigma,\nu}c_{\sigma,\nu}
(\gamma_{\sigma,\nu,1}*
 \gamma_{\sigma,\nu,2}*
 \gamma_{\sigma,\nu,3})(d)
}
\tag{7}
\]
for squarefree \(d\), with \((q_j,N)=1\) retained.

### 3. Mandatory counts

* **\(J=2\), one equal-label slot in each of \(G_1,G_2\), \(G_3=\varnothing\):**
  \[
  M=2,\qquad M_1=M_2=M_3=1,\qquad
  \frac{M_1M_2M_3}{M}=\frac12.
  \]
  For \(r>s\), the two permutation terms are
  \[
  \frac12\Bigl(
  N_J[P(r,s)f(r,s)]
  +
  N_J[P(s,r)f(s,r)]
  \Bigr).
  \]
  Each contributes \(f(r,s)\), so the result is \(f(r,s)\). Thus the displayed \(1/2\) is correct only when both permutation terms are present. A single canonically selected assignment with a \(1/2\) would undercount.

* **\(J=3\), one interval label, two slots in \(G_1\), one in \(G_2\), empty \(G_3\):**
  \[
  M=6,\quad M_1=2,\quad M_2=M_3=1,\quad
  M_1M_2M_3/M=1/3.
  \]
  Without phases, a sorted triple has six raw realizations. The convolution has three choices for the two-prime \(q_1\); \(\gamma_1\) averages the two internal orders. Hence \(3\cdot(1/3)=1\).

  For an explicit phase test, take
  \[
  \phi_1=1,\qquad \phi_2=\chi,\qquad \phi_3=1,
  \]
  and \(\chi(r)=1,\chi(s)=-1,\chi(t)=1\). Then
  \[
  \gamma_1(rs)=0,\qquad \gamma_1(rt)=1,\qquad
  \gamma_1(st)=0.
  \]
  The raw character sum over all six orders is
  \[
  2\chi(r)+2\chi(s)+2\chi(t)=2,
  \]
  while the group convolution is \(1\), and \(M_1=2\) converts it back to \(2\). After the physical factor \(1/6\), both sides equal \(1/3\). Choosing only one divisor-to-slot assignment for \(q_1\) would fail this test.

* **Mixed labels and empty group:** take labels \(A,A,B\), with
  \[
  G_1=\{1,3\},\qquad G_2=\{2\},\qquad G_3=\varnothing.
  \]
  Then \(M=2\), \(M_1=M_2=M_3=1\). The two equal-label occurrences produce the external factor \(1/2\), while the \(A\)- and \(B\)-labelled slots inside \(G_1\) are distinguished by disjoint intervals, so no \(2!\) normalization occurs there. The two convolution allocations of the two \(A\)-primes are averaged once. The empty group contributes \(\gamma_3(1)=1\).

### 4. Source-use audit

Each mode in (7) is a genuine function of its own modulus \(q_j\), the fixed tagged slots, and the mode. It is independent of the other group moduli, \(n,m\), the prime-product test, and progression outcomes. Although the arithmetic premise may use frequencies or phase exponents of polynomial size, the source’s conditional medium estimate is uniform over arbitrary one-bounded modulus sequences. Apply it mode-by-mode first, then use \(\Lambda_N\); no derivative or Mellin-variation estimate is invoked.

The squarefree indicator is not discarded. Formula (7) is asserted on squarefree physical coefficients. When the source removes rough-collision terms analytically, each normalized mode has
\[
|\gamma_1\gamma_2\gamma_3|\le1,
\]
so the absolute collision majorant is multiplied by \(\Lambda_N\), not justified by cancellation. Thus the stated collision error becomes, schematically,
\[
\Lambda_N(N+D_*)N^{-\eta_0+o(1)}.
\]

For the small-prime factor, first split the finite physical mask into sign atoms on which the original choice \(\beta^+\) or \(\beta^-\) is constant. Expand only those atom indicators. The selected signed \(\beta\) remains attached to group three; it is not declared one-bounded. The unique small/rough factorization and group-three inflation are unchanged. Rank zero is retained, with unit character phases. Since the same exact scalar and \(\gamma\)-factors multiply both terms of
\[
1_{nm=N\bmod l}-1_{(nm,l)=1}/\varphi(l),
\]
the counting coefficient and exact mean coefficient are identical. No odd-terminal deletion, wall-strip replacement, or density estimate is used.

### 5. Scope

The actual cubic gate has integer slope vector
\[
(1,\ldots,1,3,0,\ldots,0),
\]
and the displayed full/selected gates also have integer slopes. The displayed activation bounds, \(A=(1+t_1)/2\), and \(W=153/256-3t_3/8\) have rational slopes after clearing denominators. The \(p_3\)-endpoint is a one-variable wall with arbitrary fixed threshold. These qualify for the stated premise, including strict and tied walls.

This does not verify unspecified \(G_{\rm full}\), \(G_I\), branch/state tables, marked \(M_{\rm res}\), or every numerical box. It proves only the conditional medium-chart separation on one fixed licensed box, assuming its whole-slot tests and the stated analytic input. It gives no below-half or long-branch transfer and no numerical \(a\).
