# M4 · A nonnegative two-composite test with a separately paid mirror region

**Paper derivation for review.** The double-distribution input is [Pascadi, 25 Nov 2026 preprint, Thm 4.7 proof (4.11)](https://arxiv.org/html/2611.34917v1#S4) as transferred in [R12](../../round12/correlation/pascadi-polygon.md) and [R13](../../round13/sieve/rosser-sign.md). The prime-product input is [Pascadi v2, Props 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S4). This is a paper reduction using those inputs, **not** a result on the remaining block. No new bound for twin primes follows unconditionally.

## 1. Positive weights and regions

Fix a nonnegative \(V\in C_c^\infty((1,2))\) of integral one; use integer \(m,\ n=m+2,\ L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\). Use the notation
\[
 [f,g]=H^{-1}\sum_m V(m/X) f(m)g(n),\qquad
 b_X=[1_{\mathbb P},1_{\mathbb P}].
\]
All variables in this bracket are on the actual positive integers; no model weights replace the support.

Take \(\sigma=.531,\ D=X^\sigma,\ \alpha=1/500000,\ y=X^\alpha,\ z=X^{1/4}\).
For a squarefree d with \(z\ge p_1>\cdots>p_k>y\) its prime factors, put \(P_i=p_1\cdots p_i\). Define \(\lambda_d=\mu(d)\) if
\[
          P_i p_i^2<D\qquad(i\le k,\ i\ \mathrm{odd});
\]
otherwise \(\lambda_d=0\), including d with other factors; \(\lambda_1=1\). Set
\[
 A(j)=1_{P^-(j)>y}\sum_{d\mid j}\lambda_d,\qquad
 R(j)=A(j)-1_{\mathbb P}(j).
\]
This is the **upper** analogue of the lower polynomial of R13. On the support \(j\asymp X\), \(R\ge0\), and R vanishes on primes. In fact on y-rough j the unsieved indicator \(1_{P^-(j)>z}\) plus the number of distinct odd first-failure prefixes with \(p_k=P^-(j)\) equals A. To see this partition the subsets omitted from full inclusion-exclusion by their first failed odd prefix. Summing over the allowed smaller suffix gives zero unless no smaller prime is present, and the omitted sign is negative. This holds even on repeated prime factors. In particular if \(P^-(j)>X^{.2}\), then \(A(j)=1\): no first factor in the sum can pass \(p_1^3<D\).

Let
\[
 F(j)=1_{X^{.2}<P^-(j)\le X^{.4},\ \Omega(j)\in\{2,3\}},\quad
 P(j)=1_{P^-(j)\le X^{.2}},
\]
where \(\Omega\) counts with multiplicities. Define
\[
 J=[F,PR]+[PR,F],\qquad C=[R,R]-J.
\]
Since \(FR=F\) and \(FP=0\), J consists of two **disjoint** parts of the actual nonnegative sum, and C is the integral over the remaining set. Both are supported on two composites. There is no signed weight in the definition of either. Our claims are
\[
 \boxed{\quad\liminf J>1.052,\qquad b_X\ge C-5.4691+o(1).\quad}            \tag{1}
\]
Thus a lower bound \(C\ge5.47-o(1)\) on unbounded X would give a positive twin lower bound there. **This bound on C is open.** In particular J is not an extra gain on top of the complete identity for \([R,R]\).

## 2. The mixed and double arithmetic terms

Put \(G=(e^{-\gamma}/\alpha)\lim_{X\to\infty}\sum_d\lambda_d/d\). The limit exists by Mertens over each fixed ordered list; the number of primes is bounded in terms of \(\alpha\). The endpoint and repeated-factor sets have limiting measure zero. The arithmetic transfer is
\[
 b_X=[R,R]+2G-G^2+E_X,\qquad\limsup |E_X|<10^{-29}.                   \tag{2}
\]
It follows by expanding R, not by assuming a correlation of its signs. Here are the checks for using [R13 §§3–4](../../round13/sieve/rosser-sign.md):

* \(P_{i-1}p_i^2<D\) for **every** i. For odd i the defining test is stronger; for even i the preceding odd condition and \(p_i<p_{i-1}\) suffice. Consequently \(d<D\), and the ordered occupied dyadic prime cells satisfy the prefix square test with room to spare at level \(X^{.54}\), even after appending the one small component \(d_0\le X^{.0005}\) from the [R11 presieve](../../round11/sieve/fixed-double-rough.md). The splitting into two bins for each level factorization, exact finite Fourier separation of the ordering and **odd** monomial tests, and bounded factorial multiplicity of separated factors are the R13 §3 proof (both signed and absolute coefficients). Thus BFI at the fixed nonzero shifts \(+2,-2\) applies to the two mixed terms. Their normalized main terms are both G before the small-prime errors. The small-prime model uses \(1/(p-1)\) on odd p.
* The bilinear shifted-divisor term uses no cross-axis cutoff; all large-prime signs and inequalities are internal to their axes. The two modulus ranges stay \(\le X^{.5315}\) after allocating the joint small-prime label. In the R12 Poisson argument the larger and smaller dyadic exponents obey \(2x+v\le1.5945,\ 243x+146v\le206.7535\), and \(v\ge.468499\) whenever the nonzero frequencies are not negligible. These are exactly the verified R13 §4 ranges. The two coefficients after fixing the small-prime band counts are separately bounded by 1. The zero frequency gives \(G^2\) before small-presieve error. The joint small-prime model uses \(2/p\) on odd p, with the odd-interval factor one half.
* For both estimates, the absolute harmonic sum of the large weights is at most \(2/\alpha\) for X large. The presieve indicator approximation has error polynomial of expected size ≤\(\Delta=4\cdot3^{24}8^{101}/101!\) relative to its no-hit probability, in the respective models. The three total normalized errors have limsup at most \(100\Delta\alpha^{-4}<10^{-29}\), as in [the R11 replay](../../round11/sieve/rough_budget.py). No application of a prime-distribution theorem to arbitrary unstructured moduli above the half-power level is used.

## 3. An explicit lower estimate on G with the fixed positive presieve exponent

With \(\ell=\log2\), the desired bounds are
\[
                 (2-\ell^{10})/\sigma\le G\le 2/\sigma.             \tag{3}
\]
For the lower estimate one cannot simply declare a fixed-power presieve invisible. In the independent \(1/p\) divisor model, the no-hit term plus first failures at length one have normalized expectation \(3e^{-\gamma}/\sigma\) by Mertens, since they impose precisely no prime in \((y,X^{\sigma/3})\). A single exact endpoint prime is immaterial in the limit. For a later failure of length \(2j+1\), let \(u=\log_X p_1\). Then \(u\le\sigma/3\) and the remaining sequence is a lower-sieve failure of length 2j with scale \(r=(\sigma-u)/u\). The expected contribution after including this choice of \(p_1\) is bounded by
\[
 e^{-\gamma}\int_{0}^{\sigma/3} R_{2j}((\sigma-u)/u)\frac{du}{u^2}
 =\frac{e^{-\gamma}}{\sigma}\int_2^\infty R_{2j}(r)\,dr ,
\]
using the unrestricted integrals of [R13 §5](../../round13/sieve/rosser-sign.md). Indeed the last chosen prime of exponent v enforces no still smaller prime in the band; after normalization this gives \(e^{-\gamma}/v\). Rescaling the even suffix by u supplies the extra \(1/u\) besides the first prime mass \(du/u\). Removing the lower cutoff only increases this integral.

For \(j\le10\) equality holds. At the start of the suffix the budget \(b=\sigma-u\ge2\sigma/3\), and the next prime exponent is ≤b/2. Each successful pair \(a_1,a_2\) has \(a_1+3a_2<b\); its new unused budget exceeds b/3 and twice \(a_2\). At a failing pair the final exponent is at least \(b/6\). Hence every such failure has last exponent ≥\(\sigma/3^{j+1}\ge .531/3^{11}>\alpha\).

By the positive recursion of R13 §5,
\[
 h(r)=\sum_{j\ge1}R_{2j}(r),\qquad \int_2^\infty h(r)\,dr=2e^\gamma-3,
 \qquad \sum_{j>10}R_{2j}(r)\le \ell^{10}e^\gamma e^{2-r}.
\]
The integral is (5) there at s=3, and the last inequality uses the proved weighted-sup norm contraction. Retaining the first ten terms or all terms proves (3).

## 4. An actual product-shell payment, independent of the unknown twin count

The ordinary prime-product mass of F in \(X/L\) units with weight V is
\[
 m_F=\log(8/3)+\int_1^3\frac{\log z}{1+z}\,dz
 \ \ge\ m_*=\log(8/3)+2\log2-1>1.36712 .                         \tag{4}
\]
For two factors integrate \(du/(u(1-u))\) over \((.2,.4]\); for three factors every least prime is below \(X^{.4}\) for large X, and substitution \(z=1/u-2\) gives the second integral, as in [R3 §2](../../round03/repository/factorial-moment.md). The lower estimate uses \(\log z\ge2(z-1)/(z+1)\). Also \(m_F<3\), for instance by bounding the log in the integral by \(\log3\).

The two estimates we need, in each orientation, are
\[
 \liminf [F,A]\ge m_F G-10^{-29},\qquad
 \limsup [F,A']\le (10/3+o_{\rm par}(1))m_F,                      \tag{5}
\]
where \(A'\) is an auxiliary nonnegative upper polynomial, at least one on \(P^-(j)>X^{.2}\). The last error tends to zero in successive **fixed parameter** limits after the limsup. We detail the transfer because an upper bound for prime hits alone does not imply the first inequality.

Use the ordered product boxes of [R2 §§2–4](../../round02/repository/pascadi-upper.md). Choose a least prime as the SW axis of size N, \(u=\log_XN\in[.2,.4]+o(1)\); the complementary coefficient is bounded by a fixed factorial. The prime axis satisfies Pascadi Def. 4.3 by Siegel–Walfisz at the endpoints, using the trivial progression length for large moduli. Use multiplicative mesh \(1+L^{-A_0}\), \(A_0\) fixed large, and clip ties and product endpoints by boundary boxes. Each complete polynomial below is bounded pointwise by a constant depending on the fixed parameters: only primes above a fixed power of X appear in its large divisor list, and the actual small presieve for A is an indicator. For the upper majorant \(A'\) include outward boxes by positivity. For the lower estimate on A take inward boxes. Lost **unsieved** mass \(o(X/L^2)\) is obtained by elementary interval counting in the product coordinate (at most \(O(X L^{-A_0}+1)\) integers per boundary, times bounded multiplicity), or by prime harmonic summation for a coordinate boundary \(O(L^{-A_0}+X^{-.2})\). Ties among prime factors cost \(O(X^{.8})\) up to fixed constants. For the smooth weight, bound it on each product box by its supremum or infimum, then use its bounded derivative. Translation changes only the endpoints and the sign of the fixed residue.

**Transfer of A.** Bracket its small indicator by the upper polynomial U and error E from §2, multiplying E by the unsigned large expansion. For the resulting **signed or unsigned** terms use [Pascadi v2, Prop. 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4) on the true products at the reduced residue −2 or +2. A group product equal to 1 uses a bounded dyad containing 1. The required placements (up to fixed power slack) are
\[
 Q_1\le NX^{-\epsilon},\quad N^2Q_2Q_3^2\le X^{1-15\epsilon},
 \quad N^2Q_2^5Q_3^2\le X^{2-40\epsilon}.
\]

* Up to \(u=.30\), use [Prop. 5.2](https://arxiv.org/html/2505.00653v2#S5.SS1) only as a **combinatorial allocation**, at auxiliary scale \(x'=X^{.95}\), \(N'=NX^{-.001}\), fixed \(\delta=10^{-6}\). Indeed \(x'^{2\delta}\le N'\le x'^{1/3+\delta}\) and \(\sigma<.95(.6-50\delta)\). Thus a valid large tuple admits three groups with first product ≤\(N' x'^{-\delta}\); append the small-prime label \(d_0\le X^{.0005}\) there. The last two inequalities at the actual N lose a factor \(X^{.002}\) against the auxiliary exponents .95 and 1.90, leaving ample room. The **analytic** estimate is always at the true scale X, not the auxiliary scale.
* For \(.30\le u\le .40+o(1)\), the prefix squares for the large weights allow two bins of capacities \(NX^{-.002}, X^{.534}/(NX^{-.002})\), by the greedy argument in §2. Append the small-prime label in the first. The other exponents are at most \(u+.536\le.936+o(1)\) and \(5(.536)-3u\le1.78+o(1)\).

In each occupied ordered prime dyad tuple fix a witness and allocate its indices **before** separating inequalities. The same placement works throughout the tuple with a bounded factor. The exact Fourier treatment of [R2 §4](../../round02/repository/pascadi-upper.md) makes each modulus group bounded separately, at a power-of-log cost covered by the distribution saving. Errors can be summed even with the fixed large parameter-dependent number of dyads. All actual sieve primes in A are \(<X^{.177}\), so the coprime mass in the main term is the full product-box mass. We obtain \(Gm_F\) up to limsup error \(<10^{-29}\) by the same small-prime comparison as §2, now for a single factor in the main term and with the bounded multiplier \(m_F\).

**Transfer of \(A'\).** Take the product of the small pointwise upper sieve and the ordinary upper Rosser polynomial from [R2 §3](../../round02/repository/pascadi-upper.md), with fixed \(0<\delta<10^{-5},\ \theta=.6-50\delta,\ D_0=X^{\delta/10},\ w=X^\eta,\ 0<\eta<\delta/30\). The first-cube condition in the large piece forces every sieve prime \(<X^{\theta/3}<X^{.2}\). The small piece has constant coefficient at least 1 by testing its pointwise majorant at the integer 1. Thus \(A'\ge1\) on \(P^-(j)>X^{.2}\). The same transfer as R2 applies up to \(u=1/3+\delta\). Above that value take two bins \(NX^{-\delta},X^{\theta}/(NX^{-\delta})\) for the large tuple and append the small piece to the first. The exponents are \(u+\theta+\delta\le1-49\delta+o(1)\), \(5\theta-3u+5\delta\le2-245\delta\), sufficient with \(\epsilon=\delta/100\). Again the sieve primes are smaller than any input factor. The upper main term in R2 §3, taking \(\eta\downarrow0\) then \(\delta\downarrow0\), gives \(10/3\). Only the majorant and its bound are needed, not an asymptotic formula for prime hits.

## 5. Disjoint payment and what remains

For j on the original support,
\[
                   A(j)-A'(j)\le P(j)R(j).
\]
On \(P=0\) this follows from \(A=1,\ A'\ge1\). On \(P=1\) the integer j is necessarily composite and \(A'\ge0\). We do **not** claim that the difference is nonnegative. Multiply in the two orientations by F, use (5), and take the parameter limits. There is no overlap because \(FP=0\). Hence
\[
 \liminf J\ge 2m_*(G-10/3)-2\cdot10^{-29}>1.052 .
\]
This is a bound from actual product transfers, not (2) with \(b_X\ge0\) substituted. Finally
\[
 b_X\ge C-\{G(G-2)-2m_*(G-10/3)\}+o(1)-3\cdot10^{-29}.
\]
Preserve the **same** G on both sides. The braces increase on (3), so their maximum is at \(2/.531\); the maximum is below 5.46908. This proves (1). The two directions use the same smooth weight \(V(m/X)\). No event is identified with its own reflection. The remaining C still includes, among other parts, both-rough pairs and pairs of lower roughness in both coordinates. There is no proven positive surplus in this residual.

Directed constants and finite witness checks: m4_check.py. The \(\sigma\)-dependence and support of this test differ from R13 and M3, so subtracting this payment from either of their deficits would be incorrect.
