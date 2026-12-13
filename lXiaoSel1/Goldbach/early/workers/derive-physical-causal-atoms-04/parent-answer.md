## Decision card

**Verdict: conditional constructive repair, not an unconditional closure of the unmodified source.**

- I can supply an exact finite signed-atom encoding for a **finite cell-constant odd-exit causal policy**. The encoding uses actual prime-interval indicators, finite label histories, explicit signs, repeated-label factorials, marked/residual conventions, beta factors, and \((q_i,N)=1\) masks.
- The supplied source does not explicitly verify the needed **cell-constancy/box-refinement condition**. If its concrete finite policy still evaluates a product threshold on the actual primes inside a cell, then the exact source-policy expansion remains unproved. I state the precise additional assumption below and do not silently assume it.
- I give a repaired outer/inner finite policy and a finite parity-upward closure. The latter gives coefficientwise majorization over the finite reference policy, while preserving odd first exits. Its density cost is a finite sum over changed cells and can be budgeted before \(N\).
- The beta bridge is explicit. One notation correction is essential: in the convolution divisor sum, the beta polynomial is evaluated at \(n/d\), not at \(n\).
- The tensor factorization is exact. The physical squarefree indicator remains in the coefficient; only the analytic comparison removes it, with the literal repeated-prime collision error.
- The \(p_3\) endpoint, the \(C<1\) reserve, the \(D\le A\) case, and the two-sided \(q_0\) neighborhood are made explicit. No spectral theorem or numerical-cell rerun is attempted.

---

## 1. The precise exactness obstruction

A convolution atom can encode a conjunction of conditions of the form

\[
p_j\in I_j
\]

for fixed prime intervals \(I_j\). It cannot, without further refinement, encode a condition such as

\[
p_1p_2p_3<N^\lambda
\]

when that inequality cuts through the interior of a product cell. In logarithmic coordinates the wall is affine, but a finite collection of axis-parallel interval boxes generally cannot represent an oblique wall exactly.

Therefore the following is the exact additional condition needed for an exact representation of the source’s concrete policy.

### Cell-constancy hypothesis

There is a finite disjoint alphabet of half-open prime intervals

\[
\mathcal I_N=\{I_1,\ldots,I_K\},
\]

with endpoints of the form \(N^r\), \(r\) in a fixed finite rational set, such that:

1. every finite cell used by the coefficient policy is a finite disjoint union of ordered interval boxes;
2. every cap choice, branch choice, selected subset, and admission test is constant on each such box;
3. no test is evaluated on the actual prime tuple inside the box;
4. all factorization decisions are also fixed on the whole box before any arithmetic discrepancy is inspected.

Equivalently, if a source test is written as \(T(\mathbf t)<0\), then on each box either

\[
\sup_{\mathscr B}T<0
\]

or

\[
\inf_{\mathscr B}T\ge 0,
\]

with the equality/boundary cases assigned once by the finite policy.

The supplied source describes rational regions, endpoint enlargement, and outer/inner tests, but does not explicitly prove this condition for its concrete finite policy. Thus:

- the construction below is an exact bridge for a policy satisfying the hypothesis;
- it is an exact bridge for the source policy only if the source’s finite endpoint convention is defined to satisfy the hypothesis;
- otherwise the source-policy subclaim must stop here.

The abstract construction below does not assume the source’s missing factorization proposition.

---

## 2. Ordered prime cells and finite histories

Let

\[
w=N^{\eta_0},
\qquad
\mathcal P_{\rm rough}(N)
=
\{p\text{ prime}:w\le p<N^{\rho_0},\ p\nmid N\}.
\]

The upper endpoint and lower endpoint can be replaced by the corresponding finite source endpoints. Add every rational endpoint occurring in the finite policy, including factorization endpoints, to a fixed finite set

\[
\rho_0=r_0>r_1>\cdots>r_K=\eta_0.
\]

Define disjoint half-open intervals

\[
I_k(N)
=
\{p\text{ prime}:N^{r_k}\le p<N^{r_{k-1}},\ p\nmid N\},
\qquad 1\le k\le K.
\]

If a source endpoint is closed, add a singleton boundary cell. The masks \(p\nmid N\) are part of the interval indicator, not a later arithmetic correction.

For a label \(I\), define the arithmetic function

\[
\pi_I(m)=
\begin{cases}
1,&m\text{ is a prime in }I,\\
0,&\text{otherwise}.
\end{cases}
\]

Thus every \(\pi_I\) is supported on integers coprime to \(N\).

### Ordered histories

A prime-prefix history is a finite sequence

\[
h=(I_{j_1},\ldots,I_{j_r})
\]

with labels in decreasing prime order. Repeated labels are allowed. A history may also carry a finite policy state, such as the inherited cap, selected subset, or marked-family index.

The actual prime tuples belonging to \(h\) are

\[
p_1>\cdots>p_r,\qquad p_i\in I_{j_i}.
\]

For repeated labels, the ordering inside the label is imposed by sorting the distinct primes. A squarefree integer \(d\) has a unique rough-prime history: sort its prime factors decreasingly and record their labels.

Let \(R\) be the fixed maximum rank of the finite policy. The number of label histories is bounded by

\[
\sum_{r=0}^R \binom{r+K-1}{K-1},
\]

multiplied by the fixed number of policy states. This is finite and independent of \(N\). Empty intervals may produce zero support, but do not create new atoms.

---

## 3. Exact interval-history atoms

For a history \(h\), let \(m_I(h)\) be the number of slots of \(h\) carrying label \(I\). Define the unrestricted slot convolution

\[
\mathcal N_h
=
\underset{I\in\mathcal I_N}{*}\,
\pi_I^{*m_I(h)}.
\]

Define the label factorial

\[
M_h=\prod_I m_I(h)!.
\]

The normalized squarefree history atom is

\[
K_h(d)
=
\mathbf 1_{\rm sf}(d)\,
\frac{\mathcal N_h(d)}{M_h}.
\]

### Lemma: history atoms are exact indicators

For every squarefree integer \(d\),

\[
K_h(d)=1
\]

if and only if the sorted prime factors of \(d\) have precisely the label history \(h\); otherwise \(K_h(d)=0\).

#### Proof

Because the labels are disjoint, a prime can occur only in slots carrying the one label containing that prime. For a fixed label \(I\), if \(m_I\) slots are present and the integer contains \(\nu_p\) copies of the prime \(p\) in that label, the number of assignments of the prime multiset to the labeled slots is

\[
\frac{m_I!}{\prod_{p\in I}\nu_p!}.
\]

Therefore, on the support of \(\mathcal N_h\),

\[
\mathcal N_h(d)
=
\frac{\prod_I m_I(h)!}
{\prod_p \nu_p(d)!}.
\]

After imposing squarefreeness, every \(\nu_p(d)\in\{0,1\}\), so the denominator is one. Hence \(\mathcal N_h(d)=M_h\) on the squarefree support. If the label multiplicities do not match, the convolution is zero. ∎

The two factorials must not be confused:

- \(m_I!\) counts permutations of slots carrying the same interval label;
- \(\nu_p!\) counts slots choosing the same actual prime.

No additional \(\nu_p!\)-division is made after the global squarefree restriction.

---

## 4. A repaired outer/inner finite causal policy

The following is a construction, not a claim that the supplied source already defines it.

### 4.1 Endpoint table

Let \(\mathscr C\) be an ordered interval cell, and let \(T\) be one of the finite affine tests appearing in the policy. Define

\[
\underline T(\mathscr C)=\inf_{\mathscr C}T,
\qquad
\overline T(\mathscr C)=\sup_{\mathscr C}T.
\]

For an ordinary odd-rank upper-tree test, define the inner decision

\[
\delta^{\rm in}_{\mathscr C}=1
\quad\Longleftrightarrow\quad
\overline T(\mathscr C)<0.
\]

Thus the entire cell is admitted only if every point of the cell passes.

For an even-prefix cap-change or branch decision, define the outer decision

\[
\delta^{\rm out}_{\mathscr C}=1
\quad\Longleftrightarrow\quad
\underline T(\mathscr C)<0.
\]

Thus the branch is admitted if some point of the cell would admit it. Support inequalities are treated in the direction required by the source’s reserve, using the corresponding strict endpoint bound. Equality cells are assigned once, for example to the fail side, and are included in the finite wall budget.

The table is constructed in increasing rank:

- an even-prefix cap change is made after the even prefix is admitted;
- an odd-prefix cap choice is made before its own odd test;
- all ancestor labels and decisions are retained.

This gives a finite cell-constant causal reference policy \(\Pi^0\). It has no even first exits.

The table is a policy table. It does not evaluate \(p_1\cdots p_r\) on the actual tuple.

### 4.2 Parity-upward closure

Let \(\mathcal H_0\) be the retained histories of \(\Pi^0\). Define

\[
\mathcal H_{\rm even}
=
\{h\in\mathcal H_0:\ |h|\text{ is even}\}.
\]

Define the parity-upward closure

\[
\widehat{\mathcal H}
=
\{h:\ h\preceq e
\text{ for some }e\in\mathcal H_{\rm even}\}.
\]

This is a finite prefix-closed set. Since \(\Pi^0\) has no even first exits, every even history in the finite graph belongs to \(\mathcal H_0\), hence to \(\widehat{\mathcal H}\). Therefore \(\widehat{\mathcal H}\) also has no even first exits.

The closure is synthesized once from the finite history graph. Its decision at a history \(h\) is a fixed Boolean table entry and does not inspect an actual appended prime. If one insists on the stricter chronological construction in which even the finite table must be generated before child refinement, one can take \(\widehat{\mathcal H}=\mathcal H_0\); all exact atom statements remain valid, with coefficientwise equality rather than a nontrivial parity rounding.

If a particular closure exclusion cannot be realized by an admissible cap in the source formalism, retain that odd history. This only weakens the closure and preserves the inequalities below.

### 4.3 Coefficientwise majorization

Let

\[
a_N^0(d)=\mu(d)\mathbf 1_{\{h(d)\in\mathcal H_0\}},
\qquad
\widehat a_N(d)=\mu(d)\mathbf 1_{\{h(d)\in\widehat{\mathcal H}\}}.
\]

Then

\[
\boxed{\widehat a_N(d)\ge a_N^0(d)}
\]

for every squarefree rough integer \(d\).

#### Proof

If \(|h(d)|\) is even, then \(a_N^0(d)=+1\), because the reference tree has no even exclusions. The history itself belongs to \(\mathcal H_{\rm even}\), hence to \(\widehat{\mathcal H}\), so \(\widehat a_N(d)=+1\).

If \(|h(d)|\) is odd and \(a_N^0(d)=0\), then \(h(d)\notin\mathcal H_0\). If \(h(d)\) were a prefix of an even history \(e\in\mathcal H_0\), prefix-closure of \(\mathcal H_0\) would imply \(h(d)\in\mathcal H_0\), a contradiction. Hence \(h(d)\notin\widehat{\mathcal H}\), so \(\widehat a_N(d)=0\).

If \(|h(d)|\) is odd and \(a_N^0(d)=-1\), then \(\widehat a_N(d)\) is either \(-1\) or \(0\). Both are at least \(-1\). ∎

Thus the parity closure gives exactly the sign direction required for an upper coefficient. It does not rely on positivity of the coefficient; positivity comes separately from the odd-exit tree identity.

### 4.4 Density cost of the closure

Let

\[
\mathcal D_{\rm par}
=
\mathcal H_0\setminus\widehat{\mathcal H}.
\]

Every history in \(\mathcal D_{\rm par}\) is odd. Therefore

\[
\widehat a_N(d)-a_N^0(d)
=
\begin{cases}
1,&h(d)\in\mathcal D_{\rm par},\\
0,&\text{otherwise}.
\end{cases}
\]

Consequently,

\[
0\le
\sum_d\frac{\widehat a_N(d)-a_N^0(d)}{\varphi(d)}
=
\Delta_{\rm par},
\]

where

\[
\Delta_{\rm par}
=
\sum_{h\in\mathcal D_{\rm par}}
\sum_{d\in\operatorname{supp}K_h}
\frac1{\varphi(d)}.
\]

This is a finite sum of finite-history masses. A crude explicit bound is

\[
\sum_{d\in\operatorname{supp}K_h}\frac1{\varphi(d)}
\le
\prod_I
\frac1{m_I(h)!}
\left(\sum_{p\in I}\frac1{p-1}\right)^{m_I(h)}.
\]

On fixed positive-exponent intervals, the reciprocal-prime sums are bounded independently of \(N\). Cells near zero are precisely the small-last-prime tail cells that the source already truncates. Thus \(\Delta_{\rm par}\) contains no hidden \(N^\varepsilon\) factor.

The endpoint-table approximation itself changes the ideal policy only on wall cells. The supplied finite-approximation estimates give the usual bounds of the form

\[
O\!\left(
\eta\left(1+\log^2\frac{\rho_0}{\eta}\right)
\right)
\]

at the third activation, analogous rank-\(3,4,5\) bounds, and a compact-wall term of the form

\[
O(C_{\rm policy}\tau\eta_0^{-5})
\]

after the small-last-prime tail is removed. The parity cost \(\Delta_{\rm par}\) must be added to the source’s existing finite-realization allowance. No numerical certificate is recomputed here.

### 4.5 Exact rough majorant

The finite first-exit identity applies to \(\widehat{\mathcal H}\). If \(\mathcal P\) is its finite rough-prime universe, then

\[
\sum_{d\mid n}\widehat a_N(d)
=
\prod_{p\in\mathcal P}(1-\mathbf 1_{p\mid n})
+
\sum_{\substack{e\text{ first exit}\\ |e|\text{ odd}}}
\mathbf 1_{e\mid n}
\prod_{\substack{p\in\mathcal P\\p<p_{\rm last}(e)}}
(1-\mathbf 1_{p\mid n}).
\]

Every first exit has odd rank, so \(\mu(e)=-1\), and the correction terms are nonnegative. Hence

\[
\sum_{d\mid n}\widehat a_N(d)
\ge
\mathbf 1_{(n,\prod_{p\in\mathcal P}p)=1}.
\]

This is the exact rough-indicator majorant. The same identity gives the source’s upper density projection for the repaired tree.

---

## 5. Exact signed expansion of the rough coefficient

For every retained history \(h\in\widehat{\mathcal H}\), define

\[
\varepsilon_h=(-1)^{|h|}.
\]

Then

\[
\boxed{
\widehat a_N(d)
=
\sum_{h\in\widehat{\mathcal H}}
\varepsilon_h\,K_h(d)
}
\]

or, equivalently,

\[
\boxed{
\widehat a_N(d)
=
\sum_{h\in\widehat{\mathcal H}}
(-1)^{|h|}
\mathbf 1_{\rm sf}(d)
\frac{\mathcal N_h(d)}{M_h}.
}
\]

This is exact because the history supports are disjoint. The empty history contributes \(\delta_1\).

For a finite marked family, apply the same construction to each finite marked cell factor and sum. If a finite marked family has weights \(\sigma_\nu\), those weights become fixed external scalars. They do not create an \(N\)-dependent atom index set.

---

## 6. Explicit small-prime beta choice

Let

\[
P_N(w)=\prod_{\substack{p<w\\p\nmid N}}p.
\]

Choose

\[
H_N=2\left\lfloor(\log\log N)^2\right\rfloor,
\]

for sufficiently large \(N\), and define

\[
b_N^+(e)
=
\mu(e)\,
\mathbf 1_{e\mid P_N(w)}
\mathbf 1_{\omega(e)\le H_N},
\]

\[
b_N^-(e)
=
\mu(e)\,
\mathbf 1_{e\mid P_N(w)}
\mathbf 1_{\omega(e)\le H_N+1}.
\]

Both are squarefree, satisfy \(|b_N^\pm(e)|\le1\), and are supported only on primes below \(w\) not dividing \(N\).

Set

\[
B_N^\pm(n)=\sum_{e\mid n}b_N^\pm(e).
\]

If

\[
s=\omega\bigl((n,P_N(w))\bigr),
\]

then

\[
B_N^+(n)
=
\sum_{j=0}^{H_N}(-1)^j\binom{s}{j},
\]

\[
B_N^-(n)
=
\sum_{j=0}^{H_N+1}(-1)^j\binom{s}{j}.
\]

Since \(H_N\) is even, Bonferroni’s inequalities give

\[
\boxed{
B_N^-(n)
\le
\mathbf 1_{(n,P_N(w))=1}
\le
B_N^+(n).
}
\]

The same statement holds at \(n=0\), where \(s=\omega(P_N(w))\), and for negative integers by applying the finite divisor identity to \(|n|\).

### Beta density

Define

\[
L_N^\pm
=
\sum_{e\mid P_N(w)}
\frac{b_N^\pm(e)}{\varphi(e)}.
\]

Since \(N\) is even, \(2\nmid P_N(w)\), and

\[
V_N(w)
=
\prod_{\substack{p<w\\p\nmid N}}
\left(1-\frac1{p-1}\right).
\]

Bonferroni gives

\[
\boxed{
L_N^-\le V_N(w)\le L_N^+.
}
\]

Moreover,

\[
0\le L_N^+-L_N^-
=
\sum_{\substack{e\mid P_N(w)\\\omega(e)=H_N+1}}
\frac1{\varphi(e)}
\le
\frac{
\left(\sum_{p<w,\ p\nmid N}\frac1{p-1}\right)^{H_N+1}
}{(H_N+1)!}.
\]

Since

\[
\sum_{p<w}\frac1{p-1}\ll\log\log w,
\]

the gap is smaller than every fixed negative power of \(\log N\) for the displayed choice of \(H_N\).

### Beta support

Every beta divisor satisfies

\[
e\le w^{H_N+1}.
\]

Thus its base-\(N\) support exponent is

\[
\ell_\beta(N)
=
\eta_0(H_N+1).
\]

For every fixed \(\zeta_\beta>0\), eventually

\[
\ell_\beta(N)<\zeta_\beta.
\]

This is an explicit support price. The beta polynomial is treated as one convolution factor; its divisors are not expanded into an \(N\)-dependent atom family.

---

## 7. Physical beta attachment and the corrected majorant calculation

Let

\[
\widehat a_N^+
=
\max(\widehat a_N,0),
\qquad
\widehat a_N^-
=
\max(-\widehat a_N,0).
\]

Define

\[
\boxed{
\rho_N^{\rm up}
=
\widehat a_N^+*b_N^+
-
\widehat a_N^-*b_N^-.
}
\]

The small and rough prime universes are disjoint, so every \(q\) has a unique decomposition \(q=de\), with \(d\) rough and \(e\) supported on primes below \(w\).

For the divisor sum, convolution gives

\[
R_N(n)
=
\sum_{q\mid n}\rho_N^{\rm up}(q)
=
\sum_{d\mid n}
\left[
\widehat a_N^+(d)B_N^+(n/d)
-
\widehat a_N^-(d)B_N^-(n/d)
\right].
\]

The quotient \(n/d\) is essential. Since \(d\) has no small prime factors,

\[
\mathbf 1_{(n/d,P_N(w))=1}
=
\mathbf 1_{(n,P_N(w))=1}.
\]

Therefore

\[
\begin{aligned}
R_N(n)
&\ge
\mathbf 1_{(n,P_N(w))=1}
\sum_{d\mid n}
\bigl(\widehat a_N^+(d)-\widehat a_N^-(d)\bigr)\\
&=
\mathbf 1_{(n,P_N(w))=1}
\sum_{d\mid n}\widehat a_N(d)\\
&\ge
\mathbf 1_{(n,P_N(w)P_{\rm rough}(N))=1}.
\end{aligned}
\]

Thus the same physical coefficient is a nonnegative rough-indicator majorant. The source’s displayed \(B^\pm(n)\) shorthand should be read as \(B^\pm(n/d)\) in the convolution divisor sum.

The density identity is exactly

\[
\sum_q\frac{\rho_N^{\rm up}(q)}{\varphi(q)}
=
\sum_d\frac{\widehat a_N^+(d)}{\varphi(d)}L_N^+
-
\sum_d\frac{\widehat a_N^-(d)}{\varphi(d)}L_N^-.
\]

Hence the beta error is controlled by

\[
\max_\pm |L_N^\pm-V_N(w)|
\sum_d\frac{|\widehat a_N(d)|}{\varphi(d)}.
\]

No pointwise beta ordering is being used as a density estimate.

---

## 8. Exact atoms including beta

For each retained history \(h\), attach \(b_N^+\) when \(\varepsilon_h=+1\), and attach \(b_N^-\) when \(\varepsilon_h=-1\). Then

\[
\boxed{
\rho_N^{\rm up}(q)
=
\sum_{h\in\widehat{\mathcal H}}
\varepsilon_h\,
\mathbf 1_{\rm sf}(q)
\frac{
\bigl(\mathcal N_h*b_N^{\operatorname{sgn}(\varepsilon_h)}\bigr)(q)
}{M_h}.
}
\]

This is an exact finite atom expansion. The squarefree indicator remains in the physical coefficient.

The atom index set is finite and fixed by the policy mesh. The interval endpoints depend on \(N\), but the number of labels, histories, states, and atoms does not.

---

## 9. Marked slots and residual factorials

There are two safe conventions.

### 9.1 Canonical all-slot convention

Include marked slots and residual slots in one list \(L\). Let \(m_I(L)\) count all slots carrying label \(I\), and set

\[
M_L=\prod_I m_I(L)!.
\]

Then the exact normalized squarefree convolution is

\[
\mathbf 1_{\rm sf}\frac{\mathcal N_L}{M_L}.
\]

This convention is always valid, even if marked and residual slots use the same interval label.

### 9.2 Source’s residual-only convention

Suppose the marked label set and residual label set are disjoint. Let

\[
H=\mathcal N_{\rm marked},
\qquad
M_{\rm mk}
=
\prod_I m_{I,\rm marked}!,
\]

and let

\[
M_{\rm res}
=
\prod_I m_{I,\rm residual}!.
\]

Then, on squarefree support,

\[
\frac{H*\mathcal N_{\rm residual}}{M_{\rm res}}
=
M_{\rm mk}
\left(
\frac{H}{M_{\rm mk}}
*
\frac{\mathcal N_{\rm residual}}{M_{\rm res}}
\right).
\]

Thus the marked multiplicity \(M_{\rm mk}\) is an external scalar, exactly as the source intends. If marked and residual labels overlap, this residual-only formula is not the correct normalization; one must use the canonical all-slot factorial \(M_L\), or expand the marked convolution into the full slot list.

No marked multiplicity is silently discarded.

---

## 10. Exact three-factor tensor identity

Fix an atom with slot list

\[
L=J_1\sqcup J_2\sqcup J_3.
\]

Let \(m_{I,j}\) be the number of slots in \(J_j\) carrying label \(I\), and set

\[
M_j=\prod_I m_{I,j}!,
\qquad
M=\prod_I m_I(L)!.
\]

Define

\[
\gamma_j=\frac{\mathcal N_{J_j}}{M_j}.
\]

For every group,

\[
\mathcal N_{J_j}(n)
=
\frac{M_j}{\prod_p\nu_{p,j}(n)!}
\]

on its support. Hence

\[
0\le \gamma_j(n)\le1.
\]

If a group is empty, then \(M_j=1\) and \(\gamma_j=\delta_1\).

Since convolution is associative,

\[
\mathcal N_L
=
\mathcal N_{J_1}*\mathcal N_{J_2}*\mathcal N_{J_3}.
\]

Therefore

\[
\boxed{
\frac{\mathcal N_L}{M}
=
\frac{M_1M_2M_3}{M}
\bigl(\gamma_1*\gamma_2*\gamma_3\bigr).
}
\]

If the beta factor is attached to group three, define

\[
\gamma_3
=
\frac{\mathcal N_{J_3}}{M_3}*b_N^\pm.
\]

Because the beta support is disjoint from the rough interval labels, the small/rough factorization is unique, and \(\gamma_3\) remains one-bounded. The same argument works with beta attached to another group.

Thus the physical atom is

\[
\epsilon\,
\mathbf 1_{\rm sf}
\left[
\frac{M_1M_2M_3}{M}
(\gamma_1*\gamma_2*\gamma_3)
\right].
\]

The scalar

\[
\epsilon\frac{M_1M_2M_3}{M}
\]

is fixed. It can be larger than one, but it is not \(N\)-dependent.

If a marked factor is retained separately, put its normalized convolution into \(\gamma_1\), with the marked multiplicity scalar kept externally. This is the abstract lemma used by the source’s `coef:tensor-identity`.

### Factorwise \((q_i,N)=1\)

Every interval indicator \(\pi_I\) excludes primes dividing \(N\). The beta coefficients exclude primes dividing \(N\). A marked factor is either built from the same masked indicators or is explicitly masked by \(\mathbf 1_{(m,N)=1}\). Therefore

\[
\operatorname{supp}\gamma_j
\subseteq
\{m:(m,N)=1\}.
\]

This gives the factorwise residue-coprimality required by the medium proposition.

---

## 11. Whole-box meaning of \(p_3\)

For a \(W\)-branch atom cell \(\mathscr B\), let \(\bar u_3(\mathscr B)\) be the fixed upper endpoint of the third exponent coordinate in base \(N\). Define

\[
\bar p_3(\mathscr B)
=
N^{\bar u_3(\mathscr B)}
=
x^{q_0\bar u_3(\mathscr B)},
\qquad
q_0=\log_xN.
\]

In base-\(x\) notation, write

\[
\bar t_3^x(\mathscr B)=q_0\bar u_3(\mathscr B).
\]

The required whole-box hypothesis is

\[
\boxed{
\bar t_3^x(\mathscr B)\le u_0-v_0.
}
\]

Then every eligible actual third prime in the box satisfies

\[
p_3\le \bar p_3(\mathscr B)\le x^{u_0-v_0}.
\]

If a failing slot has whole-cell upper endpoint \(c\), then

\[
x^{v_0}<x^{v_0}c\le x^{u_0}.
\]

This is the required endpoint-only interpretation. If \(p_3\) means the actual third prime of an individual tuple, the group partition can vary from tuple to tuple, and no single fixed \(J_1,J_2,J_3\) exists for the atom. That interpretation must be rejected.

The same rule applies to \(b_I\): the selected subset and its endpoint value must be fixed on the atom cell. An actual-prime-dependent \(b_I\) cannot silently be treated as a fixed convolution label.

---

## 12. Three-factor packing and the \(C<1\) interface

Use the source’s notation

\[
\theta_{\rm cov}=q_0\ell_{\rm aux}+2\zeta,
\qquad
D=x^{q_0\ell_{\rm aux}},
\qquad
A_m=Ux^{-\zeta}.
\]

The selected-slot exponent \(b_I\) is measured in base \(x\).

### 12.1 Case \(C\ge1\)

Let

\[
C=\frac{D}{A_mx^{b_I}}\ge1.
\]

Put the selected slots in group two. Insert the remaining slots greedily into capacities \(A_m\) and \(C\). The selected-square condition gives, at each insertion,

\[
t^2
\le
\text{product of the two remaining capacities}.
\]

Therefore at least one capacity accepts the slot. The resulting endpoints satisfy

\[
B_1\le A_m,\qquad
B_2=x^{b_I},\qquad
B_3\le C.
\]

The source’s three monomial estimates then apply unchanged.

### 12.2 Case \(C<1\) and \(D>A_m\)

Here

\[
1<\frac{D}{A_m}<x^{b_I}.
\]

Use the full-square greedy packing into capacities

\[
A_m,\qquad \frac{D}{A_m},
\]

and set

\[
B_1\le A_m,\qquad
B_2\le \frac{D}{A_m},\qquad
B_3=1.
\]

The condition \(D/A_m>1\) is now explicit. The first monomial uses

\[
A_m^2B_2\le A_mD.
\]

A sufficient reserve is

\[
\log_xA_m\le \frac13-\frac{\zeta}{2},
\qquad
q_0\ell_{\rm aux}\le\frac58-2\zeta,
\]

because then

\[
A_mD
\le
x^{1/3-\zeta/2}x^{5/8-2\zeta}
=
x^{23/24-5\zeta/2}.
\]

The last two monomial estimates use

\[
b'=\log_x(D/A_m)<b_I\le u_0.
\]

### 12.3 Separate case \(C<1\) and \(D\le A_m\)

The source’s two-capacity construction would introduce the invalid endpoint \(D/A_m\le1\). Instead, use the full-square conditions to put all residual slots in group one.

If the ordered upper endpoints are \(t_1,\ldots,t_r\), the full-square conditions give

\[
S_{j-1}+2t_j\le q_0\ell_{\rm aux}.
\]

By induction,

\[
S_j
=
S_{j-1}+t_j
\le
\frac{q_0\ell_{\rm aux}+S_{j-1}}2
\le q_0\ell_{\rm aux}.
\]

Hence the product endpoint of all slots is at most \(D\). Since \(D\le A_m\), set

\[
B_1\le D\le A_m,\qquad
B_2=B_3=1.
\]

The monomial bounds are then easier. For example, using \(A_m\le x^{1/3-\zeta/2}\),

\[
A_m^2\le x^{2/3-\zeta}<x^{1-4\zeta}
\]

for the fixed small \(\zeta\) range, and

\[
N^\vartheta A_mB_1
\le
x^{q_0\vartheta+2/3-\zeta}
\]

has a large margin below \(x^{2-4\zeta}\) for the source’s \(q_0\)-neighborhood. The third monomial is similarly below its target. If beta is attached to the empty third group, its support costs are charged exactly as in the source’s reserve ledger.

Thus no factor endpoint below one is introduced.

### 12.4 \(W\)-branch capacity reserve

For the initialization

\[
A_m,\qquad x^{v_0},\qquad
\frac{D}{A_mx^{v_0}},
\]

the third capacity is at least one provided

\[
q_0\ell_{\rm aux}
-
\log_xA_m-v_0\ge0.
\]

Using

\[
v_0=2(q_0\ell_{\rm aux}+2\zeta)-1
\]

and \(\log_xA_m\le1/3-\zeta/2\), a sufficient condition is

\[
\boxed{
q_0\ell_{\rm aux}
\le
\frac23-\frac72\zeta.
}
\]

Together with the whole-box \(p_3\) condition, this makes the \(W\)-branch endpoint-only.

---

## 13. Two-sided \(q_0\) continuity

The source’s strict inequalities are finite in number. After the finite policy and all endpoint choices are fixed, write them as

\[
f_j(q_0)>0.
\]

On each finite compact policy piece, the \(f_j\) are continuous. If the source has positive margins at \(q_0=1\), there is a \(\kappa_->0\) such that all inequalities remain strict on

\[
q_0\in[1-\kappa_-,1+\kappa_*].
\]

This is the required two-sided replacement for the source’s one-sided interval.

For a complete scale \(x=CN\), \(C>1\),

\[
q_0
=
\frac{\log N}{\log N+\log C}
=
1-O\!\left(\frac1{\log N}\right)<1,
\]

so eventually \(q_0\in[1-\kappa_-,1+\kappa_*]\). The same conclusion follows from \(c_0x\le N\) with fixed \(c_0\). No endpoint constant is moved into an \(o(1)\).

---

## 14. Partitioning atoms before arithmetic

The order of operations is:

1. Fix the finite rational endpoint mesh, policy table, outer/inner choices, parity closure, beta schedule, and marked-family list.
2. Enumerate all finite label histories and form the atoms.
3. For each atom, fix its selected subset, \(b_I\), \(C\)-case, \(W\)-branch, and three-group partition using only whole-cell endpoint data.
4. Attach the beta factor according to the atom’s sign.
5. Only then form the arithmetic progression discrepancy and apply the medium, low-rank, or long-variable estimates.

No atom is split after a residue class, modulus, prime product, or discrepancy is observed. The factorization partition is not tuple-dependent.

The atom count is finite:

\[
|\mathfrak A|
\le
(\text{fixed number of policy states})
\sum_{r\le R}
\binom{r+K-1}{K-1}
\]

plus the fixed marked-family multiplicity. It depends on the fixed mesh and accuracy, not on the number of primes in an interval and not on an unpriced \(N^\varepsilon\).

The later smooth dyadic charts in the analytic argument are not coefficient atoms. Their logarithmic number is paid separately by the source’s stronger logarithmic accuracy.

---

## 15. Actual prime products and square-collision error

The atom convolution is over actual primes:

\[
\pi_I(p)=1
\]

only for actual primes \(p\in I\). The exponent coordinates are used only to define the finite interval endpoints and policy cells. They do not replace the actual product \(p_1\cdots p_k\) in the progression sum.

The physical coefficient keeps

\[
\mathbf 1_{\rm sf}.
\]

For the analytic tensor comparison, replace

\[
\mathbf 1_{\rm sf}\frac{\mathcal N_L}{M}
\]

by the unrestricted normalized convolution. The difference is supported on integers containing a repeated prime. With the beta factor supported below \(w\), and all marked/residual rough labels supported at or above \(w\), every such repeated prime is at least \(w\), apart from any separately treated small-prime factor, which is squarefree by construction.

For support \(q\le D_*=N^{\theta_*}\), the literal collision estimate is

\[
\sum_{\substack{q\le D_*\\p^2\mid q\text{ for some }p\ge w}}
\left(
\frac{N}{q}
+
1
+
\frac{N}{\varphi(q)}
\right)
\ll
(N+D_*)w^{-1+o(1)}.
\]

The three terms retain their distinct meanings:

- \(N/q\): complete-tuple count;
- \(N/\varphi(q)\): exact coprime mean;
- \(1\): endpoint/per-modulus contribution.

The exact complete product equal to \(N\) remains a separate case. No divisor function is evaluated at zero.

---

## 16. The actual source-consumer bridge

For the repaired finite policy, the exact bridge is

\[
\boxed{
\rho_N^{\rm up}
=
\sum_{\alpha\in\mathfrak A}
\epsilon_\alpha\,
\mathbf 1_{\rm sf}
\left[
C_\alpha
\bigl(
\gamma_{1,\alpha}*\gamma_{2,\alpha}*\gamma_{3,\alpha}
\bigr)
\right],
}
\]

where

\[
C_\alpha
=
\frac{M_{1,\alpha}M_{2,\alpha}M_{3,\alpha}}{M_\alpha}
\]

and one of the \(\gamma_{j,\alpha}\) contains the appropriate beta factor. The index set \(\mathfrak A\) is finite and fixed by the finite policy mesh.

This proves, rather than assumes, the source-consumer interface:

- the physical coefficient has an exact signed finite atom expansion;
- every factor is one-bounded;
- every factor has \((q_i,N)=1\);
- repeated labels and marked multiplicities are normalized explicitly;
- the physical squarefree restriction remains literal;
- the unrestricted tensor replacement has the displayed collision error;
- the total external scalar norm is finite because \(\mathfrak A\) is finite.

The same \(\rho_N^{\rm up}\) is used in:

1. the pointwise majorant;
2. the density calculation;
3. the distribution estimate.

No distribution-friendly replacement coefficient is introduced.

---

## 17. What remains conditional for the original source

The following source-consumer assumptions must be made explicit.

1. **Cell constancy:** the source’s concrete finite policy must be defined on finite ordered interval boxes, or must be replaced by the repaired table above.
2. **Beta identification:** the physical \(B^\pm\) must be identified with the explicit \(P_N(w)\)-supported pair in Section 6, or another pair with the same ordering, density, support, and coprimality properties must be supplied.
3. **Marked/residual convention:** either marked and residual labels are disjoint, or the canonical all-slot factorial normalization must be used.
4. **Endpoint reserves:** the \(C<1\), \(W\)-branch, and beta-support inequalities must be included in the fixed parameter ledger.
5. **Density budget:** the outer/inner wall cost and parity-closure cost must fit inside the source’s existing finite-realization allowances. No numerical rerun is performed here.
6. **Two-sided \(q_0\):** the strict compactness argument must be stated on both sides of \(1\).

If the source’s concrete finite policy does not satisfy item 1, then the exact source-policy atom expansion is not established. The valid abstract constructive lemma remains the finite label-history expansion above.

---

## Self-audit

- **Product-threshold issue:** I did not replace \(\mathbf 1_{p_1\cdots p_r\le N^\lambda}\) by a separable convolution. The repaired policy freezes the decision on the whole interval cell; the source’s original policy is not claimed exact without that condition.
- **Signs:** odd retained histories carry \(-1\), even retained histories carry \(+1\). The parity closure changes only retained odd histories from \(-1\) to \(0\), so coefficientwise majorization is exact.
- **Repeated labels:** \(m_I!\) is used for repeated interval labels. Repeated actual primes are handled by the global \(\mathbf 1_{\rm sf}\), not by a second normalization.
- **Marked slots:** the residual-only convention is valid only under disjoint marked/residual labels. Otherwise the all-slot factorial convention is used.
- **Beta convolution:** the divisor-sum calculation uses \(B^\pm(n/d)\). The literal \(B^\pm(n)\) version would not be the convolution calculation.
- **Beta density:** the explicit \(1/\varphi(e)\) Bonferroni gap is proved, not inferred from pointwise ordering.
- **Coprimality:** the \((q_i,N)=1\) masks are built into every interval indicator and beta factor.
- **Endpoints:** \(p_3\) is a whole-box upper endpoint; \(D\le A\) is handled separately; the two-sided \(q_0\) interval follows from finite strict continuity.
- **Atom count:** no enumeration of actual primes or beta divisors is used. The number of atoms is fixed by the finite mesh and policy graph.
- **Collision error:** the physical squarefree indicator remains present; the unrestricted replacement is used only in the analytic comparison, with the repeated-prime error kept literal.
- **Scope:** no spectral theorem, medium-convolution theorem, or numerical-cell certificate is reproved here.
