RIGOROUS_PARTIAL_RESULT

# Independent review of the fixed-even tensor tests

12 December 2026. Reviewer dioph. Author tensor. Audit 10, paper review only. Parent OPEN.

**PASS at the stated scope.** I find no mathematical correction required in (1)–(6) of the main paper or in the denominator, congruence and norm calculation of Appendix D. The partition obstruction (5) is elementary. The link to the arithmetic threshold uses the existing C4 estimates. The unrestricted spectral bounds in the appendix are deductions from the cited preprint statements. This review does not validate the full preprint or exhibit an arithmetic approximation giving a contradiction.

## Inputs and status

I read the two files at these SHA-256 values, matching the audit declaration.

| File | SHA-256 |
|---|---|
| [Main](tensor/fixed-even.md) | 7915a655703be18b9836ddfe24ba20f68c4a273795fd8ccddb828de8c2912e0c |
| [Appendix](tensor/weighted-stability.md) | 77d3fd8957167988686bc3e9411620aaa8c9699caff84b9caedf0dcabba5a2f8 |

The [arithmetic input](slopes/joint.md) has SHA-256 07580537cb583865aa6e367a2ba854daba03911683237e6d1f485c24f78544bd, the file already [reviewed separately](audit-slopes.md). I use its estimates at their stated scope. In particular convergence in the row norms has measure $B_q/B$ and does not give pointwise accuracy for every individual row.

The [pinned arithmetic tensor source](https://raw.githubusercontent.com/openai/math/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Arithmetic-tensor-geometry-December-11-2026/build/main.tex) and three Lean file paths match the four Git blob identifiers in Appendix A at revision 0a7d702ba75db81ba09de7600adeefcd637588c1. I also obtained the stated TeX SHA-256 3845b2b415a617e2590060eb41541b374651c90b74cea29297ff10ec996c5054. Line numbers below count blank lines in the working TeX. The checks on Lean are source reads only. There was no compiler, Comparator, kernel replay or axiom audit.

## Main (1)–(3). Sign, clipping and block normalization

Write $e_u=u(D_0)-C_N h$, $e_v=v(D_0)-C_N h$ and $e_X=v(X)-h$. All three have norm $o_a(1)$ by (9) of joint.md. Expanding (1) gives both identities
\[
                 t+z(Y)=e_X-e_v,\qquad t-z(X)=e_X-e_u.
\]
This fixes the sign of the mean. The weighted sum in (1) follows from $h=A_q/B_q$. Its $Y$ term only uses double composites on the support of $w$. The comparison term is allowed to see prime outputs.

The pointwise bounds are $-h-e_u\le t\le(C_N-1)h$. Take $a<1/20$ sufficiently small. Then $C_N-1<4$ eventually and $(-1-t)_+\le |e_u|$, so clipping to $[-4,4]$ costs $o_a(1)$ in norm. These bounds also give bounded second moments before clipping. The square of $z_q(Y)$ under the row measure equals the off-diagonal statistic plus the nonnegative slope diagonal, which costs $o_a(1)$ by (10) of joint.md. This proves the second identity of (2). The first follows by the mean formula (6) there and Cauchy. The order of limits matters for the latter. On a central miss the limiting lower bound for $\mu\{t\ge1/6\}$ is
\[
                   \frac{1/3-1/6}{3-1/6}=\frac1{17}.
\]
The relaxed $1/20$ holds for all sufficiently small fixed $a$ and then sufficiently large $N$. Jensen gives the stated $1/9-o_*(1)$ threshold.

By the stated arithmetic bounds $\mu_q\ll_a1/q$. In a block $Q<q\le2Q$, the diagonal coefficients $\sqrt{Q\mu_q}\,\bar t_q$ are uniformly bounded in terms of $a$. Their squared norm divided by $Q$ is exactly the contribution $\sum_{q\in\mathcal I_Q}\mu_q\bar t_q^2$. This proves (3) after summing. The total $\sum_Q M_Q/Q$ is bounded at fixed $a$ by twice the reciprocal-prime sum in the specified power range. The at most two partial blocks have mass $O_a(1/L)$ by Chebyshev. Among the full blocks, vanishing maximal density of heavy labels would force vanishing heavy mass by that same reciprocal-prime bound. No lower bound on every row weight is needed.

## Main (4)–(6). Direct proof of the obstruction

For (4) the class maps stay fixed throughout the comparison, though they may have been chosen from the data. On the cube based at $i$ with replacements $x_1,x_2,x_3$, the difference in direction $r$ annihilates the summand that factors through $a_r$. The total difference leaves the diagonal value $d_i$ when the four symbols are distinct. The difference of the divisible array stays in its additive subgroup. Thus distance to that subgroup is bounded by the sum of the eight absolute errors. This step uses neither integrality of the three tables nor an upstream price estimate.

Deleting initial labels in classes of size below seven costs at most $6C\|\eta\|_\infty^2$. The replacements still use the original classes. For each retained $i$ the three pair collisions have probabilities at most $u_{1,i},u_{2,i},u_{3,i}$ in cyclic order by independence before conditioning. Since their sum $b_i\le1/2$, passing to distinct replacements costs a factor of at most two in any corner probability.

For a fixed proper nonempty set of replaced coordinates $B'$, a retained coordinate determines $i$. Thus the squared coefficient norm for this corner is at most $2\sum_i\eta_i^2\prod_{r\in B'}u_{r,i}$. For the corner replacing all three symbols the supports can overlap. At a fixed first coordinate $x$, all possible initial labels lie in its first class apart from $x$ itself. Each contributes $1/(s_{1,x}-1)$ before conditioning, so their sum is at most one (zero for a singleton). Weighted Cauchy with these first-coordinate probabilities gives
\[
 \sum_{x,y,z} c_{123}(x,y,z)^2
 \le 4\sum_i\eta_i^2
    \left(\sum_x p_{1,i}(x)\right)
    \left(\sum_y p_{2,i}(y)^2\right)
    \left(\sum_z p_{3,i}(z)^2\right)
 =4\sum_i\eta_i^2 u_{2,i}u_{3,i}.
\]
The seven off-diagonal corner vectors need not be mutually orthogonal. The cost of adding them is bounded by seven times the sum of squared norms, hence by $35\sum_i\eta_i^2 b_i$ using $2b_i+6b_i^2\le5b_i$. They have disjoint support from the retained diagonal. With $S_0=\sum_{i\in A}\eta_i^2$, Cauchy gives
\[
             S_0^2\le\|E\|_F^2(S_0+35\sum_{i\in A}\eta_i^2 b_i).
\]
For $S_0>0$ divide and use $s^2/(s+x)\ge s-x$. Each class of size $s\ge7$ contributes at most $s/(s-1)\le7/6$ to the sum of $b_i$ on its leg. The total loss constant is $6+35\cdot7/6=281/6<47$. The case $S_0=0$ uses only the deletion loss. This verifies (5), including arbitrary entrywise divisible corrections.

At $2^\kappa\ge2K$, $\eta_q=|d_q|$ including the possible equality at a midpoint. Dividing (5) by $Q$ and summing gives (6). For $C_Q\le3+\delta_NM_Q$ the extra term is $O_a(N^{-a}+\delta_N)$ by the geometric block sum. For any nonempty admissible class budgets with $\sum_Q C_Q/Q=o_a(1)$, the upper witness $Z_Q=G_Q=0$ is allowed. Thus the optimal error equals $J(Y)+o_a(1)$. This is a lower obstruction to approximating the data, with the matching trivial upper witness. It does not certify small $J(Y)$.

## Appendix A–C. What the tensor input adds

The TeX rules at 234–267 give $\Delta=3/2$ and diameter one. For a fixed placement the supremum of the nonnegative spectral evaluations commutes with taking the same tensor to an integer power and is subadditive for sums by local addition after direct sum. There is no need to assert multiplicativity of the supremum on two different tensors. The three partitions have $C$ class summands, each a local image of a dimension-$M$ wire, so the price ceiling $\log_2 M+\Delta\log_2 C$ follows. Expressing each class this way is elementary. The comparison of price with a full diagonal uses the stated price rules. In particular the price discount from that ceiling needs $C=o(M^{1/3})$ for a growing bit gap, while the elementary error obstruction holds in the broader class range of (6).

* A1 has the displayed constants by TeX 253–267. The sharper modular theorem at 2030–2064 uses the modular flat of 1279–1281. For integral $Z$ congruent to an unweighted diagonal modulo two, exact powers preserve the congruence. Applying A1 with $b=0$, $\alpha=0$ to those powers and dividing by the power also yields the exact lower bound. The rank formula at 457–518 concerns a single matrix flattening.
* B1 follows by independent row projection and optimal fractional removal. The row scaling in B has squared norm and inner product against the unweighted diagonal both equal to $\Omega$. TeX 2381–2418, with the singleton extension at 2449–2459, gives $R(A)\ge\Omega$ after local monotonicity. For $\Omega=0$ this is immediate. The monotone tail function now gives B2. Keeping the largest $r$ entries is an admissible witness even with ties and zeros. **Only B1 here is independent of the spectral input.**
* In C1 the charge for each bad row is at least $\min(\eta_i,2^{-b})^2$. On the restricted good subset, $2^bZ_{iii}$ has valuation between zero and $b+\kappa-1$. The off-diagonal entries after clearing denominators have valuation at least $b+\kappa$, so dividing by that row's diagonal power leaves every off-diagonal even and the diagonal odd. The operations are local and the exact modular bound gives at most $\lfloor R(Z)\rfloor$ good indices. C2 follows by charging at most $K^2$ per good row and multiplying each bad-row charge by at most $\max(1,4^bK^2)$. For heavy rows $1/6\le t\le7/2$ and $\kappa\ge2$, distance is at least $1/6$. In the two-label counterexample the remaining off-diagonal magnitudes are $2^{-\kappa},2^{-\kappa},2^{-2\kappa}$, giving the claimed squared error.

The Lean correspondence in Appendix A is appropriately limited. The short-supply predicate at Price.lean 69–87, the obstruction at Robust/Spec.lean 55–66 and its assembly 158–161 have different error and supply hypotheses from the finite A1 theorem. Vanishing relative Frobenius error on powers alone cannot supply the exponentially small absolute $\ell^1$ requirement.

## Appendix D. Denominator and congruence audit

Here $L=\log_2 N$. All bits and sample counts use base two. The proof of D2 only needs B1, the ordinary price rules and the **finite** A1 inequality. It applies A1 to the unweighted $Y_n$, whose entries are zero and one. The input weights $t_i$ need no dyadic assumption. The fixed-target per-copy corollary would not give the required uniform loss on these moving blocks.

If the norm of the residual is already at least the norm of the target, D2 is immediate. Otherwise $\|A\|_F\le2K\sqrt M$. To disprove the claimed bound via B1 and the $K^2$ Lipschitz constant one would need $\Omega(A)-R(Z)\ge cM$ along a subsequence, for fixed $c>0$. Let $w=\Omega(A)/M\in[c,1]$. Rounding the real row multipliers to $u=\lceil2\log_2 L\rceil$ fractional bits perturbs the scaled tensor by at most $2^{-u-1}\|A\|_F$. Thus
\[
 \lambda=\langle A',Y\rangle/M=w+O_K(L^{-2}),\qquad
 \|A'\|_F^2/M=w+O_K(L^{-2}),\qquad
 \gamma^2=w+O_{K,c}(L^{-2}).
\]
In particular $\lambda>0$ eventually. Very large individual multipliers are harmless because only denominator precision is charged and the perturbation is measured on $A$, not separately on $Z$ and $G$.

For $n=\lceil(\log_2 L)^2\rceil$, a product term in $(A')^{\otimes n}-(Z')^{\otimes n}$ with $j\ge1$ copies of $G'$ has guaranteed valuation
\[
 j(\kappa-u)-(n-j)(b+u)
 =\kappa-u-(n-1)(b+u)+(j-1)(b+\kappa).
\]
The weakest guarantee occurs at $j=1$. This charges the denominators of **all** other copies. The complete accounting is

| Operation | Upper bound on denominator bits of price-controlled term | Lower bound on divisibility exponent of correction |
|---|---:|---:|
| Row multipliers | $b+u$ | $\kappa-u$ |
| Power $n$ | $n(b+u)$ | $\kappa-u-(n-1)(b+u)$ |
| Signed permutation average of $2^r$ samples | $n(b+u)+r$ | $\kappa-u-(n-1)(b+u)-r$ |
| Scalar on the $2^{-v}$ grid | $b'=n(b+u)+r+v$ | $\kappa'=\kappa-u-(n-1)(b+u)-r-v$ |

These are sufficient exponents, allowing extra divisibility from cancellations. In particular $b'+\kappa'=b+\kappa$ exactly for the stated choices.

The enlarged alphabet has size $M^n$. The sign average for a triple is the expectation of $\sigma_i\sigma_k\tau_j\tau_k$, equal to the indicator of $i=j=k$. A common permutation then averages the surviving diagonal. The projection coefficient is $\lambda^n$. For $T=(A')^{\otimes n}$ the normalized expected squared deviation of the sample mean from its expectation is bounded by
\[
 \frac{\mathbb E\|\bar T-\lambda^n Y_n\|_F^2}
      {\lambda^{2n}\|Y_n\|_F^2}
 \le 2^{-r}\gamma^{-2n}\le L^{-4}.
\]
Use that same realization on $V=(Z')^{\otimes n}$. With $v=\lceil n\log_2\max(1,\lambda)+2\log_2 L\rceil$, nearest-grid rounding satisfies $|s\lambda^n-1|\le2^{-v-1}\lambda^n\le L^{-2}/2$. This works also for $\lambda<1$ when $s$ may be large. The relative norm of $Y_n-s\bar T$ is therefore $O(L^{-2})$.

Since $r,v=O_{K,c}(n+\log_2 L)$ and $u=O(\log_2 L)$, D1 implies
\[
 b'=O_{K,c}\big((b+1+\log_2 L)(\log_2 L)^2\big),\qquad
 \beta'=\frac{b'}{b+\kappa}=o(1/L),\qquad \kappa'\ge1
\]
eventually. Also $\alpha'=O(L^{-2})$. The full entry count is $M^{3n}$. The price loss in A1 is at most
\[
 \frac{3nL(\alpha'+\beta')+\Delta\log_2 3}{1-\alpha'-\beta'}=o(n).
\]
The priced term cannot vanish, since a correction in $2^{\kappa'}\mathbb Z$ alone would leave absolute error at least one on each diagonal entry. Local maps and the sum of $2^r$ terms give
\[
 n\Delta\log_2 M-o(n)
       \le\mathcal P(s\bar V)\le n\mathcal P(Z)+\Delta r .
\]
Here $r/n=\log_2(\gamma^{-2})+O((1+\log_2 L)/n)=\log_2(\gamma^{-2})+o(1)$. Thus $R(Z)\ge M\gamma^2 2^{-o(1)}=\Omega(A)-o_{K,c}(M)$, contradicting the fixed gap. This also treats bounded $M$ and yields the asserted uniform remainder by the subsequence criterion when D1 is uniform. The matching upper witness for integer budgets and $b\to\infty$ costs at most $M\,2^{-2b-2}$ extra squared error by rounding retained entries.

## Scope of the consequences

With uniform D1, summing D2 over the dyadic blocks is legitimate by $\sum M_Q/Q=O_a(1)$. The inequality $F_t(R)\ge\sum |t_i|^2-K^2R$ yields main (7). Under a uniform exponent discount, $R_Q/Q\le Q^{-2\delta/3}$ even on partial blocks, so this term vanishes upon summation. At arbitrary finite precision C2 carries the extra error factor as stated.

For main (8) the complement indicator has $M-r_2(N)$ ones since every partner is at least two and pairs are ordered. For integral $Z$ each active bad row costs one squared unit, yielding (8) via C1. The least-factor class construction leaves $\sum_l(m_l^3-m_l)$ odd off-diagonal entries. Convexity gives the displayed lower bound, of order at least $N^2/\log N$ on a **full** miss. These combinatorial facts are elementary. The general price-budget interpretation uses the cited tensor inputs. The C1 count scale agrees with the implication in [short-spectrum-v2](short-spectrum-v2.md), which still requires its signed estimate.

The missing arithmetic step is an upper bound on the genuine signed composite energy with a fixed margin below $1/9$, or an independent construction that supplies the required budget and error simultaneously. The lower bounds here do not give that upper bound. The partition argument does not cover arbitrary networks. No implication concerning the sign of the zero sum has been verified.

~~~json
{"verdict":"PASS","first_error":null,"critical_errors":[],"gaps":[],"repair_hints":"","covered_scope":"Bound tensor files. Main (1)-(6) and Appendix D independently recomputed. Other displayed reductions checked at paper scope, with spectral inputs conditional.","residual_risk":"Upstream tensor theorems not independently validated. No Lean checks or signed upper estimate. Parent OPEN."}
~~~
