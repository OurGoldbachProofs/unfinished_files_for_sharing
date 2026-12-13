# Audit 99 • family 5 • What a weighted prime subset can preserve

Independent reviewer lean_check (Astra), 12 December 2026 UTC. Local paper audit.

Frozen 5.json SHA-256 542c7fac2ed6fb248402e06375cf20229d187869386673934caea1c156d33a25 and 5.zh.md SHA-256 1e8cc7605267c937d30cd5c76cbd6df54a30506468cb36429f3f440ce83c32c2 match the manifest. I checked each of the 16 targets, its uses and exclusions. The internal edges are acyclic and the cited paths resolve. I inspected and reran 5-check.py SHA-256 9eb6c1b454bd5f7a8c9d6dc8828d5cc4ae473d3f9e9e3f1c3cf1425cdaa7a1df locally, exit 0. The two finite statements also have a separate statement-level review in ../release-hour/review/f45.md. No online status, formal import or proof execution is asserted. The archived analytic results, the numerical integrations in the separate exclusion models and their earlier audits remain inputs. I checked the full split, not every upstream paper.

**Verdict.** The conditional construction and the finite tools pass with the scope below. The distinction between controlling a perturbation and proving the original distribution estimate is indispensable. The proof of the model reduces to three compatible steps on the same targets. The proposed test of the actual primes remains open. No counterexample here has unit weight on the full primes. The phrase “same support” refers to one fixed subset across all stages. Relative to the full primes it has deleted points.

## 5 CONDITIONAL COUNTERMODEL

Fix $Q$ before construction. The choice of a single $c$ requires the positive proportion in 5.1, the negligible exceptional set in 5.2 and the protection of old blocks in 5.3. One cannot choose different subsequences for the deficit and distribution properties. On the selected $12\mid N_j$ both endpoints of every representation have weight zero. This gives the stronger exclusion $N_j\notin\operatorname{supp}c+\mathbb P$. Inside $I_N$ the factorization and $J$ refer to ordinary primes regardless of $c$. Since $3b>1$, at most two prime factors reach $x^b$, so the layer marker is nonnegative for $3\le\omega\le20$. The quantity in (a) bounds the **difference from the true sequence**, only at the chosen $N_j$. It is not a genuine level of distribution $1-\epsilon$ for primes. Weighted U3 and Blue require the stated ordinary-prime premises. The perturbation estimates themselves and the construction do not require those two premises.

## 5.1 CONDITIONAL JOINT SELECTION

On the progression $12\mid N$ the Euler factor at 3 is fixed. The remaining squarefree divisibility averages have majorant $O(1/d)$ and local coefficients $O(1/\ell)$ at both moment orders. Thus the first mean is $4C_2\prod_{\ell>3}(1+1/(\ell(\ell-2)))=3$ and the second is bounded. The same first mean with $\Pi_N$ follows by partial summation. Hence $w=S\Pi$ has sum of order $T^2/L_T$ and squared sum $O(T^3/L_T^2)$.

For the reflection term use the common envelope $19\prod_{p\mid n}\min(1,s\log p/L_T)$ on the active layers. The small-factor argument in 5.1.1 with $B_T$ and $\sum_N\theta(N-n)\ll T$ costs $O(T^2 L_T^{-5/4})$. This use needs only a uniform upper bound, not an asymptotic at a shrinking cutoff. For each remaining $n$, the residue $-n$ is a unit modulo 12. The ordinary log mass per unit length $1/4$ on a grid of density $1/12$ gives 3 per candidate, and fixed-modulus PNT gives the needed signed interval error. On expanding $wz$ the reflection is subtracted. Therefore the difference from the version with 3 substituted is **plus** $(3-\theta)(1+F_T)W_N$, exactly the sign subtracted in $g$. Replacing by 3 leaves $-(-1)^k I_k$ on layer $k$.

For literal finite-tool use, index rows only by squarefree $n$ with $3\le\omega(n)\le20$ and $P^-(n)>B_T$. Equivalently put the first multiplier identically zero on discarded rows. The bound $a_{n,N}\le38$ uses this restriction. Put $n\in I_N$ in the row interval, not into the monotone multipliers. Then $m_b$ is nondecreasing and $J$ nonincreasing in $N$. A uniform upper bound on $z$ follows from the integer mass. No lower bound is needed. With $Z=Z_0 T/L_T$ choose $Z_0$ large. The costs $H/Z$ and $\sqrt{H\sum e}$ are a small multiple and a little-oh of $T^2/L_T$, respectively. The remaining term forces $\gg T$ admissible choices bounded in $S$. The strict excess over .75 survives.

## 5.1.1 REUSED SIMPLEX AND TAIL

The fixed-layer integral on squarefree products has the factor $1/k!$. On a compact subregion one may sum the largest prime last. For the omitted region a largest exponent is at least $1/(2k)$ for large $x$, and marking a small prime in another slot gives the stated $O_{s,k}(\eta+L^{-1})$ bound. Use $I_1,I_2$ as auxiliary signed integrals, not as part of the truncated observable. The alternating convolution has transform $u/(u+s)$ and inserting the small-coordinate count multiplies this by the transform of $-1_{(0,b)}h_s$. Removing the first two layers costs the middle integral with a minus sign. Its upper bound is $\log(14/11)<.2412$, and the exponential remainder including $e^{-s}$ is at most $401e^{-224}$. Thus $D_\infty^*>.75879$.

Only the omitted odd layers require an upper bound when lowering $D_{20}^*$. The coefficient recursion is nonnegative. The script rounds each coefficient up at denominator $10^{24}$ and uses the truncated exponential sum in the denominator. For $j>1000$, $j(j-1)w_j=400(j-1)w_{j-1}$ and the latter series has ratio at most $.4$. The resulting odd tail is below $.001823$, giving $D^*>.756967>.756$. This establishes the needed margin with the stated analytic input. A simplex law for the local model $b_n$ is a separate requirement in 5.8.

## 5.1.2 FINITE PASS

Write the nondecreasing multiplier as a positive sum of final-interval indicators and the nonincreasing one as a positive sum of initial-interval indicators. Their intersection with the row interval remains an interval. Thus one pays $A_j B_j R_j$ with no extra factor. The sum of $g$ less this cost is at most $\sum_i w_i(z_i-h)$. Drop nonpositive terms, then use $w_i\le w_i^2/Z$ for overweight points and Cauchy on the forbidden and retained sets separately. This covers zero total mass, negative scores and noninteger $e$. Without the interval structure, $(1,-1,1)$ against $(1,0,1)$ exceeds the interval budget. The lemma does not generate a positive average on its own.

## 5.2 CONDITIONAL MEAN OVER TARGETS

With $M>6T$ a multiple of $Q$, zero padding the two inputs through $2T$ and $3T$ prevents wraparound. The Fourier maximum lemma, the rough Davenport estimate and $\|\Theta\|_2\ll\sqrt{T L_T}$ give mean maximal error $O((T/d)L_T^{-H+3/2})$ after Cauchy over a positive-density candidate progression. Summing $\tau(d)^C/d$ costs a fixed log power, so a sufficiently large $H$ allows Markov at the requested threshold with $o(T)$ exclusions. For fixed $Q$ the extra modulations $hM/Q$ handle all classes of $N-n$ by finite Fourier inversion. The interval may be chosen after seeing $N$, and $S(N)$ is bounded below. Divisor combinations of level $b+\alpha<1$ with the indicated multiplicities transfer. A further condition on the prime cofactor or the exact layer does not follow from these divisor sums.

## 5.2.1 FINITE PASS

The normalized coefficient of a nonwrapping interval is bounded at nonzero frequency $j$ by $1/(2\min(j,M-j))$ from the geometric sum. Its constant coefficient is at most 1. Dominate pointwise by the sum of full modulated convolution moduli before taking the maximum. Each modulation preserves the unnormalized spectral peak $R$, so Parseval and the triangle inequality give $H_M R\|\Theta\|_2$. Squaring produces the stated bound, also for $M=1$. For $M=4$, $f=(-1,1,1,1)$ and $\Theta=1$ give $36>16$ without the log-cost envelope. This differs from an unrestricted large sieve for complete vectors.

## 5.2.2 REUSED ROUGH DAVENPORT INPUT

Complete multiplicativity gives $F_T(dm)=F_T(d)F_T(m)$. At $U=2T/d\gg T^\epsilon$ the rough Liouville to rough Möbius change costs $O(U/B_T)$ by square multiples. The convolution with the smooth indicator cancels exactly at every small prime. For $h\le\sqrt U$ use Davenport at the dilated frequency with enough log powers for the harmonic sum. For larger $h$ the Rankin factor $U^{-1/(2\log B_T)}$ beats every fixed log power. Uniformity uses fixed $\epsilon$. The extraction fails for an arbitrary nonzero residue instead of $d\mid n$.

## 5.3 CONDITIONAL GLOBALIZATION

At stage $j$ freeze $(\epsilon,A,C)=(1/j,j,j)$ before taking $T$ large. Excluding targets with a representation endpoint at most $10N_{j-1}$ removes only $O_{N_{j-1}}(T/\log T)$ candidates. The positive-density choice therefore survives. The increasing precision and enlarged divisor cutoff cover any fixed triple eventually. On the prospective block each representation has prime complement $\asymp T>B_T$ and the temporary multiplier vanishes. Outside it delete the other endpoints before restoring mass. With the separation imposed on all affected points, later deletions cannot change an earlier measured window.

Both cuts lie strictly inside one dyad and the two exterior pieces have lengths at least $.1T$ and $.275T$. Thus each compensating cell has length comparable to $Y/\log^4Y$. The exterior deletion rate and fixed-class PNT yield $D/A=O_Q(1/\log Y)$ and log discrepancy $O_Q(Y/\log^5Y)$ on a partial cell. Complete cells have zero discrepancy. The prospective block uses 5.2 instead. Sum dyadically, absorb finitely many early stages, and keep primes dividing $Q$ unchanged. This proves the prefix estimate in each class of every $q\mid Q$. There is no simultaneous claim for all unbounded moduli. If the dependency graph is packaged into standalone tasks, preserve as explicit premises of 5.3 the selected separated blocks and precision from 5.1 and 5.2, as the present parent already does.

## 5.3.1 FINITE PASS

Multiplication by $A/(A-D)$ exactly returns $D$ to survivors. Positive and negative masses of the change each equal $D$, so every subcollection has signed discrepancy of absolute value at most $D$. The restriction $D\le A/2$ keeps the multiplier at most 2. It restores no pair marginal automatically.

## 5.3.2 FINITE PASS

Row Cauchy with the original nonnegative mass bounds the squared change by $R_i\sum_jw_{ij}(\prod u_v-1)^2$. The extreme positive deviation dominates the negative one on $[1-\delta,1+\delta]^3$. A hit costs at most $49$, so after paying $C$ everywhere the additional debit is $49-C\ge0$ per distinct hit. Summation gives precisely the weighted degree $D_v$ in the statement. The labels may coincide and need no independence. Three repeated copies with multiplier 2 attain 49.

## 5.3.3 REUSED LOCAL SIEVE

The sparse set consists of deletions and doublings. Exterior compensations are estimated separately, since they can occur on many primes. In a prospective block $\log V\gg(\log h)^{3/4}$ and bounded $S(N_j)$ gives $O(h/\log^{7/4} h)$. The exterior two-prime bound saves the full second logarithm. At U3 scale, fixing an exceptional $d$ leaves $m\pm d$, while fixing an endpoint $p$ leaves $d,p\pm2d$. Their only possible odd collision is at the fixed large prime. Thus the count of affected triples is $O(H^2/\log^{15/4}X)$. Multiplying by the three log factors and the maximum original row from the three-root sieve gives $O(H^3(\log\log X)^{O(1)}/\log^{3/4}X)$. The other contribution in 5.3.2 is smaller with $\delta\ll_Q1/\log X$. A single empty row can coexist with the resulting mean-square law.

For the unlogged Blue kernels use the total perturbation $O_Q(N/\log^{7/4}N)$. The optional moment bound by fourth-power Hölder retains a log saving $3(7/4)/4-1=5/16$ relative to prime count. A terminal bound with constant one alone only gives $1+o(1)$. The assumed stronger slack is essential to the stated transfer. Neither U3 nor Blue has been proved for ordinary primes by this construction.

## 5.4 VALID SEPARATE EXCLUSION

In model/global.md the same integer sequence may carry mass on composites. Use the slope formula only for $(k,N)=1$ in the prescribed power range and for the selected targets. At prime slopes $\lambda(k)=-1$ and eventually $k>z$, so both parity choices double the benchmark. This is consistent with empty sums. The separator at $z<q\le z^2$ has mass $1-C_z/C_{z^2}\to1/2$, but the construction with the larger cutoff can avoid it. The localized signed ratio at $t<z$ is asymptotic to $\log t/\log z$ for the stated scales. Small signed ratio still allows odd composites. None of these integer-model observations is a proof of the true-support result in 5.

## 5.5 VALID SEPARATE EXCLUSION

In the Chebyshev construction the damping multiplies only the parity perturbation. The weights may depend on $N$ and the resulting sequence does not have true reflected prime support. The $x^{.547}$ divisor observations are specific to that example. With distinct ordered pairs, $N$ tending to infinity first and $s$ afterwards, the baseline grows like $s\log s$ but the absolute excess in units $\Pi$ tends to a number between 291.888 and 291.890. Ratio convergence therefore cannot deliver the required absolute tolerance. This is an invocation of the earlier pressure calculation, separate from the fixed $s=400$ deficit.

## 5.6 VALID SEPARATE EXCLUSION

The three exponent bands sum to $[.50020,.50023]$, strictly inside $(.500001,.502]$. Coprimality with $N$ and the exclusion of sieve primes dividing $N$ are part of the normalization. The numerator includes $S(N)$, and a number with multiple eligible triples is counted with its multiplicity. The prior two strict lower limits exceed 1.01025 and 1.01431 for the specified dense allocations. Protecting every multiple in the wider layer covers every tested term and restores the baseline within $10^{-16}+o(1)$ in the allowed reallocation. A putative true bound of 1.0095 removes those two original choices only. No genuine upper bound or universal evasion theorem follows.

## 5.7 VALID NECESSARY CONDITION

The weaker deletion with fixed small $\eta$ uses a genuine small-factor upper bound for each fixed $K$, and the integer box lower bound in 5.8. It can leave deficit greater than .28 with near-unit surviving weights but has no proof of (a). For the general cap $0\le c\le1+\epsilon$, $\epsilon\ge0$, the positive variation of $\Delta$ is bounded by $\epsilon\sum a^1 J$. Now $\sum|\Delta|=2\sum\Delta_+-\sum\Delta$ and the truncated marker lies in $[0,K-1]$. This proves the inequality even with deletions. Its small-error implication requires the full Jordan marginal and the stated $O(\Pi)$ bound separately. It does not follow from (a) by truncating the layers.

## 5.8 OPEN TRUE-PRIME TEST

For the first two coordinates in the proposed intervals the last lies between $x^{.67}/2$ and $x^{.80}$, hence strictly within the third band for large $x$. There is one ordered representation by the separated coordinates. The marker is $2-1=1$ and $J\ge(1-e^{-20})^3$. Integrating $1/(t_1t_2t_3)$ with $t_3\le1$ gives lower bound $(1-e^{-20})^3\log2\log(23/15)>.29$. Thus the proposed .02 cap requires normalized true reflected mass strictly greater than .27 in the lower limit. In the strong example the three primes all exceed $B_T$ eventually, so the reflected multiplier is zero term by term.

Old #61 permits grouping the first prime against the uniquely factored product of the last two. The $J$ factors separate and are bounded. The first exponent interval fits scout/mu-window.md (3) for sufficiently small fixed $\varepsilon$, but that full-coefficient Type II estimate is unproved. Its model comparison also requires the compact simplex law at a lower floor than .15, as in round2/jordan-explicit.md. Even success here leaves a separate outside-box upper bound below .18 to reach the proposed total .2 by this route. The restricted test genuinely separates one model but does not settle the remaining arithmetic.

### Finite evidence and limits

The local rerun exercised 18225 interval rows, 196608 selection tests with 3281 active lower bounds, 5184 cyclic tests with 280 failures of the zero-cost variant, 35 cells, 315 triple tables and 13824 cap tests. The three unweighted box counts and ordinary hits were (34195,0), (90215,0), (90216,7009). The last hit count is for 24000012. The toy cutoff 3 erases the hits, and is not the asymptotic $B_T$. The first two zero counts are legitimate small-scale examples. No numerical sample implies the proposed all-target inequality.
