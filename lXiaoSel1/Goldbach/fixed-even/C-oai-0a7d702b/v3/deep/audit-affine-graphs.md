# Independent review of the two affine graphs

12 December 2026. Reviewer dioph, author /root. Both SHA-256 hashes in audit 19 agree with disk. The [graph note](affine-graphs.md) is 6AB69B5C74E082B73E2F7F5AB6A84082D8E13E740331C2E76DECF28D856A9BD4 and [joint](../slopes/joint.md) is 07580537CB583865AA6E367A2BA854DABA03911683237E6D1F485C24F78544BD. Paper review only.

**PASS for (1)–(4), with the scalar and per-integer quantifiers stated.** The construction gives an unbiased randomized estimator of the original signed off-diagonal statistic and a sufficient probability test. It does not establish the required probability or a stronger bound on the arithmetic statistic. Below I also give a sharper constant-gap tail and check the cost of using the same lookups for a different, rowwise task.

## 1. Normalization and independence before restriction

For $Q\le q<2Q$ the valid integer slopes lie in $[K_q/2,3K_q/2]$, $K_q=H/q$. Thus $p>2H/Q$ leaves room for all of them, including endpoints. Also $p/(2Q)>N/(2Q^2)\ge N^{2a}/2$, so distinct labels do not collide in the field. Each valid slope occurs in exactly one slot, and all unused slots give zero. The prime can be fixed arbitrarily in the specified interval before drawing the coefficients.

The affine maps drawn here include slope zero. This detail distinguishes the proof from the permutation law in paper 1, TeX 3405–3440. For a fixed $q$ each ordered pair of slots has probability $p^{-2}$. Therefore the summand with coefficient $p^2/(BB_q)$ and a diagonal mask integrates exactly to the original contribution at $q$. Replacing $p^2$ by $p(p-1)$ without conditioning on distinct sampled slots would introduce bias. Both copies use the original signed $c_{qk}=w_{qk}-A_q/V_q$, including slots where $w_{qk}=0$ but the comparison term survives.

For distinct $q,q'$ the evaluation matrix with rows $(q,1),(q',1)$ has nonzero determinant. The four values of the two maps at those two labels are uniform on $\mathbf F_p^4$ before restriction. This implies pairwise independence of the masked products, even with the same arithmetic functions in many rows. No higher independence is needed. Using [joint (3)–(4)](../slopes/joint.md) at fixed sufficiently small $a$,
\[
 \frac{p^2}{BB_q}\ll_a
 \frac{(H/Q)^2}{(H/L)(H/(2QL^2))}\ll_a\frac{L^3}{Q}.
\]
The uniform divisor estimate on the central interval makes each product at most $Q^{-1}N^{o(1)}$ after weighting. Summing at most $Q+1$ individual variance bounds proves (2). The factor $N^{o(1)}$ is $Q^{o(1)}$ uniformly across these blocks since $Q\ge N^a/2$ and $a$ is fixed.

## 2. Conditional sampling and quadratic pieces

Put $m=\lfloor pQ^{-1/2+\sigma}\rfloor$. The pre-floor quantity exceeds $N Q^{-3/2+\sigma}$ and therefore a positive power of $N$ uniformly over the blocks. The conditioning costs precisely
\[
 \Pr(R)=(m/p)^2=(1+o(1))Q^{-1+2\sigma}.
\]
For any two fixed allowed map slopes the independent intercepts keep the marginal pair at each label uniform, so the conditional mean remains $J_Q$. In general the rows cease to be pairwise independent. The correct second moment argument is positivity,
\[
 {\bf E}(|Z_Q-J_Q|^2\mid R)
 =\frac{{\bf E}(1_R |Z_Q-J_Q|^2)}{\Pr(R)}
 \le Q^{-2\sigma+o(1)}.
\]
Division by the squared tolerance $Q^{-\sigma}$ gives (3). This bound is averaged over allowed map slopes, not a bound conditional on every prescribed pair of slopes.

The floors of $(Aq+B_0)/p$ and $(Cq+D)/p$ are nondecreasing for consecutive integers in the block, with at most $2+Q(A+C)/p$ total jumps. Where they take fixed values $m_1,m_2$, the first reflected input equals $N-Aq^2-(B_0-m_1p)q$ and the second has the analogous expression. Degree is at most two and can be one or zero. The claimed average length follows by dividing the **whole integer block** by the number of pieces. It is not a statement about the surviving prime labels in a clipped end block, nor about the number of valid evaluations after masking. Validity must be checked before evaluating $Y$ outside its domain. On each piece only $A,B_0,C,D,m_1,m_2$ are fixed. Arithmetic filters, the original weights and the diagonal mask still vary with $q$.

## 3. Aggregate error and a sharper tail at constant distance

With the prescribed conditional marginal law for each block, summing (3) gives failure probability at most $N^{-a\sigma+o(1)}$. On the complementary event the sum of the tolerances is $O_{a,\sigma}(N^{-a\sigma/2})$ by a geometric series. This proves (4) even without independence across blocks. The quantifier is for each sufficiently large fixed even $N$ over freshly chosen parameters. There is no single seed certified for infinitely many $N$. The entropy charge is at most $\sum_Q 4\log_2 p_Q=O(L^2)$ for the product law. Exact fixed-length fair-bit sampling of a non-dyadic uniform law is a different requirement.

One can keep the stronger estimate for a fixed deficit. Minkowski's inequality with the same conditional marginals gives
\[
 \left\|\sum_Q Z_Q-J(Y)\right\|_{L^2}
 \le \sum_Q Q^{-\sigma+o(1)}
 \le N^{-a\sigma+o(1)} .
\]
Fix $\epsilon>0$, choose $a$ small enough as in [joint (2)](../slopes/joint.md), and fix $0<\sigma<1/2$. At each sufficiently large central miss the event $\sum_Q Z_Q\le1/9-2\epsilon$ requires absolute error at least $\epsilon$. Its conditional probability is therefore at most
\[
                   \epsilon^{-2}N^{-2a\sigma+o(1)} .
\]
In particular the stated sufficient lower bound $N^{-a\sigma/2}$ contradicts the miss. So would a lower bound $N^{-2a\sigma+\delta}$ for any fixed $0<\delta<2a\sigma$. No endpoint constant at exponent $2a\sigma$ follows from these estimates.

## 4. Direct test against the necessary row cost

To see the difference in objectives with exactly this sampling law, consider the prime vector $f_{qk}=w_{qk}X(N-qk)/B_q$ padded to the same $p$ slots. Its sum is $r_q$. Suppose the two queries were used to estimate that row by
\[
        \widehat r_q=\tfrac p2(f_{q,k(q)}+f_{q,j(q)}).
\]
Under the restricted law the slots within a row are independent with replacement. Thus
\[
 {\bf E}|\widehat r_q-r_q|^2
 =\tfrac12\left(p\sum_k f_{qk}^2-r_q^2\right).
\]
If $m_q$ counts the nonzero slots, the two-root sieve in [01 §1c](01.md) gives $m_q\ll_a S K_q/L^2$. This uses that $k$ has no prime factor below $N^a$ on $w$ support and that $N-qk$ is prime on this vector. Since $p>2K_q$, for nonempty rows Cauchy gives $p\sum f_{qk}^2\gg_a (L^2/S)r_q^2$. Empty rows have $r_q=0$. On central misses $\mathbf E_\mu r=4/3+o_*(1)$ and $S\ll\log L$, giving
\[
             {\bf E}\|\widehat r-r\|_{L^2(\mu)}^2\gg_a L^2/S .
\]
This lower bound is for the natural two-query row estimator, not for every possible reconstruction algorithm. It verifies directly that the same queries can have large average row error while their appropriately weighted products concentrate in the single aggregate. The graph construction never squares a noisy estimate of a row mean and never claims recovery of arbitrary later reweightings.

Two queried positions per label suffice once the row normalizers, weights and arithmetic evaluations are available. Those data still include full-row sums. The scalar error estimate neither computes them cheaply nor bounds a prime sum over the resulting pieces. A deterministic or probabilistic estimate giving enough low-valued graphs for every candidate miss remains a separate arithmetic requirement.
