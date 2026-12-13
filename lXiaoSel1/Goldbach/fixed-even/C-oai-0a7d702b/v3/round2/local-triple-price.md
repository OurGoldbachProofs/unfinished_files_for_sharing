# Pricing a triple by its largest factor rather than its product alone

12 December 2026, batch 28. This is a paper implication. We use the five-factor upper envelope $k=3.443$ of [the K5 window](../scout/k5-window.md), which takes a distribution estimate from a preprint. The [consumer check](audit-k5-window.md) and [numerical check](audit-k5-numeric.md) for that window are separate from the derivation here. We do not assume an upper bound for the final signed sum.

## 1. Statement and range

Write $x=N/2$, $L=\log x$, $\Pi=x/(2L)$ with $N$ sufficiently large and even. Keep $x/2<n\le x$, $a_n,b_n,w_n=a_n-b_n$ as in the [Möbius window](../scout/mu-window.md). Fix
\[
 \nu=.14977,\quad z=x^{\nu-2\varepsilon},\quad
 D=x^{1/2-\varepsilon},\quad Y=x^{1/2-2\varepsilon}
\]
with $\varepsilon>0$ sufficiently small and fixed. For a divisor $d$, let $d_+$ be its part supported on primes $\ge z$. Set $\lambda(d)=\mu(d)1_{d_+\le Y}$ except when $\Omega(d_+)=3$, in which case multiply this expression by $j(a,b,c)\in[2,5]$, where $a,b,c$ are the three prime logarithms divided by $L$. We specify a single symmetric piecewise constant $j$ below, fixed before the primes are tested. Put
\[
 H(n)=\sum_{d\mid n,\ d\le D}\lambda(d),\qquad
 \mathcal M=\sum_{P^-(n)<z} w_n H(n).
\]
Then, under the same input as the K5 window,
\[
       \frac{\sum_{x/2<p\le x}a_p+\mathcal M}{\Pi}
             \ge .00003573-O(\varepsilon)-o_\varepsilon(1).             \tag{1}
\]
In particular a miss forces $\mathcal M\ge .000035\Pi$ for sufficiently small fixed $\varepsilon$ and all sufficiently large $N$. A sufficient condition is an upper bound $.000034\Pi$ on this particular sum at every such potential miss. We do not have it. In (1) the left prime sum is over primes. This gives no quantitative lower bound on the prime sum without control of $\mathcal M$.

The divisor coefficient is still bounded by five, depends only on the large part apart from the Möbius factor, and is unchanged in its multiplier upon inserting a smaller prime below $z$. Thus the Type I estimate, least-prime pairing, and the general sufficient Type II test of the Möbius window apply. This does not rely on any variance estimate that requires $\nu>.15$.

## 2. Local marginal

Put $t=a+b+c$, $m=\max(a,b,c)$, $s=1-t$ on the domain $E$ given by $a,b,c\ge\nu,\ t<1/2$. Define
\[
 d\mu_3=\frac{da\,db\,dc}{6abc\,s},\quad
 A(t,m)=\log\frac{1/2-m}{1/2-t+m},\qquad
 B(t)=1+\frac{sF_2(s)}2+\frac{sF_3(s)}6 .
\]
Here $F_i$ is the ordered convolution density of the earlier window at this $\nu$. Write $C_2$ for the constant of its doubled coefficient, evaluated at the current floor. For any symmetric step rule $j=2+g$ in $E$, $0\le g\le3$, the constant on the right of (1) before rounding is bounded below by the following price functional (indeed it is exactly this functional for the specified upper envelope and deletion of negative actual terms):
\[
                     C_2+\int_E g(a,b,c)\,[kA(t,m)-B(t)]\,d\mu_3.       \tag{2}
\]
To see this, mark every triple of sum below half. Each increment $g$ reduces the rough coefficient $H$ by $g$. At four factors the original coefficient on such rows is $-1$, and at six it is $-10$. Thus no actual positive term can arise there. At five factors the old value is $6-3R$ with $R$ the number of pairs above half. The number of marked triples is exactly $R$. When $R=0$ nothing changes. For $R=1$ the positive part decreases by $g$, since $0\le g\le3$. For $R\ge2$ it remains zero. Thus at most one marked triple per row earns any actual positive-part saving, and that earning occurs precisely for $R=1$. All marked triples pay their model cost, counted with multiplicity.

After distinguishing three factors in an unordered $3+i$-fold configuration, the density for the remaining $i$ factors is $F_i(s)/i!$ and the marked triple has factor $1/6$. This follows by multiplying $1/(3+i)!$ by $\binom{3+i}3$. The three model charges are exactly the three summands in $B(t)$. For $R=1$ the pair complementary to the marked triple is the unique large pair. Each of the remaining two coordinates must be smaller than $1/2-m$. One runs from $1/2-t+m$ to $1/2-m$. The lower endpoint is above $\nu$ and the interval is nonempty because $m\le t-2\nu<t/2$. Integrating $s/(2v(s-v))$ over this interval gives $A$. This proves (2). Consequently the pointwise optimal choice **within this class and this price functional** takes $g=3$ on $kA>B$ and zero on $kA<B$. A finite union of polytopes will suffice and avoids any unproved regularity extension of the upper sieve.

## 3. A fixed step rule and a rational lower bound

Put $w=t-3\nu$, $u=(m-\nu)/w$ with $1/3\le u\le1$. At fixed $t,m$ distinguish which of the three is largest, and integrate the second coordinate from $\ell=\max(\nu,t-2m)$ to $t-m-\ell$. Ties have zero measure. The projected density becomes
\[
      \frac{w\,dt\,du}{(t-m)m(1-t)}
               \log\frac{t-m-\ell}{\ell}.
\]
Use a $256$ by $256$ equal grid in $[3\nu,1/2]\times[1/3,1]$. Grid intervals are closed on the left and open on the right, and we may define $g=0$ on all grid edges or outside $E$. A grid cell is described by linear inequalities in $t,m$, so in each sector with specified maximum it gives just a fixed polytope. For the actual $n$ the change from $\log x$ to $\log n$ moves each linear boundary by $O(1/L)$. There are finitely many fixed boundaries and the earlier box estimate on arbitrarily small fixed neighborhoods suffices. The original $O(\varepsilon)$ deleted bands still have bounded cost. No uniformity in a growing number of cells is needed.

For each cell use the following test, with the indicated integer rounding in [the certificate](local-triple-price.py). Take a lower bound for $A$ by using the upper endpoint of $u$ and the smaller of the two values at the ends of $t$. Indeed $A$ decreases with $m$ at fixed $t$, and the ratio inside the logarithm is fractional linear in $t$ at fixed $u$. Take an upper bound for $B$ at the left endpoint of $t$ since $sF_i(s)$ is increasing. The script uses the right cell containing the next higher mesh node in $s$, bounding $F_i$ there and multiplying by the original $s$. Set $g=3$ on the cell exactly when the resulting lower bound on $kA-B$ is positive, and zero otherwise.

For the density logarithm the argument is
\[
                 \min\!\left(\frac{m}{t-2m},\frac{t-m-\nu}{\nu}\right).
\]
Both increase with $t$ at fixed $u$ because $3u\ge1$ for the first and $u\le1$ for the second. The first increases and the second decreases with $u$, so use the two corresponding corners at the lower endpoint of $t$. Maximize the positive denominator factors separately. Lower logarithms use the first ten positive odd terms of the series $2\,\operatorname{atanh}((b-c)/(b+c))$ for $\log(b/c)$ with integer rounding down. All operations in the certificate are rational. The base $C_2$ uses the one-sided formulas and star bounds of the K5 window with $400000$ mesh cells and scale $10^{15}$.

| grid | selected cells | certified incremental gain | lower bound on sum with $C_2$ |
|---|---:|---:|---:|
| 64 | 1125 | .000359100657700 | −.000003762263894 |
| 128 | 4577 | .000385121623833 | .000022258702239 |
| 256 | 18481 | .000398597768260 | .000035734846666 |

The baseline certificate gives $C_2\ge-.000362862921594$. This is a lower bound. The negative values in this comparison alone do not prove the true signs for any of the constant rules. The positive result concerns the specific rule in (1), not the distribution of actual primes in the signed window.
