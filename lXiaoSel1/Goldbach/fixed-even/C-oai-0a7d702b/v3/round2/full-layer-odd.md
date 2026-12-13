# The full three-prime layer and its odd residuals

12 December 2026. Paper derivation by Astra, lean_check, batch 33. The reduction uses the uniform arithmetic transfers stated in §2 as inputs. The exponent geometry and residual coefficients below are independent of their proofs. The last inequality remains open.

## 1. Full layer and exact good intervals

Use $N=2x$ even, $L=\log x$, $\Pi=x/(2L)$, $J=[x,3x/2)$ and the singular series $\mathfrak S(N)$ of [the capacity test, §6](audit-avoid-triples.md). Take its precise family $\mathcal H_+$ of squarefree $q$ coprime to $N$ with three prime factors $>x^{.14868}$ and
\[
 x^{.500001}<q\le x^{.505900}.
\]
Write $A_+(v)=\sum_{q\in\mathcal H_+}1_{q\mid N-v}$, $T_+=\sum_{q\in\mathcal H_+}1/q$, $W(v)=A_+(v)-T_+$. The labels on $q$ are the nondecreasing prime exponents $a\le b\le c$ to base $x$, with $s=a+b+c=.5+\delta$. In particular $c\le .20854$.

Use the four strict inequalities from [the K5 check](audit-direct-factor.md), read from [Karalis–Cleveland, Proposition 7.1, pp. 17–18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18). Write $A,B,C$ for the total exponents in the three slots, allowing an empty slot of exponent zero. For the chosen factor of $v$ with exponent $u$ these inequalities reduce to
\[
 0<u-A<\min\{B/2-\delta,\ 57/32-2s-3B,\ 1-3s/2-B/2\}.           \tag{1}
\]
If $B=0$ the first entry rules it out. If $B\ge2(.14868)$ the second is negative. For any singleton $B$ the first entry is smallest since the other entries exceed it by $41/32-s-7B/2$ and $(1-s)/2-B$ respectively. These are both positive with fixed room at $s=.5059,B=.20854$.

For each choice of $A$, maximize $B$ among the remaining singletons. The starts with one label in $A$ are $a,b,c$, and those with two are $a+b,a+c,b+c$. Consecutive starts in each row differ by at most $c-a\le.05986$, below every width $B/2-\delta\ge .06844$. The right endpoints for the one-label row are $a+c/2-\delta,b+c/2-\delta,c+b/2-\delta$ in increasing order. The two-label endpoints are $.5-c/2,.5-b/2,.5-a/2$. Hence the exact open union at zero margin is
\[
 (0,c/2-\delta),\quad (a,.5-a-b/2),\quad(a+b,.5-a/2).             \tag{2}
\]
Here $a+b-(.5-a-b/2)\ge3.5(.14868)-.5>0$. These are the possibilities for this slot assignment method only. Every actual application must stay strictly inside (1).

At fixed $s$, $c\ge s/3$, $a\le s/3$, $a+b\le 2s/3$ and $a+b/2\le s/2$. The narrowest union across the layer is approached at the balanced top $a=b=c=.5059/3$. Taking fixed buffers gives the common good intervals
\[
 [\eta,.0784],\quad [.1687,.2470],\quad [.3373,.4156].           \tag{3}
\]
The least endpoint margin other than $\eta$ is $.5059/6-.0059-.0784=1/60000$. Shrinking each slot interval by $10^{-6}$ at both ends preserves the overlaps and covers (3) for $\eta>10^{-6}$. For smaller fixed positive $\eta$ shrink by $\min(10^{-6},\eta/4)$. Choose K5's parameter smaller still, for instance $\min(10^{-8},\eta/100)$. This leaves room for the base change and small rectangular subdivisions as $x\to\infty$. Slot choices can depend on the modulus cell and on the exponent interval selected for $u$. A finite subdivision suffices by the strict cover of the compact closed parameter range. A single choice of slots on the entire layer is unnecessary.

A cellwise improvement follows by using the infima of the three right endpoints and the suprema of the two nonzero left endpoints in (2) over that cell, with fixed inward margins. One can always retain (3). All residual supports given below then intersect the tighter bad bands in that cell. Their half-cutoff coefficients stay the same. Within a given cell all described constraints are linear in the sorted factor exponents.

## 2. Arithmetic interface and power budget

Here is the precise use of the [five-shape argument](five-odd.md) with the uniform variants of the [stopped presieve](stopped-presieve.md) and the product deletion as inputs.

1. At a small fixed floor, say $\eta=.07$, assume arbitrary logarithmic saving for the sum of $W(v)$ over the $x^\eta$-rough $v$ of any subinterval of $J$, weighted by $\sum_{d\mid v,\ d\le R} c_d$ with unit-bounded divisor coefficients supported on products of the retained prime bands, including $1$. Require uniformity for $R\le\sqrt{3x/2}$, and also $R\le (3x/2)^{.5844}$ only for the optional §5. The stopping argument uses its own smaller auxiliary cutoffs before reaching the fixed floor.
2. Use the product transfer with arbitrary fixed logarithmic saving to delete any prescribed class where a nonempty proper subproduct of the prime factors of $v$ belongs to the good ranges. This requires the bilinear first array for a product of specified rough primes, with the Siegel–Walfisz condition, and the separated modulus arrays of K5. The unit condition on $q$ factors over its labels. Each slot product has bounded multiplicity. Ordered prime labels count a squarefree modulus exactly once in sorted order. If using all orders, divide by $3!$ and preserve the selected slot choice after sorting.

In particular the full product cut on $q$ must be resolved before appealing to the separated arrays. With mesh ratio $1+L^{-K}$ on each modulus prime, boxes meeting an ordering equality or a product cutoff have total harmonic mass $O(L^{-K}+x^{-.14868})$. Fix the other labels and sum the remaining reciprocal over one strip by the integer bound, then use the bounded prime harmonic masses on the other two labels. The same method handles fixed cell endpoints. The total actual count there is at most the sum of $O(x/q+1)$, with the extra terms $O(x^{.5059})$ by unique factorization up to permutations. Equal primes lie in the ordering strips. Thus $K$ can absorb any fixed logarithmic loss, including the factor $\log v$. On the retained boxes the comparison of $1_{(v,q)=1}/\varphi(q)$ with $1/q$ costs $O(x^{1-.14868})$ up to logarithms by the [earlier argument, §3](audit-direct-factor.md). These estimates permit summing over fixed cells. They do not license arbitrary joint weights in the three K5 arrays.

For the Type I input the earlier [DFI calculation](audit-minorant-dfi.md) applies to all the moduli at once, since it only needs a weight on the whole modulus. With $d\le x^{.5005}$, $q\le x^{.5059}$, take smoothing width $x^{-.0001}$ in $v/x$ and frequencies through $x^{.0066}$. The tail parameter is at least $x^{.0001}$, so repeated integrations by parts suffice. The single rectangle exponent from [DFI Theorem 2](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=2) with $\epsilon=.0001$ is
\[
 .5032+1.0066(3/8)+.5059(11/48+.0001)<.996662 .
\]
The two Abel summations cost another $.0002$ in exponent plus logarithms. The edge error is $O(x^{.9999+o(1)})$. At $d\le x^{.5011}$ instead, use $x^{.0072}$ frequencies, giving $.5035+1.0072(3/8)+.5059(11/48+.0001)<.997187$ before Abel. This meets the $.5001+.001$ version of the stopping budget. The same proof works uniformly on subintervals, using direct edge bounds for intervals shorter than two transition widths. Non-unit pairs $(d,q)>1$ have zero actual count and omitted harmonic mass costing $O(x^{1-.14868}L)$ by summing $1/d$ over multiples of each label of $q$. Counting the constant $T_+$ on multiples of $d$ costs $O(T_+x^{.5011})$ in total endpoint errors. These are aggregate signed estimates.

For exact geometry use $t_i=\log_v p_i$ on $v=p_1\cdots p_k$, with increasing primes. Thus $\sum_i t_i=1$ exactly. This normalization can be implemented without discarding an $O(1/L)$ strip. Presieve and delete individual primes first with fixed base-$x$ intervals $[.07,.07838]$, $[.16872,.24698]$, $[.33732,.41558]$, using $\mu(d)$ restricted to the complementary bands. Afterward apply the full product transfer using (3) in base $v$ with lower endpoint $.069$ on the first interval. For large $x$ every remaining factor is above this lower endpoint in base $v$, and the first deletions are contained in these latter ones. The $O(1/L)$ exponent change is harmless for the strict K5 margins. For a boundary $d=v^\sigma$ in the second step, a box of relative mesh $1+L^{-K}$ meeting it gives $d\asymp x^\sigma$ and $v=dm$ with $m=d^{(1-\sigma)/\sigma}(1+O(L^{-K}))$. The entire strip therefore costs $O(xL^{-K}+x^\sigma)$ integer pairs. This covers moving square roots as well. For definiteness take the interiors of the good bands at the five listed non-floor endpoints, leaving closed bad bands. Any exact endpoint assignment costs only the same admissible error. Squareful products on the rough support cost $O(x^{1-.07})$ before logarithms. All factor multiplicities are bounded at fixed floor.

We consequently use the transferred cancellation, for each fixed $D>0$,
\[
 \sum_{\text{survivors }v\in J} W(v)\log v\,H(v)=O_D(xL^{-D}),
 \qquad H(v)=\sum_{d\mid v,\ d<\sqrt v}\mu(d).                       \tag{4}
\]
The survivors are squarefree, with every nonempty proper subset sum avoiding the good intervals. Primes have $H=1$. Even $k$ give zero by pairing complementary divisors. If a composite has a factor above $\sqrt v$, exactly the divisors of the complementary product occur and they sum to zero. Only odd $k=3,5,7,9,11$ remain, since $13(.0784)>1$.

## 3. Classification by connected supports

Let
\[
 S=[.0784,.1687],\quad M=[.2470,.3373],\quad G=[.4156,.5844].
\]
Write $1-I=\{1-t:t\in I\}$. By complementing subsets, every nonempty proper subset sum belongs to exactly one of $S,M,G,1-M,1-S$. Singletons lie in $S,M,G$ and are below $.5$. The same classification below also handles all singletons at most $.5844$ for §5.

Use a digit word $\lambda=(\lambda_1,\dots,\lambda_k)$ of positive digits summing to 12 as an **index** for linear inequalities. For every nonempty proper subset $C$ put $j=\sum_{i\in C}\lambda_i$. Require $\sum_{i\in C}t_i$ to lie in the band
\[
 \begin{array}{c|ccccc}
 j&1,2&3,4&5,6,7&8,9&10,11\\ \hline
 \text{band}&S&M&G&1-M&1-S .
 \end{array}                                                         \tag{5}
\]
The digits need not estimate the single prime exponents closely. There is also one exceptional word $U$ of length seven, all singles in $S$, all pairs in $M$ and all triples in $G$, with the complementary conditions. These definitions on the ordered simplex give convex sets. The following derivation proves completeness and disjointness of the table in §4.

**Triples.** The only singleton patterns summing to one are $MMM,SMG,MMG,SGG$, represented respectively by $444,246,336,255$. The pairs are their complements. This remains true up to the expanded upper bound $.5844$ since $2(.1687)+.5844<1$. On the half-cutoff support all triples give $H=-2$.

**At least five factors, with a close pair.** A close pair means two $S$ factors whose sum is in $S$. Let $r,t$ be the two smallest coordinates, so $r\le .08435$ and $r+t\le .1687$. Other $S$ factors paired with $r$ must have sum in $S$ or $M$. The $M$ factors paired with $r$ must give $M$ or $G$. This forces the following distinct digit intervals, including $r,t$ in digit 1.
\[
\begin{array}{c|ccccccc}
 \text{digit}&1&2&3&4&5&6&7\\ \hline
 \min&.0784&.16265&.2470&.33125&.4156&.4940&.57835\\
 \max&.0903&.1687&.2589&.3373&.4276&.5060&.5844
\end{array}
\]
For a $G$ coordinate $y$, if $y+r\ge .6627$ then $y\ge .57835$. Otherwise $y+r\le .5844$, giving $y\le .5060$. Now $y+r+t\le .5844$ or $\ge .6627$, respectively forcing $y\le .4276$ or $y\ge .4940$. With the original half cutoff digit 7 is absent and digit 6 is below $.5$.

Each coordinate differs from its digit divided by 12 by less than $.011$. For $k\le7$ the sum error is below $1/12$. For $k=9$ no $G$ and at most one $M$ are possible by the minima, and the error is at most $8(.007)+.009<1/12$. For $k=11$ only $S$ is possible, giving $11(.007)<1/12$. Hence the integer digit total must be exactly 12. For a subset of at most five indices the error is below $.055$. At each $j/12$ the distance to any incorrect band in (5) exceeds $.055$. This proves (5) for these subsets and their complements. It also fixes the side of $1/2$ for $j\ne6$. Enumerating nondecreasing partitions of 12 of these lengths beginning with two 1's gives exactly the rows with prefix $11$ in §4. The only extra row when allowing 7 is $11127$.

**At least five factors, without a close pair.** All $SS$ pairs are in $M$, since their maximum $.3374$ is below $G$. Every $SSS$ triple has sum at least $3(.247)/2=.3705$ and at most $.5061$, hence belongs to $G$. Averaging gives a lower bound $.4156/3$ for the mean of at least three $S$ factors, and $.247/2$ for two. Thus seven or more factors permit only seven $S$ factors. In fact one non-$S$ and six $S$ already cost $.247+2(.4156)>1$, and fewer $S$ only increase the bound. This gives $U$. Each triple is below half because its complementary four have sum at least $4(.4156)/3>.5$. Thus $H=1-7+21-35=-20$.

For five factors, the minima, maxima and the triple bound leave just $S^4G,S^4M,S^3M^2,S^2M^3$. In particular $S^3MG$ costs at least $2(.4156)+.247>1$. The following pair tests suffice by complementation.

- $S^4G$ gives $12225$. Each $SG$ pair is in $G$ by complementing an $SSS$ triple. Only the smallest $S$ can pair with $G$ below half. Otherwise the smallest $S$ plus two others would exceed half, forcing even the smallest above $.5-2(.1687)=.1626$, impossible with four $S$ and one $G$.
- $S^4M$ gives $22224$. Its $M$ is at least $.3252$ and each $S$ at least $1-.3373-3(.1687)=.1566$, so all $SM$ pairs are central.
- For $S^3M^2$ the $MM$ pair is central by the triple bound. If some $SM$ sum is at most $.3373$, the smallest $S$ is at most $.0903$, both other $S$ at least $.1567$, and the smaller $M$ at most $.2589$. The larger $M$ is at least $1-.0903-2(.1687)-.2589=.3134$. Thus just the smallest $S$ and smallest $M$ have their pair in $M$, giving $12234$. The $MM$ pair is above half, and the only $SM$ pairs of uncertain side involve a larger $S$ and the larger $M$. Otherwise all $SM$ pairs are central, giving $22233$. They all lie below half. If some $SM$ pair exceeded half, the two complementary $S$ factors would total less than $.253$ and the complementary $M$ would be below $.253$. Each of those two $S$ would then exceed $.4156-.253=.1626$, a contradiction.
- For $S^2M^3$ every $M$ is at most $1-3(.247)=.259$ by the $SS$ pair bound. Each $S$ is either at most $.0903$ or at least $.1566$ by its pair with an $M$. Two small values violate the pair bound, two large ones violate the total. This is $12333$, with small-$S$ pairs with $M$ in $M$ and large-$S$ pairs with $M$ in $G$ below half. Each $MM$ pair is central.

All the prescribed patterns are distinct by their bands on subsets. They have interior points given by small ordered perturbations of the digit vector divided by 12, shifting a digit 6 singleton below half when necessary. For $U$ perturb the equal vector $1/7$. A pattern cannot be changed along a continuous admissible path since that would cross a forbidden open interval for some subset. Thus the 27 rows are the connected components for (3) on the ordered real exponent simplices before deleting any internal zero coefficients. This count makes no claim about existence of actual primes at an individual point.

## 4. Exact coefficients and the threshold

For a digit word put $P_\lambda(z)=\prod_i(1-z^{\lambda_i})$. Write $c_\lambda=\sum_{j=0}^5[z^j]P_\lambda$ and $b_\lambda=\sum_{j=0}^4[z^j]P_\lambda$. Define $E_r(v)$ to be the sum of $+1$ for $\prod_{i\in C}p_i<\sqrt v$ and $-1$ for $\prod_{i\in C}p_i>\sqrt v$, over subsets $C$ of size $r$ with digit sum 6. Equality cannot occur for squarefree $v>1$. Each complement pair with digit sums $6,6$ occurs once for $r\le(k-1)/2$. The opposite subset has opposite Möbius sign. By §3 the half-cutoff value is exactly
\[
 H(v)=c_\lambda+\sum_{r=1}^{(k-1)/2}(-1)^r E_r(v).                    \tag{6}
\]
The coefficient of a residual on the prime side is **minus** this value. Keep the tests inside each sum, including their ordering. For example, $22224$ gives $H=2+E_2$, testing the four pairs with the unique digit 4. The four pair sums are increasing, and if $j$ are below half then $H=2j-2$. A single constant for that entire word could reverse the sign. The table gives the exact $H$ and a separate constant $H_*$ for §5. All entries can be obtained by starting with coefficient one at zero and multiplying successively by $1-z^{\lambda_i}$, keeping degrees through five. The counts are the numbers of terms in each displayed $E_r$ in order.

| $k$ | Word | $H$ | Counts | $H_*$ |
|---:|---|---:|---|---:|
|3|444|$-2$| |$-2$|
|3|246|$-2$| |$-1$|
|3|336|$-2$| |$-1$|
|3|255|$-2$| |$0$|
|5|11136|$-2$| |$2$|
|5|11145|$1+E_2$|3|$-1$|
|5|11226|$-2$| |$1$|
|5|11235|$E_2$|2|$1$|
|5|11244|$2+E_2$|2|$-2$|
|5|11334|$1+E_2$|1|$1$|
|5|12225|$-1+E_2$|1|$3$|
|5|12234|$2+E_2$|2|$0$|
|5|12333|$3+E_2$|3|$0$|
|5|22224|$2+E_2$|4|$2$|
|5|22233|$5+E_2$|1|$-1$|
|7|1111116|$-2$| |$5$|
|7|1111125|$3+E_2$|5|$-5$|
|7|1111134|$-2-E_3$|10|$4$|
|7|1111224|$2+E_2-E_3$|2,6|$-6$|
|7|1111233|$-3+E_2-E_3$|1,8|$3$|
|7|1112223|$-4-E_3$|10|$2$|
|7|1122222|$-10-E_3$|10|$10$|
|7|$U$|$-20$| |$15$|
|9|111111114|$-14-E_3$|28|$34$|
|9|111111123|$-E_3+E_4$|7,35|$6$|
|9|111111222|$14-E_3+E_4$|1,45|$-22$|
|11|11111111112|$-42-E_5$|210|$90$|

For the digit-6 singleton rows $E_1=1$ has already been substituted. If a constant-coefficient subdivision is desired, impose each indicated half test as a strict linear inequality in $t$. The resulting cells remain convex, empty cells and cells with $H=0$ can be ignored. The unsplit formula counts each increasing prime tuple once with no factorial. Every row has a nonzero portion. Where there is a variable $E_r$, perturb the balanced digit point across one of its sum-6 walls while avoiding the finitely many other such walls. Distinct subsets of size below $k/2$ give distinct walls on the total-one simplex. One may perturb before sorting within equal digit groups because the resulting value is invariant under these permutations. The value changes by two, so at least one side is nonzero.

Let $\mathcal V_\lambda$ denote the exact squarefree tuples in the row on $J$ with all prime factors below $\sqrt v$. Then (4) and the ordinary PNT with arbitrary logarithmic saving give
\[
 \sum_{\substack{p\in J\\ p\ {\rm prime}}} A_+(p)\log p-\frac{xT_+}{2}
 =
 -\sum_\lambda\sum_{v\in\mathcal V_\lambda} H(v)(\log v)(A_+(v)-T_+)
   +O_D(xL^{-D}).                                                      \tag{7}
\]
Here $A_+$ is bounded by $\binom63$ and $T_+=O(1)$ by the floor and Mertens. With refined modulus cells use $A_{\rm cell}-T_{\rm cell}$ for each restricted collection of rows and then sum over cells. No first-order harmonic simplex approximation to the composite terms is used.

The [audited template deficit](audit-avoid-triples.md) is at least $(31742\cdot10^{-12}/6-o(1))\Pi$ before the conservative rounding to $5\cdot10^{-9}\Pi$. Each marked quintuple counts at least once, and its coefficient in the capacity balance is at most six. Therefore the sufficient genuine-prime discrimination test in the specified ceiling-$3.30$ template becomes
\[
 \limsup_{N\to\infty,\ N\ {\rm even}}
 \frac{-\displaystyle\sum_\lambda\sum_{v\in\mathcal V_\lambda}
           H(v)(\log v)(A_+(v)-T_+)}{\mathfrak S(N)\Pi}
 <5\cdot10^{-9}.                                                       \tag{8}
\]
There is no factor $T_+$ in the denominator. Equivalently if dividing every $H$ in the numerator by two, use $2.5\cdot10^{-9}$ on the right. The direction and the log weight matter at this precision. This reduces the test to an explicit signed sum and supplies no upper bound of the required size.

## 5. Optional constant coefficients from a wider divisor range

There is a second reduction if the stronger Type I input and its presieve transfer through exponent $.5844+o(1)$ hold. For [the divisor-with-factor estimate](../scout/divisor-with-factor.md), choose the smallest prime factor of $q$ in $[x^{.14868},x^{.16864}]$. The exponent checks at $u=.60,\ v_0=.5059$ give $u+v_0-1=.1059<.14868$ and $u+5v_0/2+.16864/2=1.94907<2$. This leaves room for the $.001$ presieve cost. This application depends on that separate argument and uniformity over subintervals. DFI at $.5011$ alone does not establish it.

Replace $1_{t<1/2}$ in the divisor sum by $F(t)$ equal to one below $.4156$, one half on $[.4156,.5844]$, and zero above $.5844$, for $t=\log_v d$. This is a half-sum of two cutoff tests, with the endpoint convention as specified. Since $F(t)+F(1-t)=1$, even factor counts still cancel. A composite with a singleton above $.5844$ has weight zero by summing over all divisors of the complement. For odd counts, contributions on the entire central band cancel in complementary pairs. Hence only the empty set and subsets in $S,M$ contribute. Formula (5) gives $H_*=b_\lambda$, and for $U$ the value is $1-7+21=15$.

Use the table's last column with the singleton ceiling raised to $.5844$ everywhere. Add $11127$ with $H_*=-1$ and discard the zero rows $255,12234,12333$. There are 25 convex supports with nonzero **constant** coefficients. The same identity (7) and threshold (8) hold with these replacements. The support enlargement is essential. This option avoids hundreds of individual tests on the longest words without presuming that a product larger than $\sqrt v$ has been removed.
