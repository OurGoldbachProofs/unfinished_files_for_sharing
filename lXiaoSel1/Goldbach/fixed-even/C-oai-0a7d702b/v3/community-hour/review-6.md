# Independent decomposition review of family 6

12 December 2026. Reviewer synthesis_audit. Author route_design. Local mathematical audit of all 19 nodes in [the plan](6.json) and [its proof notes](6.zh.md). All twelve bindings of audit 99 matched. The two reviewed SHA-256 hashes are 080eb60b9507d959b7adebda5f19dae1b4e7e41600f40d6604f46a0c8093cd14 and 041a0f67885c66b2acade5a7e42a41fb46decc3baf07dcdd754f0f3e99dcd36c. No Lean run or platform verification.

**Verdict.** The finite probability tools, transfer from the stated row inputs, and two conditional implications pass. The actual arithmetic problems 6.2.2 and 6.3.1 remain open. The reduction isolates an exact positive statistic. Up to changing a fixed margin, both proposed arithmetic inputs are as strong as the original unconditional row second-moment upper bound. The diagnostic lower bound 6.4 cannot replace either input.

## Hardest step tested in both directions

Keep $W=L^4$, $h=L^{-5}$ and the original $a$ fixed sufficiently small. Define $b=16/9$ and $m_N=\sum_q\mu_q u_q^2$ on precisely the integers for which a construction is proposed. Let $Y_i$ denote the untrimmed positive blocks. Then
\[
 \sum_i\mathbb E Y_i=m_N-o_a(1),\quad
 0\le\sum_iY_i-U\ll_a L^{-3},\quad
 0\le V_h-U\ll_a L^{-1}.
\]
For every fixed $\delta>0$, the independent block argument in 6.1 yields
\[
 \Pr(U\le m_N-\delta)\le\exp(-c_{a,\delta} L\log L)
\]
for every sufficiently large even $N$. This use needs only the uniform row bounds, diagonal and deterministic trimming. No Goldbach miss or first-moment formula is needed for concentration around $m_N$.

* If 6.2.2 holds and $m_N\ge b-\epsilon$, condition on its event and use Markov at $b-3\epsilon/2>0$. The conditional probability of $U\le b-3\epsilon/2$ is at least $(\epsilon/2)/(b-3\epsilon/2)$. Multiplying by $N^{-A_0}$ contradicts the preceding estimate with $\delta=\epsilon/2$. Thus $m_N<b-\epsilon$ for large $N$ under the claimed construction.
* If 6.3.1 holds, conditional selection changes the total selected mean by $o_a(1)$ by 6.3. Charge the unselected blocks their stated upper bound. Then $m_N\le b-\epsilon+o_a(1)$.
* Conversely, given $m_N\le b-c$ with fixed $c>0$, one can take the full event in 6.2.2, and the full event in every block with no unestimated blocks in 6.3.1. Use the actual expectations of the grid counts as the local bounds. Their sum is at most $m_N+O_a(L^{-1})$. Both targets follow with any sufficiently small fixed $\epsilon<c/3$.

This equivalence concerns existence with some fixed margin and matching domains in $N$. It makes no assertion of effective computability. A construction valid only on putative misses yields the same implication only on those misses. A uniform bound on all sufficiently large even $N$ would imply a uniform positive lower bound on the normalized Goldbach count by $(\sum\mu_q u_q)^2\le m_N$ and the first moment of joint (4), once $a$ is small enough relative to the margin. This exceeds a mere test for existence of one pair. Sampling may offer another proof technique, but conditioning at the proposed probabilities cannot manufacture a fixed decrease in the mean.

## Node checks

**6.** Conditional implication passes. Choose a margin, take $a$ sufficiently small, then take $N$ sufficiently large. Use 6.1 and 6.2 together. The alternative 6.3 uses only the nonnegative row estimates and part of 6.1. Neither alternative supplies a completed proof.

**6.1.1.** Pass. With $c_q(y)=\mathbb E_x f_q(x,y)$ the residual sum is mean zero in $b$ at fixed $A,C,d$, proving orthogonality to the sum of the $c_q-r_q$. Extend the first square over $A$ at cost $p/|U_1|$. The linear map from $(A,b)$ to the two slots at unequal labels has determinant $q-q'\ne0$, eliminating cross terms. Average $d$ to finish. The second square needs only $C$ extended, costing $p/|U_2|$. For equal sizes this is $p/s$ times the sum of the row variances. The equal-slope counterexample gives $2\,1_{b=d}$ at $p=3$, variance $8/9$ against $4/9$. Old 27 is a full-field same-table product and old 28 uses a much larger slope range. Neither has this general energy bound.

**6.1.2.** Pass. Subtract $p_E$ from $1_E$ and use Cauchy. A strict deficit $>t_i$ then has probability at most $v_i/(v_i+t_i^2)$, including the case of zero probability. On each sample take exactly its exceeding indices. Nonnegativity bounds the additional deficit beyond $t_i$ by $(a_i-t_i)_+$. Cover each admissible set by simultaneous exceedances on that set alone and use independence. The empty-set product is one. Old 42 allows the real error $V-\sum F_r$ with no sign assumption. Its singleton substitution gives $Q=0$, $Q-V+2E+J=\sum_r(F_r-1)^2=v_i$, $D=p_E(1-p_E)$ and both signs recover the first inequality. Old 32 requires separate operator estimates. The dependent and signed counterexamples both require all three indices in the putative product bound and violate it as stated.

**6.1.3.** Pass. With $\sigma=1/4$ the ceiling $s$ is eventually below $\lfloor pQ^{-1/4}\rfloor$ even at the first clipped block. Apply old 29 with both masks intact and the varying denominator external. The jump bound plus one gives $3+Q(A+C)/p\le3+2\mathscr D$ since $A,C<s$. Multiplying the discarded integer count per block by $O_a(L^5/Q)$ and summing gives $O_a(L^{-3})$, valid after arbitrary conditioning.

**6.1.4.** Pass on [joint (3)–(4)](../slopes/joint.md) and [marked (1)](../scout/marked-prime-errors.md). The actual prime support forces coprimality by $k<x_{qk}$. The model comparison costs the nonunits and $D(k)-1$, negligible on rough support. The largest-prime sieve gives $u_q\ll_a1$ and prime slopes give $B_q\gg_a K_q/L$. Intercept averaging removes the diagonal by subtracting $\sum_kF_{qk}F'_{qk}/B_q^2$ in each normalized row. Its weighted size is $O_a(L/(S\min B_q))$. At a miss the true mean is $4/3+o_*(1)$, the model mean is $1+o_a(1)$ and subtracting the two mixed terms then adding the model square changes the lower threshold from $16/9$ to $1/9$. The proper-power comparison in absolute mean alone cannot transfer a rare event.

**6.1.** Pass. From $\sum F^2\ll_a L^{\alpha(F)}B_q/S$, a row square costs $O_a(L^{2+\alpha+\alpha'}/(Q^2S^2))$. Multiply by $O_a(Q/L)$ rows and by $Q/\mathscr D$ to get $O_a(L^{\alpha+\alpha'-3}/W)$ per block, hence $v_i\ll_a L^{-5}$ for $PP$. The mean is $O_a(1/L)$ by $\mu_q\ll_a1/q$. With total deficit $\epsilon/2$, the thresholds consume at most $\epsilon/4$. At least $\lceil\epsilon L/(4C_a)\rceil$ blocks must exceed them. Each costs $O_{a,\epsilon}(L^{-3})$, and the $2^{O(L)}$ union is affordable. Independence across blocks is essential.

**6.2.1.** Pass. Strictly exceeding $mh$ counts exactly $\lceil z_1 z_2/h\rceil$ levels even at zero and grid endpoints. Since $\gamma_q\ll_a L^4/(QS^2)$, the harmonic mass of the prime labels gives $U^\circ\ll_a L^4/S^2$ on every seed. The grid error at $h=L^{-5}$ is therefore uniform. A fixed grid for local selections requires the small total conditional shift of 6.3 for the bare-count table too. The floors $p_i\ge L^{-3+\tau}$ at $W=L^4$ suffice. Mere nonemptiness would not justify that improvement.

**6.2.2.** Open. All the levels and all blocks need one event in the original product law. No bound for that joint prime sum is supplied. An event depending only on slopes fails by 6.3.2.

**6.2.** Conditional implication passes. For $0<\epsilon<8/9$, nonnegativity and the stipulated upper mean give low-event probability at least $N^{-A_0}\epsilon/(16/9-\epsilon)$, contradicting 6.1 on misses. This condition asks for a single common event. The separate block selections have their own probability constraints.

**6.3.** Pass for the shift estimate with $W=L^4$. Division by $p_i>0$ in the first inequality of 6.1.2 gives cost $\sqrt{v_i(1-p_i)/p_i}$, hence $O_a(L^{-\tau/2})$ in total at the prescribed floors. The open child 6.3.1 is required only for the alternative contradiction. It is not a premise of the shift estimate itself. For a minimal dependency graph, use 6.1.1–6.1.4 and 6.2.1 for the conditional implication without using the exponential claim as a black box.

**6.3.1.** Open. The cap $C'_a\sum_{i\in\mathcal B}\sum_{q\in i}\mu_q$ is valid by $u_q^2\le C'_a$ and the nonnegative diagonal subtraction. Mixing separate local events needs no lower bound on their simultaneous probability. An upper estimate meeting the total budget is still absent.

**6.3.2.** Pass. Expand the mean against the conditional joint-slot law, keeping $p$ block-dependent. Nonnegative entries permit the positive-part upper bound. Conditioning on the slopes alone leaves each pair of slots independent uniform. Setting $A=C,b=d$ in one block has probability $1/(sp)$ and preserves the two marginal laws but erases its off-diagonal count. The kernel test applies directly before trimming.

**6.4.** Pass as a diagnostic. The exact factorial row count, all-random variance, trimming and probability amplification were checked independently in [the affine audit](../deep/audit-affine-real.md) §§4–5. The row upper bound is used along with the lower bound. The conclusion covers the complete band and a positive sub-sum. It does not determine the signed discrepancy. Child 6.4.2 is needed only for the nondegenerate polynomial refinement.

**6.4.1.** Pass. The two disjoint loss estimates leave more than $1.838975\,SK_q/L^2$ on each nonexceptional row with the stated absolute cutoff. See the affine audit §§1–3.

**6.4.1.1.** Pass. Old 66 gives the downward-closed optimum and unit coefficient bounds for $h(\ell)=\nu_\ell/\ell$. The two-root CRT and endpoint count cost at most $(\sum_{n\le R}\tau(n))^2$. Old 39 alone does not give this two-root inequality.

**6.4.1.2.** Pass under its quantitative hypotheses. The translated mesh enlarges the total deficit by exactly $36\cdot10^{-6}$. The two independently evaluated losses are less than $.227584$ and $.873441$. The upper bound for each $d$ and the harmonic bounds come from combining 6.4.1.1 and 6.4.1.3. The mesh is a conditional geometric lemma in isolation.

**6.4.1.3.** Paper pass with the cited standard sieve inputs. I checked the level $37/75$, bounded multiplicity of a modulus, prime-power conversion, absolute row remainder, linear sieve constant and the uniform Euler-product estimate in the separate audit. This resolves the pending local check for this input.

**6.4.2.** Pass. Two nonzero unequal slopes ensure quadratic degree and nonproportionality. A nonprimitive polynomial can hit only at its content and a reducible primitive one only with a linear factor $\pm1$. At most eight hits are lost per piece. A surviving hit witnesses every small prime up to five, and larger primes exceed the nonzero product degree. Local admissibility alone cannot guarantee a hit for a specified pair.

**6.5.** The exclusions are valid in their respective settings. At $N=200002$ the inequalities $15^{200}<N^{49}<21^{200}$ make the four terms for $3,5$ cancel exactly while the other two marks are positive. The sample refutes equal weighting of hits. All-zero slopes have mass $\exp(-\Omega_a(L^2))$, insufficient for 6.2.2. The extension discrepancy is precisely the complete-square positive comparison in [weighted graphs (3)](../deep/weighted-graphs.md), under its own inputs. It does not compute a prime-only conditional sum.

## Evidence boundary

I read the paired text and JSON, the inherited positive-graph estimates, and the frozen statements of items 27–29, 32, 39, 42 and 66. I replayed 6-check.py locally without the archive option, SHA-256 90560e4bc1719ecf1a114f9c2cc6f47642154a0be7a7a21c94a8c88b1f1b6a35. The replay returned 27,392 table/support cases, 774 block tests, 150 grid cases, 126,736 seeds with 288 ordered hits and 108 retained hits, 126 finite sieve checks, 76,481 lattice samples and a 19-node DAG. These tests are secondary to the paper arguments. I did not replay the old Lean proofs, re-prove the upstream complete-complement estimates, repeat the archive collision search, or issue a release decision.
