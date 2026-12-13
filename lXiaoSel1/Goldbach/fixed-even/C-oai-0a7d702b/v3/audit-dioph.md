RIGOROUS_PARTIAL_RESULT

# Independent review of the family 383 row tests

12 December 2026. Reviewer erh. Author dioph. The SHA-256 of [dioph.md](new-papers/dioph.md) is 8D18C4ACFE23998D02A4C24CABCF93120D36D9D4AC3B2E7D742C0CE7B0411C8B, matching audit-10.json.

**PASS at the stated paper scope.** I found no blocking error in §§2–5. The short-block and prime-input squarefreeness bounds use manuscript assumptions. The signed support deletion follows from the existing C4 sieve estimates without those manuscripts. The geometric exclusions concern the particular maps tested. None gives an upper bound contradicting a missed even integer. This review covers the deductions from the stated inputs. It does not certify the upstream proofs, their formalization or a priority claim. No Lean execution.

## 1. Fixed geometry and every short block

I used the pinned Vojta manuscript, lines 223–296, and abc manuscript, lines 166–197. The former explicitly counts one contact per finite place, including at a crossing. Over the rationals the normalized discriminant term vanishes.

For $0<\delta<\epsilon<1$ fix rational $\eta\in(0,\epsilon-\delta)$ and then $m$ with $m(\epsilon-\delta-\eta)>2$. The projective product with the $3m$ coordinate divisors is smooth, proper and integral. Through any point at most one component per factor occurs, with independent local parameters. Its log canonical bundle is the specified ample $\mathcal O(1,\ldots,1)$. The Segre presentation gives exactly the sum of coordinate logarithmic heights with maximum norms. The product model, field, degree, presentation and all tolerances are now fixed before $N,k$, the block and its anchor. This order allows a single exceptional closed $Z$ and constant $C$.

Write $\Delta_i=t_i-t_0\ne0$, $d_i=(y_i,y_0)$. Since $(y_0,k)=(N,k)=1$, $d_i=(y_0,\Delta_i)$ and $x_i=y_i/y_0$ is away from $0,1,\infty$. The coordinate height is $\log\max(y_i,y_0)-\log d_i\le L$. A prime of contact divides some reduced numerator, reduced denominator or reduced difference. The shared part of these denominators and differences costs at most $\log(y_0 k)$ in total. Hence any tuple outside $Z$ satisfies
$$
 \sum_i\log\frac{y_i}{\operatorname{rad}(y_i)}
 \le \log(y_0k)+\sum_i\log|\Delta_i|+m\eta L+C.
$$
Indeed $-\log d_i$ appears on both sides before cancellation, and the height tolerance costs at most $m\eta L$. The inequality is impossible for $m$ bad coordinates when $N$ is large. No lower bound $y_i\gg N$ was needed here.

Repetitions among the non-anchor indices create no boundary contact identically equal to $0,1,\infty$ in characteristic zero. They are allowed in this implication, including when the resulting tuple is already exceptional. Thus the *entire Cartesian power* of the set of non-anchor bad ratios lies in $Z$. On the dense affine chart choose a fixed nonzero polynomial vanishing on $Z$ there. If the number of distinct ratios exceeds its maximum separate degree, iterated univariate interpolation gives a contradiction. Distinct indices give distinct ratios since $k>0$. The possible loss of one anchor and the bounded initial range of $N$ are harmless. Partitioning an interval proves (1) uniformly, including at the endpoints of the allowed output range.

For the alternative moving-form proof the indices must instead be distinct. The form has coefficient $1$ on $X^mY$, distinct projective roots and degree $m+1$. A coefficient bound follows from the product of the factor coefficient $\ell^1$ norms. The point $(y_1:k)$ is primitive, so normalized contact equals the log radical claimed. For $y_1\ge cN$ the inequality would force
$$
 (m\epsilon-2-\eta)L\le C_{1,m+1,\eta}\,m\log(1+H)+O_{m,c,\eta}(1).
$$
Choose $m$ first, then a small positive power for $H$ depending on that fixed constant. This argument has a more restricted exponent range than Vojta A and uses central outputs.

## 2. The squarefree sieve on the prime-input side

The actual scales in [common-prime.md](slopes/common-prime.md) §1 are $N^a\le K\le N^{1-a}$, $Q=N/K$ and $M_b\asymp Q/(\varphi(W)\log Q)$, with $W=L^{o(1)}$. The upper endpoints of $k,q$ give $N-kq\ge(\sigma-\eta(1-\sigma))N>0$ with that note's constants. The argument works uniformly for each fixed tuple size $r$, including data-dependent choices of compatible slopes.

1. If $d^2\mid y$, then $d\mid y/\operatorname{rad}(y)$ by comparing prime valuations. With $\kappa=a/(4r)$, a discarded divisor forces the tail of (1) with $\epsilon=\kappa,\delta=\kappa/2$. Even over all integer indices the exceptional count is $O_{a,r}(1+QN^{-\kappa/2})$. Multiplication by $N^{o_r(1)}$ for the divisor sums still leaves a power saving relative to $M_b$.
2. A surviving tuple of squarefree divisors has squarefree lcm $d\le N^{a/4}$. Nonempty conditions exclude primes of $N,W$ and any divisor prime with a noninvertible corresponding slope. At each remaining prime there is one required unit residue modulo its square if all prescribed residues agree. Thus one simultaneous class modulo $d^2$ suffices. There are at most $(2^r-1)^{\omega(d)}$ tuples per lcm. For $d>L^B$ the integer majorant costs $O_r(QL^{-B/2}+N^{a/4+o(1)})$ by summing the convergent series in the paper. One can take $B>2(A+3)$.
3. For $\max d_i\le L^B$ the combined modulus is at most $WL^{2Br}$, a fixed power of $\log Q$ up to a constant. [Siegel–Walfisz, Theorem 6](https://arxiv.org/pdf/1710.08403#page=3) pays for both endpoints and the $O(L^{Br})$ choices. Removing $q\mid N$ costs $O(L)$ per tuple. The normalization is $1/\varphi(d^2)$ relative to the already selected progression. For the infinite extension of the main term the series with factors $(2^r-1)^{\omega(d)}d^{1/2}/\varphi(d^2)$ converges by its squarefree Euler product.
4. Inclusion–exclusion counts **distinct** forbidden unit residues $N/k_i$ modulo $\ell^2$. Their number is exactly $\nu_{\ell^2}$ as inversion and scaling by $N$ are bijections on units. This checks (2) including coincident classes. It imposes individual squarefreeness and permits shared prime factors. Its density is $1+O_r(1/w)$, whereas the high-tuple benchmark is $L^{-r+o(1)}$ in the same units. The sieve gives no contradiction. There is no estimate here uniform in growing $r$.

## 3. The support deletion uses the other C4 orientation

I checked the input formulas (3), (4), (9), (10) of [joint.md](slopes/joint.md) against the [earlier audit](audit-slopes.md) and the [folded estimate](../../C-complete-whole.zh.md) §3. The SHA-256 digests of joint.md and common-prime.md respectively are 07580537CB583865AA6E367A2BA854DABA03911683237E6D1F485C24F78544BD and 12719AF32818A7716D2F78237723F62537939CEF1E0CCE2D0AACDFD9703FCD74. They match those earlier reviews. Keep $a$ sufficiently small as in joint.md, for example also impose $2a<1/12$ when importing the earlier complete-complement bound. The local fold used directly here needs only $R/N^a\ge N^{1/10}$ eventually, which follows from $a<1/20$.

Now $q$ is summed with probability $B_q/B$ and $Q$ is a sieve coefficient. For $T=Y-Y_\theta\ge0$ the $u$ average has weight $w_{qk}/B$. Its support has at most one orientation per $N-x$ and $U'(N-x)=1$. For the $v$ average the weight is $A_q/(BV_q)$, each $N-x$ occurs for at most $1/a$ distinct primes $q>N^a$, and $A_q/V_q\ll_a S/L$. Since $B\asymp_a N/L$ and $T\le LU/S$ on the discarded set, these give precisely $L^2/(NS)$ and $L/N$ up to fixed factors in (4). All contributing $x$ are units modulo $N$.

For one divisibility condition $\ell^j\mid x$, exact CRT main densities arise on expanding both weights and the unit condition. Absolute coefficient sums cost at most $R^2N^{2a+o(1)}$ per $\ell,j$ including unit divisors. Hence the complete rounding cost is $N^{1/2+a+o(1)}$. To compare the main densities, **reassemble the two nonnegative squares** before using domination. For each odd $p\nmid N$ the actual local law on $00,10,01$ equals the product Bernoulli law of parameter $1/(p-1)$ times $(p-1)^2/(p(p-2))$ on each of those states and is zero on $11$. The product of these ratios is bounded absolutely. The prime 2 lies in $N$. Requiring $\ell^2$ instead of $\ell$ adds precisely the conditional factor $1/\ell$ because all sieve divisors are squarefree. The remaining independent expectations are $Q_\ell,Q'$ as claimed.

More explicitly, [the harmonic estimate (6)](../../C-complete.zh.md) gives
$$
 Q_\ell=\frac{H_{N\ell}(R)-H_{N\ell}(R/\ell)}{H_N(R)^2}
 \ll_a \frac{S\log\ell}{L^2}.
$$
The interval difference cancels the constant term. The two sums over $\ell$ produce $1+\theta L$. The tail with $\ell>N^a$, $\ell^2\mid x$ has cost $N^{1-a+o(1)}$ before normalization, since each such square contributes at most $N/\ell^2$ integers. After the two normalizations the main upper bounds are
$$
 \mathbb E u_q(T)\ll_a (Q'/S)(1+\theta L)+o_a(1),\qquad
 \mathbb E v_q(T)\ll_a (1+\theta L)/L+o_a(1)
$$
with $Q'/S\ll_a1/L$ in the first expression. Both remainder estimates are uniform for $0\le\theta\le a$.

For $R_q=u_q(T)+v_q(T)$, positivity gives $0\le R_q\le D_q$. By (9) write $D_q=2C_N h_q+e_q$, with $h_q\le1$, $C_N=O_a(1)$ and $\|e\|_2=o_a(1)$. Then
$$
 \mathbb E D_qR_q\le 2C_N\mathbb E R_q+\|e\|_2\|D\|_2.
$$
This explains the linear dependence on $\theta$. Direct Cauchy on the whole expression would lose precision. The diagonal bound (10) applies by domination for both weights. Thus (3) holds, and $\theta=L^{-1/2}$ is eventually admissible at each fixed $a$. The lower bound $1/9-o_*(1)$ follows in the original order of limits. Taking $\theta=a$ would cost $O_a(a)$, with no stated uniform decay as $a$ decreases. The unrestricted unit comparator in $c_{qk}$ remains present. The earlier review's extra §5 is unnecessary for this argument.

## 4. Geometric tests and their precise limits

**Radicals and heights.** The common-prime box ensures $q,k_i=O(N^{1-a})$ and $p_i\ge cN$ with $c>0$. Hence each $p_i$ is eventually larger than $q$ and every $k_j$. Unit conditions imply $(p_i,N)=1$ and distinct slopes give distinct $p_i$. This checks the primitive triple, the degree $r+2$ form and the product height. The $p_i$ alone supply $rL+O_{r,c}(1)$ of distinct contact mass. Artificially added ratio coordinates obey algebraic equations, so the uniform grid argument in §1 cannot be invoked on them.

**Cotangent planes.** The Vojta source at 5254–5267, 5348–5358, 5834–5871 and 5952–5964 fixes the tautological subbundle and uses the Euler vector of the original point even after arbitrary extension. The primitive vector $(p_i,N)$ has finite norm one and archimedean maximum norm $N$. Its dual frame therefore gives determinant height $sL-h(P)+O_r(1)$, with the minus sign on the Plücker height. At $p_i$ the other coordinates avoid all three marks since $p_i$ divides neither $N$ nor $p_j$ nor $k_jq$ for $j\ne i$. The simple contact gives a unit functional on row $i$ modulo $p_i$ over the rational base. Over a place $u$ of the field of definition, the image length is $e_u-\min(e_u,m_u)$. Saturation makes some minor a unit. For a single globally chosen nonzero minor $I$, expansion along row $i\in I$ bounds the lost length by its local valuation relative to that unit norm. Multiplying by $\log\operatorname{Norm}u/[E:\mathbb Q]$ gives exactly the local normalized log ratio in the paper. The disjoint rational prime sets allow each place to be charged at most once. The product formula bounds the sum by $h(P)$, uniformly over the chosen plane and its field. The squarefree extension needs the stated absence of other contacts and the inherited unit condition. This checks the test for this pair and these points.

**Modular curve.** For the affine embedding into projective space, a common denominator of degree $r+1$ gives the asserted degree cap. Each coordinate has its own denominator prime. The [modular description](https://arxiv.org/pdf/1905.00827#page=2) and [Sutherland, Lecture 20, Definition 20.11 and Theorem 20.13](https://math.mit.edu/classes/18.783/2015/LectureNotes20.pdf#page=6) justify the modular test. The lecture proves integrality explicitly for prime levels. That already suffices. A cyclic isogeny factors into prime-degree cyclic isogenies over $\mathbb C$. Along such a chain the monic integral equation preserves integrality at a chosen denominator prime at every step, including through algebraic intermediate values. This rules out even composite-level relations. See [Lecture 21, Theorems 21.3 and 21.11](https://math.mit.edu/classes/18.783/2015/LectureNotes21.pdf) for the correspondence and CM integrality. No nontrivial self-relation is possible for a non-CM elliptic curve, since multiplication of degree above one has noncyclic kernel. A hit already forces the containing curve to have full special closure. The Zilber–Pink manuscript, lines 197–247, therefore gives point defect $r+1$ against curve defect $r$. The point fails optimality. This verifies the proposed example without assuming that different geometric encodings have the same obstruction.

~~~json
{"verdict":"PASS","first_error":null,"critical_errors":[],"gaps":[],"repair_hints":"","covered_scope":"Frozen dioph.md sections 2 through 5 as paper deductions from the specified inputs","residual_risk":"Manuscript proofs and Lean fidelity unverified here. Fixed-order squarefreeness does not upper-bound prime counts at the required scale. The signed covariance upper bound remains open."}
~~~
