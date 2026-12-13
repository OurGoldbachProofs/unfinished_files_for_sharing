## Decision

**(i) Yes, conditionally on the accepted finite-cell premises and the analytic inputs listed below.** The 22 gains can be realized by one causal rank-\(1,\dots ,8\) policy. The potentially delicate \(G_{21},G_{22}\) pair is additive because the stated records are successive, not two comparisons with the same original baseline.

**(ii) Yes.** Even conservatively omitting both \(G_{21}\) and \(G_{22}\), the same \(K\) follows from the first twenty gains, with the supplied positive slack.

## 1. One causal finite policy

At rank \(j\), let the current action on a prefix cell be inherited unless one of the selected certificates supplies a rank-\(j\)-measurable replacement. If several replacements overlap, choose the admissible one with the larger certified lower bound. This is a policy choice, not merely a pointwise maximum of unrelated estimates, because the source facts make every relevant replacement either:

- a change at the current node,
- a change to the later residual after retaining the old admission, or
- a restoration explicitly allowed at the fifth rank.

The hierarchy is:

1. **Rank 3:** choose the \(T_3\) or \(W\) initialization, then apply the selected \(G_5,G_6\) actions.  
   The conditions \(a(x)<y<x\) or \(a(x)<y+z<x\) imply \(x>\mu _0\), since
   \[
   x>a(x)\iff x>\frac{25}{128}.
   \]
   Thus these actions are disjoint from the earlier witness-restricted patches below \(\mu _0\). Use only the selected coarse \(G_5\) bound and charge its old small-third limit once.

2. **Rank 4:** insert the disjoint \(G_1\) fourth boxes, retaining the inherited third cube.

3. **Rank 5:** apply \(G_2,G_3,G_4\).
   - \(G_2\)'s parentwise maximum is made at the fifth prefix; its 64 children are finite refinements of that same parent cell, not later prime slots.
   - \(G_3\)'s grid exclusions prevent overlap with the old parents and the coarser keys.
   - \(G_4\)'s negative-gap portions inherit the old action, while its positive-part and gate regions are fifth-prefix measurable. Hence positive-part Jensen does not create a new ancestor policy.

4. **Rank 6:** apply \(G_7,\dots,G_{14}\).
   - \(G_7\) replaces, rather than adds to, the earlier Jensen valuation.
   - \(G_8\)'s two descending additions are disjoint.
   - \(G_9,G_{10}\) use the actual adopted sixth action; an increase above \(D33\) contributes only the residual interval above \(D33\).
   - \(G_{11},G_{12}\) are separated by the stated tent signs.
   - For \(G_{13}\), the only counted identity is
     \[
     k(R_0,D33)+k(D33,M)=k(R_0,M)
     \]
     on the stated ordered subcells. The masks, the exclusion of \(G_{12}\), and the restriction of pattern \(1371\) above \(\max(R_0,A34)\) make this a current-node residual change, not an unpaid change of a rank-3 or rank-4 parent.
   - For \(G_{14}\), \(\lambda _5\le R17\), together with the old history passing below the buffered \(\lambda _3\), verifies the ancestor gates. Thus its four nonsingleton regions can be admitted at rank 6 without reopening an ancestor.

5. **Ranks 7 and 8:** apply \(G_{15},\dots,G_{20}\) on their certified domains. The 30/15/13/29 families are separated by the stated subset-interval or tent-half tests, so no cross-family double count occurs. The radial seed is counted once, and the final same-domain logarithmic valuations replace the older ones.

   For the third-minorant families, note
   \[
   A(s)-v(s)=
   \begin{cases}
   0,&s\le \mu _0,\\
   2(s-\mu _0),&s>\mu _0.
   \end{cases}
   \]
   Thus the 13-cell choice \(A(t_2+t_3)\) is the indicated \(v\)-component when \(t_2+t_3<\mu _0\). The 29-cell use of \(A(t_1)\) is justified by the accepted affine component inequalities of that named cell system, not merely by the displayed condition \(t_2+t_3>\mu _0\). These inequalities supply \(B_3\le L_3\); the strict-interior checks supply \(H_3,H_5,H_7<B_3\).

   Every adopted sixth increase satisfies
   \[
   \lambda _3^{\rm buf}\le \lambda _6\le R_6.
   \]
   For a retained seventh cube,
   \[
   \lambda _6-S_8>2t_7-t_8>t_8,
   \qquad M>R_6,
   \qquad M-S_8<3t_8.
   \]
   These telescope the actual sixth, seventh and eighth residuals. They do not require disjoint cylinders of different ranks.

### The \(G_{21},G_{22}\) identity

Let \(A\) be the adopted value on a fixed unequal-parent winner9 simplex, \(L\) the maximum of the certified log-floor values, and
\[
Q=\max\{L,\text{curvature-certified values}\}.
\]
Record 0200 changes \(A\) to \(L\), and record 0211 then changes \(L\) to \(Q\). Hence
\[
G_{21}=L-A,\qquad G_{22}=Q-L,
\]
so
\[
G_{21}+G_{22}=Q-A.
\]
This is one rank-8 action on the same parent, with no cap change. The radial equal-parent seed is a different domain. Thus there is no double counting here. If 0211 instead subtracted the original \(A\), this conclusion would fail; the stated “successive” clause is precisely what rules that out.

## 2. Finite-policy approximation

Choose all buffers coarse-to-fine, once, with rank-\(j\) decisions depending only on \(t_1,\dots,t_j\).

- Proper lower-dimensional walls may be trimmed. Their weighted contribution tends to zero after the stated positive truncations.
- Structural equality and inheritance regions are retained.
- At even nodes, retain the old admission first and alter only the later residual. At odd nodes, use the fixed strict/non-strict tie convention.
- Uniform compact-range Rosser convergence, continuity and monotonicity give dominated passage to the limiting policy. Choose every buffer on the conservative side, so the inequality direction is preserved.

The last-prime \(T_3\) loss is bounded by
\[
\frac{18h}{(\rho _0/2-h)^2}
 \left(\log^2\frac{\rho _0}{h}
       +2\log\frac{\rho _0}{h}+2\right),
\]
and the third coarse loss is at most \(4\cdot 10^6\chi\), with \(\chi<e/10\). Choose \(h,\chi\), the \(W\)-initialization slack, and then the finite meshes so that the **total** finite-policy loss is \(<u\). The positive cutoff \(t_8>53/13824\) and the finite number of cells make the constants fixed; no additional unbounded dependence on the mesh is introduced.

## 3. Physical compilation

Endpoint compilation gives coefficients \(c(d)\ge\lambda(d)\), using outer lower endpoints/non-strict tests at final even ranks and inner upper endpoints/strict tests at final odd ranks. The resulting fine support need not be prefix closed.

Use the same \(w=N^\omega\) in the rough decomposition and in the first-exit identity. For the unique squarefree decomposition \(d=ab\), with \(a\) composed of small primes and \(b\) \(w\)-rough, attach:

- an upper beta weight to \(b\) when \(c(a)>0\);
- a lower beta weight to \(b\) when \(c(a)<0\).

Thus
\[
\rho(ab)=c(a)\beta^{\operatorname{sgn}c(a)}(b).
\]
For every \(n\), the beta upper/lower inequalities give
\[
(\rho*1)(n)\ge (c*1_{\rm rough})(n)
              \ge (\lambda*1_{\rm rough})(n).
\]
The supplied first-exit identity then yields the required full majorant. Uniqueness of the small/rough decomposition prevents cross-term interference; the coefficients remain squarefree, supported away from primes dividing \(N\), and uniformly bounded.

Choose, in this order,
\[
\ell_\beta=\nu _0\eta,\qquad
\omega=\nu _0\eta^2,\qquad
J>\theta _*/\omega+2,
\]
and only then the fine mesh \(\tau\). The support/inflation audit gives \(d\le N^{.599}\), and the factorization margins remain strict. For the fixed coarse family, the prospective total error relative to \(V_N(z)\) is
\[
O\!\left(e^{-c_0/\eta}\omega^{-2}
       +C_{\rm policy}\tau\omega^{-5}\right)+o(1).
\]
Choose \(\eta\) first and then \(\tau\) so that this is below the single physical allowance after normalization. Indeed,
\[
\frac{\log N}{C_N}V_N(z)
=
\frac{2e^{-\gamma}}{\rho _0}+o(1),
\]
so a relative error \(\delta\) costs
\[
\left(\frac{2e^{-\gamma}}{\rho _0}+o(1)\right)\delta
\]
in the target units. Choose it to be \(<u\), and absorb the final \(o(1)\) by taking \(N\) sufficiently large. The auxiliary factorization level may differ, but it is not substituted for the physical density level.

## 4. Constants and final decisions

For all 22 gains,
\[
K-E-2u
=
\frac{71229286727542131248758574547050908572431}
{737956775481100613973390309549676607569920000000}>0.
\]
Therefore the 22-term realization and the two global allowances give the stated \(K\).

For the conservative omission of \(G_{21},G_{22}\),
\[
G_{21}+G_{22}
=
\frac{279366614689654856703}
{39614081257132168796771975168},
\]
and the supplied calculation gives
\[
K-(E+G_{21}+G_{22})-2u>8.947\times10^{-8}.
\]
So the first twenty realized terms alone also suffice for this \(K\).

**First unresolved record-to-policy arrow:** none, under the stated “successive” interpretation of 0200/0211 and the accepted 0366 affine premises. The remaining assumptions are external analytic premises: the uniform Rosser/continuity inputs, the \(V_N(z)\) asymptotic and beta-sieve estimates, the support/inflation audit, and the separately reviewed atomwise distribution estimates. Later use of local \(\sigma=\zeta/2000\) does not alter the frozen policy.

If the 29-cell affine system did **not** supply the required \(B_3\le L_3\) ordering, the first unresolved arrow would instead be \(G_{18}\) (record 0366): the displayed condition \(t_2+t_3>\mu _0\) alone does not imply the needed \(A(t_1)\)-component ordering. In that case the supplied 20-term fallback would not cure the issue.
