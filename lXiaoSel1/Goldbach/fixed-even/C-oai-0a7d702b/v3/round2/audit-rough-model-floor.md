# Audit 66b. Cofactor sieve and the two fixed dense models

Independent review by Astra, lean_check, 12 December 2026, audit 66. The [target note](rough-model-floor.md) has SHA-256 `169e30766390f7f00ea900043cf2271813e808bffc7345f9561f00ca13f08f53`. All five manifest inputs matched. I did not author the target note. I previously wrote the [unrestricted increment calculation](audit-direct-separation.md) and the [second allocation](variable-cap-wall.md). Independent checks of those inputs are [audit 60, §1](audit-avoid-triples.md) and [audit 56b](audit-variable-cap-realization.md). I rederive the constants needed here, using the [earlier numerical bounds](audit-switched-numeric.md) for $B',U'$.

**Verdict.** Both lower bounds in (1) pass on the stated dense, uniformly scaled models. The absolute scale after multiplying by the singular series is $S\Pi T$, times a constant. In particular the specified genuine-prime upper test at $1.0095$ would separate these two choices. The genuine-prime upper estimate, arbitrary reallocations and rounded analogues are outside this conclusion.

## 1. Which primes are removed

Use $x=N/2$, $L=\log x$, $\Pi=x/(2L)$, $I=(x/2,x]$, $y=\exp(L^{1/10})$, $z=x^\rho$ with $\rho=.003$, and $P(u)=\prod_{\ell<u}(1-1/\ell)$. All $\ell$ in such products are prime. The labels $q=rst$ of the stated box are disjoint in size and each exceeds $z$ eventually. In particular $q$ has a unique representation and is invertible modulo all primes used by either sieve. Mertens gives $T\to\prod_{[a,b]}\log(b/a)>0$ over the three fixed exponent bands. Dropping the prime divisors of $N$ in these bands costs $O(x^{-.149})$ in harmonic mass since their number is bounded independently of $N$. The limit is small but fixed.

For the cofactor test the exact excluded primes are $\ell<z$ with $\ell\nmid N$. Its inclusion-exclusion divisors $e$ are squarefree and satisfy $(e,N)=1$. Conversely every squarefree product of such primes is eligible in the exact expansion. Also $(q,e)=1$, so testing $e\mid m$ at $n=qm$ uses $qe\mid n$ and $(qe,N)=1$. At a prime row $v=N-n\in[x,3x/2)$ any $\ell<z$ dividing both $N$ and $m$ would divide $v$, which is impossible. The dense model needs a separate check because the entries do not require primality.

In the joint count of $R_N(m)$ and the model indicator in $S b_{qm}$, a prime $\ell<y$ excludes $N\bar q$ from the model. The cofactor condition excludes zero only if $\ell\nmid N$, exactly when the two classes are distinct. In the range $y\le\ell<z$ only the cofactor condition acts. Thus the forbidden fractions are precisely those in §2 of the note. In particular at 2 the forbidden fraction is $1/2$ since $N$ is even. The primes of $N$ below $y$ cannot be dropped from the **model** sieve. Any expanded divisor containing some of those primes need not be coprime to $N$. This expansion is only for the model CRT computation.

Put $V_N=\prod_{\ell<z,\ \ell\nmid N}(1-1/(\ell-1))$. Dividing by $P(z)$ gives the factor 2 at 2 and the two odd-prime factors $\ell/(\ell-1)$ for $\ell\mid N$, $1-1/(\ell-1)^2$ otherwise. The missing logarithms in the full binary singular series $S$ cost $O(\sum_{j\ge z}j^{-2}+\omega(N)/z)=O((1+L)/z)$. Also $S\ge1$ by comparison with $2\prod_{j\ge2}(1-1/j^2)=1$. Consequently
\[
 V_N\sim S e^{-\gamma}/(\rho L),\qquad
 D=xT V_N/2\sim S\Pi T/(\rho e^\gamma),\qquad D\gg x/L .
\]
These relative estimates are uniform over even targets. For the actual model multiplier $C_y=1/P(y)$, the local product at $\ell<y$ after including $C_y$ is exactly the factor in $V_N$. For $y\le\ell<z$, $\ell\nmid N$, the ratio to that factor is $(\ell-1)^2/(\ell(\ell-2))=1+1/(\ell(\ell-2))$. The tail product is $1+O(1/y)$ from above. This verifies both (2) and (3).

## 2. Absolute errors versus relative errors

The first block below $y$ and the nonempty subsequent dyadic blocks of the note partition the primes below $z$, with every shared endpoint assigned once. If $r$ forbidden prime events hold in one block, the upper and lower Bonferroni polynomials of even and preceding odd degree have difference $\binom r k$ for the even degree $k$. The upper polynomial is nonnegative. Telescoping against the exact indicator product and increasing each of the other factors to its upper polynomial proves the stated joint brackets, including when some lower polynomial is negative.

Write $P_i$ for the exact density of avoiding block $i$. In the complete CRT mean over $m$ the prime events are independent, and so are distinct blocks. Thus the upper-minus-lower mean in a block divided by $P_i$ is bounded by $e_i=(\sum g_\ell)^k/(k!P_i)$. Below $y$, $\sum g_\ell=O(\log L)$ and $\log(P_i^{-1})=O(\log L)$ since $g_\ell\le2/3$. Degree $2\lceil(\log L)^2\rceil$ then gives $o(L^{-A})$ for each fixed $A$ by $k!\ge(k/e)^k$. In all other blocks the upper endpoint is at most the square of the lower endpoint and the latter is at least $y$. Mertens uniformly bounds the sum by $\log 2+o(1)<1$. Hence $P_i^{-1}\le e^2$ eventually. The total relative error parameter obeys the simpler bound
\[
 E=\sum_i e_i\le\frac{9}{20!}\,\frac{462}{461}+o(1)<3.71\cdot10^{-18}+o(1),
\]
using the successive factorial ratio at most $1/(21\cdot22)$. The joint upper mean relative to the full exact product lies in $[1,\exp E]$, and the relative amount subtracted to make the lower mean is at most $E\exp E$. Neither the number of blocks nor $1/V_N$ multiplies this last error.

The divisor exponent bound is $\rho(20\cdot2+2\cdot2)+o(1)=.132+o(1)$ because both $\sum 2^{-j}$ and $\sum j2^{-j}$ are 2. The first block contributes $O(L^{-9/10}(\log L)^2)$ in exponent. A chosen divisor specifies its intersection with each block. Its coefficient is bounded by one plus the number of blocks, $O(1+\log L)$. For each such divisor $d$, CRT gives at most $2^{\omega(d)}\le\tau(d)=x^{o(1)}$ forbidden-class intersections to count on $(x/(2q),x/q]$. Each costs at most one in endpoint error. Including $C_y=x^{o(1)}$ and all $q\le x^{.50023}$ gives $O(x^{.63223+o(1)})=o(D)$. The interval length contributes exactly $x/(2q)$. This proves $|\mathcal M(b)/D-1|\le10^{-16}+o(1)$ with room. The bounded-degree blocks give a fixed tolerance, so an exact limiting ratio one is unnecessary here.

This calculation does not supply coefficients of level $x^{.020}$ for [the genuine-prime transfer](four-small.md). For that purpose a separate upper weight supported on $e\le x^{.020}$, $(e,N)=1$ is required. If $\sum_{e\mid m}\lambda_e\ge R_N(m)$ then positivity of the prime measure bounds its statistic by the corresponding weighted sum. In particular the exact inclusion-exclusion series for $R_N$ cannot simply be truncated at this level and treated as an identity.

## 3. The original increments and cell precision

Put $\nu=.14868$, $g=.499999$, $\theta=.500001$, $X_0=x^g/2$. The support check is exact. An erased prime cannot have a three-prime divisor. An erased triple would have to equal $q<x/2$. On a compensator $dP$, $P>x^\theta$ prime and $d<X_0$, each factor of $q$ is below $P$, so $q$ would divide $d$, also impossible. The only changes on the rows are positive quintuple increments, and $R_N(n/q)=1$ there since both remaining primes exceed $x^\nu$. Therefore, with each incidence counted once for its own $q$,
\[
 \mathcal M(a_i^*)-\mathcal M(b)
  =S\sum_{q\in\mathcal H}\sum_{q\mid n,\ n\in I}(a_{i,n}^*-b_n).
\]

For cell length $H=x/(2\lceil L^j\rceil)$ with fixed integer $j$, normalize model masses by $H/L$. The mass limits of the prime, erased triple, all-small-pair and unique-large-pair classes are $1,(1-B')/2,U',V_G$, respectively. The [first construction](switched-wall.md) uses the ratio of prime mass minus twice the erased triple mass to six times the all-small-pair mass. The [second, §5](variable-cap-wall.md) scales both proposed increments $2.30$ and $4/3$ by the same cell factor. Thus the limiting coefficients relative to $b$ on $\mathcal F$ are respectively
\[
 t_1=\frac{B'}{6U'},\qquad t_2=\frac{B'}{6U'+(160/69)V_G},
\]
while on $\mathcal G$ they are $0$ and $(40/69)t_2$. The factor $40/69$ is exactly $(4/3)/2.30$.

For clarity on uniformity, [Sedunova, Theorem 1.1, p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3), PDF SHA-256 `45f6fe6061be96d5c375f1061876b425ad8315ba24b8578874d76b2f6a9f8722`, has both the endpoint and reduced-residue maxima inside the sum with center $u/\varphi(d)$ at endpoint $u$. For a fixed multiplier $b'$ consisting of the other factors let $X=x/b'\ge x^\nu$ for nonempty final-prime ranges. Every prime of $b'$ exceeds $y$. At each $\ell<y$ with $\ell\nmid N$ the last prime avoids one reduced class, and at $\ell\mid N$ the condition is automatic for the last prime. The Bonferroni brackets of order $O_A(\log L)$ use moduli $\le y^{O_A(\log L)}=x^{o(1)}$, well inside the theorem at scale $X$. Each subset gives one modulus and a reduced residue. The endpoint maxima allow all cell and factor constraints. Prime powers over these moduli cost $O(x^{o(1)}\sqrt X\log^2 X)$, and partial summation gives total error $O_A(XL^{-A})$ with arbitrary fixed $A$. The local multiplier after normalization is $C_y V_N(y)/S=1+O(L/y)$, where $V_N(y)$ denotes the product defining $V_N$ truncated at $y$. Unlike the integer baseline in §1, a prescribed final prime produces the ordinary prime-density factor.

Summing over fixed-floor remaining primes costs bounded harmonic mass. For each fixed $j$ choose the logarithmic saving larger than $j+2$ after accounting for prefactors. The full-cell asymptotics and limiting cutoffs then hold uniformly over cells, as in [the mass argument, §2](audit-switched-wall.md) and [the unique-pair argument, §§1,4](audit-variable-cap-realization.md). For a single sequence with increasing fineness, at stage $j$ take a threshold after which the finitely many normalized cell-mass errors are at most $1/j$ for every target and every cell at that stage. Increase thresholds as needed for the original construction's other bounds and use the resulting slow diagonal. Denominators are bounded away from zero after normalization by $H/L$. Thus the increment multipliers have uniform $o(1)$ error. The two constructions may use different slow diagonals. Arbitrary growth of $j$ without such uniform limits would not justify this step.

For the incidence comparison one may now sum the unscaled quintuple masses over the **whole** $I$ for each $q$. The uniform coefficient error times their total mass is $o(\Pi T)$, without an extra factor for the number of cells. In particular this step needs no uniform theorem for arbitrarily short prime intervals relative to their own lengths.

## 4. Completion factors and outward constants

Let $a,b,c$ be the ordered exponents of $q$ in the three indicated intervals, and $\sigma=1-a-b-c$. A residual prime at exponent $u$ leaves the other at $\sigma-u+O(1/L)$. The pair itself lies below $g$ with fixed margin. In $\mathcal F$ both exponents must be below $g-c$ in the limit, giving the interval $(\theta-a-b,g-c)$. The floor is redundant. In $\mathcal G$ the unique large pair uses the $c$ prime and the larger residual prime. Its complement is below $X_0$ and its next cross pair is small, giving the interval $(\theta-c,g-b)$ for that larger residual prime. The other residual exponent is at least $\theta-a-c\ge .149781>\nu$ in the limit. All other cuts have slack away from the stated endpoints.

The last-prime argument just given works for each $q$ here, with the first residual prime also fixed. The integrated error is $O_A((x/q)L^{-A})$ by the bounded harmonic mass. Repeated residual primes and coincidences with a factor of $q$ cost $O(L^{O(1)}(\sqrt{x/q}+(x/q)x^{-.149}))=o(\Pi/q)$. Constant factors in cutoffs change the integral by $o(1)$ uniformly by Mertens on fixed positive exponents. The two mass coefficients per $\Pi/q$ are therefore
\[
 J_F=\frac1\sigma\log\frac{g-c}{\theta-a-b},\qquad
 J_G=\frac1\sigma\log\frac{(g-b)(g-a-b)}
                              {(\theta-c)(\theta-a-c)}.
\]
These are the integrals of $du/(u(\sigma-u))$ on the two intervals with a factor $1/2$ only for $\mathcal F$. The $\mathcal G$ coordinate is uniquely designated. A positive harmonic average over the disjoint modulus box preserves every uniform lower bound.

Here is my rational check. Use the largest $\sigma=.4998$ as denominator, each smallest numerator and largest denominator in the log ratios, and $\log r\ge2(t+t^3/3+t^5/5)$ for $t=(r-1)/(r+1)>0$. This gives $J_F>.79316$ and $J_G>.90437$. The [fixed-floor bounds](audit-switched-numeric.md) give $B'\ge .056052483052$ and $U'\le.003850423594$. Hence $t_1>2.42624$. From the row bound $W_1<\log 2<.694$ of [the second construction, §5](variable-cap-wall.md),
\[
 V_G\le .694\frac{(g-3\nu)^3}{36\nu^3(1-g)}<.00184298 .
\]
Even using $.056$ and $.003851$ for the numerator and the $U'$ bound gives $t_2>2.04532$. Thus the harmonic-mean constants $C_1=t_1\langle J_F\rangle$ and $C_2=t_2\langle J_F+(40/69)J_G\rangle$ exceed $1.92$ and $2.68$ respectively.

Finally, integrating the strict trapezoid inequality for $1/t$ over each integer interval and summing gives $\gamma>H_{16}-\log16-1/32$. The degree-12 partial exponential sum at $H_{16}-1/32$ divided by 16 exceeds $1.780405$ by rational arithmetic. The exact ratio of scales tends relatively to
\[
 \frac{S\Pi T}{D}=\frac{S}{L V_N}=\rho e^\gamma(1+o(1)).
\]
Thus the lower gains after subtracting the baseline tolerance are at least $.003(1.78)(1.92)-10^{-16}$ and $.003(1.78)(2.68)-10^{-16}$, strictly above $.01025$ and $.01431$. The stronger rounded inputs just obtained allow $.01027$ and $.01439$ respectively. The factor $S$ cancels and the baseline now also has the prime-density scale $1/L$.

The [avoidance construction, §2](audit-avoid-triples.md) leaves every multiple of every tested $q$ unchanged because $[.50020,.50023]\subset[.500001,.502]$. Its statistic equals the baseline exactly. The separation claim must retain the two fixed allocations and their cell-limit conditions.
