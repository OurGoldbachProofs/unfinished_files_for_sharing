# Independent audit of real prime hits in the short affine list

12 December 2026. Reviewer synthesis_audit. Author dioph. Local paper review for item 5 of audit 97. The 8 audit bindings and 7 batch 53 bindings agree. The reviewed [affine-real.md](affine-real.md) has SHA-256 b122273b25e05117d909fb69b200045dedc14567c071a5337cf5b78fbd693fbd. I also checked the explicit cutoff in [family 6, §6.4](../community-hour/6.zh.md), file SHA-256 041a0f67885c66b2acade5a7e42a41fb46decc3baf07dcdd754f0f3e99dcd36c. Other sections of that plan, formal proof status and publication are outside this verdict.

**PASS** for (2)–(6) of the paper with the indicated quantifiers, the degree-two conclusions and the lower bound on the positive sub-sum. The absolute choice $\xi=10^{-5}$ works, so the cutoff on the squared weight is $10^{-10}$. The two-root upper sieve and the ordinary maximal Bombieri–Vinogradov theorem suffice for the row count along with the linear lower sieve. For the final weighted comparison I retain the total normalizer estimate of [joint (4)](../slopes/joint.md) as a separate input. There is no upper bound here on the net signed discrepancy.

## 1. Support and the lower count

Throughout, $N$ is even, $L=\log N$, $S=\mathfrak S(N)$ as in joint §1, $K=N/(2q)$ and $t=\log q/L$. The complete dyadic blocks give $.13\le t<2/15$ and belong to the original label set after removing primes dividing $N$. For $x=N-qk$ the closed interval $[N/4,3N/4]$ is exactly $K/2\le k\le3K/2$. Both endpoints are allowed. For large $N$ every such $k$ is below $x$ and below $p$. A prime $x$ forces $(k,N)=1$, because any common prime divisor divides $x$ and is smaller. Thus omitting primes of $N$ from the sifting set is exact, including 2. The marked extension $w^*$ agrees with $w$ here.

For $d$ squarefree on primes $\ell<q$ with $\ell\nmid N$, $d\mid k$ is equivalent on the row to $x\equiv N\bmod qd$. This is a reduced class with main term $H/((q-1)\varphi(d))$ for the prime logarithm. Closed-interval endpoint conventions may alternatively charge $O(L)$ per modulus. I checked the local Iwaniec scan, SHA-256 a6a962b15345953fe522160e0323df2bee9b29a93102c9fba2ad2c9b047d70e9, via pp. 308–313. The needed statements are the dimension condition (1), delay equations, lower sign on pp. 310–311 and Lemmas 2–3 on p. 313. The lower pointwise inequality on singletons extends to nonnegative prime logarithms. Its coefficients have absolute value at most one and are supported on $d<q^{2.7}$, since the sifting cutoff $q$ is below $(q^{2.7})^{1/2}$. No bilinear remainder theorem is needed.

The prime density is $1/(\ell-1)$ on the sifting set. Relative to the usual Mertens product the odd-prime factors are $1-1/(\ell-1)^2$, with their product corrected by $(\ell-1)/(\ell-2)$ at primes dividing $N$. Removing 2 contributes the factor 2. On a subinterval starting at $w\ge3$ the inverse-product correction for all odd primes is $1+O(1/w)$, and further omitted primes only improve the dimension upper bound. At the full cutoff one obtains $(1+o(1))Se^{-\gamma}/\log q$, uniformly since the tail of corrections at primes dividing $N$ costs $O(L/q)$. Integrating the lower delay equation gives $2e^\gamma\log(1.7)/2.7$. After division by $L$ the coefficient of $SK/L^2$ is bounded below up to $o(1)$ by
\[
 \frac{2\log(1.7)}{2.7(2/15)}
 >\frac{277527295360}{94143178827}>2.9479 .
\]
The fraction uses just the first four positive terms of $2\sum_{j\ge0}(7/27)^{2j+1}/(2j+1)$ for $\log(1.7)$. Dividing by $L$ is in the lower-bound direction since $\log x\le L$.

Each modulus $qd\le N^{37/75}$ has at most three distinct prime divisors $\ge N^{.13}$. Thus the aggregate absolute errors for a block are $O_A(NL^{-A})$ by maximal Bombieri–Vinogradov, with room to spare below level $1/2$. Replacing von Mangoldt weights by prime logarithms costs at most $O(N^{37/75+1/2}L^2)$ in that sum. The threshold $K/L^3$ for the absolute row error before division discards $O_A(QL^{3-A})$ rows. The transition from $P^-(k)\ge q$ to $P^-(k)>q$ and squarefreeness loses at most
\[
 \frac{3K}{2}\left(\frac1q+\sum_{n>q}\frac1{n^2}\right).
\]
This count uses the full positive interval up to $3K/2$ and introduces no error per square. Consequently the coefficient $2.94$ holds before the mark cut, for all but $O_J(QL^{-J})$ labels in each block for every fixed $J$.

## 2. Last factor and the uniform upper constant

Write $k=dr$ with largest prime $r$, $c=qd$, $U=N/c$, $z=\log U/L$. Then $U/4\le r\le3U/4$, $z\ge.13$ and $(c,N)=1$. For the polynomial $v(N-cv)$ there is a single forbidden class if $\ell\mid Nc$ and two otherwise. In particular $\nu_2=1$. For integer $1\le R<U/4$ both prime values in question exceed $R$.

An independent check of the finite upper sieve gives the exact estimate of §6.4.1.1. On squarefree $m\le R$ put $h(\ell)=\nu_\ell/\ell$ and $g(\ell)=h(\ell)/(1-h(\ell))$, extended multiplicatively. With $y_m=\sum_{m\mid n}\lambda_n h(n)$, the quadratic mean equals $\sum_m y_m^2/g(m)$ and $\lambda_1=\sum_m\mu(m)y_m$. Thus one can take $y_m=\mu(m)g(m)/G_R$ with $G_R=\sum_m g(m)$, giving mean $1/G_R$. Inversion yields
\[
 |\lambda_n|=\frac{\prod_{\ell\mid n}(1+g(\ell))}{G_R}
 \sum_{\substack{b\le R/n\\(b,n)=1}}\mu^2(b)g(b)\le1 .
\]
Indeed the numerator expands over distinct products $eb\le R$ with $e\mid n$, using the unique splitting at primes of $n$. This also matches the downward-closed family in local item 66. Each root class in the closed interval has counting error at most one. The number of classes at $[m,n]$ is at most $\tau(m)\tau(n)$. Summing proves the bound $K/(dG_R)+R^2(1+\log R)^2$.

For the asymptotic write $\mu^2g=(\tau(n)/n)*b$ in Dirichlet convolution notation. At each prime the local polynomial of $b$ is $(1-X/\ell)^2(1+g(\ell)X)$. For $j=0,1,2$, the sum of absolute nonconstant coefficients times $(\log\ell)^j$ over $\ell\nmid Nc$ is bounded absolutely since the linear coefficient is $O(1/\ell^2)$. At divisors of $Nc$ use $O(1/\ell)$ instead. Those $\le L$ cost $O(1+\log\log L)$ for $j=0$ and a power of $\log L$ for $j=1,2$. Those $>L$ number at most $2L/\log L$ and cost $O((\log L)^{j-1})$ by monotonicity. Expanding the absolute Euler product and its first two logarithmic moments gives $\sum |b(m)|(1+\log^2m)\ll(\log L)^{O(1)}$. At $X=1$ the local factor is $1-1/\ell$ if $\ell\mid Nc$ and $(1-1/(\ell-1)^2)^{-1}$ otherwise. Hence $\sum b(m)=1/\mathfrak S(Nc)=(1+o(1))/S$ uniformly by roughness of $c$.

With $R=\lfloor U^{.46}\rfloor$, summing $\tau(n)/n$ to $R/m$ gives main term $(\log R)^2/(2\mathfrak S(Nc))$ with absolute error $O(L(\log L)^{O(1)})$. The omitted tail times $\log^2 R$ is covered by the second logarithmic moment. Since $S\ll\log L$ and $\log U\ge .13L$, this proves the needed uniform equivalent. Now $2/.46^2<10$ and $U^{.92}(1+\log U)^2=o(U/\log^2 U)$, proving (4). All eligible auxiliary products have reciprocal mass at most
\[
 \prod_{N^{.13}\le\ell\le N}(1+1/\ell)\le 1/.13+o(1)<10
\]
by Mertens, including the empty product. This proves the row upper bound uniformly, with no deletion of labels.

## 3. Numerical mark and boundary checks

Each factor of $qk$ has exponent at least $.13$, so every term of degree at least two vanishes in the positive-part formula. The weight is the square of $\Xi=1-\sum_{\ell\mid qk,\ \ell<N^\rho}(1-t(\ell)/\rho)$, using $t(\ell)=\log\ell/L$. A factor exactly on the boundary contributes zero. Take $\xi=10^{-5}$ and bound even $|\Xi|\le\xi$.

* For $r\ge N^\rho$, only $q$ entering would force $\Xi\ge .52$. Otherwise remove any entering factor $\ell$ of $d$, and fix $d'=d/\ell$. The coefficient of $t(\ell)$ in $\Xi$ is $1/\rho$. The allowed interval in $[.13,1]$ has length at most $\xi/2$. One may sum over all such choices of $\ell$ since overcounting only increases this cost. Uniform Mertens on the fixed exponent band gives a reciprocal prime mass at most $\int_J du/u+10^{-10}$ on every subinterval $J$ for sufficiently large $N$, including possible endpoints. In units $SK/L^2$ the loss from (4) is at most
\[
 A=\frac{100}{.13^2}\left(\frac{\xi}{2\cdot.13}+10^{-10}\right)
 =\frac{5000013}{21970000}<.227584.
\]

* For $r<N^\rho$ all factors enter. Since $qk/N\in[1/4,3/4]$, $\Xi=1-\omega(qk)+1/\rho+O(1/L)$ with absolute implied constant. For $\rho\in(.24,.25)$ the absolute main term is at least $5/6$ unless $\omega(qk)=5$. In that exceptional case write $d=r_1r_2r_3$ in increasing order. With $u_i=t(r_i)$, one has $u_3\le t(r)\le z\le .25+\log(4)/L<.251$. Thus the four deficits from $.251$ of $(u_1,u_2,u_3,z)$ are nonnegative and nonincreasing, of sum $\theta=.004+t<.14$. The $j$-th deficit is at most $\theta/j$, giving $u_2>.18,u_3>.20,z>.216$.

For the last case I checked the explicit mesh version in §6.4.1.2. In each intersecting half-open cube of side $\delta=10^{-6}$ the first three deficits differ from a feasible triple by at most $\delta$ each. The omitted fourth changes by at most $3\delta$. Thus every adjacent difference is at least $-4\delta$ and the fourth is at least $-3\delta$. Translating by $(15,11,7,3)\delta$ restores order and nonnegativity, preserving disjointness in the first three coordinates. The available volume is bounded by $(.14+36\delta)^3/144$, since exchanging any of the first three coordinates with the fourth has determinant $-1$ in this parametrization and ties have zero volume. Intersecting projected prime intervals with $[.13,1]$ can only reduce mass. Use the lower bound on $z$ on feasible points before extending each projected sum. Applying (4) gives the loss in the same units at most
\[
 B_*=\frac{10(.14+36\delta)^3}{144(.216)^2}
 \prod_{m\in\{.13,.18,.20\}}\left((m-\delta)^{-1}+10^{-10}/\delta\right)
 <.873441.
\]
Direct rational evaluation gives numerator $1589269327472541984673178830843788638454973$ and denominator $1819550796678287611200000000000000000000000$. Thus $2.94-A-B_*>1.838975$ on each good row, also proving the stated weaker constant 1. Neither this estimate nor the lower sieve requires a threshold proportional to $a$.

## 4. Sampling and degeneracies

The full row fits the intercept field and $1/8<K/p<1/2$. Uniform independent intercepts, conditional on any slopes, give the exact factorial count $M_q(M_q-1)/p^2$ for each label. Distinct slots give distinct prime values. The block has $\asymp Q/L$ prime labels after all exceptions, using $J>1$ and the prime number theorem. As $SK/L^2\to\infty$ uniformly, the subtraction of one is harmless in the lower estimate and (5) follows.

As an independent derivation of the completion cost, let $f_q$ indicate this off-diagonal hit on the field square and decompose $f_q-\mathbb E f_q$ into $f_q-\mathbb E_xf_q$ and $\mathbb E_xf_q-\mathbb E f_q$. The sums of the two parts are orthogonal by averaging $b$. For the first, fix $C,d$, extend the nonnegative square in $A$ to the full field at cost $p/s$, and average $b$. For different labels the two evaluated slots are independent since $q-q'$ is invertible. Cross terms vanish by centering. Averaging $d$ then gives the row second moments. For the second part extend $C$ alone. This proves $\operatorname{Var}C_Q^0\le(p/s)\sum_q\operatorname{Var}(f_q)\le(Q/D)\mathbb E C_Q^0$ under the full law, hence relative variance $O(L/W)$. Nothing comparable for arbitrary fixed slopes is implicit.

The common partition has at most $3+Q(A+C)/p\le 3+2D$ pieces. This uses $A,C<s$ so $A,C<pD/Q$, also when that ratio is an integer. Short pieces cost $O(Q/L^9+D)$ integer labels per block. Since $1\ll D\ll L^8$ this is $o(S^2Q/L^5)$, deterministically. With the factor $L^4/(QS^2)$, per-block mean before trimming is $\asymp 1/L$ and variance $O(1/(LW))$. Independent blocks give $\mathbb E Y^0\asymp1$ and $\operatorname{Var}Y^0\ll1/W$, with $0\le Y^0-Y\ll L^{-4}$. This proves (2) by the nonnegative second-moment lower bound, Chebyshev and the union bound over blocks. For (6) take $2J$ independent near-equal groups. Each untrimmed mean is at least $c_2/(2J)$ with absolute $c_2>0$ once $N$ is large for fixed integer $J$. If $J$ groups reach $c_2/(4J)$ then $Y\ge c_2/8$. Each failure costs $O(J/W)$ by Chebyshev, giving the desired $O_J(W^{-J})$.

The probability of zero or repeated slopes in any of these blocks is at most $\sum_Q3/s=O(LN^{-11/15})<N^{-.7}$ eventually. On the complementary event both polynomials have degree two. A polynomial of content greater than one can hit a positive prime only at that content, on at most two labels. A primitive reducible quadratic has two integral linear factors, one of which must take a value $\pm1$, on at most four labels in total. Removing unsuccessful polynomial types thus costs at most eight hits per piece. The two remaining quadratics have distinct leading coefficients and common nonzero constant, hence are nonproportional. For any hit the three values are primes greater than five, witnessing a unit class for $\ell\le5$. For $\ell>5$ primitivity gives a nonzero product polynomial over the field of degree at most five. This proves local admissibility and the pigeonhole lower bound on a surviving arc in a successful nondegenerate block.

## 5. Transfer and limits of the conclusion

On this band the weight is absolutely bounded and $D(k)=1+O(N^{-.13})$ on its support, where $D(k)$ denotes the arithmetic factor. Counting the largest prime by $O(K/(dL))$ and using the same reciprocal mass bound gives $B_q\ll K/L$ absolutely. By joint (3)–(4), $V_q\sim K/S$ and $B\le4H/L$ for sufficiently small fixed $a$, then sufficiently large $N$. Hence $A_q/V_q=O(S/L)=o(1)$. Both centered marks on the hits remain positive. For the sampled discrepancy $x$ is prime and exceeds $y$, so $w^*(\log x-C_y)/S\gg L/S$ on each hit. Since $p^2/(BB_q)\gg L^2/Q$, each hit contributes $\gg L^4/(QS^2)$ both to this positive sub-sum and to the prime-prime term alone. Constants are absolute, though very small for the explicit mark.

This applies to each sufficiently large even integer under the original random law. The two complements $qk_q,qj_q$ remain composite. A prescribed polynomial pair, the signs of the mixed terms, the net sum, and the existence of a low-value seed require separate arithmetic information.
