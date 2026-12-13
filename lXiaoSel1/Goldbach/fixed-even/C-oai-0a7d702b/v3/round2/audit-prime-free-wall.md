# Independent paper review of the prime-free comparison at 3/20

12 December 2026. Reviewer nt_scout, audit 47, first assignment. The six batch hashes matched. The [main paper](prime-free-wall.md) has SHA-256 c85be002c9b86da033e5147516c1d5cd690a1666a8daa99e6e1cb34dd59491d4. The numerical certificate has a separate reviewer. I use its stated strict inequalities as numerical hypotheses and do not rerun it.

**Verdict.** The construction passes on paper with the stated data. It is on the actual integer indices and the given $b_n$ support at each individual even $N$. It does not enforce actual primality of $N-n$, or even all its local unit conditions. The dense exact-marginal version and the sparse log-height version must be distinguished. Section 5 below supplies explicit counterexamples to two stronger readings. Section 4 also gives a uniform divisor-weighted estimate that includes superlogarithmic starts in the original factorization.

## 1. Integer support and exact identities

Write $N=2x$, $L=\log x$, $\Pi=x/(2L)$, $\nu=3/20$, $y=\exp(L^{1/10})$. Fix the cell exponent $B$ first. The $\lceil L^B\rceil$ half-open cells have real length $H=x/(2\lceil L^B\rceil)$ and partition all integers $x/2<n\le x$ exactly. The measure $M$ in a cell is summation of the actual $b_n$ on those integers. In particular positions where $b_n=0$ receive no mass from a proportional change.

For $n$ in the three-prime class $\mathcal C$, the complementary factor to any pair is strictly below $\sqrt x/2$. Hence the pair product exceeds $\sqrt x$ since $n>x/2$. In the five-prime class $\mathcal F$, the same argument shows that all triples exceed $\sqrt x$. The only nontrivial divisors through $\sqrt x$ on the two classes are therefore the specified singletons for $\mathcal C$ and the singletons and pairs for $\mathcal F$. Every one of those divisors $d$ satisfies $d<\sqrt x/2$. If $dq$ lies in the cell, $q>x/(2d)>\sqrt x$. On $\mathcal U_d$ this prime is the unique prime factor exceeding $\sqrt x$, because two such factors cannot occur in an integer at most $x$. The quotient identifies $d$. In particular the auxiliary classes are mutually disjoint, are disjoint from the original three classes, and admit only divisors of $d$ through $\sqrt x$. No changed integer has a prime divisor $\le x^\nu$. The assertions include the case of integral $\sqrt x$.

For a pair $pq$ from $\mathcal F$, the change $tM_{pq}(\mathcal F)$ is cancelled directly by its own auxiliary class. For a given singleton $p$, the sum of the pair marginals containing it is $4M_p(\mathcal F)$, since each five-fold product containing $p$ has exactly four other primes. Thus the change is
\[
 -M_p(\mathcal C)+tM_p(\mathcal F)-4tM_p(\mathcal F)
       +M_p(\mathcal C)+3tM_p(\mathcal F)=0 .
\]
This covers overlap of the singleton lists of $\mathcal C$ and $\mathcal F$ by using the union once. Summing the changes for $d=1$ gives
\[
 -M(\mathcal P)+2M(\mathcal C)+(1-10+15)tM(\mathcal F)=0
\]
by the stated choice of $t$. Repeated prime factors in a divisor cannot intervene, since the altered integers are squarefree. All cancellations are exact on each cell. No assumption that continuous densities at finite $x$ are exact is used.

Consequently the full-interval identities hold for all $d\le\sqrt x$ at once. If $2\le m\le x^\nu$ and $mr$ is in the interval, it has a prime divisor $\le x^\nu$ and the comparison vanishes term by term. Any restrictions or coefficients on such positions are harmless in the dense version. The same argument applies to a product carrying any prescribed prime of size $x^{o(1)}$ eventually.

## 2. Uniform cell and auxiliary masses

The arithmetic ingredient is [signed window §3](../scout/ford-window.md) with a fixed lower exponent $.15$ and cell lengths reduced by a fixed log power. I used [the maximal Bombieri–Vinogradov theorem, Theorem 1.1 p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3) in its form with both the residue and upper endpoint maxima inside the sum over moduli.

Fix the prescribed $d$ and all but the final residual prime. Call the resulting multiplier $m$. The only relevant multipliers satisfy $X=x/m\ge x^\nu$, and every prime factor of $m$ exceeds $x^\nu>y$. A final prime in the indicated range is also a unit at every sieve prime. At $\ell<y$ dividing $N$, the condition on $N-mq$ is automatic. At each other $\ell<y$ one reduced residue of $q$ is excluded. Bonferroni brackets through consecutive orders of size $C_A\log L$ have moduli $\le y^{O_A(\log L)}=x^{o(1)}<X^{1/3}$. Every subset gives a unique squarefree modulus. The relative gap of the main terms is bounded by $(O(\log L)/j)^j$ at order $j$ and can be made smaller than any prescribed inverse log power. For the prime-counting version remove powers at a cost $O(\sqrt X\log^2 X)$ per modulus and use partial summation. This gives $O_A(XL^{-A})$ for the total error for each $m$ and either endpoint, after increasing the saving to absorb the model prefactor. It is uniform in varying reduced residues and intervals.

The normalized density is
\[
 \frac1{S(N)}\prod_{\ell<y}(1-1/\ell)^{-1}
       \prod_{\substack{\ell<y\\\ell\nmid N}}(1-1/(\ell-1))
       =1+O(L/y).
\]
The factor at 2 is included, as $N$ is even. The tail from primes of $N$ at least $y$ has reciprocal sum $O(L/y)$. This computation only requires $m$ to be a unit at the sieve primes. It applies even when $(m,N)>1$.

The ordinary logarithmic integral for a full cell is $(1+O(1/L))H/(m\log X)$ uniformly since its prime range lies in $(X/2,X]$. For an upper bound one can forget the upper restrictions and use that same expression for any shortened interval. Summing the error over the remaining fixed number of primes costs
\[
 \ll_A (x/d)L^{-A}
            \left(1+\sum_{x^\nu<p\le x}p^{-1}\right)^{O(1)}
 =o(H/(dL))
\]
for $A>B+3$. The estimate is uniform for each $d$ separately, so there is no factor counting all possible $d$.

For $\mathcal U_d$ the final prime condition is automatic in the whole cell range by the support argument. This gives $M(\mathcal U_d)\sim H/(dLs)$ with $s=\log(x/d)/L>1/2$. For $j\ge2$ residual primes, division by $j!$ counts the distinct unordered products. Dropping distinctness only increases the ordered count. The remaining harmonic measures $\sum_{p>x^\nu}p^{-1}\delta_{\log p/L}$ restricted to $p\le x$ converge to $du/u$ on $[\nu,1]$. The final coordinate in an admissible upper sum is $s-\sum u_i\ge\nu$, so its reciprocal is bounded. The residual integral is exactly $F_j(s)/j!$. A fixed mesh gives uniformity in $s$ since the translated boundary strips have uniformly vanishing volume, and each finite mesh box converges. One can first take $x\to\infty$ and then shrink the mesh. The same sandwich gives the full-class limits, since changing $n$ within $(x/2,x]$ or introducing the factor two in the product cutoffs shifts fixed log hyperplanes by $O(1/L)$. Repetition errors there are $O(x^{1-\nu}L^{O(1)})=o(H/L)$. In particular the cell estimates are simultaneous over all cells and eligible auxiliary divisors.

Thus $M(\mathcal P)\sim H/L$, $M(\mathcal C)/(H/L)\to V_3(\max v_i<1/2)$, and $M(\mathcal F)/(H/L)\to U_5$. Both composite regions have positive volume near equal coordinates. Uniform asymptotics imply positive auxiliary denominators for large $x$. Given the separate table bounds, $0<t<2.98$ with room to spare. The pair removal fraction is bounded by $t\,s F_3(s)/6+o(1)$ for $s\le .70$, and the singleton addition fraction by $s(F_2(s)/2+3t F_4(s)/24)+o(1)$ for $s\le .85$. The identity $sF_j(s)=j\int_0^{s-\nu}F_{j-1}(v)\,dv$ makes each relevant endpoint comparison valid. The supplied bounds with $t<3$ keep the removal below $.95$ and the addition below $2$. All weights are therefore between zero and $3.98 b_n$ including the five-factor enlargement. This proves the exact construction conditional on the numerical enclosure.

## 3. Maximal Type I norm and the diagonal

The norm justified by the argument is the stronger order of quantifiers
\[
 \sum_{d\le\sqrt x}\ \sup_{I\subset(x/2,x]}
       \left|\sum_{\substack{n\in I\\d\mid n}}(a_n^\star-b_n)\right|
 \ll L\sum_{d\le\sqrt x}(2H/d+2)
 \ll xL^{2-B}+\sqrt xL .                                           \tag{A}
\]
Here $I$ ranges over intervals and may be chosen independently for each $d$. All full cells cancel and there are at most two partial cells. This uses $b_n\ll L$ and the cap. The full interval still has zero discrepancy exactly. In particular (A) does not claim exact equality on every subinterval, which would force pointwise equality already at $d=1$.

For each integer $j\ge1$ fix a threshold $X_j$ such that all the requisite fixed-$B=j$ sign, denominator and cap estimates hold for every $x\ge X_j$ and all cells and divisors, and $L^j\le x^{1/10}$ thereafter. The thresholds may be chosen strictly increasing and tending to infinity. Use $B(x)=\max\{j:X_j\le x\}$ on this tail. This uses the fixed-$j$ estimates only past their own thresholds. The constants in (A) are independent of $j$ because the cap is uniform. Thus the same family achieves $O_A(xL^{-A})$ for every fixed $A$, with no growing-power Bombieri–Vinogradov invocation.

## 4. One simultaneous sparse choice

At each integer let $h_n=\log(N-n)/S(N)$. Since $\log(N-n)\ge L$ and the model Euler prefactor is $O(\log y)=O(L^{1/10})$, $a_n^\star/h_n\le1$ eventually. Taking independent log-height or zero entries $A_n$ at those probabilities gives independent centered errors $Z_n=A_n-a_n^\star$ of range length at most $CL$. One can set entries of probability zero deterministically to zero. This preserves the zeros at prime indices and the small-prime obstructions of the reflected model.

For any $d\le\sqrt x$ and interval there are at most $2x/d$ relevant integers. Hoeffding at $C' L^2\sqrt{x/d}$ gives failure probability $\le 2\exp(-cL^2)$, summable over the polynomial number of choices of $d$ and integer endpoints. The sum of these errors is $O(x^{3/4}L^2)$, so the maximal norm in (A) retains all fixed logarithmic savings.

For every fixed number of factors and positive exponent floor, the model gives a bounded limiting density on the corresponding simplex by §2. A simultaneous box argument as in [the Hughes consumer §5](hughes-consumer.md) suffices. At a given dimension $k$ the number of different intersections of coordinate boxes with the finite sample of log vectors is at most $(2x+2)^{2k}$, for example using sorted coordinates. The coordinates may be normalized by $\log n$, or by $L$ with the boundary adjustment above. Hoeffding at $x^{3/4}$ absorbs this count for fixed $k$. One may even take $k\le \log_2 x$ since the log of the number of boxes is $O(L^2)$. Approximate any fixed polytope in its simplex by finite unions of boxes inside and outside, working in $k-1$ independent coordinates. The boundary strips have model mass $o_{\rm mesh\to0}(\Pi)$ in the limiting sense. The dense cap and positivity of both measures control the sandwich. For $k=1$ use the exact zeros. Thus $A$ and $a^\star$ differ by $o(\Pi)$ on each fixed rough polytope, giving the limiting cap there. This does not assert pointwise domination of the sparse entries.

### 4.1. Uniform Type II estimate, including subpower starts

The manuscript's union bound is valid for each fixed $0<\sigma<\nu$. With $x^\sigma\le m\le x^\nu$, the discrepancy $A_{mr}-b_{mr}$ equals $Z_{mr}$. The supremum over real coefficients is attained at signs times the prescribed bounds by separate linearity, and splitting complex coefficients into real and imaginary parts costs at most four. Grouping by $n$ is essential because different factorizations of one integer use the same random entry. The stated single-test exponent $x^{1-\sigma/2-o(1)}$ dominates the logarithm of the test count $O(x^\nu+x^{1-\sigma}+\log x)$.

There is also a direct bound without diagonalizing over $\sigma$. For every integer $2\le D\le x^\nu$, simultaneously,
\[
 \sup\left|\sum_{\substack{D\le m\le x^\nu\\mr\in I}}
       \xi_m\gamma_r(A_{mr}-b_{mr})\right|
                   \ll xL^{10}/\sqrt D,\qquad
 |\xi_m|\le\tau(m),\quad|\gamma_r|\le\tau(r).                         \tag{B}
\]
The interval $I$ may be arbitrary inside the original range. One can also intersect with one separate interval per row and per column. Indeed the coefficient at $n$ after grouping is at most $\sum_{mr=n}\tau(m)\tau(r)=\tau_4(n)$ in modulus. The sum of squared random range lengths for one real test is
\[
 \ll L^2\sum_{n\le x}\tau_4(n)^2\le L^2\sum_{n\le x}\tau_{16}(n)
 \ll xL^{17}.
\]
For the middle inequality, at each prime exponent two four-part weak compositions of that exponent are the row and column sums of some nonnegative integral $4$ by $4$ matrix. The matrices count the sixteen-part compositions and surject onto the pairs. The last bound follows by summing the first fifteen factors harmonically.

At the threshold in (B) Hoeffding gives failure at most $2\exp(-c xL^3/D)$. The logarithm of the number of sign and endpoint choices is at most $O((x^\nu+x/D)L)=O((x/D)L)$ even for the indicated separate intervals, since $D\le x^\nu$ and $2\nu<1$. This absorbs the union over all $D$ as well. Thus one choice works for all these tests, all the boxes, and the Type I norm simultaneously for every large $x$. The weights and intervals may be chosen after seeing the sample. In particular (B) gives the required $O(x^{1-\sigma/4})$ at every fixed $\sigma$, and arbitrary fixed logarithmic savings for any start exceeding every fixed log power eventually, including $\exp(L^\kappa)$ with fixed $\kappa>0$. Taking the right weight to select the phase gives absolute summation over cofactors. The original alignment $mr=n$ is necessary for the centering argument. No such conclusion for translated factorizations of this construction is asserted.

## 5. Two boundaries and counterexamples to stronger readings

**Full unit support.** Exact marginals for every $d\le\sqrt x$ cannot in general coexist with a further restriction to $(n,N)=1$. Take $N=2p^3$ for growing odd primes $p$, $x=p^3$ and $d=p$. A prime $q\in(p^2,3p^2/2)$ exists eventually by the prime number theorem. Then $n=N-pq$ belongs to the interval, $p\mid n$, and $b_n>0$ since $p,q>y$. Yet every multiple of $p$ in the interval has $N-n$ divisible by $p$ and larger than $p$. Thus the true reflected prime weight vanishes throughout this marginal. The paper explicitly uses the model at sieve primes, for which this contradiction does not arise.

If only arbitrary logarithmic accuracy is required, one may erase the nonunit entries in either version as in [the Hughes consumer §5](hughes-consumer.md). At most $O(xL/y)$ indices can be lost, since a common prime at a surviving position must be at least $y$ and divide $N$. Each change is $\ll L$. For the summed Type I norm or the divisor-weighted Type II tests, the total absolute change is bounded by
\[
 \ll L\,(xL/y)^{1/2}\left(\sum_{n\le x}\tau_4(n)^2\right)^{1/2}
 \ll xL^9/\sqrt y.
\]
It is negligible for every fixed log saving. The exact identities should not be carried over to this erased version.

**Fixed small multipliers after sparsification.** Take $N=2^j$ growing and $m=3$. The same singular series $S$ occurs for all these $N$. The elementary inclusion-exclusion brackets on $3\mid n$ give $\sum_{3\mid n}b_n\sim x/(4S)$ on the interval. Indeed the length is $x/2$, the progression density is $1/3$, and the normalized sieve contributes an extra $3/2$ because $3\nmid N$. For large $x$, $h_n>2b_n$ wherever $b_n>0$. Thus either log-height choice has $|A_n-b_n|\ge b_n$ there. Taking only $\xi_3=1$ nonzero and choosing the right signs proves a lower bound $\gg x$ for this bilinear test. Hence the exact statement for every $m\ge2$ on the dense data cannot carry over to the sparse version with arbitrary right weights. The positive-power or superlogarithmic lower starts avoid this issue.

These limitations concern possible deductions from the specified comparison data. They do not provide a missed Goldbach integer. Paper review only, without Lean execution or external submission.
