# A two-profile alternative to subtracting an endpoint prime pair

**A pointwise lemma and a limitation of one transfer to 166.**
No new bound on prime gaps. The obstruction below concerns a family
of lower-bound certificates, **not** all scores or all possible lifts.

## 1. Exact arithmetic rule

Use the 37-tuple of [audit168](audit168.md). Under absence of any pair
at distance at most 166, its number $s$ of prime hits is at most one
unless precisely its endpoints 0 and 168 hit. Write $r$ for the number
of hits on the 35 interior offsets. For any two real divisor sums
$A(n),B(n)$ satisfying $|B(n)|\ge|A(n)|$ on double endpoint hits,
\[
                  A(n)^2(s-1)+B(n)^2(r-1)\le0.                    \tag{1}
\]
Indeed in the exceptional case the left side is $A(n)^2-B(n)^2$,
and otherwise both terms are nonpositive. Thus for a positive total
it suffices to pay only the **ordinary mass minus the interior prime
credit** for the second root, not its entire ordinary mass. This
identity needs no sieve or equidistribution input.

For the extension-by-erasure implementation require equality of both
discrete marginals on deleting the two endpoints. On prime hits each
endpoint-local numerator $1-p1_{p\mid n+h}$ equals 1, since the root
primes are smaller than $n+h$; hence this suffices. One can also impose
the equality as a finite-grid constraint: in the independent-label
construction of [erase-null §1](erase-null.md), add a correction to
$A$ whose cell sums vanish jointly over the two endpoint indices,
for each fixed interior cell. Rescale the two endpoint cell masses
as there. Repeated primes between distinct coordinates are allowed
in this correction. Then $B-A$ vanishes on double endpoint hits.
Only the vanishing is asserted here, not an interior prime estimate
for such a correction. If a geometric equality is used instead, its
arithmetic realization needs separate justification.

## 2. A necessary condition on a harmonic payment

Take $A$ to be either of the two frozen profiles in [audit168](audit168.md),
and normalize its ordinary harmonic mass to 1. Work in physical lengths:
use the measure $\rho\,d\nu_1$ per coordinate, $\rho=.296$, and divide
the old arrays by $\sqrt{I(A)}\rho^{37/2}$ before making this change.
A coordinate's total in this measure has Lebesgue density 1 up to
$\rho$, with conditional probabilities on fragments (H10:7–20 of
the [pinned source](https://hexagonmath.org/src/2612.01611v1)).
The squared norm of the physical double integral of $A$ is the old
$\rho^2\|E_1E_{37}A\|^2/I(A)$. By audit168 it is at least
$e=.0005781775$.

For the following test require $B$ to have full physical radius at most
$\rho$ and the same double integral as $A$. Denote the endpoint profiles
by $u,v$, their combined physical size by $t$, and put $b=B(u,\cdot,v)$
in the 35 remaining slots. Write
\[
 I_{uv}=\|b\|^2,\qquad J_{uv}=\sum_{j=1}^{35}\Big\|\int b\,d\mu_j\Big\|^2,
 \quad d\mu_j=\rho\,d\nu_1 .
\]
Then
\[
 J_{uv}\le \alpha(\rho-t) I_{uv},\qquad
            \alpha=35\log(35)/34<3.66 .                           \tag{2}
\]
Here is the short proof for arbitrary signed fragment dependence.
Fix the other 34 coordinates, and let $w$ be the residual length
$\rho-t$ minus their total. For $w>0$ apply Cauchy with multiplier
$w+34z_j$, where $z_j$ is the coordinate total. Its reciprocal
integrates to $\log(35)/34$ on $[0,w]$. At a point of total $S$
across the 35 slots these multipliers sum to
$35(\rho-t-S)+35S$. Integrating gives (2); at zero residual length
the slot integral vanishes.

Suppose a proposed interior credit has lower-bound value no greater
than
\[
       \int \min\{J_{uv}, (1-\delta)I_{uv}\}\,d\mu(u)d\mu(v),
       \qquad\delta=.00022.                                       \tag{3}
\]
This includes any slice-by-slice payment never exceeding geometric
credit and never exceeding the score .99978 on the slices
$t<.022837$; the second cap elsewhere is automatic by (2).
Such a method cannot obtain 166 from (1) by combining just this
lower bound with either of the two final printed guarantees
of the preprint. No assumption that (3) itself is an arithmetic
lower or upper bound is made.

In fact, set $a=3.66$, $g=\rho-1/a$, $t_0=g+\delta/a$. The debit
for (3) is at least the integral of $I_{uv}$ against
$D(t)=\max(\delta,a(t-g))$. Weighted Cauchy over the endpoint pair,
extending the pair integral to the full triangle $t\le\rho$, gives
\[
   e\le\Big(\int D(t) I_{uv}\,d\mu(u)d\mu(v)\Big)
           \int_0^\rho \frac{t\,dt}{D(t)} .
\]
The second factor is
\[
 \frac{t_0^2}{2\delta}+\frac{\rho-t_0}{a}
                    +\frac{g}{a}\log(1/\delta)<1.3123.
\]
Thus the debit exceeds $.00044058$, already greater than the largest
quoted guaranteed surplus $.00043690624622275$ of the two methods.
The exact arithmetic in [endpoint-compensation.py](endpoint-compensation.py)
uses lower Taylor sums for exponentials to verify the logarithm
bounds. No score optimization is necessary for this obstruction.

One could enlarge the second support, alter the first root, improve
the first guaranteed score, or use a payment not satisfying (3).
In particular, a genuinely joint estimate using nondiagonal endpoint
terms is **not** ruled out. A low-cost slice-by-slice solution in the
stated range would already require a very efficient 35-shift comparison
on some small-endpoint slice. This explains why (1) alone is not a
shortcut from the newly announced 168.
