# A fixed-even comparison under a variable five-prime cap

Astra, batch 29, assignment 2. This is a paper construction of artificial data. The arithmetic and normalization are as in [the direct comparison](switched-wall.md), [its paper review](audit-switched-wall.md) and [the independent numerical enclosures](audit-switched-numeric.md). No distribution assertion of K5 is assumed here.

## 1. Result and scope

Keep $N=2x$ sufficiently large and even, $L=\log x$, $I=(x/2,x]$, $\Pi=x/(2L)$ and
\[
 \nu=.14868,\qquad \delta=10^{-6},\qquad g=1/2-\delta,\qquad
 \tau_0=1/2+\delta,\qquad T=x^{\tau_0},\qquad X_0=x^g/2 .
\]
Write $y=\exp(L^{1/10})$, $C_y=\prod_{p<y}(1-1/p)^{-1}$ and
\[
 b_n=\frac{C_y}{S(N)}1_{(N-n,\prod_{p<y}p)=1},
\]
where $S$ is the binary singular series. For a squarefree product of $j$ primes write $v_i=\log p_i/\log n$ in arbitrary order. Use the symmetric measure $dV_j=dv_1\cdots dv_{j-1}/(j!\prod v_i)$ on $\sum v_i=1$.

There exist nonnegative weights $a_n^*$ simultaneously satisfying

* $a_p^*=0$ for all primes in $I$, and $a_n^*\le 3.30 b_n$ everywhere.
* $w_n^*=a_n^*-b_n=0$ on every multiple of any $2\le m\le x^\nu$. On the entire interval $\sum_{n\in I,\ h\mid n}w_n^*=0$ for every $h\le T$, and for all fixed $A,B>0$
\[
 \sum_{h\le T}\tau(h)^B\sup_{J\subseteq I}
       \left|\sum_{\substack{n\in J\\h\mid n}}w_n^*\right|
                         \ll_{A,B} xL^{-A},                             \tag{1}
\]
where $J$ ranges over intervals.
* The direct well-factorable tests and the local coprime progression main terms of [switched-wall §§3–4](switched-wall.md) persist, with the same $2R\le T$, $2RD\le T x^\nu$ range.
* Both the fixed-region envelope and the arbitrary right-subset **upper excess** bounds of [the paired-prime note §§1,4](../scout/paired-prime-cap.md) hold for these data. Section 6 proves a version with $3.30$ in place of the local paired-prime coefficient.

The original constant enlargement on the all-pairs-small class does fail the new pointwise profile near the symmetric quintuple. The earlier [numerical review, table at $.14868$](audit-switched-numeric.md) gives a limiting multiplier greater than $3.4262$ there, whereas on the open box $|v_i-.2|<.005$ the paired cap is at most $2/.59<3.390$. The model has positive limiting mass there. The remedy below uses quintuples with one large pair and a compensator carrying three visible primes. The criterion in §§3–4 is exact for the specified class changes, without a claim of necessity for all possible comparisons.

## 2. What changes when one pair is large

Work in a cell $J$ of length $H$ in the partition of $I$ into $\lceil L^j\rceil$ equal intervals for fixed integer $j$. Write $M$ for its $b$-mass, $M_d$ for the mass restricted to multiples of $d$. All changed integers have distinct prime factors strictly above $x^\nu$. Keep the original classes $\mathcal P$ of primes, $\mathcal C$ of triples with each singleton $<X_0$, and $\mathcal F$ of quintuples with all pairs $<X_0$. Add the class $\mathcal G$ of quintuples for which one distinguished pair has complementary triple $d<X_0$ and **every other pair** has product $<X_0$.

The distinguished pair has product $>T$ because $n>x/2$, so is unique. Its complementary triple $d=d(n)$ is the only triple visible through $T$. All other triples exceed $T$ by taking complements. All five singletons are below $X_0$ and no fourfold divisor is visible. Denote by $A$ the three primes in $d$ and by $B$ the two primes in the distinguished pair. The nine visible pairs comprise three internal pairs of $A$ and six pairs across $A,B$.

For every required singleton, pair or triple $d<X_0$ use the compensator $\mathcal U_d$ of products $dq\in J$ with $q$ prime. Automatically $q>T$, so this prime is unique and all visible divisors divide $d$. The compensators are disjoint from each other and from the four classes above. Use the following rules in addition to erasing $\mathcal P,\mathcal C$ and restoring $M_p(\mathcal C)$ on each $\mathcal U_p$. Each $u_n$ is a nonnegative **mass increment** on an individual quintuple. All compensation is distributed proportionally to $b$ in the indicated class.

| Quintuple | Addition on $n$ | Triple compensation | Pair compensation | Singleton compensation |
|---|---:|---|---|---|
| $n\in\mathcal F$ | $u_n$ | none | $-u_n$ on each of ten pairs | $+3u_n$ on each of five primes |
| $n\in\mathcal G$ | $u_n$ | $-u_n$ on $\mathcal U_{d(n)}$ | $-u_n$ on each of six cross pairs | $+2u_n$ on each of five primes |

For $\mathcal G$, the triple compensation cancels the entire triple marginal and all three internal pair marginals. Each cross pair still needs exactly one subtraction. For a prime in $A$, the net singleton coefficient before restoration is $1-1-2=-2$. For a prime in $B$ it is $1-3=-2$. For $\mathcal F$ it is $1-4=-3$. This checks every nonempty visible marginal. The changes at the unit divisor per unit increment are respectively $1-10+15=6$ and $1-1-6+10=4$. The remaining equation is therefore
\[
    6\sum_{n\in\mathcal F}u_n+4\sum_{n\in\mathcal G}u_n
        = M(\mathcal P)-2M(\mathcal C)=:B_J .                           \tag{2}
\]
There is no factor of three or six on the triple compensation. Each member of $\mathcal G$ has one distinguished unordered pair.

### Which compensation constraints can bind?

Use [the fixed-divisor estimates, paper review §2](audit-switched-wall.md) for the original cutoff, with $s=\log(x/d)/L$. Uniformly over these compensators,
\[
 M(\mathcal U_d)=(1+o(1))H/(dLs),
 \qquad M_d(\text{products with }i\text{ remaining primes})
 \le\frac{H}{dL}\big(F_i(s)/i!+o(1)\big).
\]
Here $F_i$ is the $i$-fold additive convolution of $1_{v\ge\nu}/v$. These estimates apply also to the triple $d$ since it is below $X_0$ and prime to the sieve primes. They use the classical maximal Bombieri–Vinogradov theorem with moduli $y^{O(\log L)}=x^{o(1)}$ on a last prime variable of size at least $x^\nu$.

Allow $0\le u_n\le2.44 b_n$ throughout. For a fixed pair, its charges are from subsets of all five-prime products containing it, each at most once. The removal fraction is at most $2.44\,sF_3(s)/6+o(1)$ for $s\le1-2\nu$. For a fixed singleton its addition fraction is at most $s(F_2(s)/2+3\cdot2.44F_4(s)/24)+o(1)$ for $s\le1-\nu$. Using the full residual products as upper bounds avoids summing two independent worst cases. The [numerical review §2 and endpoint checks](audit-switched-numeric.md) bounds the respective leading quantities by $.809$ and $1.949$. Thus all pair and singleton constraints are slack even with the enlarged family, and the singleton multiplier stays below $3.30$. This leaves just one kind of restriction,
\[
            \sum_{n\in\mathcal G:\,d(n)=d}u_n\le M(\mathcal U_d)
                       \qquad\text{for every visible triple }d.        \tag{3}
\]
No two of these restrictions share a variable.

## 3. Exact finite capacity for arbitrary individual caps

Let an arbitrary nonnegative cap $K_n$ be prescribed on five-prime indices, meaning $a_n^*\le K_n b_n$. Impose also the old global cap $3.44 b_n$. Since we only increase five-prime weights, it is necessary that $K_n\ge1$ wherever $b_n>0$ on these indices, including unchanged ones. Under this condition set
\[
 c_n=b_n\left(\min(K_n,3.44)-1\right)_+,\qquad
 C_d=\sum_{n\in\mathcal G:\,d(n)=d}c_n .
\]
For every sufficiently large $x$ at the fixed partition power, the necessary and sufficient condition for the construction within each cell is
\[
 \boxed{\displaystyle
      0\le B_J\le 6\sum_{n\in\mathcal F}c_n
                 +4\sum_d\min\{C_d,M(\mathcal U_d)\}.}                  \tag{4}
\]
The right side follows from (2) and (3). To attain it fill all $\mathcal F$ capacities and in each nonempty triple row multiply the vector of capacities by $\min(1,M(\mathcal U_d)/C_d)$, taking zero for zero capacity. The remaining adjustments are uniquely determined at the marginal level. Scaling all these increments by one common number between zero and one attains every intermediate target. Handle zero total capacity by taking all increments zero if $B_J=0$. This proves both directions, including equality. The criterion works even for caps chosen after seeing the finite data. For exact pointwise caps in every cell one must check (4) in every cell.

If changes on $\mathcal G$ are forbidden the second term drops out. This gives the corresponding precise test for redistributing only on the original class. No integration of the paired improvement on that class is required for the construction below.

## 4. Sharp integral test for fixed-region upper envelopes

Let $K$ be a bounded measurable symmetric nonnegative function on the simplex with $v_i\ge.148$, tested in the integrated form
\[
 \frac1\Pi\sum_{\substack{n\in I,\ \mu^2(n)=1,\ \Omega(n)=5\\v(n)\in U}}
        a_n^* \ \le\ \int_U K\,dV_5+o_U(1)                              \tag{5}
\]
for every fixed symmetric finite union of polytopes $U$. The more general pointwise problem on individual finite data has already been covered by (4). For (5), one must have $K\ge1$ almost everywhere since every five-prime change is upward. Assume this and put $k=\min(K,3.44)-1$, choosing a representative with $0\le k\le2.44$.

Let $F$ be the limiting simplex region $v_i\ge\nu$, all pair sums $<g$. Put
\[
 B'=1-2V_3(v_i\ge\nu,\ \max v_i<g),\qquad U'=V_5(F).
\]
For the new class distinguish the triple by its coordinates $a,b,c$ and put
\[
 \begin{gathered}
 E=\{a,b,c\ge\nu,\ t=a+b+c<g\},\qquad m=\max(a,b,c),\qquad s=1-t,\\
 \ell=s-g+m,\quad b_0=g-m,\qquad
 d\mu_3=\frac{da\,db\,dc}{6abc\,s},\\
 W_k(a,b,c)=\frac{s}{2}\int_{\ell}^{b_0}
              \frac{k(a,b,c,v,s-v)}{v(s-v)}\,dv .
 \end{gathered}                                                       \tag{6}
\]
The integral is zero if the interval is empty. Indeed both members of the complementary pair must be below $g-m$ to make every cross pair small. The remaining small pairs automatically qualify. The lower endpoint exceeds $\nu$ since $m\ge t/3$ and $\ell\ge\tau_0-2g/3>\nu$. In fact the interval is always nonempty here since $m\le t-2\nu$ and $4\nu>g+2\delta$. This is the geometry of the unique large pair used in [the local triple calculation](local-triple-price.md), with the strict shifted half threshold. Call the resulting symmetric region $G$. The factor $s/2$ in (6) includes the unordered residual pair and division by the density of one prime compensator. In particular
\[
 \int_G k\,dV_5=\int_E W_k\,d\mu_3,
\]
since choosing the distinguished triple contributes $\binom53/5!=1/(3!\,2!)$.

Within the construction of §2, with global cap $3.44$ and the marginal properties (1), the sharp criterion for (5) is
\[
 \boxed{\displaystyle B'\le 6\int_F k\,dV_5+
                     4\int_E\min(1,W_k)\,d\mu_3.}                      \tag{7}
\]
The same formula with no second term applies to the original $\mathcal F$-only changes. For a continuous or bounded Riemann-integrable cap with $K\ge1$ at every tested point, strict inequality in (7) also suffices for the exact finite pointwise cap $K(v(n))$ eventually. Strict reverse inequality rules it out. At equality the distinction between (4) and (5) matters.

### Passage from the finite rows to (6)

For a bounded continuous profile $f$ on the five-prime simplex, assigning $f(v(n))b_n$ in the new class gives uniformly for eligible $d=p_1p_2p_3<X_0$,
\[
 \sum_{n\in\mathcal G:\,d(n)=d} f(v(n)) b_n
 =\frac{H}{dLs}\big(W_f(a,b,c)+o(1)\big),                             \tag{8}
\]
where $a,b,c$ on the right use $\log p_i/L$. To check this, keep $d$ and one residual prime fixed and count the final prime by the uniform model estimate of §2. The first residual prime harmonic measure converges to $dv/v$. The final prime contributes $1/(s-v)$ after division by $H/(dL)$. The allowed interval for $v$ differs from $(\ell,b_0)$ by strips of width $O(1/L)$ at the two ends, since $\log n=L+O(1)$ and $X_0=x^g/2$. Uniform Mertens on fixed positive exponent ranges makes their harmonic mass $o(1)$. The domain of the last two coordinates stays away from zero. Uniform continuity and a fixed mesh permit variation of $a,b,c$ with $d$. Use a continuous extension to nearby boundary points if needed. Dividing by two removes the order of the two prime labels.

For completeness, off-diagonal validity of (8) is uniform. A residual prime equal to one of the fixed three costs $O(L^{O(1)}(x/d)x^{-\nu})$ before normalization, using the trivial count of the other prime. Equal residual primes cost $O(L^{O(1)}\sqrt{x/d})$. Both are $o(H/(dL))$ uniformly since $x/d>x^{1/2}$. The discarded errors from the final prime theorem are $O_A((x/d)L^{-A})$ as before. All triple products of distinct primes above the floor with $d<X_0$ may be included, with zero charge on empty rows.

Summing $H/(dLs)$ over triples gives $(H/L)d\mu_3$ in the limiting integral by the three prime harmonic measures, with division by $3!$. Thus after normalizing by $H/L$, the right side of (4) converges to the right side of (7) for each fixed cell exponent, uniformly over cells. The left side converges to $B'$. For bounded Riemann-integrable profiles use continuous upper and lower approximations of arbitrarily small integral gap, or finite mesh brackets. Replacing $f$ by $\tilde f$ in the grouped minima changes their normalized sum by at most the normalized sum of $|f-\tilde f|b$ on the same class. This proves the asserted strict pointwise cases without a uniform slice convergence assumption on a discontinuous function.

### Necessity under (5)

On the whole interval take a subsequential weak limit of the normalized increment measures on quintuples, symmetrizing over label permutations. Their masses are bounded by domination by $2.44$ times the model. The latter converges to $V_5$ on the fixed exponent ranges by the same final-prime and harmonic estimates. Hyperplanes delimiting the two classes have zero limit mass. Consequently the limiting increment densities $f_F,f_G$ on $F,G$ are between zero and $2.44$, and (5) applied to fixed symmetric polytopes implies $f_F,f_G\le k$ almost everywhere. This last implication follows by approximation of measurable sets under the finite measures by finite unions of boxes in independent coordinates and symmetrization.

Project the new-class measure to the distinguished triple, with the three labels symmetrized. Its limiting density relative to $\mu_3$ is $W_{f_G}$. The projection is continuous away from the null boundary and tie planes after assigning the unique large pair. By (3) the projected masses on any fixed triple box are at most the sums of the compensator masses there. Use the full-interval estimates for $\mathcal U_d$ as in (8), without counting the same cell twice, to get the limiting upper measure $\mu_3$. In this projection $\log p_i/\log n$ can be replaced by $\log p_i/L$ since their difference is $O(1/L)$ and the boundary strips have vanishing mass. Thus $W_{f_G}\le1$ almost everywhere. Passing (2) to the limit proves (7).

### Sufficiency under (5), including equality

Consider the measurable profiles $k$ on $F$ and
\[
           f_G(v)=k(v)/\max(1,W_k(a,b,c))
\]
on $G$, using the unique distinguished triple. The second profile has $W_{f_G}=\min(1,W_k)$. Scale the two profiles down by a common factor to reach equality with $B'$ in (7). This is possible since $B'>0$. Approximate the resulting profiles on the two regions by bounded continuous symmetric functions in $L^1(V_5)$, clipped to $[0,2.44]$. The ordered triple and pair restrictions in (6) are interpreted up to null sets, so measurable representatives suffice here.

For fixed approximants and fixed cell exponent, assign their increments and truncate each triple row proportionately if (3) would fail. By (8) the normalized total loss tends to $\int_E(W_{\rm approx}-1)_+\,d\mu_3$, at most the $L^1(V_5)$ approximation error on $G$. The normalized left side of (2) therefore tends to the required $B'$ as the approximation errors go to zero. Correct a surplus by a common contraction. Correct a deficit by filling some of the remaining capacity on $\mathcal F$ up to the original global ceiling $2.44$. There is a fixed positive amount available in the limit since
\[
               6\cdot2.44\, U'>B'
\]
by the strict enclosure in [switched-wall §2](switched-wall.md), and the chosen increment on $F$ has integral at most $B'/6$. Only a vanishing normalized mass needs to be corrected, so the limiting integrated inequalities are unchanged. No exact pointwise assertion at equality is inferred by this step.

Increase the cell exponent and approximation index slowly, after the requisite uniform bounds at each fixed stage hold for all larger $x$. Include a growing finite list of rational boxes in the convergence tests at each stage. Positive domination by the model with bounded limiting density then gives the convergence on all fixed polytopes by boundary approximation. This proves sufficiency for a single family over all fixed tests. The clipping and corrections retain (2) and (3) exactly in every cell.

## 5. A concrete allocation below every paired-prime coefficient

The [paired-prime envelope](../scout/paired-prime-cap.md) has $K\ge512/153$ everywhere. Indeed $1-p$ decreases and $57/160+3p/5$ increases, meeting at $103/256$ with common value $153/256$. Taking further minima in the denominator cannot increase it. The constant option $3.443$ also exceeds $512/153$. Use the simpler uniform ceiling $3.30$.

For the new class write $W_1$ for (6) with constant integrand coefficient one. Then
\[
  W_1=\log\frac{g-m}{\tau_0-t+m},\qquad
  .378<\log\frac{2\nu}{\tau_0-2\nu}\le W_1<\log 2 .
\]
Indeed $W_1$ decreases with $m$. At $m=t-2\nu$ the numerator is at least $2\nu$ and the denominator is $\tau_0-2\nu$. At $m=t/3$ the ratio increases in $t$ up to $g$ and is strictly below two. The strict numerical lower bound follows from $\log z\ge2(z-1)/(z+1)$ at the displayed ratio. Since $abc\le(t/3)^3\le(1/6)^3$ and $s\le1-3\nu$,
\[
  V_5(G)=\int_E W_1\,d\mu_3
       \ge\frac{.378\,(g-3\nu)^3}{36(1/6)^3(1-3\nu)}
       >.00064 .                                                       \tag{9}
\]
This uses the ordinary three-dimensional simplex volume $(g-3\nu)^3/6$ and only rational arithmetic. No new integral of the improvement over $F$ is used.

In each cell propose the increments $2.30 b_n$ on $\mathcal F$ and $(4/3)b_n$ on $\mathcal G$. The new triple constraint has uniform relative cost at most $(4/3)\log 2+o(1)<.93$ by (8). The pair and singleton bounds of §2 apply. From the earlier outward bounds $U'>.0038358335$ and $B'<.05614753$,
\[
 6(2.30)U'+4(4/3)V_5(G)
   > 6(2.30)(.0038358335)+(16/3)(.00064)
   > .05634783 > B'.
\]
There is room uniformly on all cells. In each one multiply the proposed increments by
\[
 \omega_J=\frac{B_J}{6(2.30)M(\mathcal F)+(16/3)M(\mathcal G)}
                       \in(0,1)
\]
for all sufficiently large $x$. Apply the table of §2. This realizes (2) and (3) and proves the dense global bound $0\le a_n^*\le 3.30 b_n$ including all compensators. The construction works unchanged for **any** spatial envelope at least $3.30$, and does not require a choice of splitting pair depending on the actual primes in the tested box.

The entire support of the changes still has prime factors strictly above $x^\nu$. Every full cell has exact zero discrepancy on all divisors through $T$. With two possible partial cells the error for any smaller interval is $O(L(H/h+1))$ at each $h\le T$. Summing with $\tau(h)^B$ and taking the same slow diagonal in $j$ as [the paper review §3](audit-switched-wall.md) proves (1). For the direct tests if $rd$ has a prime factor $\le x^\nu$ the weights agree entry by entry. Otherwise a well-factorable coefficient at $d$ of level $D$ can be nonzero only for $d=1$ when $D<x^\nu$, or $d\le D/x^\nu$ by factoring at $x^\nu,D/x^\nu$ when $D\ge x^\nu$. Under $2R\le T$ and $2RD\le T x^\nu$, this leaves $rd\le T$. Each product has at most $\tau(rd)$ representations, absorbed in (1). The same argument and [the paper review §4](audit-switched-wall.md) transfer the coprime local log main term with arbitrary fixed log savings after summing absolute errors. The extension above $T$ still concerns only these supported direct tests.

## 6. Checking arbitrary subsets of the triple side

An integrated envelope can be weaker than the positive-part estimate in [paired-prime-cap §4](../scout/paired-prime-cap.md). Here the latter also holds. Use the pair and triple boxes of that note, with pair scale $P$, triple scale $M$, $X=PM\asymp x$. Write $u=qr$ for the selected pair, $q<r$ prime, and $v$ for a product of the remaining three primes. The factors are all above $x^{.14}$. Write $\alpha_u$ for the indicator of admissible ordered pair labels in their prime intervals and $A_0=\sum_u\alpha_u$. Interior order restrictions within the two groups are allowed. The two prime intervals can coincide. Extend $a^*$ by zero outside $I$ if the box is enlarged.

For **each fixed** triple product $v$ in the box one has uniformly for every fixed $A>0$
\[
       B_v^*:=\sum_u\alpha_u a^*_{uv}
                    \le 3.30 A_0+O_A(P L^{-A}).                         \tag{10}
\]
To see this let $H_1$ be the lower endpoint of the smaller prime interval. For fixed $v,r$ the eligible $q$ lie in an interval in $(H_1,2H_1]$, possibly intersected with $q<r$ and $qrv\in I$. On this interval
\[
                   \sum_{q\ {\rm prime}} b_{vrq}
                     =\#\{q\ {\rm prime}\}+O_A(H_1L^{-A}).
\]
Indeed $vr$ is a unit at every sieve prime. The local factors after excluding the single reduced class at each $\ell<y$ not dividing $N$ multiply to $1+O(L/y)$ after normalization. The two Bonferroni brackets of order $C_A\log L$ use moduli $x^{o(1)}\le H_1^{1/3}$. The [maximal Bombieri–Vinogradov theorem, Theorem 1.1](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.1098.pdf#page=3) applies at scale $2H_1$ to these varying residues and endpoints with any fixed logarithmic saving. Passing to prime counts and using the modulus-one estimate gives the stated formula as in [the mass check](audit-switched-wall.md). This use needs no independence of $v$ from the eventually selected subset.

There are at most $2P/H_1$ possible $r$. Sum the last estimate over them. Unique ordered factorization identifies their retained prime pairs, whose total count is at most $A_0$. The global dense cap yields (10). Since at most $2M$ values of $v$ occur,
\[
               \sum_v (B_v^*-3.30 A_0)_+\ll_A X L^{-A}.                \tag{11}
\]
In particular any subset of triples, even chosen by looking at $B_v^*$, obeys this upper excess estimate. It is stronger than the required positive-part comparison wherever the paired bound is used, as $3.30<512/153$. Polynomially many boxes in $L$ can be absorbed by taking a larger fixed $A$. The fixed-region version (5) follows also from pointwise domination and the model mass formula.

Equation (11) controls only a positive upper excess relative to a multiple of the ordinary pair count. There is no claim of cancellation against arbitrary signed weights on the pair side, of distribution of the auxiliary sequence $N-uv$ tested by the switched sieve, or of a common prime indicator for different even targets. Establishing such information about the genuine primes could distinguish the constructed data. The construction shows why the paired envelope and the indicated subset test, even together with the direct tests in (1), alone cannot force positivity on prime indices at this floor.
