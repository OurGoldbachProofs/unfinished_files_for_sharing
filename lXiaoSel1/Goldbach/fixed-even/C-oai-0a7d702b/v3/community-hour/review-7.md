# Family 7 · independent check of the 18 proof connections

12 December 2026 UTC · route_design · audit 102

**Verdict — pass as a conditional dependency map, with the two usage restrictions under 7.3 and 7.3.2.** The fixed-even estimates 7.1.4, 7.2.3 and 7.3.2 are open. The last one would address only part of the marked discrepancy. Neither route gives an unconditional exclusion of all large misses.

I checked all 18 nodes in [the machine list](7.json) against [the text](7.zh.md), including the requested targets, uses, boundary tests, dependency directions and local citations. There are six reused inputs, three combinations, three tools, three open inputs, two exclusions and one parent. The common-dependency graph is acyclic and all cited local paths resolve. The parent has an alternative, so its empty list of common requirements does not close it. I checked the relevant passages of the earlier papers and audits at the interfaces. I did not independently reprove their external analytic estimates, run [the example code](7-check.py), build a proof or make an external request.

Frozen SHA-256 values agree with the assignment.

* 7.json — de7aa62d86e026191515d6e82e3922c268929f5bf79965562a76969fedb43b99
* 7.zh.md — 550a16e5eef24fcf16beb31de07fa178aa01fb7d16a471352f1e4da896b2b32e
* 7-check.py — 7d924eaaf9fdfe01eb15490a083bd33e30115410f6c1227030d4e45f58a65e6e

**7 — Open parent.** A global miss forces absence in each tested interval. Excluding an infinite sequence of misses in either interval suffices. Absence in one interval alone does not imply a global miss. The central table uses $H=N/2,L=\log N$ and the second route uses $N=2x,L=\log x,\Pi=x/(2L)$. No savings transfer by addition between these two statistics.

## Central rows

The inputs are [joint](../slopes/joint.md), [tensor](../round2/tensor.md), [c4c5](../round2/c4c5.md) and [the tensor review](../round2/audit-tensor.md). Take $N$ large at fixed $a$ before sending $a$ to zero in the iterated errors. Throughout, the probability is $B_q/B$ on the allowed prime labels $N^a<q\le N^{1/2-a}$, $q\nmid N$. Keep $(k,N)=1$, $N-qk$ in the central interval, and the weight supported on squarefree $qk$ with least prime $q$.

**7.1 — Conditional pass.** Apply 7.1.3 to these exact rows with $C=4$, $R=\sqrt{Er^2}$ and $\varepsilon=\sqrt{E(r+y-4)^2}$. Write $D$ for the covariance deduction. On a central miss 7.1.1 gives
\[
 E(ry)+D\le m(4-m)+R\varepsilon=32/9+o_*(1).
\]
No factor depending on the number of tests enters. A fixed lower margin from 7.1.4 contradicts this after choosing small $a$, then large $N$. Equality has no such consequence.

**7.1.1 — Reuse passes.** With $h_q=A_q/B_q$, the row inputs are $h\to1$ in mean square, $r+y=C_Nh+o_{L^2}(1)$, $C_N=4+o_*(1)$ and $Er=(4-G)/3+o_*(1)$. Nonnegative rows give bounded second moments. On a miss $G=0$. The mixed diagonal is exactly zero by disjoint prime and composite support, whereas the composite diagonal needs the small-error estimate of joint. Multiplying the row sum by $r$ yields
\[
 J(Y)=E(r-1)^2+o_*(1)=1+2m-E(ry)+o_*(1)=11/3-E(ry)+o_*(1).
\]
Jensen gives $1/9-o_*(1)$ from below. The finite identity in #42 alone would leave the row estimates missing.

**7.1.2 — Pass for the restricted pieces.** The tensor mark and the tiny mark on $M$ give $y\ge y^A+1_My^0$ since $N^{.00105}<(N/4)^{.135}$ eventually. Multiply by nonnegative $r$ and average. The strict slack of 7.1.2.1 and a fixed positive part of 7.1.2.2 give $J(Y)\le11/3-.00104-\delta$ for some $\delta>0$. This needs no independence.

**7.1.2.1 — Reuse passes.** Keep the squarefree mark $x_k^{.135}<P^-(x_k)<x_k^{.15}$ after deleting the four-factor region $|u_4-.5|\le.02$ and the five-factor region $u_5\le.27$. The reverse charge is at most $(4/3)(.0174+.006)=.0312$ up to the iterated error. Take $b_q=\min(r_q/4,1)$ fixed by label for each table, independent of the remaining free prime. Since $(r-4)_+\le |r+y-4|$, we have $4E[bh]=Er+o_*(1)$. The lower saving is $.0064(.2155\cdot4/3-4\cdot.0312)=.0010402133\ldots$ before error. The weaker $.0010069333\ldots$ prices the same rows. One cannot count both or drop prime slopes while retaining the same $h$. The finite bracket #32 leaves this arithmetic step.

**7.1.2.2 — Reuse passes on $M$ only.** Fix the tiny exponent $0<b<.001$ sufficiently small, then $a<b/2$ sufficiently small. Here $M$ means the allowed labels within $[N^{.01},N^{.49}]$. The missed mass bound $\mu(M^c)\le.21/3+o_*(1)$ and the row sum give $E[1_Mr]\ge4/3-4(.21/3)+o_*(1)>1$ eventually. Removing exceptional labels costs a vanishing amount by Cauchy. The small mark of c4c5 has exponent at most $1.05b$.

**7.1.3 — Finite tool passes.** For centered $z_j$ and the stated $b_j,d_j$, set $u_j=b_j/d_j$ with value zero if $d_j=0$. Such a label has $Ez_j^2=0$ and $b_j=0$. Symmetry and $2|u_i u_j|\le u_i^2+u_j^2$ give $E(\sum u_jz_j)^2\le\sum d_ju_j^2=\sum u_jb_j=D$. Expanding the residual square gives $D\le\operatorname{Var}(r)$. Use
\[
 E(ry)=m(C-m)-\operatorname{Var}(r)+E[r(r+y-C)]
\]
and Cauchy. Repeating the entire family doubles every row denominator and gives two copies of each numerator, leaving $D$ unchanged. See the statement review for the comparison with #18, #42 and #43.

**7.1.4 — Open, as marked.** Even a test $f=r$ recovers at most the variance. Constant rows $r=4/3,y=8/3$ meet the moment budget at equality. Thus a strict margin requires a genuine arithmetic contradiction on every hypothetical infinite miss sequence. This target restates the missing obstruction and carries no independent proof credit.

**7.1.5 — Exclusion passes within its scope.** Simultaneous sign actions on the two slope axes of tensor and approximant preserve flattening singular values and corresponding dyadic error costs. Random signs make the expected full square equal to the negligible diagonal, so one choice has small absolute off-diagonal contraction. The rough sign in tensor §2 changes the centered row to $y+v(Y)+o_{L^2}(1)$ with mean $(17+G)/3+o_*(1)$. Jensen gives at least $289/9-o_*(1)$. This leaves tests retaining an external direction or the actual arithmetic centering untouched.

## Signed witness

Use the original hypotheses of [bridge](../round2/bridge.md), [its audit](../round2/audit-bridge.md), [compact bridge](../round2/compact-bridge.md) and [the corrected audit input](../round2/audit-compact-bridge.md), including the Karalis–Cleveland preprint, the specified ABL input and sieve estimates. Use $I=(x/2,x]$ and $w_n=a_n-b_n$ with the common singular normalization. Fix $\nu$, then sufficiently small $\varepsilon$ and the prescribed $\Phi$, then sufficiently small $\eta$, then the finite mesh, then large $N$.

**7.2 — Conditional pass.** At the first floor $.14970$, the bound for $P/\Pi$ is $.000687-.000679-.000001=.000007$. At $.14964$ it is $.000082-.0000795-.0000005=.000002$. These follow by subtracting the upper bound on $T'+|T-T'|$ from the lower bound for $P+T$ within one parameter choice. If the upper bound holds only on misses, one can exclude large misses without concluding either quantitative bound on other targets.

**7.2.1 — Reuse passes with the corrected price.** Use the selected positive cells of bridge §4, $z=x^{\nu-2\varepsilon}$, $Y=x^{1/2-2\varepsilon}$, $E=.027$, $E'=E-\sqrt\eta$. Globally use $G^\sharp=1_{P^-\ge x^\eta}G_1$ and $h=H_\Phi-G^\sharp$. For prime indices $\mathcal P$, indices $U$ with least factor below $z$, and remaining composites $C$,
\[
 P+\sum_U wh=\sum_{\mathcal P}b+\sum_I wH_\Phi-\sum_I wG^\sharp-\sum_C wh .
\]
Thus the global marked term needs an upper estimate. In each cell before the $3/2$ multiplier the price of switching to the hard cutoff is bounded by $(2/E')T_B(F(s)-f(s))+o(1)$ at $s=1/\sqrt\eta$. There is no further factor $e^{-\gamma}$. The tiny-factor and nonsquarefree losses are $O_\Phi(\eta)\Pi$ and $O_\eta(x^{1-\eta}L)$ respectively. The centering and arithmetic estimates go beyond #41, #53 and #73.

**7.2.2 — Pass on the specified support.** On squarefree $pr$ with $p=P^-(pr)<z$ each mark divides $r$. Pair $d,pd$ only in $H_\Phi$. The other switches occur at $E'/2$ or $t(d)+3t(p)=E'$. Keep the face $E'/2$, remove the band containing both least factors and require the factors of $r$ above or at the upper endpoint. The fixed positive floor and the two-root sieve pay for the boundary strips, including equality, at $O_{\eta,\Phi}(\Delta)\Pi+o_{\eta,\Delta}(\Pi)$. There are finitely many types of faces at fixed $\eta$. Freeze only the coefficient on the band. Its allowed dependence on $x$ through the cuts remains, and $pr\in I$ and $w_{pr}$ are still evaluated at the actual prime. The finite identities #37 and #61 alone do not pay these costs.

**7.2.3 — Open, as marked.** The upper bound concerns the total signed sum at each sufficiently large even target with the same chosen cuts. Either fixed parameter choice suffices. An average over targets leaves the required quantifier open.

## Four-row subproblem

The input is [asym-four](../round2/asym-four.md) under [its audit](../round2/audit-asym-four.md), with Karalis–Cleveland Proposition 7.1 and ABL Theorem 2.3 in the specified prime-factor setup. The additional estimate is [vanishing-four (T)](../round2/vanishing-four.md).

**7.3.1 — Reuse passes.** Use the squarefree ordered triple coprime to $N$ in precisely the region $.14868\le a\le.156$, $.500001<a+b+c\le.520$, $a+b\le.33330$, $c\le.21550$. In each fixed cell one independent real array $|\lambda_e|\le1$ is common to its labels, with $e\le x^{.027}$ and $(e,N)=1$. Retain the all-subproduct admission rule, $\log v$ on $J=[x,3x/2)$ and the exact centering $M_\lambda$. Moving the nonprime rows across the identity gives $-6D_{13}+6D_{32}+30D_{51}+90D_{70}$. The finite checks #71 and #72 do not establish distribution on this region.

**7.3.2 — Open with a label convention.** In the Chinese phrase for the smallest modulus prime, $s=p_a$ is the smallest of the **three designated primes**. There may be much smaller primes in $e$. Here $q=p_b p_c e$, $(qs,N)=1$. Require the independently weighted sum over labelled dyadic boxes with $mn\asymp x$ of
\[
 1_{mn\equiv N\bmod qs}-1_{(mn,qs)=1}/\varphi(qs)
\]
to be $O_C(xL^{-C})$ for every fixed $C$, with the prescribed convolution arrays. This is averaged over those moduli at each fixed $N$. The exponent of $qs$ goes up to $.520+.027=.547$. At $t=.15$ the lower exponent of $n$ is $.42498$. The finite reductions #77–80 leave this cancellation open.

**7.3 — Conditional pass with a mesh restriction.** For $t=a\le.151$ use the upward grid $\alpha=10^{-5}\lceil10^5t\rceil$, $A=\alpha+.00001$, $g=.5-\alpha/2-.00001$. In each row $i+2j=7$, distinguish a small prime of exponent $h$. Pair remaining small labels and retain each middle label as a singleton. This gives three disjoint blocks. Adjoining the distinguished label to each yields three candidate products. Each has exponent at least $g$ by admission, and their mean exponent is
\[
 (\log_x v+2h)/3\le(1+2A+O(1/L))/3<.435.
\]
Pick one minimum by midpoint and index on sufficiently fine separated rectangles. The lower margin follows from $g\ge .5-t/2-.000015$. Its two or three primes are all of exponent at least $.0676$. Arbitrary log savings absorb the number of boxes and partial summation. This handles each of the four terms once.

For use in bridge §4, first intersect with $a\le.151$ and subdivide each width $10^{-4}$ price cell into the stated finer arithmetic cells. The **coarse** upper endpoint alone would give only $g\ge .5-t/2-.00006$, insufficient for the $.00002$ allowance of (T). Add the resulting **prime progression discrepancies** on the fixed fine cells. They are additive with the same array, even though the auxiliary admitted nonprime rows depend on the grid. Retain the original coarse prices elsewhere. A zero main discrepancy here leaves the hard-cutoff switch and the other cells to handle. It does not give 7.2.3.

## Other interfaces

**7.4 — Reuse passes.** In [family 2](2.zh.md) keep the ordered distinct prime pairs and its $V_j$ normalization. For $0<\nu\le.1663$, $b_j=\nu/2^{j+1}$ makes the sum of $\sqrt{b_j}$ for $j\ge J$ geometric. The [tail estimate](../round2/scale-tail.md) and [review](../round2/audit-scale-tail.md) allow restriction to any subset by positivity. When $3\nmid N$ and $4<x/r<5$, only slope 3 survives. The off-diagonal contribution vanishes, while restoring the diagonal over these rows costs $\gg\sqrt L/S^2$ in units of $\Pi$. Neither the tail nor #38, #39 and #42 give the missing coefficient one.

**7.5 — Exclusion passes for the withdrawn inference.** In [direct-box](../round2/direct-box.md) the added mass $O(\Pi T)$ divided by $L\Pi T/S$ is only $O(S/L)$, already vanishing for powers of two and generally since $S\ll\log L$. This invalidates the asserted fixed separation by that calculation. It leaves the separate conditional upper bound (1) intact and establishes no new bound for 7.2.3. The withdrawal alone does not refute every possible proof of the former inequality.
