# Independent review of the compact parity calculation

12 December 2026. spectral, second assignment of audit 43. I verified all four frozen digests. The [reviewed manuscript](compact-parity.md) has SHA-256 bc9fbe9ebc7387e39cc570b95b3781a7a31206ca8abc5d1b51bc97cd9d4eaa45. I use the [signed-window estimates](../scout/ford-window.md), [their arithmetic review](../scout/audit-ford-window.md), [the compact argument](ford-compact.md) and [its review](audit-ford-compact.md).

**Pass at paper level.** The explicit small-factor deletion (3), uniform factorial bound (5), signed model cancellation (6), collision estimate (7) and the lower bound (8) hold in the iterated limits of the draft. The original $.020$ in (1) is valid. Section 2 below also gives a separate check using the already reviewed fourfold upper sieve. No cancellation of the surviving signed central discrepancy or of the odd term is established.

Fix $\varepsilon>0$ sufficiently small before sending $N$ to infinity through the even integers. Keep $h=\log(1/\varepsilon)$, $M=\lceil24h\rceil$, $\eta=\varepsilon^4$, $\nu=.1663$, $\zeta=\nu-2\varepsilon$, $z=x^\zeta$ and $Y=x^{1/2-2\varepsilon}$. All claims with a subsequent decay in $\varepsilon$ concern the absolute limsup at fixed $\varepsilon$, or the corresponding liminf for lower bounds. Constants in vanishing errors as $N$ grows may depend on $\varepsilon$.

## 1. Cutoff and the improved small-prime estimate

The centered convolution has half-width at most $\varepsilon/8+M\varepsilon/(8M)=\varepsilon/4$. It is constant outside the indicated transition on the positive axis. Differentiating a uniform density of width $\varepsilon/(4M)$ once gives a signed measure of total variation $8M/\varepsilon$. Taking separate densities for the first $j\le M$ derivatives therefore proves the simultaneous bound $(8M/\varepsilon)^j$ without a growing prefactor. The negative-axis extension can equal one near zero before switching off farther to the left. For $\Psi$, extension by zero is smooth since the function vanishes near both endpoints.

For $F=\Phi,\Psi$ one has $\|F\|_1+\|F'\|_1\ll1$ and $\|F^{(5)}\|_1\ll\varepsilon^{-4}$ by differentiating the step once and the single smooth probability density four times. Hence
\[
 |\widehat F(\xi)|\ll \min(1,|\xi|^{-1},\varepsilon^{-4}|\xi|^{-5}).
\]
Integration up to 1, then up to $1/\varepsilon$, then beyond gives $\int|\widehat F(\xi)|(1+|\xi|)^3d\xi\ll\varepsilon^{-3}$ uniformly in $M$.

Let $R=1+|\xi|$, $U=x^{.01/R}$ and $V=x^{.01}$. At $U\ge2$ the local upper bound from [the compact review (A)](audit-ford-compact.md) continues to $e\le x^{.51}$. The main product argument is unchanged when dropping all conditions at primes of $e$. The CRT remainder with the original level $x^{.07}$ is $O(x^{.42})$ before weighting and $O(x^{.42}L)$ afterwards. Even the smallest main allowance $x/(e\log U)$ is $\gg x^{.49}/L$. The ratio tends to zero uniformly. The level retains a fixed fraction of the diagonal Euler mass since the expected logarithm under its product distribution is at most $.021L<.07L$. The omission probabilities $\rho_\ell=R\log\ell/L$ satisfy $\rho_\ell\le.01$ for $\ell\le U$ and $\sum_{\ell\le U}\rho_\ell/\ell\ll1$. The resulting bound, with the primes of $e$ omitted from the product, is
\[
 \sum_{e\mid n}(a_n+b_n)\prod_{\substack{\ell\mid n,\ \ell\le U\\\ell\nmid e}}
               \rho_\ell \ll \frac{x}{e\log U}\Big(\frac e{\varphi(e)}\Big)^2.
\]
Here and below every $n$ is in $(x/2,x]$.

Each distinct prime dividing $n$ in $(U,V]$ contributes at most 2 to the absolute Fourier product. If there are $m$ such primes, each subset and its complement have product of products at most $x$. At least one therefore has product $\le\sqrt x$. Counting the empty case directly gives $2^m\le 2\sum_d1$ with exactly the support in §2 of the manuscript. This gives the Euler cost
\[
 \sum_d\frac1d\Big(\frac d{\varphi(d)}\Big)^2
 \le\prod_{U<\ell\le V}\left(1+\frac{(1-1/\ell)^{-2}}\ell\right)
 \ll \frac{\log V}{\log U}=R ,
\]
where higher-order terms are absolutely summable uniformly down to $U=2$. Primes above $V$ have bounded count, hence absolute cost bounded by an absolute constant. With the extra $Y$ restriction use the same product below $z$ and an absolute bound $2^6$ for the restricted divisor sum on factors at least $z$.

If $\eta\le.01/R$, mark a prime $p<x^\eta$ of $n$. Then $e=pd\le x^{.51}$ and $p\nmid d$ by the disjoint ranges. Restoring the factor $\rho_p$ once suffices even on $p^2\mid n$ since divisors with a square factor have zero Möbius weight. The extra sum is $O(\sum_{p<x^\eta}\rho_p/p)=O(R\eta)$. For $\eta>.01/R$ simply drop the small-factor condition, using $1<100R\eta$. Together with $1/\log U=100R/L$ the total frequency cost is $O(\eta R^3 x/L)$. For $U<2$ one has $R\gg L$ and the crude $O(xL^2)$ integrates against the fifth-derivative tail to $O_\varepsilon(xL^{-2})=o_\varepsilon(\Pi)$. Thus (3) follows from $\eta\varepsilon^{-3}=\varepsilon$. The symmetry-based summations always precede the absolute value on the small-prime divisor sum.

On the remaining support, nonsquarefree integers cost $O_\varepsilon(x^{1-\eta}L)=o_\varepsilon(\Pi)$. For squarefree integers the substitution $t(d)\mapsto\log d/\log n$ in a smooth factor costs $O_\varepsilon(1/L)$ per integer since the number of divisors is bounded at fixed $\eta$. Its total cost is negligible by the $O_\eta(\Pi)$ bound for the positive and model masses. The $Y$ indicator itself can stay in its original variables.

## 2. Sign and numerical reserve of the rough part

Both versions of the weight have coefficients of magnitude at most one supported below the distribution level $x^{1/2-\varepsilon}$. Hence the full signed sum is $o_\varepsilon(\Pi)$ by the window's (4), and the prime weight is 1. The lower bound on the prime contribution uses $-w_nH=b_nH-a_nH$ on the rough composites. There are at most six factors. Cutoff disagreements and near-half ties on this part have mass $O(\varepsilon\Pi)+o_\varepsilon(\Pi)$ by the window thin-strip estimate. Every rough coordinate is above $.16$ for small $\varepsilon$.

For even order exactly one of each complementary pair lies below half off the bands, with the two signs equal. Thus the alternating sum is zero. At order three it is $-2$ if every coordinate is below half and zero otherwise. The old three-factor integral must be increased by $J_{21}(2\nu,b)/2$, where $b=(1-\nu)/2$, because the extra cost of a pair below $b$ has disappeared. At order five the value $6-2N_+$ lies between $-14$ and 6. Use the positive weight only where this is positive and the model only where it is nonpositive.

The manuscript's factor 20 follows by fixing the other four primes $j$ and taking the largest prime $q\in(X/2,X]$, $X=x/j$. For $(j,N)>1$ the prime weight vanishes since $N-jq\ge x>j$. Otherwise the excluded classes at sieve primes $\ell\nmid Nj$ are reduced. The dimension-one square at $T=X^{1/4}/(\log X)^B$ has denominator at least $(1-o(1))(\log T)/S$. Indeed the unrestricted odd sum has residue $1/(2\prod_{\ell>2}(1-(\ell-1)^{-2}))$ by convolution with $1/n$, and removing primes of $Nj$ costs at most their product of $(\ell-1)/(\ell-2)$ by positivity. The four factors of $j$ contribute $1+o(1)$. The lcm multiplicity of the square is at most $3^{\omega(d)}$ on squarefree $d$ and the two coefficients cost $O(\log^2 X)$. Cauchy, the maximal BV bound and the trivial $O(X\log X/d)$ bound on each discrepancy absorb the weights since $\sum_{d\le X}9^{\omega(d)}/d\ll(\log X)^9$. Increasing the fixed shortening exponent suffices. The progression endpoints may depend on $j$ and the interval. Finally $(4+o(1))L/\log X\le20+o(1)$, and $\sum_j1/j=O(1)$ on this five-factor region. The estimate is relative to the complete unweighted product count, which has the model main term.

The positive part costs at most $120$ times its model volume. On the disjoint nonpositive part the cost is at most 14 times its volume. The combined loss is at most $120V_5$, with no additional 14. My exact substitutions with $v=b-2\nu$ give
\[
 V_5\le \frac{1007649825078125}{921842967611225808}<.001093082,
 \qquad
 4\sum_{i=1}^{4}\frac{(-1)^{i+1}v^{i+1}}{i(i+1)\nu^i}
 =\frac{21583983290225659}{293697480720422400}>.073490529 .
\]
The bounds use the product minimum at a vertex of the translated simplex and the fourth-order lower polynomial for $\log(1+s)$ on $0\le s\le v/\nu<1$. The latter polynomial is nonnegative there, so replacing $1/(t(1-t))$ by 4 preserves the lower bound. The [old lower endpoint](../scout/audit-ford-window.md) for $I_3$ now gives
\[
 1-.921375306+.073490529-120(.001093082)=.020945383.
\]
This leaves room for the claimed $.020$ after all iterated errors.

**Alternative check using the earlier fourfold bound.** The hypothesis of [the Möbius window (4)](../scout/mu-window.md) is a fixed symmetric region with coordinates at least $.15$. It holds here since $.1663>.15$ and the weights $a_n,b_n$ are unchanged. The estimate on the positive region would cost $6\cdot4=24$ instead of 120. The nonpositive cost 14 still fits. The same arithmetic then gives $.125881255$ before the iterated errors, enough to use $.125$ in (1) if that previously reviewed input is incorporated. This separate calculation is unnecessary for the pass on the draft's stated number.

## 3. Factorial control with an absolute leading constant

On squarefree inputs use normalized coordinates $u_i=\log p_i/\log n$. For even $k\ge2$,
\[
 -\tfrac12\sum_A(-1)^{|A|}\Psi(u_A)=
 \tfrac12\sum_A(-1)^{|A|}(\Phi(u_A)+\Phi(1-u_A))
 =\sum_A(-1)^{|A|}\Phi(u_A).
\]
For odd $k$ the left side is zero by the symmetry of $\Psi$. Adding the $Y$ truncation subtracts the terms with $d_+>Y$ from the even weight. On their support $\log d/\log n>1/2-2\varepsilon$ and the smooth term vanishes above $1/2-5\varepsilon/4$.

For $k\le M$, put $\delta=\varepsilon/h^3$. Every prime with $u_i<\delta$ is below $z$ for sufficiently small $\varepsilon$, so inserting any of these primes leaves the $d_+>Y$ condition unchanged. Summing over their subsets for each fixed subset $A$ of other coordinates produces mixed finite differences of order $t$ equal to the number of tiny factors. By repeated integration of the $t$-th derivative, the absolute cost is at most
\[
 C\,(8M/\varepsilon)^t\prod_{\rm tiny}u_i
\]
with $C$ absolute for both smooth terms, including $t=0$. This incurs no $2^t$ or $t!$ loss. A nonzero difference has $|u_A-1/2|\le4\varepsilon$ since $M\delta=o(\varepsilon)$. The non-tiny chosen and unchosen sets then each have mass at least $.4$.

Count ordered representations, divide by $k!$ and select one pivot from each of these sets with coordinate at least $.4/k$. There are at most $k(k-1)$ ordered choices, giving $1/(k-2)!$ after division. The inside pivot belongs to $A$ and the outside pivot is omitted from it. This fixes their two choices in the subset count.

* For the prime weight leave the outside pivot $q$ free and fix the product $j$ of the rest. A nonempty pivot interval forces $X=x/j$ to have $\log X\ge .39 L/k$. If $(j,N)>1$ there are no admissible primes. Otherwise the two-root upper sieve for $q,N-jq$ has cost $O(SX/(\log X)^2)$ with an absolute leading constant after taking the limsup. The extra Euler factors from $j$ are $1+o_\varepsilon(1)$ because $P^-(j)\ge x^\eta$ and there are at most $1/\eta$ factors. The sieve level can be a fixed small power of $X$ independent of $k$. The weight $O(L/S)$ makes this $O(k^2\Pi/j)$.
* For the model the ordered simplex density puts at most $k/.4$ in the denominator factor of the outside pivot. The model formula extends for each fixed $k,\eta$ by using auxiliary exponent $\eta/2$ and bounded piecewise continuous approximation. Its limiting density has coefficient 1. Thus this part is bounded by the same $O(k^2)$ allowance.

The other coordinates change by at most $O(1/L)$ when switching to $\log p_i/L$. Enlarge all the corresponding restrictions before freeing $q$. The inside pivot lies above $.39/k$ in an interval of length at most $8\varepsilon+O(k/L)$, so its harmonic cost has limsup $O(k\varepsilon)$ with an absolute constant. For every remaining coordinate the two non-tiny choices cost $2\int_\delta^1 du/u$. The tiny case has already summed both choices and costs at most $(8M/\varepsilon)\int_0^\delta du$. The lower floor $\eta$ can be dropped in this last integral since the cancellation factor removes the singularity. Mertens gives these bounds in the limit. The finite products of the vanishing errors are taken at fixed $k,\varepsilon$, leaving no residual constant raised to $k$. Therefore
\[
 \limsup_{N\to\infty}\frac{E_k}{\Pi}\ll
 \varepsilon k^3\frac{(2\log(1/\delta)+8M\delta/\varepsilon)^{k-2}}{(k-2)!}.
\]
This proves the uniform leading constant in (5). For $k>M$ the same pivots work directly with no tiny classification, giving base $2\log(1/\eta)=8h$.

Write $F_b(c)=-1+c\log(be/c)$ with $F_b(0)=-1$. Since $2\log(1/\delta)+8M\delta/\varepsilon=2h+O(\log h)$, the factorial lower bound gives limiting rate at most $F_2(c)$ for $k/h\to c$ in the first range. Continuity at 0 handles $k=o(h)$ and $k=2$ is immediate. The derivative is $\log(b/c)$. My rational enclosures in units of $10^{-8}$ are

| Value | Lower | Upper |
|---|---:|---:|
| $F_2(.373)$ | -61214 | -61213 |
| $F_2(.374)$ | 106585 | 106586 |
| $F_2(4.32)$ | -686752 | -686751 |
| $F_8(24)$ | -336669493 | -336669492 |
| $F_{1.8}(.8)$ | 44874417 | 44874418 |

For each entry use $z=(b-c)/(b+c)$ and approximate $\log(b/c)$ by $2\sum_{i=1,3,\dots,55}z^i/i$ with absolute error at most $2|z|^{57}/(57(1-z^2))$. The strict negative maxima on the deleted compact ranges give exponentially small bounds uniformly there by subsequences. There are $O(h)$ such orders below $M$. Above $M$, the successive ratio of the majorants is $(1+1/k)^3\,8h/(k-1)<1/2$ eventually, so even summing all integer orders gives a negligible tail. This establishes the stated absolute deletion in both coefficient versions.

## 4. Model cancellation and the crossing of the square root

Summing the symmetric expression in (4) over all orders includes zero at odd orders. Empty and full subsets have $\Psi=0$. The multiplicity for a split into $i,j\ge1$ is $\binom{i+j}i/(i+j)!=1/(i!j!)$. Adding the two group sums as a coordinate change has unit projection Jacobian. This gives exactly the model integral $-\frac12\int\Psi(u) B_-(u) B_+(1-u)\,du$ in (6).

For $f(u)=1_{u\ge\eta}/u$, multiplying each convolution $f^{*j}(u)$ by $u$ and cancelling one denominator gives the displayed recurrence for $B_\pm$. Induction on intervals of width $\eta$ gives $0\le B_+\le1/\eta$. For $D(s)=1+\int_0^s B_-(v)\,dv$ one has $D'(s)=-D(s-\eta)/s$ above $\eta$. The derivatives of $sD(s)$ and $\int_{s-\eta}^sD(v)\,dv$ agree almost everywhere, with matching values at $\eta$. This identity excludes a first zero by positivity of the integral there. Thus $D$ decreases and $D(s)\le(\eta/s)D(s-\eta)$. Iterating any fixed number of times on the compact interior gives the stated faster-than-any-power bound. The formula for $B_-$ and support near half make (6) negligible even with the $1/\eta$ bound on $B_+$.

Removing the rough portion in the even model costs $O(\varepsilon)+o_\varepsilon(1)$ by the even sign and thin strips. Thus replacing the remaining even $w_n$ by $a_n$ costs $o_*(\Pi)$. This gives (1). Reversing the deletion, extending the symmetric expression over odd orders, restoring $t(d)$ and using (3) for $\Psi$ gives the unrestricted expression with sign $-1/2$. At fixed $\varepsilon$ the lower cutoff $x^{1/2-\varepsilon^4}$ is strictly below the BV level by a power. Terms below or at that bound have summed absolute progression discrepancy $o_\varepsilon(\Pi)$. The other endpoint is the support bound of $\Psi$. This proves (2). The argument leaves the $Y$-truncated extra term in place and does not give (2) for that truncation.

## 5. Collision estimates and both signs on a single order

Fix $0<c<\alpha<1$, set $r=\varepsilon^\alpha$, $m=2\lfloor ch/2\rfloor$, $b_0=.01$ and $J=\log(b_0/r)$. The $m$ independent small coordinates have density $ds/(Js)$ on $[r,b_0]$. Their sum has expectation $m(b_0-r)/J\to .01c/\alpha<.01$, so the probability of sum at least $.1$ is eventually at most $.1$.

For **one fixed** subset $A$, each nonempty symmetric difference $I$ determines exactly one competitor $B=A\triangle I$. Choose $i\in I$ at the maximum coordinate and condition on the other variables. A collision requires $s_i$ to lie in an interval of length $12\varepsilon$ above $W=\max(r,\max_{j\in I\setminus\{i\}}s_j)$. The conditional probability is at most $12\varepsilon/(JW)$. Use
\[
 \mathbb E(1/W)=1/b_0+\int_r^{b_0}
       \left(\frac{\log(s/r)}J\right)^{|I|-1}\frac{ds}{s^2}.
\]
For fixed $i$ the sum over the other indices of $I$ runs through all subsets of $m-1$ indices. The resulting union bound is precisely
\[
 \frac{12m\varepsilon}{J}\left(\frac{2^{m-1}}{b_0}+
 \int_r^{b_0}\left(1+\frac{\log(s/r)}J\right)^{m-1}\frac{ds}{s^2}\right).
\]
Take any fixed $\theta\in(c/\alpha,1)$. For small $\varepsilon$ the power in the integral is at most $(s/r)^\theta$ and $2^{m-1}\le(b_0/r)^\theta$ by evaluation at $b_0$. The bracket is $O_\theta(1/r)$, and the collision probability is $O_{c,\alpha}(\varepsilon/r)=o(1)$. Thus each fixed $A$ has success probability at least $.8$ eventually with a uniform bound in $A$. One never demands that all $2^m$ choices work on the same small vector.

For a nonempty proper successful $A$, choose the first large coordinate in $|v+s_A-1/2|\le\varepsilon/2$. At fixed small vector these intervals are disjoint for different successful $A$. The complementary large coordinate is $v'=1-v-\sum s_i$. Both large coordinates exceed $.39$ and are below $1/2-r+\varepsilon/2<1/2-2\varepsilon$ eventually. Subsets with zero or two large coordinates are away from half. Among those with the first large coordinate, every subset except $A$ is more than $5.5\varepsilon$ from half, and complementation handles those with the second. The two contributing subsets have $\Psi=1$ and common sign $(-1)^{|A|+1}$, so (4) gives $H=(-1)^{|A|}$. All cutoffs have slack for the return to $t(d)$ at fixed $\varepsilon$. The two large factors separately satisfy the $Y$ restriction, and any subset containing both is outside the support of $\Phi$. The value is therefore unchanged by that restriction or by the original singleton coefficient on the large part.

In either parity the number of allowed $A$ before the probability condition is $\gg2^m$. Integrate the disjoint $v$-intervals of length $\varepsilon$ after summing the success indicators. Each integrates over at least $.8$ of the probability space. The two large coordinates contribute $1/(vv')\ge1$. The ordered model count is divided by $m!2!$ for the permutations of the small and large labels. Equivalently there are $\binom{m+2}2$ ways to choose the large labels before dividing by $(m+2)!$. Swapping the two large labels replaces $A$ by $A^c$ and preserves parity since $m$ is even. This verifies both the support and the multiplicity in (8). Its model use at each fixed $\varepsilon$ involves finitely many polytope conditions above a fixed positive exponent floor.

Where $a_n>0$, $b_n/a_n=C_y/\log(N-n)=o(1)$ uniformly. On the selected region $P^-(n)\ge x^{r/2}$ for large $x$, so the total $a_n$ there is $O_r(\Pi)$ by the same upper sieve used in §1 with the small primes excluded. Removing that set therefore loses $o_\varepsilon(\Pi)$ of model mass. On the rest $w_n=-b_n$, reversing the two signs and preserving both lower bounds. Stirling gives rate $-1+c\log(2e\alpha/c)$ for $\varepsilon 2^m J^m/m!$. The last row of the rational table exceeds $.44$, hence at $c=.8,\alpha=.9$ both signs have mass $\gg\varepsilon^{-.4}\Pi$ at order $2\lfloor.4h\rfloor+2$. This order lies in the retained interval for small $\varepsilon$.

For each fixed $c$ strictly above the smaller root of $F_2(c)=0$ and below 1, choosing $\alpha$ sufficiently close to one gives positive rate. Strictly below that root the upper argument deletes these orders with every fixed margin. There is no conclusion at the root itself. A change in the lower prime cutoff alone can only split the examples between the two absolute costs. No assertion about the net signed sum follows.
