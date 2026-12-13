# Audit 71b — common Rosser center and asymmetric layer price

12 December 2026. Independent paper and integer check of [variable-rosser](variable-rosser.md) and [asym-price.py](asym-price.py) under audit 71. All five frozen SHA-256 values matched. The two reviewed inputs have hashes 76311a89923bdaf6589707800cb55721a3f5a30ed9bb73346c43e4d94df2963e and 048526d7e82f9b00e47d5798847fc8ffc01ef8764c4bb65fe60d0bd98a5641c6, respectively.

**Verdict.** The common center, the two-sided residue calculation, the model increment and the upper price pass. The script computes the price **after** charging six units of capacity for each unit of positive increment. Before that charge the statistic has one sixth of the displayed upper bound. No further factor six is required. I was the author of [asym-four](asym-four.md) and [the earlier two-weight construction](two-weights.md). This report uses the arithmetic reduction as a separately reviewed input and checks the change in its parameters and the downstream price. It gives no independent verdict on my own reduction, the capacity lower bound or the proposed additional cost $.000919$.

## 1. Adjustable sieve weight

In [Iwaniec, *A new form of the error term in the linear sieve*, Lemma 3, formula (12), printed p. 313](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=4), the upper bound applies to the sum of the explicit upper coefficients there. The hypotheses of that lemma use condition (1) and $z\le D$. The [independent review of the previous weights §§1–2](audit-two-weights.md) checks both the fixed choice and restriction of the same array to every subset. In fact the test on odd prefixes in descending order only sees the primes in the prefix. Grouping the omitted terms at their first violating odd prefix gives a nonpositive contribution to full inclusion-exclusion, since the remaining alternating suffix sum is a zero-one indicator. This proves nonnegativity of the retained sum and equality to one on avoidance. Each coefficient has modulus at most one, and the preceding odd-prefix test forces even-length supported products below $D$ as well.

The sieve primes exclude 2. For any subset of $U$, the inverse density product on $[w,t)$ is bounded by the ordinary Mertens inverse product times
$\prod_{p\ge w,\ p>2}(1+1/(p(p-2)))=1+O(1/w)$. Thus the dimension-one constant is uniform. Here $D=x^{.027}$, $z=D^{1/2}$ and $s=2$. The [initial equations on printed p. 309](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=2) give $F(2)=e^\gamma$. Therefore $V_N\le Z\le(e^\gamma+o(1))V_N$, with the lower inequality coming from independent marks of probabilities $1/(p-1)$ on $U$. The ratio of $V_N$ to the ordinary Mertens product has local factors 2 at 2, $p/(p-1)$ at odd primes dividing $N$, and $1-1/(p-1)^2$ elsewhere below $z$. The omitted logarithmic tail is $O((1+L)/z)$, uniformly in $N$. This gives
\[
        V_N=(1+o(1))\frac{2S}{E e^\gamma L},\qquad
        Z\le(2/E+o(1))S/L.
\]
The proof uses a common upper bound for the actual coefficient sum $Z$ and the conditional ones. The comparison centers the **actual** $Z$ on both sides.

For the joint main term, mark $p$ in the $f$ coordinate with probability $1/p$ at all primes below $x^R$. At $p\in U$ give the $e$ mark the same probability and forbid their coincidence. Use independent pairs across primes. Then the monomial average is exactly $1_{(e,f)=1}/(ef)$. Conditional on the $f$ marks, the still available primes in $U$ have $e$ probability $1/(p-1)$. The conditional bound picks up $(p-1)/(p-2)$ at each deleted prime. Multiplication by the nonnegative Selberg square and expectation change the $f$ probabilities to $h(p)=1/(p-1)$ on $U$ and $1/p$ otherwise, with normalizing multiplier
\[
             C_U=\prod_{p\in U}\frac{(p-1)^2}{p(p-2)} .
\]
The square has expectation $1/G$, where $G$ sums the squarefree multiplicative coefficients $h(p)/(1-h(p))$ below $x^R$. Dividing their Dirichlet convolution by the sequence $1/n$ leaves coefficients at $p,p^2$ of size $O(p^{-2})$ uniformly, and zero at higher prime powers. Its total sum is $C_U$ and its absolute first log moment is bounded. Hence $G=C_U RL+O(1)$. This applies for $R=.065>E/2$, as the supply of all primes below the radius is then available. Combining these checks gives exactly (1) of the reviewed note, including nonnegativity. No upper estimate near one for $F(2)$ has been used.

## 2. CRT baseline and support of model changes

For each supported $q,e$ the interval for $j$ in $qej\in I$ has length $x/(2qe)$. Every prime of $q$ exceeds $y$ for sufficiently large $x$. For $p<y$ dividing $e$, $N-qej$ is automatically a unit. For other $p<y$ it has precisely one forbidden residue, including the case $p\mid N$ when this is zero. CRT gives a single forbidden intersection modulo each selected squarefree product.

Take $k=2\lceil(\log L)^2\rceil$. The even and preceding odd inclusion-exclusion bounds differ in density by at most
\[
 \frac{(\sum_{p<y}1/p)^k}{k!}
 \le \left(\frac{O(\log L)}{k}\right)^k
 \ll_A L^{-A}
\]
for every fixed $A$. Each endpoint error is $O(1)$ per term, and there are at most $y^k=x^{o(1)}$ terms per pair. There are at most $x^{.520+.027}$ pairs. The factor $C_y\ll L^{1/10}$ is admissible in both estimates. The density bracket is applied separately before summing the errors against the signed coefficients. The polynomial-weighted estimate follows by absolute summation of the errors only.

After multiplication by $C_y$ the product density is $\prod_{p\mid e,\ p<y}(1-1/p)^{-1}$. Reinstating the factors at $p\ge y$ costs relative $O(L/y)$ uniformly, so the leading term is $x/(2q\phi(e))$. The sum over $1/q$ is bounded by the cube of the harmonic prime mass between fixed powers of $x$, and $\sum_{e<D}1/\phi(e)\ll L^2$ suffices. The resulting error is $O_A(xL^{-A})$ for any fixed $A$, even with an arbitrary subfamily of the moduli in (1). This confirms the centering at $(x/2)TZ$.

For the [variable-cap changes §2](variable-cap-wall.md), all changed prime labels exceed $x^{.14868}$. A multiple of an allowed $q$ cannot be a prime, or an erased three-prime index since the latter would be $q<x/2$. Any compensator has a prime greater than $x^{.500001}$ and complementary part below $x^{.499999}/2$. That prime cannot be among the labels of $q$, so $q$ would have to divide the complementary part, which is impossible. Only nonnegative quintuple changes remain. Their complementary factors avoid $U$, hence $\Lambda(m)=1$ exactly there. Each incidence counts separately. This argument requires no approximation by the sharp roughness indicator on genuine prime data.


## 3. Cell prices and the two factors of six

Use $\Pi=x/(2L)$, $a_n=1_{N-n\ {\rm prime}}\log(N-n)/S$ on $I$, and the reviewed baseline $b_n$. Write $b$ for the upper endpoint of the small-prime band in this section only. In the cell with upper minimum exponent $\alpha$ the script has
\[
 b=\alpha+10^{-5},\quad g=1/2-\alpha/2-10^{-5},\qquad
  .14869\le\alpha\le .156.
\]
For a residual set $U'$ put $P_{U'}=\sum_{v\in U'}(\log v)A_\lambda(v)$ and $W_{U'}=\sum_{v\in U'}\log v$. By the baseline, the PNT on $J$, the signs of the four rows and the nonnegativity of $A_\lambda,Z$,
\[
 S\mathscr L_{\rm cell}(a-b_{\rm data})
   \ \le\ 6TZ W_{13}+6P_{32}+30P_{51}+90P_{70}+o(S\Pi).
\]
Here $b_{\rm data}$ means the sequence $b_n$. This is conditional on the independently audited four-row identity. Only finitely many cells are used. I bound the two terms on the right separately.

### 3.1. The $13$ term

Fix the small exponent $t$. Each of the three medium exponents must be at least $g-t$. In the limiting simplex their sum is $1-t$, so $s_0=(3g-1)/2\le t\le b$ and the available two-coordinate area is at most $(1-3g+2t)^2/2$. The product of the four exponents is bounded below by
\[
              H(t)=t(g-t)^2(1-2g+t).
\]
Indeed expanding the three factors about $g-t$ and discarding the nonnegative terms of degree at least two in their increments gives this bound. On the entire range, $g-t>.265$, $t<.157$ and $1-2g+t<.313$, so
\[
 \frac{H'(t)}{H(t)}
 =\frac1t+\frac1{1-2g+t}-\frac2{g-t}
 >\frac1{.157}+\frac1{.313}-\frac2{.265}>0 .
\]
The minimum is therefore $H(s_0)=s_0(g-s_0)^3$. Using only the individual lower bounds on the three medium factors would not by itself give this particular denominator.

For the weighted count, order the three distinct medium primes, paying their factor $3!$. Fix the small and first two medium primes with product $d$. Sum the last prime in $[x/d,3x/(2d))$ by the PNT, enlarging its interval after requiring feasibility of the three lower bounds. Since the last prime has exponent bounded away from zero, multiplying by $\log v=L+O(1)$ gives leading weight $(x/2)/(d(1-\log_x d))$ uniformly. The other three harmonic prime sums converge by Mertens to the product of logarithmic densities. The $O(1/L)$ shift of the total exponent changes the limiting polytope by boundary strips of vanishing mass. Thus
\[
 \frac{6W_{13}}{x/2}
 \le \int_{s_0}^b\frac{(1-3g+2t)^2\,dt}{2H(s_0)}+o(1)
 =\frac{(1-3g+2b)^3}{12s_0(g-s_0)^3}+o(1)
 =V_{13}+o(1).
\]
Consequently the first term divided by $S\Pi$ costs at most $(2/E)T V_{13}+o(1)$.

### 3.2. Marked triples and the three corner cuts

For an unordered triple with exponents $t_i$ put $x_i=b-t_i\ge0$, $d_*=\sum x_i$, $w=3b-g$, $\delta=1-2g-b$. In the script $\delta=10^{-5}$ exactly. The total and minimum constraints from (5) of [the arithmetic reduction](asym-four.md) imply in the limit
\[
                 d_*\le w,\qquad 2\max_i x_i-d_*\le\delta .
\]
In particular $w>\delta>0$. Begin with the simplex of volume $w^3/6$. The three forbidden corners $x_i>x_j+x_k+\delta$ are disjoint even up to all positive-measure overlaps. In one corner set $r=x_i-x_j-x_k-\delta$. Its constraint is $r+2x_j+2x_k\le w-\delta$, with nonnegative coordinates. The change to $r,x_j,x_k$ has absolute Jacobian one and the two subsequent dilations each cost a factor $1/2$. Each removed volume is $(w-\delta)^3/24$. The finite $O(1/L)$ allowance in the minimum constraint perturbs the limit by $o(1)$.

The product denominator satisfies
$\prod_i(b-x_i)\ge b^2(b-d_*)\ge b^2(g-2b)>0$ by the elementary product inequality for the three numbers $x_i/b$ in $[0,1]$. Thus harmonic summation over **unordered** marked triples gives
\[
 \frac6R\sum_{d\ {\rm marked}}\frac1d
 \le \frac{w^3/6-(w-\delta)^3/8}{R b^2(g-2b)}+o(1)
 =V_3+o(1).
\]
The ordered volume pays for the factor $3!$ in the harmonic sum. The covering inequality before the joint local estimate is $6(L+O(1))(x/2)T\Phi_N\sum_d1/d$ up to a power-saving error, where $\Phi_N$ is the left side of (1) in the reviewed note. Inserting its bound and dividing by $S\Pi$ gives $(2/E)T V_3+o(1)$.

Together the upper bound for $\mathscr L_{\rm cell}(a-b_{\rm data})/\Pi$ is $(2/E)T(V_{13}+V_3)+o(1)$. A capacity comparison charging at most six per unit of positive increment yields the script's $12/E$ multiplier. The factor six at this last step is distinct from the permutation normalizations already paid in both volume bounds.

## 4. The coarse modulus density and grid endpoints

Now use ordered exponents $a\le b\le c$ of the modulus with $s=a+b+c$. The two extra cuts $a+b\le .33330$ and $c\le .21550$ may both be dropped in this upper bound. The harmonic prime mass on the retained region has limiting density $da\,db\,ds/(ab(s-a-b))$ with absolute Jacobian one. Ignoring $(q,N)=1$ can only increase it. The labels are already ordered, so no further divisor of six applies.

At fixed $a,s$, the enlarged $b$ interval is $[a,(s-a)/2]$. Its length is $(s-3a)/2$ and $b(s-a-b)\ge a(s-2a)$ by monotonicity up to the midpoint. The integrated density is therefore bounded by
\[
             f(a,s)=\frac{s-3a}{2a^2(s-2a)}.
\]
This increases with $s$, with derivative $1/(2a(s-2a)^2)$. It decreases with $a$ since $f=(1-a/(s-2a))/(2a^2)$ and both positive factors decrease. Thus the supremum used by the code at $a_0=(m-1)/10^5$ and the right endpoint in $s$ is valid. The single interval in $s$ suffices. Its width is $.019999$ and the width in $a$ is $10^{-5}$.

The 732 cells $m=14869,\ldots,15600$ cover $(.14868,.156]$. The isolated left endpoint allowed by the statement is harmless for the limiting upper bound. A prime exponent exactly $.14868$ gives at most one prime and $O(x^{-.14868})$ total reciprocal mass after summing the other two labels. Alternatively attach the point to the first cell for this bound. All finite-grid asymptotic errors can be summed.

## 5. Recalculation with integer bounds

The frozen script ran successfully and printed the ceiling $4222383592$ in trillionths. My [separate integer check](audit-variable-rosser-int.py) does not import it. It scales exponents by $400000$ so that the lower endpoint $(3g-1)/2$ is integral in those units. It uses the combined numerator $4w^3-3(w-\delta)^3$ over 24 for the truncated cone. Each component in each cell is rounded **down** at scale $10^{20}$, then the total number of summands is added back for the upper bound. The resulting enclosures in those units are

| component | lower | upper |
|---|---:|---:|
| $13$ | 41786143151171632 | 41786143151172364 |
| triples | 380452215975564131 | 380452215975564863 |
| sum | 422238359126735763 | 422238359126737227 |

In particular the total is at most $.00422238359126737227$, strictly below $.004222384$. The numerical comparison
\[
 .0051415317-.000919-.00422238359126737227
               =.00000014810873262773>0
\]
passes. The use of the external lower threshold and of the extra $.000919$ charge remains conditional on their own justifications. This review concerns the two stated paper inputs and arithmetic only. No Lean build or external submission was made.
