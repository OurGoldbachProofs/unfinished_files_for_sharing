# Variable five-prime caps, audit of the finite and limiting tests

12 December 2026. Reviewer nt_scout. Audit 56, first assignment. All three frozen hashes matched, in particular [the reviewed draft](variable-cap-wall.md), SHA-256 82e99da37497292c35352d8bc5ba129bfe539dc20c568aae2a073a42be9be951. I use [the direct construction](switched-wall.md), [its mass proof](audit-switched-wall.md) and [the existing numerical enclosures](audit-switched-numeric.md) for the previously established cutoff. The concrete $3.30$ allocation and the right-subset excess estimate are assigned separately. No assertion of prime distribution from the K5 preprint is needed for this criterion.

**Verdict.** The necessary and sufficient conditions (4) and (7) hold for the specified upward changes and compensators. This includes equality in the finite test and equality for the integrated envelope, with different meanings. The pointwise conclusion from (7) alone uses a strict gap and the stated regularity. I would specify a bounded continuous **symmetric** $f$ in (8), or take its permutation average first. On unordered tuples an arbitrary nonsymmetric test, such as the fourth coordinate, depends on the labeling and cannot simply be divided by two after summing ordered residual primes. Every use in this proof permits symmetric profiles. The symmetric measurability and finite pointwise qualifications are made explicit below. Section 4 gives an alternative direct proof of necessity by testing triple subsets.

## 1. Visible divisors and compensation

Let $I=(x/2,x]$, $X_0=x^g/2$ and $T=x^{1-g}$, where $g=1/2-10^{-6}$. Then $X_0 T=x/2$, so the complement in $n\in I$ of any divisor below $X_0$ is strictly above $T$. All changed indices are squarefree with every prime factor above $x^\nu$, $\nu=.14868$. A visible divisor means one of size at most $T$. The classifications below concern nonunit divisors.

* In the prime class $\mathcal P$ none are visible. For a triple in $\mathcal C$ precisely its three singletons are visible. For a quintuple in $\mathcal F$ the five singletons and ten pairs are visible.
* In $\mathcal G$ the distinguished pair has product above $T$. Every other pair is below $X_0$ by definition. Each singleton belongs to some such small pair, so every singleton is below $X_0$ and every fourfold product is above $T$. By complementation the one visible triple is exactly $d(n)$, the complement of the distinguished pair. Its three constituent primes form group $A$. The two remaining primes form group $B$. Of the nine visible pairs three lie inside $A$ and six cross from $A$ to $B$.
* On $\mathcal U_d$, $dq\in I$ with $q$ prime and $d<X_0$ a prescribed singleton, pair or triple. Then $q>T>\sqrt{x}$ and all visible divisors divide $d$. There is at most one prime above $T$ in the product, hence $d$ is recovered uniquely. The compensators are disjoint from each other and from the four principal classes. In particular a three-prime compensator has one large singleton and cannot be in $\mathcal C$. The triple compensator creates a four-prime product, so it is outside all five-prime cap constraints.

Write $M$ for the model mass in a cell $J$ and $u_n$ for the individual nonnegative increment. Erasing $\mathcal C$ and restoring its singleton marginals on the corresponding $\mathcal U_p$ has unit effect $+2M(\mathcal C)$. Erasing $\mathcal P$ has unit effect $-M(\mathcal P)$. Each $\mathcal F$ increment charges the ten pair compensators by minus one each and restores three on each singleton, so the nonunit visible discrepancy vanishes and the unit effect is $1-10+15=6$.

For a $\mathcal G$ increment, removing one copy from the compensator of $d(n)$ settles the whole triple discrepancy and the three internal pairs. The six crossing pairs require one removal each. The singleton discrepancy before restoration is $1-1-2=-2$ on $A$ and $1-3=-2$ on $B$. Restore two per singleton. This gives unit effect $1-1-6+10=4$. All coefficients here are per unit increment. When a compensator receives several charges they add linearly. A squareful divisor never sees a changed index. Thus the complete remaining equality is
\[
 6\sum_{\mathcal F}u_n+4\sum_{\mathcal G}u_n
   =M(\mathcal P)-2M(\mathcal C)=B_J.
\]
This also follows by descending through the triple, pair, singleton and unit equations, giving uniqueness of the required compensator totals.

## 2. Slack constraints and the exact finite test

Fix the partition power $j$ and write $H$ for a cell length. The argument of [the direct mass review §2](audit-switched-wall.md) only needs $d<X_0$ and the absence of small prime factors in the prescribed product. The count of prescribed factors does not enter the last-prime inclusion-exclusion. Hence for a triple as well as a singleton or pair, with $s=\log(x/d)/L$,
\[
 M(\mathcal U_d)=(1+o(1))H/(dLs)
\]
uniformly over the cells, eligible $d$ and even targets. It is positive for all sufficiently large $x$. For $i$ residual primes the corresponding upper bound is $H(F_i(s)/i!+o(1))/(dL)$, by the ordered residual count on this squarefree support.

For a fixed pair, charge only once for each incident $\mathcal F$ quintuple or incident cross pair in a $\mathcal G$ quintuple. These are disjoint subfamilies of all five-prime products containing the pair. For a singleton, the quintuple additions have multiplier at most three and the removed $\mathcal C$ mass is restored once. Thus, uniformly in $0\le u_n\le2.44b_n$, the pair removal fraction and singleton addition fraction are bounded respectively by
\[
  2.44s F_3(s)/6+o(1),\qquad
  s\left(F_2(s)/2+3\cdot2.44 F_4(s)/24\right)+o(1).
\]
The endpoint enclosures in [the prior numerical review §2](audit-switched-numeric.md) cover the full $2.44$ at $\nu=.14868$, with leading terms below $.809$ and $1.949$. Therefore all pairs stay nonnegative and all singleton multipliers are below $3.30$ for sufficiently large $x$. The only remaining compensator restrictions are
\[
    \sum_{\mathcal G_d}u_n\le M(\mathcal U_d),\qquad
    \mathcal G_d=\{n\in\mathcal G:d(n)=d\}.
\]
The sets $\mathcal G_d$ are disjoint. The bounds and the threshold in $x$ are independent of the chosen caps.

For the finite problem under global ceiling $3.44b_n$, require $K_n\ge1$ on **all** capped five-prime indices with $b_n>0$, including unchanged ones. A cap below one on an index with $b_n=0$ is harmless since that index stays at zero. On the changed five-prime classes put $c_n=b_n(\min(K_n,3.44)-1)_+$ and $C_d=\sum_{\mathcal G_d}c_n$. The attainable unit mass is exactly the closed interval with endpoints
\[
 0,\quad 6\sum_{\mathcal F}c_n+4\sum_d\min(C_d,M(\mathcal U_d)).
\]
Necessity follows by the row inequalities. For the upper endpoint fill $\mathcal F$ and set $u_n=c_n\min(1,M(\mathcal U_d)/C_d)$ on rows with $C_d>0$. Empty or zero-capacity rows contribute zero. Each intermediate value follows by common scaling of the quintuple increments and their associated compensations. The fixed removal of $\mathcal P,\mathcal C$ and restoration of the latter's singleton marginals stay unchanged. A zero upper endpoint is feasible exactly when $B_J=0$. A negative $B_J$ cannot be reached. This proves (4) also for data-dependent caps. Forbidding changes on $\mathcal G$ removes its entire term. The finite construction is cellwise, so every cell must pass.


## 3. Transition to residual pair integrals

For the labeled triple $a,b,c\ge\nu$ with $t=a+b+c<g$, write $s=1-t$, $m=\max(a,b,c)$. The complementary pair has mass $s>1-g$ and its two entries $v,s-v$ must both be below $g-m$. This is exactly
\[
 \ell=s-g+m<v<b_0=g-m.
\]
The three internal pairs have sums below $t<g$. Moreover $\ell-m=s-g>2\delta$ and
\[
 b_0-\ell=t-2m-2\delta\ge4\nu-t-2\delta>4\nu-g-2\delta=.094719.
\]
Thus both residual coordinates lie strictly above the floor and the pair is unique. Summing the ten possible choices of distinguished triple in the five-labeled simplex gives $10/120=1/(6\cdot2)$. With $d\mu_3=da\,db\,dc/(6abc\,s)$ the projected profile is
\[
 W_f(a,b,c)=\frac{s}{2}\int_\ell^{b_0}\frac{f(a,b,c,v,s-v)}{v(s-v)}\,dv.
\]
In particular $\int_E W_f\,d\mu_3=\int_G f\,dV_5$. For bounded measurable symmetric profiles take bounded symmetric Borel representatives. Fubini shows that changes on a $V_5$-null set only affect a $\mu_3$-null family of slices.

To verify (8) take the triple's exponents relative to $L=\log x$ at fixed $d$ and keep a first residual prime $q=x^v$. The restrictions on $q$ and the last prime, including the factor $1/2$ in $X_0$, differ from the limiting interval by strips of width $O(1/L)$. Off these strips the whole last-prime cell is available. The direct mass estimate at multiplier $dq$ gives main term $H/[dqL(s-v)]$ with relative error $O(1/L)$ and an additional $O_A(xL^{-A}/(dq))$ from prime distribution. End strips are bounded by the upper form of that estimate. The last prime scale is bounded below by a fixed positive power of $x$, as are the first residual prime and all three prescribed factors. Summing $1/q$ over the strips gives $o(1)$ uniformly by Mertens. On the rest it converges to $dv/v$, uniformly for the varying endpoints and profiles in this bounded equicontinuous family by fixed mesh approximation. Replacing the argument of a fixed continuous symmetric $f$ by the limiting tuple costs $o(1)$ in the normalized estimate by uniform continuity. The summed distribution error is $O_A((x/d)L^{-A})=o(H/(dL))$ for fixed $j$ and sufficiently large $A$.

The repeated residual prime costs $O(L^{O(1)}\sqrt{x/d})$ and repetition with a prescribed prime costs at most $O(L^{O(1)}(x/d)x^{-\nu})$, uniformly negligible since $x/d>2T$. Divide by two for the two orders of a distinct pair. This proves
\[
 \sum_{\mathcal G_d} f(v(n))b_n
       =\frac{H}{dLs}\bigl(W_f(a,b,c)+o(1)\bigr).
\]
Unordered prime triples have harmonic factor $1/6$. Summing the last normalization with weight $1/(ds)$ therefore gives the measure $\mu_3$ after division by $H/L$. All boundary perturbations from $\log n$ versus $L$ are negligible under the bounded limiting densities. In particular for a continuous nonnegative $k$ the grouped minima in (4) converge to $\int_E\min(1,W_k)\,d\mu_3$, uniformly in the cells at each fixed exponent. There is no extra factorial on the compensation.

For bounded Riemann-integrable $k$, the absolute change in the row-minimum sum caused by replacing $k$ with a continuous approximation $\tilde k$ is at most $\sum_{\mathcal G}|k-\tilde k|b_n$. The latter normalized sum tends to $\int_G |k-\tilde k|\,dV_5$ by the fixed mesh model estimate since the integrand is Riemann-integrable. The limiting row integral is Lipschitz with the same bound by Fubini. The $\mathcal F$ term is simpler. This argument proves the strict-gap finite pointwise conclusions without requiring convergence along every discontinuous slice. On the tested domain the condition $K\ge1$ must hold at each point where a finite positive model mass is to be capped. Outside the domain of (5) leave the five-prime indices untouched or require any separately imposed caps there to pass this same elementary condition.

## 4. Necessity and an equivalent family of triple-subset tests

The draft's weak-limit proof works by symmetrizing the five labels, using domination by $2.44$ times the convergent model, and projecting the unique distinguished triple off null faces. The projected full-interval compensator measure dominates the projected increment measure because each triple row is charged once per cell and the cells partition $I$. Its limit is $\mu_3$. In particular $W_{f_G}\le1$ almost everywhere, whereas $f_G\le k$ only gives $W_{f_G}\le W_k$. Both inequalities matter.

There is also a direct proof avoiding any subsequence. At the finite level the row term equals
\[
 \sum_d\min(C_d,M(\mathcal U_d))
 =\min_{\mathcal D}\left(\sum_{d\in\mathcal D}M(\mathcal U_d)
                 +\sum_{\substack{n\in\mathcal G\\d(n)\notin\mathcal D}} c_n\right).
\]
Indeed put $d$ into $\mathcal D$ exactly when the first charge is smaller, breaking ties freely.

In the integrated setting the baseline has limiting measure $V_5$ on the full tested simplex. All quintuple increments are nonnegative. Testing symmetric polytopes in (5) and approximating invariant measurable sets by such tests therefore forces $K\ge1$ almost everywhere. With $k=\min(K,3.44)-1$, the limsup of normalized increments on any fixed symmetric polytope union $U$ is at most $\int_U k\,dV_5$. To see the minimum inside the integral, split $U$ by a fixed symmetric polytope approximation to $\{K\le3.44\}$, use (5) on that part after subtracting the baseline, and use the dense cap on the remainder. Then shrink the approximation error. All faces are null by global model domination, so open, closed and complementary pieces are interchangeable. Such approximations follow from regularity of the finite absolutely continuous measure and finite symmetrization.

For any fixed symmetric finite union $A$ of triple polytopes in $E$, add the exact unit identities over all cells. Charge the rows in $A$ to their compensators and bound $\mathcal F$ and the remaining $\mathcal G$ increments by the preceding limsup. The preimage of $A$ in $G$ is a finite union of polytopes obtained by selecting the ten possible triples. Membership tested with $\log p/L$ instead of $\log p/\log n$ differs only on vanishing strips. The compensator sum over all cells is a single full-interval mass for each $d$. Hence
\[
 B'\le 6\int_F k\,dV_5
       +4\left(\mu_3(A)+\int_{G:\ d\notin A}k\,dV_5\right),
\]
where $d$ in the last integral denotes the distinguished triple of coordinates. The infimum over these tests is exactly the right side of (7), since
\[
 \inf_A\left\{\mu_3(A)+\int_{E\setminus A}W_k\,d\mu_3\right\}
   =\int_E\min(1,W_k)\,d\mu_3.
\]
For measurable tests the minimizer is $A_*=\{W_k>1\}$ up to ties. Approximate it by symmetric finite polytope unions in the finite measure $(1+W_k)\mu_3$ to obtain the same infimum. Thus fixed triple-region tests suffice for necessity even for a bounded measurable spatial envelope. This is a criterion for the specified artificial allocation, with no assumption that the genuine prime sequence satisfies these row inequalities.


## 5. Sufficiency, equality and one family of weights

Suppose (7) holds and $K\ge1$ almost everywhere. Choose a representative $0\le k\le2.44$. Define the target increment profiles on $F$ and $G$ as $k$ and $k/\max(1,W_k(d))$ respectively. The second denominator is constant along the residual pair slice, so the projected density is $\min(1,W_k)$. Scale both by the same factor in $(0,1]$ to reach the required unit mass $B'>0$. This construction also covers the $F$-only case by omitting $G$. If the total available mass is zero then (7) already fails.

Approximate each scaled profile on its region by continuous symmetric profiles on the whole compact tested simplex in $L^1(V_5)$, with values clipped to $[0,2.44]$. Extend by zero before approximation and average over the finite group to preserve symmetry. For a fixed approximation and fixed partition exponent, uniformly on cells, clipping the proposed increments within each triple row at its compensator mass loses normalized quintuple mass tending to
\[
 \int_E (W_{\rm approx}-1)_+\,d\mu_3
 \le \int_G |f_{\rm approx}-f_{\rm target}|\,dV_5.
\]
Indeed the target projection is at most one and the integral transform is positive. Thus, after weighting the two terms by six and four, the cell discrepancy from $B_J$ divided by $H/L$ tends to zero along an appropriate diagonal. A surplus can be contracted since $B_J>0$ eventually. A deficit can be filled in $\mathcal F$ up to the global increment ceiling $2.44$. The normalized spare unit mass there is asymptotically at least $6(2.44)U'-B'$ up to the approximation errors. Even the weaker outward bounds of the draft give
\[
 6(2.44)(.0038358335)-.05614753=.00000907244>0 .
\]
Thus this correction exists, respects all hard row constraints and changes only a vanishing normalized mass. Correcting a deficit this way could violate a local pointwise cap. The conclusion here is the integrated form (5), for which vanishing mass is harmless.

To choose one family rather than different weights for different tests, at stage $r$ take partition exponent $r$, approximation error tending to zero and the first $r$ rational boxes, including their symmetrizations. Delay that stage until all uniform fixed-stage estimates hold with errors tending to zero on every larger even target. The projected clipping loss and total correction then also tend to zero after summing over the cells because $\sum_J H/L=\Pi$. The model domination controls the boundaries and extends convergence to every fixed symmetric polytope union. Exact finite unit and row constraints hold throughout. The two partial-cell bound of [the direct review §3](audit-switched-wall.md) gives (1) for every fixed log saving on this same diagonal. At a strict Riemann-integrable pointwise gap one can instead use (4) directly at each fixed stage, then choose the partition exponent slowly in the same way.

These arguments preserve the distinction between finite pointwise conditions and a limiting integrated envelope. For example the integrated profile $K=3.44$ almost everywhere can be changed to zero on the countable symmetrized set of all finite quintuple exponent vectors without changing (5) or (7). Such a representative cannot serve as a finite pointwise cap at positive model masses. At equality the finite test remains (4) under its own hypotheses. No conclusion here makes these artificial weights into a prime indicator.
