## Decision card

**Overall: FAIL as a proof of concrete source closure; PASS for the finite abstract interface; CONDITIONAL for the repaired policy as an admissible source policy.**

“FAIL” here means that the proof does not reach the source coefficient, not that the abstract construction is false.

| Scope | Verdict | Reason |
|---|---|---|
| Finite label-history atoms, beta attachment, and three-factor tensor algebra | **PASS, with local corrections** | The interval-history normalization, signs, repeated-label factorials, global squarefree restriction, \(n/d\) beta evaluation, and tensor identity are correct after fixing the closure proof and one marked-overlap remark. |
| A real admissible finite causal policy | **CONDITIONAL** | A cell-constant endpoint table can be defined, but finite-rank leaves, local realizability of the closure by admissible caps, q\(_0\)-dependent endpoints, and all support reserves must be stated explicitly. |
| Actual numerical-density/source closure | **FAIL / STOP** | The repaired coefficient is not proved identical to the source’s concrete \(a_N\), and the added closure/wall mass has no bound showing that it fits the prescribed allowances. |

No conclusion about \(G(a)\), the complete Chan argument, or the spectral estimates follows.

---

## 1. Prefix closure and odd first exits

Let \(\mathcal T_0\) be prefix-closed and have no even first exits. Put
\[
E=\{e\in\mathcal T_0:|e|\ \text{even}\},
\qquad
\widehat{\mathcal T}
 =\{h:h\preceq e\text{ for some }e\in E\}.
\]

The candidate’s sentence

> “no even first exits implies every even history in the finite graph belongs to \(\mathcal T_0\)”

is false. An even history below an excluded odd prefix is also excluded. The proposed closure nevertheless works, for a different reason.

### Correct closure proof

1. \(\widehat{\mathcal T}\subseteq\mathcal T_0\), because every prefix of a retained history is retained.
2. Every retained even history belongs to \(\widehat{\mathcal T}\).
3. \(\widehat{\mathcal T}\) is prefix-closed.
4. It has no even first exits. Indeed, suppose an even \(h\) were a first exit from \(\widehat{\mathcal T}\). Its odd parent \(u\) belongs to \(\widehat{\mathcal T}\), hence to \(\mathcal T_0\). Since an even retained history would belong to \(\widehat{\mathcal T}\), one must have \(h\notin\mathcal T_0\). Thus \(h\) would be an even first exit from \(\mathcal T_0\), a contradiction.

This is the actual needed property: retain every retained even history and all its prefixes; do not retain every even history in the ambient graph.

The coefficient proof also needs correction. For every history \(h\),

- if \(h\) is even and retained, it remains retained;
- if \(h\) is even and excluded, it cannot be a prefix of a retained even history, since prefix-closure would then retain \(h\);
- if \(h\) is odd, the closure can only change a retained coefficient \(-1\) to \(0\); it never adds an excluded odd history.

Therefore
\[
\widehat a_N(h)\ge a_N^0(h)
\]
coefficientwise. The candidate’s claim that every even history has \(a_N^0=+1\) should be deleted.

### Literal finite example

Take the finite ordered prime set \(\{5,3\}\), with singleton labels. Let
\[
\mathcal T_0=\{1,3\}.
\]
The complete prefix graph also contains \(5\) and \(15\). Its only first exit is \(5\), of odd rank; \(15\) is excluded because its parent \(5\) is excluded. Thus there are no even first exits, but the even history \(15\) is not retained.

Here
\[
E=\{1\},\qquad \widehat{\mathcal T}=\{1\}.
\]
The coefficients are
\[
a^0(1)=1,\quad a^0(3)=-1,\quad a^0(5)=a^0(15)=0,
\]
and
\[
\widehat a(1)=1,\quad
\widehat a(3)=\widehat a(5)=\widehat a(15)=0.
\]
Thus the closure has a strict coefficient gain at the odd terminal history \(3\):
\[
\widehat a(3)-a^0(3)=1.
\]

In fact, if the graph contains every possible child, then
\[
\mathcal T_0\setminus\widehat{\mathcal T}
\]
consists precisely of retained odd terminal histories. If a retained odd history had any possible child, that child would be an even first exit if excluded, which is impossible. Consequently, a nontrivial closure is not available merely from “no even first exits”; it comes only from genuinely terminal odd nodes.

As written, the closure is defined using retained even descendants and therefore looks ahead. It becomes causal if one first proves the terminal characterization and removes an odd history using only the fixed alphabet/support data. Otherwise the safe causal choice is \(\widehat{\mathcal T}=\mathcal T_0\), losing the strict gain.

### Finite-rank leaves

A fixed maximum rank \(R\) is not by itself enough. If enumeration simply stops at an odd rank while omitted children exist in the finite prime universe, those children are even first exits. One must either:

- include all possible children when testing first exits;
- choose the truncation so omitted first continuations have the required parity; or
- encode the residual continuation at leaves as an explicit coefficient atom.

The natural support bound helps: if every rough prime is at least \(N^{\eta_0}\) and rough support is at most \(N^{\theta_*}\), then the rough rank is at most \(\theta_*/\eta_0\). But the leaf convention still has to be stated.

---

## 2. Coefficient identities

### 2.1 Ordered history atoms: PASS

For a nonincreasing label history \(h\), with \(m_I(h)\) slots carrying the disjoint label \(I\),
\[
\mathcal N_h=\underset I *\pi_I^{*m_I(h)},
\qquad
M_h=\prod_I m_I(h)!.
\]
On its unrestricted support,
\[
\mathcal N_h(d)
=
\frac{M_h}{\prod_p\nu_p(d)!}.
\]
After applying \(\mathbf1_{\rm sf}\), every \(\nu_p(d)\in\{0,1\}\), so
\[
\mathbf1_{\rm sf}(d)\frac{\mathcal N_h(d)}{M_h}
\]
is exactly the indicator of the corresponding squarefree label history.

The two multiplicities are correctly distinguished:

- \(m_I!\) counts permutations of slots carrying the same interval label;
- \(\nu_p!\) counts repeated choices of the same actual prime.

There is no second division by \(\nu_p!\) after squarefree restriction. The signed expansion
\[
\widehat a_N
=
\sum_{h\in\widehat{\mathcal T}}
(-1)^{|h|}
\mathbf1_{\rm sf}\frac{\mathcal N_h}{M_h}
\]
is exact because the squarefree history supports are disjoint.

### 2.2 Beta attachment and \(n/d\): PASS

For
\[
\rho_N^{\rm up}
=
\widehat a_N^+*b_N^+
-
\widehat a_N^-*b_N^-,
\]
the divisor sum is
\[
R_N(n)
=
\sum_{d\mid n}
\left[
\widehat a_N^+(d)B_N^+(n/d)
-
\widehat a_N^-(d)B_N^-(n/d)
\right].
\]
The quotient \(n/d\) is essential. The source’s shorthand \(B^\pm(n)\) in the termwise comparison should be corrected to \(B^\pm(n/d)\).

Because the rough and small-prime universes are disjoint,
\[
\mathbf1_{(n/d,P_N(w))=1}
=
\mathbf1_{(n,P_N(w))=1}
\]
for rough \(d\). The explicit even-order Brun choice gives
\[
B_N^-\le I_0\le B_N^+,
\]
including at \(n=0\), and its \(1/\varphi(e)\) density gap is correctly bounded. Its support exponent
\[
\eta_0(H_N+1)=o(1)
\]
is also correct.

The exact beta atoms
\[
\epsilon_h\,
\mathbf1_{\rm sf}
\frac{\mathcal N_h*b_N^{\operatorname{sgn}(\epsilon_h)}}{M_h}
\]
are valid. The beta convolution remains one-bounded because small/rough factorization is unique.

### 2.3 Marked/residual overlap: PASS after a routine correction

For raw slot convolutions, let \(L=M\sqcup R\) be the marked and residual slot lists. Then
\[
\frac{\mathcal N_M*\mathcal N_R}{M_R}
=
M_M
\left(
\frac{\mathcal N_M}{M_M}
*
\frac{\mathcal N_R}{M_R}
\right),
\qquad
M_M=\prod_I m_{I,M}!,
\]
as an algebraic identity. This does **not** require marked and residual labels to be disjoint.

More directly, if all slots are split into three groups and \(M_j\) counts all label multiplicities in group \(j\), then
\[
\frac{\mathcal N_L}{M_R}
=
\frac{M_1M_2M_3}{M_R}
(\gamma_1*\gamma_2*\gamma_3).
\]
Thus the source’s residual-only convention can be retained without a label-disjointness assumption. Overlap can create repeated actual-prime assignments across marked and residual slots, but:

- global \(\mathbf1_{\rm sf}\) removes them physically;
- the unrestricted replacement pays for them in the rough-prime collision sum;
- each \(\gamma_j=\mathcal N_{J_j}/M_j\) remains individually one-bounded.

If the source’s “marked convolution” is not a raw slot convolution, it still needs an explicit normalization. The candidate’s statement that overlap invalidates the residual-only formula is too strong.

### 2.4 Tensor identity and external scalars: PASS

For a fixed partition \(L=J_1\sqcup J_2\sqcup J_3\),
\[
\frac{\mathcal N_L}{M}
=
\frac{M_1M_2M_3}{M}
(\gamma_1*\gamma_2*\gamma_3),
\qquad
\gamma_j=\frac{\mathcal N_{J_j}}{M_j},
\]
is exact. Empty groups contribute \(\delta_1\). Attaching \(b_N^\pm\) to one group preserves one-boundedness because its prime support is disjoint from every rough label.

The external scalar is fixed by the finite slot multiplicities. It need not be bounded by one, but it introduces no \(N^\varepsilon\) factor.

### 2.5 Coprimality and square collisions: PASS for the constructed factors

The interval indicators and beta coefficients exclude primes dividing \(N\), so each constructed factor has support in \((q_i,N)=1\). A separately supplied marked factor must be explicitly masked or constructed from the same indicators.

The global squarefree removal is supported on a repeated rough prime \(p\ge w\). The candidate’s bound
\[
\sum_{\substack{q\le D_*\\p^2\mid q\text{ for some }p\ge w}}
\left(\frac Nq+1+\frac N{\varphi(q)}\right)
\ll (N+D_*)w^{-1+o(1)}
\]
is consistent with the three distinct roles of \(N/q\), \(N/\varphi(q)\), and \(1\). The exact product \(N\) remains a separate case; no divisor function is evaluated at zero.

### 2.6 Same repaired coefficient: PASS within the repair

The candidate uses the same
\[
\rho_N^{\rm up}
\]
in the majorant, density identity, and distribution expansion. It does not substitute a different distribution-friendly coefficient. This statement is valid for the repaired coefficient itself; identification with the source’s existing coefficient is a separate issue.

---

## 3. Real policy and source identification

The candidate correctly observes that an atom can encode fixed conditions
\[
p_i\in I_i,
\]
but cannot exactly encode an oblique product wall such as
\[
p_1p_2p_3<N^\lambda
\]
when it cuts through an interval box. The proposed outer/inner table is therefore a genuine repair: it changes the policy so that every decision is constant on a whole cell.

The history lemma proves an implication:
\[
\text{cell-constant finite source policy}
\quad\Longrightarrow\quad
\text{exact finite history-atom expansion}.
\]
The supplied source says that it uses “outer endpoint tests,” “inner tests,” and “whole atom endpoint data,” but it does not display the actual finite table or verify that every cap, branch, membership, and factorization decision is constant on its boxes. The candidate’s generic table is therefore a valid replacement policy, not a proof that the source’s already-defined \(a_N\) equals the repaired \(\widehat a_N\).

There are two further policy qualifications:

1. The closure comparison is only
   \[
   \widehat a_N\ge a_N^0.
   \]
   It does not by itself compare the repaired policy with the source’s ideal/raw coefficient. That comparison must come from the source’s outer/inner parity rules and must be retained when the table is changed.

2. A prefix-closed odd-exit tree is not automatically an admissible cap policy. If an odd terminal history is removed, one must show that the removal is realizable by an allowed causal cap decision while preserving all support inequalities. Otherwise that history must be retained.

A minor endpoint generalization is also needed. The source has endpoints such as \(x^a=N^{a/q_0}\), so not every factorization endpoint is \(N^r\) with a fixed rational \(r\). The history lemma itself works unchanged for finitely many ordered endpoint functions \(N^{r_j(q_0)}\), or after a finite q\(_0\)-partition. Rationality is not essential; fixed ordering and disjointness are.

---

## 4. Density budget: the decisive unpaid interface

The candidate’s bound
\[
\Delta_{\rm par}
=
\sum_{h\in\mathcal D_{\rm par}}
\sum_{d\in\operatorname{supp}K_h}\frac1{\varphi(d)}
\le
\sum_{h\in\mathcal D_{\rm par}}
\prod_I
\frac1{m_I(h)!}
\left(\sum_{p\in I}\frac1{p-1}\right)^{m_I(h)}
\]
is a valid crude bound, but it proves only finiteness. On positive-exponent intervals, the reciprocal-prime sums have positive limiting size. Refining the mesh does not force this quantity to zero.

Moreover, for the physical beta-attached coefficient, removing an odd history changes the density by
\[
S(\widehat\rho_N^{\rm up})-S(\rho_{N,0}^{\rm up})
=
L_N^-\,\Delta_{\rm par},
\]
because an odd history carries \(b_N^-\). Since \(L_N^-\) need not be nonnegative, the physical change is not automatically positive. An upper error bound must at least control the corresponding absolute beta factor and the ideal projection term.

The assertion that all relevant cells are “near zero” or already in the source’s discarded tails is not proved. Terminal odd leaves can lie in compact positive-mass regions. Likewise, finiteness of the atom set and finiteness of the total external scalar norm may be enough for distribution estimates after choosing stronger logarithmic accuracy, but they say nothing about fitting a prescribed density allowance.

Therefore the new closure/wall cost has not been shown smaller than the source’s fixed realization allowance. This is not a numerical rerun issue; it is a missing mesh-limit/mass estimate.

---

## 5. Endpoint and reserve checks

- **Whole-box \(p_3\):** The candidate’s repair is correct. The source must define \(p_3\) as a uniform whole-cell upper endpoint. An actual tuple-dependent third prime would make the group partition vary inside the atom.

- **\(C<1\), \(D>A_m\):** The two-capacity packing is valid provided
  \[
  \log_x(D/A_m)>0.
  \]
  A sufficient fixed condition is
  \[
  q_0\ell_{\rm aux}>\frac13-\frac{\zeta}{2},
  \]
  together with the stated upper reserve
  \[
  q_0\ell_{\rm aux}\le\frac58-2\zeta.
  \]

- **\(D\le A_m\):** The candidate’s separate all-in-group-one construction is sound. The full-square induction gives total product endpoint at most \(D\), hence
  \[
  B_1\le D\le A_m,\qquad B_2=B_3=1.
  \]
  The displayed monomial estimates then have large margins, subject to the fixed small-\(\zeta\) range and the beta-support charge.

- **\(W\)-branch:** The condition
  \[
  q_0\ell_{\rm aux}\le\frac23-\frac72\zeta
  \]
  correctly ensures \(D/(A_mx^{v_0})\ge1\). One should also record \(v_0\ge0\), so the middle capacity is not below one.

- **Two-sided \(q_0\):** The compactness repair
  \[
  q_0\in[1-\kappa_-,1+\kappa_*]
  \]
  is correct and covers the allowed \(q_0<1\) endpoint.

- **Direct \(A_m\to U\) arithmetic:** The source’s quoted savings
  \[
  \zeta,\quad 2\zeta,\quad \frac9{16}\zeta
  \]
  do not follow by direct substitution. Since \(U=A_mx^\zeta\), the direct savings are
  \[
  2\zeta,\qquad 3\zeta,\qquad
  (3+2\vartheta)\zeta=\frac{55}{16}\zeta.
  \]
  The weaker quoted list needs a separate reserve ledger.

- **Beta factor support:** An exact one-bounded beta convolution is not automatically a single factor supported on one dyadic shell. Its support from \(1\) to \(w^{H_N+1}\) should be split into dyadic shells before invoking the medium proposition. This is polylogarithmic rather than \(N^\varepsilon\), but it should be charged explicitly.

---

## 6. Single stop point for the source claim

The exact source-consumer bridge still requires:

1. an explicit finite cell-constant table identifying the source’s actual \(a_N\), rather than merely defining a new repaired coefficient; and
2. a quantitative mesh/closure mass bound showing that the wall and odd-leaf changes fit inside the source’s fixed density allowances.

Neither is supplied. Accordingly, the concrete source-closure claim stops here. The corrected finite history/tensor lemma remains a useful verified abstract interface, but it does not authenticate the source’s numerical coefficient or any downstream Goldbach conclusion.

## Self-audit

- No spectral theorem, medium-convolution proof, or numerical-cell certificate was rechecked.
- Repeated labels, repeated actual primes, signs, beta quotients, marked multiplicities, factorwise masks, squarefree collisions, and endpoint cases were checked directly.
- The closure’s false explanatory sentence was separated from its valid conclusion.
- “FAIL” is a proof-closure verdict, not a counterexample to the abstract lemma.
- No claim about \(G(a)\) or complete Chan authentication is made.
