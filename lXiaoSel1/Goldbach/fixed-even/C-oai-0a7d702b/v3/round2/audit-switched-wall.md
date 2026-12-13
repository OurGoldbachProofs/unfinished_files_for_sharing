# Independent paper review of the direct prescribed-factor comparison

Astra, assignment 1 of audit 51. The reviewed [switched-wall.md](switched-wall.md) has SHA-256 3b39007debe5ec7be63471ee301159b10d86e140842b2abee8fbac94bb6cd018. I checked the proof and its dependencies on the [earlier construction](prime-free-wall.md), with the numerical enclosures of §2 of the new note left to the separate certificate reviewer.

**Verdict.** Subject to those numerical enclosures, the dense construction, simultaneous maximal estimates and direct well-factorable support lemma hold as written. The progression error is an **absolute** summed error after subtracting the indicated main term. Pointwise relative accuracy for arbitrarily short intervals would be false. No Karalis–Cleveland distribution theorem enters the construction. Section 6 below gives a separate check of the extent of the support lemma. This last observation is my own addition and has not had an independent numerical or proof review.

## 1. Cell support and exact cancellation

Write $I_0=(x/2,x]$, $L=\log x$, $\nu=.14868$, $\delta=10^{-6}$, $\tau_0=1/2+\delta$, $T=x^{\tau_0}$ and $X_0=x^{1-\tau_0}/2$. Use the manuscript's $N=2x$, $b_n$ and $y=\exp(L^{1/10})$. For a fixed integer $J$ take $\lceil L^J\rceil$ equal half-open cells of length $H$. Work first within one cell and write $M$ for its $b$-mass.

All changed indices are squarefree with every prime factor strictly greater than $x^\nu$. A prime in the original interval exceeds $T$ eventually. In a changed triple each singleton is below $X_0$, so its complementary pair exceeds $x/(2X_0)=T$ strictly. In a changed quintuple every pair is below $X_0$, so each complementary triple exceeds $T$ strictly. Every singleton is then also below $X_0$. For each eligible singleton or pair $d$, the class $\mathcal U_d$ consists of $dq$ in the cell with $q$ prime. Automatically $q>T$ as $d<X_0$. Since $T>\sqrt x$, there can be at most one such large prime. This identifies $d$ uniquely, makes the compensator classes disjoint and prevents their overlap with the prime, triple and quintuple classes. On these compensators all divisors through $T$ divide $d$.

With $\mathcal P,\mathcal C,\mathcal F$ denoting respectively the prime, triple and quintuple classes, set
\[
 t=\frac{M(\mathcal P)-2M(\mathcal C)}{6M(\mathcal F)}.
\]
The changes from the earlier construction are zero in every marginal through $T$ by the following count.

* A pair $pq$ in $\mathcal F$ has increment $tM_{pq}(\mathcal F)$ and the corresponding compensator loses precisely this amount. A pair outside these products is absent from all visible changed indices.
* For a singleton $p$, each quintuple containing $p$ contributes to four pair compensators involving $p$. Including its singleton compensator, the coefficient of $tM_p(\mathcal F)$ is $1-4+3=0$. The removed $M_p(\mathcal C)$ is restored separately.
* For the unit divisor the mass change is $-M(\mathcal P)+2M(\mathcal C)+(1-10+15)tM(\mathcal F)=0$.
* Nonsquarefree divisors and every other divisor through $T$ have no changed entries.

All changed entries are proportional to $b$ on their own classes. If a prime divides $N$ and is above $y$, there is no requirement that an entry divisible by it vanish in this exact version. Conversely if any integer $2\le m\le x^\nu$ divides an index, its weight is unchanged pointwise. This proves the full-interval equalities and every dense homogeneous short-factor identity without coefficient restrictions.

## 2. Uniform mass asymptotics at the new cutoff

For fixed $J$ the required estimate is uniform over the cells, the prescribed factors and every sufficiently large even $N$. I checked the form of [Sedunova, Theorem 1.1, p. 636](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3), PDF SHA-256 45f6fe6061be96d5c375f1061876b425ad8315ba24b8578874d76b2f6a9f8722. The maximal Bombieri–Vinogradov input has both the reduced-residue and endpoint maxima inside the sum over moduli. I use that standard theorem without reproving it.

Fix the prescribed product $d$ and all but the last residual prime. Write $m$ for the resulting combined multiplier, $X=x/m$. For a nonempty final interval $X\ge x^\nu$, and all prime divisors of $m$ exceed $y$. The final prime ranges in a subinterval of $(X/2,X]$ cut by the cell and the factor constraints. At a prime $\ell<y$ dividing $N$, the reflected number $N-mq$ is automatically a unit for these primes $q$. Otherwise one reduced class $q\equiv N/m\bmod\ell$ is excluded. Every inclusion-exclusion subset gives a distinct squarefree modulus and a single reduced class. Bonferroni brackets of adjacent orders near $C\log L$ use moduli $\le y^{O_C(\log L)}=x^{o(1)}\le X^{1/3}$. The sum of the excluded local fractions is $O(\log L)$, so choosing $C$ large makes the main-term gap smaller than any fixed inverse log power, even after the model prefactor. The maximal theorem gives total error $O_A(XL^{-A})$ for any fixed $A$. To pass to prime counts, prime powers cost $O(\sqrt X\log^2 X)$ per modulus before partial summation. This stays negligible over the indicated moduli.

The remaining normalized local multiplier is
\[
  \frac{C_y}{S(N)}\prod_{\ell<y,\ \ell\nmid N}
                   \left(1-\frac1{\ell-1}\right)=1+O(L/y).
\]
The factor at 2 is included through $C_y$ and $S(N)$ because $N$ is even. The missing factors at primes of $N$ at least $y$ have total reciprocal sum $O(L/y)$. The estimate is uniform even for $(m,N)>1$. A full cell gives the ordinary integral $(1+O(1/L))H/(m\log X)$, with this same expression an upper bound for a truncated cell. Summing the prime-distribution error over the other residual prime choices costs $O_A((x/d)L^{-A})$ since their number is fixed and $\sum_{x^\nu<p\le x}1/p=O_\nu(1)$. This is $o(H/(dL))$ for $A>J+3$.

Put $s=\log(x/d)/L$. For each eligible $d$ the prime compensator mass is thus $(1+o(1))H/(dLs)$, positive uniformly because $d<X_0$. For $j\ge2$ residual primes, dropping upper constraints and using ordered tuples gives at most
\[
 \frac{H}{dL}\left(\frac{F_j(s)}{j!}+o(1)\right),
 \qquad F_1(u)=1_{u\ge\nu}/u,\quad F_j=F_1^{*j}.
\]
Here every admissible distinct residual product has exactly $j!$ orderings. Allowing additional repeated factors is harmless for this upper bound. The remaining harmonic sums converge by Mertens to the corresponding integrals with bounded densities on the fixed positive floor. Uniformity in $s$ follows by a fixed mesh and the uniform volume bound for translates of each thin boundary strip, taking the large-$x$ limit before shrinking the mesh.

For the full classes the same argument gives the projected simplex volumes with the cutoff $1/2-\delta$. In particular using $X_0=x^{1/2-\delta}/2$ and $\log n=L+O(1)$ shifts the limiting planes by only $O(1/L)$. Fixed positive floors allow an upper and lower sandwich through these planes. Repeated primes in the full counts cost $O(x^{1-\nu}L^{O(1)})=o(H/L)$. This proves, uniformly in the cells,
\[
 \frac{L}{H}\big(M(\mathcal P),M(\mathcal C),M(\mathcal F)\big)
  =\big(1,(1-B')/2,U'\big)+o(1),\qquad t=t_0+o(1),\quad
 t_0=\frac{B'}{6U'} .
\]

**Use of the numerical input.** Positive $B'$ and $U'$ give a uniform lower bound on $t$. Using the stated enclosures, $1+t_0<3.439606<3.44$. The fraction removed from a pair compensator is at most $t_0sF_3(s)/6+o(1)$ with $s\le1-2\nu$. The singleton addition fraction is at most $s(F_2(s)/2+3t_0F_4(s)/24)+o(1)$ with $s\le1-\nu$. By symmetry $sF_j(s)=j\int_0^{s-\nu}F_{j-1}(v)\,dv$ for $j\ge2$. Thus the endpoint enclosures $<.809$ and $<1.949$ suffice respectively for positivity and the cap. The strict gaps absorb the uniform vanishing errors. This audit uses those enclosures without certifying the quadrature or its cut slivers independently.

For fixed five-factor regions of [the switched upper envelope](../scout/k5-window.md), the model calculation works also at the slightly lower floor $.148$ by the same argument. The dense pointwise cap therefore gives the advertised $3.443$ upper envelope for the nonnegative step tests there. This transfers only this numerical bound on regions.

## 3. Maximal sums and the direct support lemma

Let $E_h=\sup_{I\subseteq I_0}|\sum_{n\in I,\ h\mid n}(a_n^*-b_n)|$ over intervals. At most two partial cells remain after the exact cancellations for $h\le T$. Since $|w_n^*|\ll L$, for any fixed $B>0$ and integer $k\ge\max(1,B)$,
\[
 \sum_{h\le T}\tau(h)^B E_h
 \ll L\sum_{h\le T}\tau_{2^k}(h)(H/h+1)
 \ll_k xL^{1+2^k-J}+T L^{2^k}.                                      \tag{A}
\]
The inequality $\tau^k\le\tau_{2^k}$ follows prime by prime by comparing successive ratios $(1+1/(j+1))^k\le1+(2^k-1)/(j+1)$. The sums of $\tau_{2^k}$ follow by counting ordered products and summing harmonically. Since $\tau_0<1$, take $J>A+2^k+2$ for a saving $xL^{-A}$. For a single choice serving all powers, increase integer $J$ only past a threshold where the fixed-$J$ class estimates, the cap, $t\ge t_0/2$ and $L^J\le x^{1/10}$ hold simultaneously for every larger $x$. Such increasing thresholds exist by §2. This uses no distribution theorem with a growing logarithmic exponent.

The only feature of [K5, Definition 5.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf?download=1#page=12) needed here is exact Dirichlet convolution for **every** real split $D_1D_2=D$ with $D_i\ge1$ and unit-bounded factors supported through $D_i$. The split $1,D$ gives $|\lambda(d)|\le1$. Consider any $R,D$ in (2) of the manuscript. For $h=rd$ there are three possibilities.

1. If $h$ has a prime factor $\le x^\nu$, then $w_n^*=0$ at every multiple, with no restriction on the size of $h$.
2. Otherwise if $D<x^\nu$, only $d=1$ is possible and $h\le2R\le T$.
3. Otherwise use $D_1=x^\nu$ and $D_2=D/x^\nu$. The only divisor of $d$ in the support of the first factor is 1. Thus $\lambda(d)\ne0$ forces $d\le D/x^\nu$ and $h\le2RD/x^\nu\le T$.

This proves the exact individual full-interval identities, including equality at either threshold. It also proves the stronger summed version with different intervals for each pair, since
\[
 \sum_{R\le r\le 2R}\sum_{d\le D}|\lambda(d)| E_{rd}
 \le\sum_{h\le T}\tau(h)E_h\ll_A xL^{-A}.                             \tag{B}
\]
The inequality is uniform over all permitted $R,D,\lambda$ and over additional restrictions on $r,d$. Even separate choices of a well-factorable weight for each $r$ obey the same support argument, provided their respective levels obey (2). The displayed bound concerns one set of pairs counted once. It does not sum over infinitely many choices of test. For $k$-fold well-factorability, $k\ge2$, if $D\ge x^{(k-1)\nu}$ assign $k-1$ factors the level $x^\nu$. The same reasoning forces $d\le D/x^{(k-1)\nu}$ on the rough support. Below that threshold distribute $D$ among $k-1$ factors of level at most $x^\nu$ and take the last level one. Only $d=1$ remains.

At the prescribed levels $X\asymp x$, $R\le X^{25/128}$ and $D=X^{1/2-\eta}R^{-1/2}$,
\[
       2R\ll x^{25/128},\qquad 2RD\ll x^{153/256-\eta}.
\]
Here $153/256=.59765625<.648681=\tau_0+\nu$. Thus all the indicated direct levels fit for sufficiently large $x$. The arbitrary-weight exact cancellation runs through $x^{.500001}$. Extension beyond it in (B) depends on the actual factorization support and does not give arbitrary-modulus distribution through $x^{.648681}$.

## 4. The logarithmic progression main term

For $h\le x^{.66}$, $(h,N)=1$, the progression $n=hm$ in an interval $I$ gives no local exclusion from primes $\ell<y$ dividing $h$. Every other $\ell<y$ excludes a single residue of $m$, possibly zero. The model calculation here uses integers $m$, so the local fraction is $1/\ell$, in contrast to the final-prime calculation of §2. Bonferroni brackets at consecutive orders $j\asymp(\log L)^2$ have main gap bounded before normalization by
\[
 \frac{|I|}{h}\left(\frac{O(\log L)}j\right)^j .
\]
There are at most $y^{O(j)}=x^{o(1)}$ distinct squarefree products, each with $O(1)$ endpoint error. The multiplier $C_y/S\ll L^{1/10}$ is absorbed. Thus for every fixed $C$ the sum of $b_n$ on this progression is
\[
 \frac{|I|}{hS(N)}\prod_{\ell\mid h,\ \ell<y}(1-1/\ell)^{-1}
                    +O_C\left(x/(hL^C)+x^{o(1)}\right).
\]
Completing the product to $h/\varphi(h)$ costs relative $O(L/y)$ because the number of distinct prime factors of $h$ is $O(L)$. The absolute error from this replacement is absorbed by $x/(hL^C)$ for every fixed $C$, since $h/\varphi(h)\ll L$. The same divisor estimates as (A) then give
\[
 \sum_{\substack{h\le x^{.66}\\(h,N)=1}}\tau(h)^B
  \sup_{I\subseteq I_0}
  \left|\sum_{\substack{n\in I\\h\mid n}} b_n-
                \frac{|I|}{\varphi(h)S(N)}\right|\ll_{A,B}xL^{-A}.     \tag{C}
\]
The endpoint contributions sum to $x^{.66+o(1)}$. This is an absolute sum of discrepancies. For an interval containing only a single prime index at $h=1$, the constructed weight is zero although the length main term is positive, so there is no uniform per-interval small relative error for $a^*$.

For $a^*$, (C) transfers on the restricted family
\[
 \mathcal G=\{h\le x^{.66}: h\le T\ \text{or}\ P^-(h)\le x^\nu\}.
\]
Indeed (A) applies through $T$ and there is pointwise agreement for the second alternative. All pairs with nonzero $\lambda(d)$ in (B) belong to this family, since $rd\le 2RD\le x^{.648681}$. With at most $\tau(h)$ pairs per $h$, this proves the direct **coprime** progression assertion for the log-weight comparison. The model statement for every $h\le x^{.66}$ should not be assigned unconditionally to $a^*$.

There is also a local count normalization if desired. Multiply the dense data by $S(N)/\log(N-n)$. On $I_0$ this factor has supremum and total variation $O(S(N)/L)$ with $S(N)\ll L$. Partial summation against the preceding maximal interval errors gives the count main term
\[
          \frac1{\varphi(h)}\int_{N-I}\frac{du}{\log u}.
\]
The prime number theorem with arbitrary fixed log saving, applied to endpoints $\asymp x$, permits replacing the integral by the actual number of primes in $N-I$. Its error divided by $\varphi(h)$ is summable with the fixed divisor factors by increasing the log saving. Endpoint choices are harmless. This remains a comparison on the one reflected class $N\bmod h$, for the indicated $h$ and $(h,N)=1$. It does not invoke Proposition 5.2 with an upper endpoint smaller than the absolute residue $N$, nor infer a result for a different switched variable.

## 5. Optional random thinning

A zero or $\log(N-n)/S$ entry with expectation $a_n^*$ is admissible because $3.44 C_y\ll L^{1/10}<\log(N-n)$ eventually. Make these choices independently. For each $h\le x^{.66}$ and interval the sum of squared ranges is $\ll L^2 x/h$. The centered error bound $O(L^2\sqrt{x/h})$ holds simultaneously with probability tending to one by Hoeffding and a union over the polynomial number of moduli and integer endpoint pairs. A dyadic summation with $\tau(h)^B$ gives $O_B(x^{.83}L^{O_B(1)})$. This cost must include every represented modulus, also those with small factors, since there is no pointwise agreement after thinning. It is still smaller than any required log saving.

For fixed $0<\sigma<\nu$ and $x^\sigma\le m\le x^\nu$, the rounded discrepancy on $mr\in I_0$ has mean zero. Grouping all representations at one integer gives one coefficient bounded in modulus by $\tau_4(n)$ when the two coefficients are bounded by $\tau$ in their respective variables. Thus the sum of squared ranges is $x^{1+o(1)}$. Real extrema reduce to signs, with a factor at most four for complex tests. At threshold $x^{1-\sigma/4}$ the failure probability $\le2\exp(-x^{1-\sigma/2-o(1)})$ defeats the number $\exp(O(x^\nu+x^{1-\sigma}+\log x))$ of sign and interval choices. A diagonal over fixed rational lower exponents suffices. On each fixed rough factor region the centered total is $o(x/L)$ by the same concentration. One can first cover all fixed-dimensional coordinate boxes, with only polynomially many distinct intersections, then approximate the fixed polytopes using the bounded limiting model density and positivity.

These are the limited thinning claims of [the first construction §6](prime-free-wall.md). As in [its review §5](audit-prime-free-wall.md), arbitrary right weights down to a constant multiplier such as $m=3$ cannot generally give the same small bilinear norm after thinning. The dense version alone has the exact identities and the pointwise cap.

## 6. Additional check of the upper endpoint for this construction

The exponent $\tau_0+\nu=.648681$ in the **second** condition of (2) cannot be raised by a fixed positive amount while keeping all the exact or arbitrary-log conclusions for this particular construction. This check uses the actual positive changes in $\mathcal F$. It does not disprove larger ranges for any other sequence.

Let $\rho>0$ and choose $0<\epsilon<\min(10^{-5},\rho/10)$. Use five prime log coordinates $\log p/L$ in intervals of radius $\epsilon/10$ about the respective centers
\[
 c=.19,\qquad s=\nu+\epsilon,\qquad
 t'=\tau_0-c-\nu+3\epsilon,\qquad
 u=u'=(1-\tau_0-4\epsilon)/2 .
\]
The centers sum to one. The first three intervals are disjoint from each other and from the last interval. All coordinates exceed $\nu$. The largest possible pair sum is at most $1-\tau_0-3.8\epsilon$, so the product condition $<X_0$ holds for large $x$. For distinct prime factors and product in $I_0$ the box is contained in $\mathcal F$, and its intersection with the unit simplex has positive projected volume. By §2 on the full interval, its $b$-mass is $\gg_\epsilon x/L$. Excluding primes dividing $N$ from these factors costs $o(x/L)$ since there are $O_\nu(1)$ such primes above $x^\nu$ in $N$ and each costs $\ll Lx^{1-\nu}$. The changes on this box are positive and bounded below by $(t_0/2)b_n$ by the fixed-parameter diagonal.

Let $\mathcal S,\mathcal V$ denote the primes in the intervals about $s,t'$ excluding divisors of $N$. Put $S_+=x^{s+\epsilon/10}$, $V_+=x^{t'+\epsilon/10}$ and
\[
                 D=x^{\tau_0-c+\nu+6\epsilon},\qquad
                 \lambda=1_{\mathcal S}*1_{\mathcal V}.
\]
The supports are disjoint, so $\lambda$ takes only the values zero and one. Directly $D\ge S_+^2V_+$ and $D\ge V_+^2$. For the first inequality the required exponent is $\tau_0-c+\nu+5.3\epsilon$, and for the second it is $2(\tau_0-c-\nu)+6.2\epsilon<.323$. For every split $D_1D_2=D$ order the endpoints so $D_1\le D_2$. If $D_2\ge S_+V_+$, the split with the point mass at 1 and $\lambda$ works. Otherwise $D_1>D/(S_+V_+)\ge S_+$ and $D_2\ge\sqrt D\ge V_+$. Use the two original indicators. Interchange the factors for the other ordering. This proves well-factorability in the exact sense of Definition 5.1.

Take $r$ prime in the interval about $c$, excluding divisors of $N$. For every nonzero term $h=rd$ the first three selected prime coordinates sum to a value between $\tau_0+3.7\epsilon$ and $\tau_0+4.3\epsilon$. Hence $T<h<x/2$ for large $x$, and $h$ has three distinct prime factors, all below $T$. No changed class except $\mathcal F$ can contribute to a multiple of $h$. A triple would have to equal $h$, outside $I_0$, and a compensator has at most two prime factors below $T$. Thus each of the corresponding sums of $w_n^*$ is nonnegative. Together they include the entire positive box above.

Partition the $c$ interval into $O_\epsilon(L)$ dyads with lower endpoints $R$ lying in that interval, using coefficient zero outside the selected part of a dyad. Some dyad then has
\[
 \sum_{R\le r\le 2R}c_r\sum_{d\le D}\lambda(d)
                 \sum_{\substack{n\in I_0\\rd\mid n}}w_n^*
                      \gg_\epsilon x/L^2,                             \tag{D}
\]
where $c_r$ is the indicated zero-one mask. It satisfies $2R\le T$, $R\le x^{25/128}$ and $2RD\le 2x^{\tau_0+\nu+6.1\epsilon}\le x^{\tau_0+\nu+\rho}$ eventually. All moduli actually contributing to (D) are coprime to $N$ and below $x^{.51}$, so the same lower bound up to a constant persists after replacing the model by its main term using (C).

The level $D$ used in (D) has exponent at least $.458681$ at $R$ near $x^{.19}$. The K5 prescribed level there has exponent near $.405-\eta$, strictly smaller. This additional test describes the limit of the dense support argument beyond the stated direct levels. It says nothing about the truth of an estimate for the genuinely switched sequence.
