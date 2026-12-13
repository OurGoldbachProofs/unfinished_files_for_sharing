## Decision

**Literal verdict:** author25 is incomplete; the cover and four inequalities are not certified, but no admissible counterexample is established. Repairable components are the rank/mesh bound, equality clipping, the \(W\) endpoint arithmetic, parameter ordering, and the displayed \(u_0-v_0\) algebra. The proposed \(I=\{2\}\) is not a repair: a numerical gate interval neither establishes a retained policy history nor preserves the required \(\lambda\)-to-\(\ell\) support relation. The first unresolved interface is the fixed finite policy/certificate table: it must identify the tie-inherited history at the first-stop box and provide uniform quantitative margins for exponent, capacity, and reassignment estimates. Sections 4–6 instead assume those estimates. Even after a boundary history is supplied, the \(Q_i\) exponent bounds and dyadic constants are not derived. Thus the result is “not proved,” not “false.”

## Checked repairs

### 1. Rank and mesh

“First twenty” counts numerical gain valuations, not rough ranks. Let \(J\) be the actual finite rank cutoff chosen after \(\omega\); inherited descendants can exceed ranks \(8\) or \(20\).

For \(\|U-L\|_\infty\le\tau\),
\[
|F_r(U)-F_r(L)|
 \le (r-1)\tau+3\tau=(r+2)\tau,
\]
so the required odd-test allowance is \((J+2)\tau\), not \(22\tau\).

For a full gate,
\[
|\Delta(S_{r-1}+2t_r)|\le(r+1)\tau.
\]
For a complement gate, the exact safe bound is
\[
\left(|I|+\#\{i<r:i\notin I\}+2\right)\tau;
\]
when \(I\subseteq\{1,\ldots,r-1\}\), this is \((r+1)\tau\). Also,
\[
|\Delta v(b_I)|\le \frac32|I|\tau,\qquad
|\Delta W(t_3)|\le\frac38\tau.
\]
All these allowances must be uniform in the source-defined \(J\).

### 2. The proposed first-stop history

At
\[
L=(\rho_0,1/16,1/16,1/16),\qquad \rho_0=19/96,
\]
one has
\[
3\rho_0=v(\rho_0)=19/32,
\]
whereas
\[
v(1/16)=\min(17/32,51/64)=17/32.
\]
The candidate’s numerical gate calculation does give
\[
\max(1/2,\text{gates})<17/32.
\]
But the prescribed support-compatible \(W\) choices have
\[
\ell=\lambda+e/4\quad\text{or}\quad\ell=\lambda+e,
\]
so the required ordering is \(\lambda<\ell\). If the retained physical baseline level is
\(\lambda=19/32\), then \(I=\{2\}\) would require
\[
\frac{19}{32}=\lambda<\ell<v(1/16)=\frac{17}{32},
\]
which is impossible. Thus the gate calculation is only a tentative numerical license, not a valid replacement history.

There are two legitimate possibilities, neither supplied by the candidate:

* use the actual tie-assigned inherited action on the equality component, with the surface \(t_1=\rho_0\) as a partition breakpoint; or
* verify that the fixed policy really retains an inherited \(W\)-action there.

For the latter, at \(L\),
\[
A_1(\rho_0)=\frac{115}{192},\qquad
W(1/16)=\frac{147}{256},
\]
and \(A_1>W\). For a sufficiently small positive box, \(\Gamma=A_1(L)\), hence
\[
\lambda=\frac{115}{192}-2e,\qquad
\ell=\frac{115}{192}-\frac74e.
\]
Choosing \(e<1/384\) gives both
\[
\lambda>3\rho_0,\qquad \ell>3\rho_0.
\]
This repairs the local arithmetic only if the source table confirms that inherited \(W\)-history.

### 3. What the finite compilation does not yet prove

The license \(\ell<v(b)\) alone gives
\[
b>2\ell-1,\qquad
b<\frac{19}{32}-\frac23\ell.
\]
Consequently,
\[
q_0b>2T-q_0-4\zeta,
\]
not automatically \(q_0b\ge2T-1\). A quantitative reserve and a separate treatment of \(q_0\le1\) and \(q_0>1\) are necessary. Likewise, the raw upper bound does not by itself imply either claimed upper envelope.

The algebra
\[
\frac{2-(2+2\gamma)T}{3-4\gamma}-(2T-1)
=
\frac{5-4\gamma-(8-6\gamma)T}{3-4\gamma}
\]
and
\[
\frac{2-2T-\alpha_0\gamma}{3}-(2T-1)
=
\frac{5-\alpha_0\gamma-8T}{3}
\]
is correct; at \(\gamma=7/32\), the first threshold is \(66/107\). But this does not prove that \(q_0b\) satisfies those envelopes.

The capacity and final estimates remain entirely unproved. Writing \(q_i=\log_xQ_i\), the four required logarithmic inequalities are
\[
q_1<u-\sigma,
\]
\[
2u+q_2+2q_3<1-8\sigma,
\]
\[
\gamma q_0+u+q_1+5q_2+2q_3<2-15\sigma,
\]
\[
(1+2\gamma)u+q_1+(5-2\gamma)q_2+(2+2\gamma)q_3<2-15\sigma.
\]
No formulas for the \(q_i\), uniform dyadic factors, or first-failure reassignment are supplied. The local estimate
\[
2q_0\ell_\beta\le\sigma/50,\qquad
(2+2\gamma)q_0\ell_\beta\le39\sigma/1600<\sigma/40
\]
is correct under \(q_0\ell_\beta\le\sigma/100\), but does not establish these four lines.

For the same compiler, the parameter order should be preserved: choose \(\eta\), hence \(\ell_\beta=\nu_0\eta\) and \(\omega=\nu_0\eta^2\); verify the coarse third margins; fix \(J\); choose \(\tau\); then choose \(\zeta,\sigma=\zeta/2000\); finally choose \(\kappa,\kappa_0\). The candidate chooses \(\zeta\) before \(J,\tau\) without proving that this change is harmless.

The exact missing source data are the retained history/equality table, its \(I,b_I,\lambda,\ell,\chi\), all endpoint reserves, the uniform capacity/reassignment inequalities, and the definitions and dyadic constants entering \(Q_1,Q_2,Q_3\).

## Self-audit

- The rank-four box is an exact stress box, not a claimed admissible counterexample; no individual prime tuple is used.
- Equality, inherited actions, \(W\), rank \(J\), \(q_0\), and dyadic scale were separated.
- No source validity was inferred from the abstract or citations.
- No signed prime-product, full distribution, PP, or \(G(a)\) claim is made.
