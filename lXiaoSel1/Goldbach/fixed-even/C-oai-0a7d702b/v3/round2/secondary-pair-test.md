# A two-prime modulus with a common cofactor weight

12 December 2026. dioph, batch 37, third assignment. All five fixed input hashes matched. This is a paper deduction using the cited ABL theorem and K5 preprint proposition. It concerns a fixed even target. There was no proof build.

**Outcome.** A signed identity reduces the negative test against all the stated dense allocations to two terms. A one-sided bound for just the four-prime term with a fixed absolute tolerance of $.00446$ in units of the new main term would suffice. The five-prime term can be paid outright. A variant yields a genuine lower coefficient above $.922$ from the same estimates. It does not separate the comparisons. Section 6 exhibits a positive continuous measure with a larger than required prime loss and all of the limiting divisor tests unchanged.

## 1. Keep the same statistic on both distributions

Write $N=2x$, $L=\log x$, $I=(x/2,x]$, $J=[x,3x/2)$, $\Pi=x/(2L)$, $\mathfrak S=S(N)$ as in [the model calculation](rough-model-floor.md). Use base $x$ for every exponent unless indicated otherwise. Use all $q=rt$ coprime to $N$, with $r,t$ prime in the respective exponent intervals
\[
 [.214500,.214501],\qquad [.285510,.285511].
\]
Write $\mathcal H$ for this family and $T=\sum_{q\in\mathcal H}1/q$. Its limiting harmonic mass is positive by Mertens. Removing primes dividing $N$ costs a power saving by the lower exponent bound. The intervals move away from the earlier $.225,.2752$ choice to permit both a longer second weight and a divisor test above $.60735$.

Set $E=.0295$, $D=x^E$, $z=x^{E/3}$. Take the upper Rosser coefficients $\lambda_e$ on squarefree products of primes below $z$ not dividing $N$. On a decreasing list $(p_i)$ put $\lambda_e=\mu(e)$ if $p_1\cdots p_{i-1}p_i^3<D$ for every odd $i$, and zero otherwise. This includes $\lambda_1=1$. They satisfy $e<D$ on support and $\Lambda_+(m)=\sum_{e\mid m}\lambda_e\ge0$, with equality to one for a sifted $m$. Put
\[
 A(v)=\sum_{q\in\mathcal H}\sum_{qe\mid N-v}\lambda_e,\qquad
 Z=\sum_e\frac{\lambda_e}{\varphi(e)},\quad M=TZ,\quad B=Mx/2.
\]
Here $(q,e)=1$, and $A(v)\ge0$ by applying $\Lambda_+$ to $(N-v)/q$ for every contributing $q$. The choice of $\lambda_e$ is independent of the two prime labels and of $v$. By [Iwaniec, Lemma 3, (12)](https://doi.org/10.4064/aa-37-1-307-320), with the same dimension-one hypothesis and upper prefix weights as [checked here, §§1–2](audit-two-weights.md), at $s=3$ one has uniformly
\[
 V=\prod_{p<z,\ p\nmid N}(1-1/(p-1))\ \le Z\le (2e^\gamma/3+o(1))V,
 \qquad V=(1+o(1))\frac{3e^{-\gamma}\mathfrak S}{EL}.
\]
The lower bound uses independent local marks of means $1/(p-1)$ and upper majorization. The product relation follows by the Euler factor computation in [the rough model estimate](rough-model-floor.md). In particular
\[
             3e^{-\gamma}/E-o(1)\le B/(\mathfrak S\Pi T)\le 2/E+o(1).       \tag{1}
\]
We test the upper polynomial itself on both distributions. A lower bound on a count weighted by $A$ need not be one on the actual rough indicator.

For the [dense comparison class](variable-cap-wall.md) with ceiling at most $3.44$, define
\[
 P_*=\mathfrak S\sum_{n\in I}a^*_n A(N-n),\qquad
 P_{\rm pr}=\sum_{v\in J,\ v\ {\rm prime}}A(v)\log v .
\]
The baseline $b$ in place of $a^*$ gives $B+O_C(xL^{-C})$ for every fixed $C$. Indeed $qe\le x^{.529512}<x^{.66}$, $qe$ uniquely recovers the labels, and $(qe,N)=1$. Apply [the model progression calculation §4](switched-wall.md), then $q/\varphi(q)=1+O(x^{-.2145})$ and $\sum_{e<D}1/\varphi(e)\ll L^2$.

Every modified row on these multiples has $\Lambda_+(n/q)=1$. Its primes have exponent at least $\nu=.14868$. The negative-change argument from [the two-prime check §2](audit-three-prime-tests.md) applies as follows. Put $D_0=x^{.500001}$ and $X_0=x/(2D_0)$. Since $q>2D_0$ eventually and both labels are below $D_0$, a compensator would require $q$ dividing a factor below $X_0$, impossible. For $\sigma=1-\log_x q\in[.499988,.499990]$, every prime completion in $(x/(2q),x/q]$ has exponent $\sigma+O(1/L)$, exceeds both labels and is below $X_0$. Its triple is erased. The removed mass in $b$ units is $(1+o(1))\Pi/(q\sigma)$ by [the last-prime model estimate §2](audit-switched-wall.md) with the fixed multiplier $q$. The labels are units at the model sieve primes. The residual positive completion must belong to the class with distinguished pair $rt$, since that pair exceeds $D_0$. A residual unordered triple has exponent triangle of area $(\sigma-3\nu)^2/2$ and density at most $\nu^{-3}/6$. Thus it can compensate at most a fraction
\[
       \frac{2.44\,(1/2)(1/2-3\nu)^2}{12\nu^3}+o(1)<.091
\]
of the removed mass, uniformly even for an adaptive choice. Here the same last-prime estimate applies with two additional labels above the fixed floor. Discarding their further constraints only increases this upper bound. Hence eventually
\[
           1.818\,\mathfrak S\Pi T\le B-P_*\le 2.001\,\mathfrak S\Pi T.
\]
In particular, using $e^\gamma<2$ as in [the weight check §3](audit-two-weights.md),
\[
 \limsup P_*/B\le 1-1.818 E/2=.9731845,\qquad
 \limsup (B-P_*)/B\le 2.001 E e^\gamma/3 < .03936 .                     \tag{2}
\]
These bounds are for the specified comparisons. They do not describe all possible prime-free weights.

## 2. Available divisor marks and factor-product deletions

The following application of [Assing–Blomer–Li, Theorem 2.3](https://arxiv.org/pdf/2005.13915v1#page=4) and [Karalis–Cleveland, Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) changes the exponents in earlier arguments. I give the transfer checks since neither earlier numerical statement covers this box verbatim.

For the Type I estimate in [the divisor proof](../scout/abl-divisor.md) and [its review §§1–4](audit-abl-divisor.md), separate the prime $r$ and use odd $m=te$. The latter recovers $t,e$ uniquely, and its coefficient is independent of $r$. Use
\[
 u=.6079,\quad v_0=.529512,\quad w_0=.214500,\quad w=.214501,\quad
 m\le x^{.315011},\quad h_0=u+v_0-1=.137412 .
\]
Here $u$ is the divisor exponent and $v_0$ bounds the exponent of $rm$. The long blocks have divisor scale $\gg x^{1-v_0-\epsilon}$ exceeding the $m$ scale. Also $1-u-w>0$ and $.315011<3w_0$. The four savings before smoothing are
\[
 (w_0-h_0,\ 25/32-h_0-3w,\ 2-u-2v_0-w,\ 3-3u-v_0-w)
      =(.077088,.000335,.118575,.432287).
\]
With $\epsilon=10^{-6}$, the $6\epsilon$ loss before two square roots and $4\epsilon$ in partial summation still leave a fixed power. The small exponents of the ABL theorem can then be chosen sufficiently small. This uses the same distinct-prime square with $A_{\rm ABL}=2N$, $r_{\rm ABL}=2$, and the same norm estimate since $(r,N)=1$. Thus for any independent divisor array bounded by one on $h\le x^u$ and any common interval $J'\subseteq J$, the counts with $h\mid v$, $qe\mid N-v$ have signed aggregate main term $1_{(h,qe)=1}|J'|/(hqe)$ and power saving, with the modulus array kept in the sum.

Use the initial comparator
\[
 C(v)=\sum_{q,e}\lambda_e \frac{1_{(v,qe)=1}}{\varphi(qe)} .
\]
Indeed summing this on multiples of $h$ gives the preceding center up to total endpoint error $O(x^u L^4)$ by expanding coprimality, since $\tau(k)/\varphi(k)\le\tau_4(k)/k$. A common factor of $h,qe$ kills both terms. Keep the indicator against $e$ until $v$ has no prime below $x^{.09}$. Thereafter replacing $C(v)$ by $M$ costs $O(x^{1-.2145}L^2 T)$ against any bounded weight, by $q/\varphi(q)=1+O(x^{-.2145})$ and the count of multiples of each prime of $q$.

For K5, with first product exponent in $[p_-,p_+]$ and slot upper exponents $(a,b,c)$, the entries below in millionths are
\[
 p_- -a,\quad 1-2p_+-b-2c,\quad 57/32-p_+-a-5b-2c,\quad
 2-2p_+-a-4b-3c .
\]
The $57/32$ already pays for the growing residue $N$.

| First product | Modulus slots | Four margins |
|---|---|---|
| $[.00001,.05]$ | $1,r,te$ | $10,55477,28723,96963$ |
| $[.05,.10720]$ | $e,r,t$ | $20500,77,1023,41563$ |
| $[.28555,.335]$ | $t,r,e$ | $39,56499,29234,97985$ |
| $[.335,.39265]$ | $te,r,1$ | $19989,199,1084,41685$ |

Each slot separately recovers its coefficient. An integer one can use scale $1/2$. Take K5 $\epsilon=10^{-7}$ for the losses $\epsilon,8\epsilon,15\epsilon,15\epsilon$ and allow $O(1/L)$ for dyads and changing base to product scale $X\asymp x$. The paired variable has complementary scale so $N\le X(\log X)^2$ eventually. This uses the signed K5 estimate with no inserted absolute values per modulus.

Apply the proof of [the stopped presieve §§3–6](stopped-presieve.md) with [the weighted error bounds §§3–4](../scout/audit-stopped-presieve.md) to $A-C$. It applies to independent bounded divisor coefficients with $d\le x^{.60736}$ and every prime of $d$ at least $x^{.09}$. Here are the relevant size and uniformity details.

* The unstopped squarefree prefix of primes below $x^{.00001}$ is at most $x^{.0005}$, so the combined divisor lies below $x^{.60786}<x^u$. The prefix is recovered by separating the small primes of this divisor.
* At the first longer prefix, separate its part composed of primes at most $x^{2/(\log L)^3}$. The cases with this part above $x^{.0001}$ cost $O_C(xL^{-C})$ by the Rankin and moment bounds of that review. Combine the retained small part with the cofactor so the first product has exponent in $(.0004,.00051)$ and consists of primes above the K5 floor. The Möbius coefficient with a least-prime bin and prefix stop satisfies the uniform Siegel–Walfisz condition by fixing all but the largest prime. The interval for the last prime has dyadic scale with log at least $2L/(\log L)^3-O(1)$. Nonunit fixed products yield zero on both reduced-class terms. This is the first row of the table.
* The remaining small-prime deletion through $.09$ uses rows one and two, with each marked prime divided out and its multiplicity corrected on the cofactor. Throughout, $|A-C|\ll\tau(N-v)+L^2$ by unique recovery. Thus with mesh $L^{-D'}$, $D'>2C+200$, the same crossing, truncation and square errors hold by the moment estimate $O(\sqrt{x|\mathcal E|}L^{68})$ on discarded sets $\mathcal E$ including the prefix multiplicities. The powers of log from retained bins, modulus dyads and scaled arrays can be absorbed by increasing the requested K5 saving.

Write
\[
 l=.10720,\qquad \alpha=.28555,\qquad \beta=.39265,\qquad
 S=[l,\alpha],\quad G=[\beta,\infty).
\]
Call a squarefree $v$ admitted if **all** its nonempty prime subsets have product exponent in $S\cup G$. On the sifted squarefree support one may discard from the signed sum all tuples having a subset in $[.09,l)$ or $(\alpha,\beta)$. Use the table for the first offending subset. This step follows the [grouped-product proof check §§2–3](audit-four-small.md). More explicitly, partition each of at most eleven labelled primes into intervals of ratio $1+\omega$, $\omega=L^{-H}$, $H>2C+12$, and divide by the factorial of their number. In a retained rectangle eligibility, the chosen subset and the polynomial below are constant. After allowing repetitions at the square error cost, the two grouped arrays count labelled products independently, bounded by a fixed factorial. The Siegel–Walfisz condition follows by fixing all but one prime in the first group, using the prime-interval statement at K5 lines 1633–1654 at scale at least a constant times $x^{.09}$. The number of fixed tuples is at most a constant times the ratio of group scale to free scale. This suffices for all retained rectangles with absolute logarithmic savings, even with short coordinate intervals.

In these applications allow the moving divisor cutoff $R(v)=v/x^\beta\le 1.5x^{.60735}<x^{.60736}$ eventually. For presieving, freeze $R$ on intervals of length $O(\omega x)$ then restore it. A changed divisor term requires $v=dm$ with $m$ in a relative $O(\omega)$ strip at $x^\beta$, costing $O(x\omega+x^{1-\beta})$ multiples over the whole interval. On the subsequent prime rectangles the same bound covers any crossed complement cut at $\beta$. Every crossed fixed subset cut at exponent $\theta\ge.09$ has $O(x\omega+x^{1-\theta})$ multiples by harmonic summation. Endpoints cost $O(x\omega+1)$ integers and repeated primes cost $O(x^{.91})$. These union bounds have bounded multiplicity for the subset polynomial, and thus cost $O(\sqrt{x|\mathcal E|}L^2)$ before log weighting. The number of retained rectangles and common intervals is a fixed power of $L$. All estimates hold with a further common interval cut, so partial summation inserts $\log v$.

Consequently, for the bounded divisor polynomials $H(v)$ below, whose coefficients are constant on these rectangles, we have for every fixed $C$
\[
       \sum_{v\in J\ {\rm admitted}} H(v)(A(v)-M)\log v
                     = O_C(xL^{-C}).                                    \tag{3}
\]
The constant center in this formula is taken only after reaching roughness. No estimate of that accuracy for a separate factor pattern follows from (3).

## 3. Cancel every composite containing a large prime

Write $U$ for the set of primes of $v$ in band $S$, $\ell(D)=\log_x\prod_{p\in D}p$, and use the following coefficients on divisors at most $R(v)$. For a subset $D\subseteq U$ take
\[
     c_D=(-1)^{|D|}
       +\frac12\sum_{\substack{F\subseteq D\\\ell(F)\ge\beta}}
                       (-2)^{|D|-|F|}.
\]
For one prime $g$ in $G$ times a subset $D$ of $S$ primes use $-\frac12(-1)^{|D|}$. Put zero on the other divisors. Denote their sum by $H$. A prime has $H=1$.

For one $G$ prime and nonempty $U$, all $S$ subsets fit. The initial alternating signs sum to zero, and the additional coefficients sum by the binomial formula to
\[
 \tfrac12\sum_{\substack{F\subseteq U\\\ell(F)\ge\beta}}
                         (-1)^{|U|-|F|}.
\]
Exactly their opposites occur on the $gD$ divisors since $g\prod D\le R(v)$ if and only if $\ell(U\setminus D)\ge\beta$. For two $G$ primes the $S$ sum is at most $1-2\beta+O(1/L)<\beta$. All $S$ and one-$G$ marks fit, so their coefficients cancel even when $U$ is empty. Three $G$ primes cannot fit.

Suppose all $k$ primes belong to $S$ and order their exponents $t_1\le\cdots\le t_k$. Each pair sums to at most $\alpha$ or at least $\beta$. Every triple sums to at least $\beta$ since $3l>\alpha$. We have $k\ge4$. For $k\ge8$ the smallest triple has sum at most $3/8+O(1/L)$. For $k=7$ the largest pair sums to at least $\beta$ by $2/7>\alpha$, so the smallest triple sums to at most $3(1-\beta)/5+O(1/L)<\beta$.

For $k=6$, if $t_4+t_5\le\alpha$, the first five sum to at most $2.5\alpha$, and the total is at most $3.5\alpha=.999425<1$. Otherwise $t_4+t_5\ge\beta$, so $t_5\ge\beta/2$ and $t_1+t_5\ge l+\beta/2>\alpha$. Thus $t_1+t_5\ge\beta$. The first triple and the fourth-fifth pair force $t_6\le1-2\beta+O(1/L)$. The total is at least $4(\beta-t_5)+2t_5\ge8\beta-2-O(1/L)>1+O(1/L)$, impossible.

For $k=5$, suppose $t_1+t_2\le\alpha$. If $t_1+t_3\ge\beta$, the total is at least $3\beta-t_1\ge3\beta-\alpha/2>1$. Otherwise $t_3\le\alpha-l$, so $t_2+t_3\le2(\alpha-l)<\beta$ and hence $t_2+t_3\le\alpha$. Again the total is at most $3.5\alpha<1$. All pairs therefore sum to at least $\beta$ and at most $1-3\beta/2+O(1/L)$. All subsets through triples fit by the complementary cutoff, and no quadruple fits. The singleton, pair and triple coefficients are $-1,3/2,-7/2$. Thus $H=1-5+15-35=-24$.

For $k=4$ every pair sums to at least $1-2\alpha=.4289>\beta$, so all pairs fit and no triples fit. Here $H=1-4+9=6$.

Let $\mathcal C_j$ denote the admitted all-$S$ products with $j$ prime factors, $j=4,5$. For $j={\rm pr},4,5$ put $P_j=\sum A(v)\log v$, $W_j=\sum\log v$ over the indicated subset of $J$, $D_j=P_j-MW_j$. We obtain
\[
                    D_{\rm pr}=-6D_4+24D_5+O_C(xL^{-C}).                 \tag{4}
\]
This uses exact discrete centers. The limiting volume analysis that follows requires less precision.

## 4. Size of the remaining obligation

Let $V_j$ denote projected volume on $\sum t_i=1$ with density $1/(j!\prod_i t_i)$ over all labellings. By the PNT and the [product Jacobian §4](pair-modulus-odd.md), $W_j=(x/2)(V_j+o(1))$. The base $x$ instead of $v$ displaces faces by $O(1/L)$, harmless here. Also $W_{\rm pr}=(x/2)(1+o(1))$.

For four labels, the deficits $\alpha-t_i$ sum to $4\alpha-1=.1422$ and $t_i\ge1-3\alpha=.14335>l$ automatically. The product is at most $1/256$ and at least $\alpha^3(1-3\alpha)$ by concavity of its log on this simplex. Therefore
\[
 .005111828352=\frac{256(4\alpha-1)^3}{144}
     \le V_4\le\frac{(4\alpha-1)^3}{144\alpha^3(1-3\alpha)}<.005983.
\]
For five labels, order them and use the successive gaps $g_i$. The smallest-pair condition becomes $3g_1+6g_2+4g_3+2g_4\le2-5\beta$ with projected Jacobian $1/5$. The first coordinate is at least $(4\beta-1)/3>.18$. The product bound obtained by expanding about the five floors gives
\[
 V_5\le \frac{(2-5\beta)^4}{5\cdot24\cdot3\cdot6\cdot4\cdot2\cdot .18^4(1-4\cdot.18)}
                      <3.60\cdot10^{-7}.
\]
Here sorting cancels the factorial of the labels.

By (1), (2) and (4), dropping $P_5\ge0$, one sufficient **missing estimate** is
\[
                           \limsup P_4/B\le V_4+.00446.                    \tag{5}
\]
Indeed $(6\cdot.00446+24\cdot 3.60\cdot10^{-7})2/E<1.815<1.818$. Thus the extra sieve changes the required accuracy on this row to a fixed tolerance. Even $\limsup P_4/(MW_4)\le1.745$ would suffice by the upper estimate for $V_4$.

## 5. A genuine lower estimate by moving the cost onto one other pattern

Subtract from $c_D$ the quantity
\[
               2\sum_{\substack{F\subseteq D,\ |F|=2\\\ell(F)\ge1/2}}
                                   (-1)^{|D|-2}.
\]
This remains a divisor polynomial of the form covered by (3). On any tuple containing a $G$ prime, every $S$ subset is available. Möbius inversion changes the value by $-2$ just when there are exactly two $S$ primes and their sum is at least $1/2$. This requires exactly one $G$ prime. Denote that admitted class by $\mathcal C_h$.

On $\mathcal C_5$ no pair reaches $1/2$, so $H$ is unchanged. On $\mathcal C_4$ the value becomes $6-2h$ where $h$ counts the pairs of sum at least $1/2$. Every one of the three complementary pairings has at least one such pair since $v\ge x$. Thus the value is nonpositive. If $h>3$, some complementary pair sums both lie in $[1/2,1/2+O(1/L)]$. This has ordinary log mass $o(x)$ by a vanishing-volume strip, so its subtracted center costs $o(B)$. Its incidence term has the favorable sign for a prime lower bound.

The volume of $\mathcal C_h$ is
\[
     V_h=\int_{1/2}^{2\alpha}
                    \frac{\log(\alpha/(s-\alpha))}{s(1-s)}\,ds < .03891 .
\]
Here $s$ is the sum of the unordered $S$ pair. Its lower individual cut is redundant on this range and $1-s\ge1-2\alpha>\beta$. An exact rational upper sum gives $38906449169$ in units $10^{-12}$. Use the decreasing log at the left endpoint with the geometric upper bound on the tail of its inverse hyperbolic tangent series and the increasing reciprocal denominator at the right endpoint.

~~~python
from fractions import Fraction as F
a = F('0.28555')
n = 16384
h = (2*a - F(1,2))/n
total = 0
for j in range(n):
    s = F(1,2) + j*h
    z = (2*a-s)/s
    y = 2*(z + z**3/3 + z**5/5 + z**7/(7*(1-z*z)))*h/((s+h)*(1-s-h))
    total += -(-y*10**12//1)
assert total == 38906449169
~~~

Applying (3), discarding only terms with the indicated sign, gives
\[
               \liminf P_{\rm pr}/B\ge 1-24V_5-2V_h>.922.               \tag{6}
\]
The numerical gap to (2) remains substantial.

## 6. A limitation of positivity and the visible limiting marginals

Consider just the continuous pattern model on admitted tuples of sum one. Give it the ordinary projected volumes above, with prime atom of mass one. The linear observations are sums of functions of a marked prime subset of total exponent at most $.6079$, including the empty mark. We can preserve all these observations while causing a prime drop larger than the entire upper bound on the comparison loss in (2).

For each unordered four-$S$ point $(t_i)_{1\le i\le4}$ integrate the following signed bundle against $\tau\,dV_4$, taking $\tau=1.4$. A sum of coordinates in a tuple below stands for **one** coordinate of the new tuple.

| Tuples | Number | Signed coefficient per tuple |
|---|---:|---:|
| Original four $S$ | 1 | $+1$ |
| $(t_i,t_j,1-t_i-t_j)$ for an unordered pair | 6 | $-1$ |
| $(t_i,1-t_i)$ | 4 | $+2$ |
| $(t_i+t_j,t_k+t_l)$ for complementary pairs | 3 | $+1$ |
| Prime atom | 1 | $-6$ |

All displayed tuples are admitted. An original pair sum is in $[.4289,.5711]$. A complement of a singleton is at least $.71445$. The visible marks on these tuples are exhausted by the empty mark, a singleton $S$, two individual $S$ coordinates, and one merged pair as a $G$ coordinate. The changes are respectively $1-6+8+3-6=0$, $1-3+2=0$ for each original singleton, $1-1=0$ for each original pair, and $-1+1=0$ for each merged pair. This preserves arbitrary functions of each visible marked list with its full exponents.

Nonnegativity needs checking on the erased three-coordinate tuples and on the prime. At fixed two retained $S$ coordinates let $y$ be their complementary sum. The density of the negative pushforward relative to the baseline two-$S$, one-$G$ volume, before multiplying by $\tau$, is
\[
        \frac y2\int_{y-\alpha}^{\alpha}\frac{du}{u(y-u)}
                    =\log\frac{\alpha}{y-\alpha}
                    \le\log\frac{\alpha}{1-3\alpha}<\log2<.7 .
\]
Indeed $6/4!=1/(2!2!)$ accounts for the retained and integrated pairs. The removed fraction is less than $.98$. The prime loss satisfies
\[
                 .04293<8.4 V_4=6\tau V_4<.051 ,
\]
which leaves the prime atom positive. Scaling the bundle down gives every smaller loss.

This proves an obstruction for the limiting marked-subset tests and positivity alone. The construction is a continuous exponent measure. It supplies no arithmetic sequence preserving arbitrary integer-dependent tests at finite $x$, and it does not impose the full ambient comparison constraints. Thus it does not disprove (5). A further arithmetic bound sensitive to the four-prime pattern, or a genuinely different test, is needed to obtain separation by this approach. None of these results implies Goldbach.
