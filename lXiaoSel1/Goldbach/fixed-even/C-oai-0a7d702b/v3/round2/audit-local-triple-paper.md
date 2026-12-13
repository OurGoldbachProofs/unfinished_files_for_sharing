# Paper audit of pricing a triple by its largest prime

12 December 2026. Reviewer nt_scout. First assignment of audit 53. The three frozen hashes matched. The [draft](local-triple-price.md) has SHA-256 3a76c5594c3a6142c39cdebb43a5df3eba625f842982c1c1a7572cbafce3c01a. Its [certificate](local-triple-price.py) has SHA-256 b19a96e4853b39ccef63a49e7db22ac2863b0d3b060bb533476b24dacf0edf4c.

**Verdict.** The reduction to the local functional, its use for genuine prime weights, and the fixed-grid signs pass with the short monotonicity justification in §4 below. This check takes [the K5 window](../scout/k5-window.md) in the scope of [its paper audit](audit-k5-window.md), in particular the external Proposition 5.3 as an input. The original numerical totals are assigned separately. I give a different single-inequality rule with an independent enclosure of its increment in §6. It imports the same lower bound for the base coefficient $C_2$. Neither rule supplies the missing fixed-even signed estimate.

## 1. Transfer to the signed sum, including small factors

Let $N$ be even, $x=N/2$, $L=\log x$, $\Pi=x/(2L)$ and $x/2<n\le x$. The actual log prime weight on $N-n$ and the corresponding small-prime model are both divided by $S(N)$, giving $a_n,b_n$ and $w_n=a_n-b_n$. Fix $\nu=.14977$ and take $0<\varepsilon<10^{-5}$ sufficiently small. Then $\zeta=\nu-2\varepsilon>.148>1/7$. Use $z=x^\zeta$, $Y=x^{1/2-2\varepsilon}$ and $D=x^{1/2-\varepsilon}$. For each divisor let
\[
 \lambda(d)=\mu(d)1_{d_+\le Y}J(d_+),\qquad
 J(h)=\begin{cases}2+g(a,b,c)&\Omega(h)=3,\\1&\text{otherwise}.\end{cases}
\]
Here $d_+$ contains every prime factor at least $z$ to its full multiplicity. Divide the three prime logs by $L$ and set $g=0$ off $E=\{a,b,c\ge\nu,\ t=a+b+c<1/2\}$. Thus the baseline multiplier remains two on triples between the true and limiting cutoffs. All rules used here are symmetric, fixed independently of the tested primes, with $0\le g\le3$.

From [the signed window (4)–(6)](../scout/ford-window.md), $|\lambda|\le5$ gives $\sum_n w_n H(n)=o_\varepsilon(\Pi)$ for $H(n)=\sum_{d\mid n,\ d\le D}\lambda(d)$, and $\sum_p b_p\sim\Pi$. If $p=P^-(n)<z$ and $p\nmid d$, then $(pd)_+=d_+$ and $\lambda(pd)=-\lambda(d)$. Higher powers of $p$ have coefficient zero. Consequently the inner coefficient on this support is exactly
\[
 \sum_{\substack{d\mid n,\ p\nmid d\\D/p<d\le D}}\lambda(d).
\]
There are no primes in this support for large $x$. At a prime in the original interval the coefficient is one. This proves
\[
 \sum_p a_p+\mathcal M=\Pi-
 \sum_{\substack{n\ {\rm composite}\\P^-(n)\ge z}}w_n H(n)+o_\varepsilon(\Pi),
 \qquad \mathcal M=\sum_{P^-(n)<z}w_nH(n).
\]
All sums retain the original interval. The sign in front of $\mathcal M$ on the left is positive.

For the stronger sufficient test, $1<n_-<x^\varepsilon$ gives zero by summing $\mu(d_-)$ over all divisors of $n_-$, since $Yx^\varepsilon=D$. If $n_-\ge x^\varepsilon$, take the first ordered prefix $q$ reaching $x^\varepsilon$. Its last prime is below $z$ and $x^\varepsilon\le q<x^{\nu-\varepsilon}$. All large factors belong to $r=n/q$. A possible shared prime $P^+(q)$ is assigned only to the $q$ divisor, retaining multiplicity one for squarefree divisors. Thus [the Möbius separation §5](../scout/mu-window.md) is exact with the replacement $\lambda(d_2)$ on the $r$ side. The three comparisons still cost $O(L^3)$ and the coefficients have bounds $\tau(q),5\tau(r)$. The corresponding $o_\varepsilon(x/L^4)$ Type II test would suffice. Its uniformity for a fixed even $N$ is unproved here.

## 2. Rough support and boundaries

On rough $n$, each divisor is entirely large, so its cutoff reduces to $Y$. At most six factors occur and $|H|\le320$. Repeated factors contribute $O(x^{1-\zeta}L)=o(\Pi)$ using the square-divisor count. Use coordinates $\log p_i/\log n$ for the simplex. Their discrepancy from $\log p_i/L$ is $O(1/L)$. The original strips of width $10\varepsilon$ around each $t_i=\nu$ and each nonempty proper subset sum $1/2$ cost $O(\varepsilon\Pi)+o_\varepsilon(\Pi)$ by the model identity and the fourfold true bound of [the Möbius window §2](../scout/mu-window.md), valid on the common domain $t_i\ge.148$ by the auxiliary lower exponent $.14$. On the remainder, admissible triples have exactly the limiting support.

For the new price grid put $m=\max(a,b,c)$ and $w=t-3\nu$. The face $w=0$ has zero projection measure. In a sector with specified maximum, $u=(m-\nu)/w$ is tested by comparing $m-\nu$ with fixed multiples of $w$. Thus every boundary is affine in the factor coordinates. This avoids any division by a potentially small $w$ in estimating the boundary movement. The rule can be assigned zero increment on all edges. Half-open conventions have the same asymptotic effect. The finitely many differences at distances $O(1/L)$ from internal faces are covered by arbitrarily thin fixed strips, giving $o_\varepsilon(\Pi)$ by first letting $x$ tend to infinity, then shrinking those strips. Here every marked triple is proper since its sum is below half. Its three coordinates have a full-dimensional projection in the interior of each relevant simplex. In particular no extra affine comparison is identically an equality there. Sum over the finitely many possible markings or symmetrize the resulting sets. The same proof works for the single additional linear inequality of §6.

## 3. Signs and marking multiplicities

For the rough-squarefree limiting coefficient compare the rule with the constant $J=2$ on eligible triples. Every marked triple of sum below half enters with sign minus and therefore decreases $H$ by its own $g$. No divisor with four large factors has mass below half. With two or three factors there is no eligible triple. With four, a row admitting one has old coefficient $-1$. With six, ten triples are admitted and the old coefficient is $-10$. Hence $H_+$ stays zero in both affected cases. With five, all singletons are below half. Exactly $R$ triples are admitted, in bijection with pairs above half. The old value is $6-3R$.

* At $R=0$ there is no change.
* At $R=1$ the old positive part is three. It decreases by $g$ on the unique eligible triple since $g\le3$.
* At $R\ge2$ the positive part stays zero.

Use $-wH\ge bH-aH_+$ and the $k=3.443$ bound on the nonnegative five-factor step function $H_+$. This compares the two **calculated lower bounds**. It does not assert that the actual five-factor prime contribution gains $k$ times a model mass. All marks incur model cost, whereas only the unique mark at $R=1$ saves positive-part cost.

For the layer of $3+i$ factors the density multiplier of a marked triple is $\binom{3+i}{3}/(3+i)!=1/(6i!)$. At fixed triple let $s=1-t$ and $d\mu_3=da\,db\,dc/(6abc\,s)$. The remaining $i=1,2,3$ ordered factors integrate to $F_i(s)$ in projection measure. After division by $d\mu_3$ the charges are $sF_i(s)/i!$. Their sum is
\[
 B(t)=1+\frac{sF_2(s)}2+\frac{sF_3(s)}6.
\]
The number of eligible triples on each row was already counted by distinguishing one of them. A further multiplier ten at six factors would count it twice.

For the unique large pair write its coordinates as $v,s-v$. Since $m\le t-2\nu<t/2$, the interval $(1/2-t+m,1/2-m)$ is nonempty and both coordinates exceed $m\ge\nu$. This is exactly the condition excluding mixed large pairs, off boundaries. The remaining three cannot contain a large pair since their total is below half. Thus the saving density, relative to $d\mu_3$, is
\[
 \frac{s}{2}\int_{1/2-t+m}^{1/2-m}\frac{dv}{v(s-v)}
   =\log\frac{1/2-m}{1/2-t+m}=A(t,m).
\]
This gives $C_2+\int_E g(kA-B)\,d\mu_3$. As a normalization check, taking $g=3$ throughout recovers $C_5-C_2=3(kV_1^*-J_{\rm pair}/2-W_4-W_6)$ from the K5 window, with $J_{\rm pair}=2\int R\,dV_5$. The pointwise sign of $kA-B$ optimizes this functional within $0\le g\le3$. The actual argument uses only fixed polytopes.


## 4. Grid direction and a monotonicity detail

At fixed $t,m$ choose the largest of the three coordinates in three ways and let $y$ be one of the other two. Its interval is $[\ell,t-m-\ell]$ with $\ell=\max(\nu,t-2m)$. The factor $3/6$ and the integral of $1/[y(t-m-y)]$ yield
\[
 d\mu_3\ \longmapsto\
 \frac{w}{(t-m)m(1-t)}
 \log\frac{t-m-\ell}{\ell}\,dt\,du,\qquad
 m=\nu+uw,\quad w=t-3\nu.
\]
Here $dm=w\,du$ at fixed $t$. There is no extra permutation factor for the other two coordinates.

For the lower price bound, $A$ decreases with $m$ at fixed $t$. At fixed $u$ its log argument has affine numerator and denominator of constant positive sign, hence takes its minimum at an endpoint in $t$. For the cost, $sF_i(s)$ is increasing by the integral recursion, so take the left endpoint in $t$.

**Detail to add to the original explanation.** The code in gain uses the right mesh index $\lceil Ms\rceil$ but multiplies its $F_i$ upper bound by the old $s$. Monotonicity of $sF_i(s)$ alone would not justify that particular step. Here $F_2,F_3$ themselves increase throughout the relevant range. In fact
\[
 F_2(v)=\frac2v\log\frac{v-\nu}{\nu},\qquad
 F_2'(v)=\frac2{v^2}\left(\frac{v}{v-\nu}-\log\frac{v-\nu}{\nu}\right)>0
 \quad (2\nu\le v\le .550695),
\]
because $(v-\nu)/\nu<2.7<e$. The upper endpoint covers $1-3\nu+2/400000$. Also $F_3(v)=3v^{-1}\int_{2\nu}^{v-\nu}F_2(y)\,dy$ is increasing for $3\nu<v\le.550695$, since the integral is at most $(v-3\nu)F_2(v-\nu)$. This supplies the missing comparison with the next mesh cell, including mesh coincidences by continuity.

The density log argument is the smaller of
\[
 \frac{\nu+uw}{\nu+(1-2u)w},\qquad
 \frac{\nu+(1-u)w}{\nu}.
\]
Both are at least one and nondecreasing in $w$ on the grid, with derivative signs $3u-1$ and $1-u$. They increase and decrease, respectively, in $u$ at fixed $w$. Use the lower $t$ edge and the lower and upper $u$ corners respectively. The denominator factors $t-m=2\nu+(1-u)w$, $m$ and $1-t$ have maxima at the upper-left, upper-right and lower-$t$ corners, respectively, taking $u$ as the horizontal axis. The rounded-down positive odd log series is safe. Discarding a cell with nonpositive certified price means using $g=0$ there, so no adverse residual cost is hidden.

For an $n$-by-$n$ original grid the $u$ width is $2/(3n)$ and the multiplier is three. In the common integer scale $D_0=3Mn^2$ the log and price floors $q,\Delta$ have scale $K$. The contribution in units of $1/K$ has lower bound
\[
 \left\lfloor
 \frac{2\,\Delta t\, w_{\min} D_0\,q\Delta}
 {n\,(t-m)_{\max}\,m_{\max}\,s_{\max}\,K}
 \right\rfloor
\]
where the five dimensioned entries are integers in scale $D_0$. This agrees with the script. Its products defining $m$ are integral before division since $\Delta t$ is a multiple of $3n$. This checks the directions and factors without taking over the separate numerical audit.

## 5. Meaning of the original threshold

Subject to the original numerical enclosures, the $256^2$ grid has
\[
 -.000362862921594+.000398597768260
   =.000035734846666\ge.00003573.
\]
The margin over $.000035$ in the rounded statement is $.00000073$. Choose $\varepsilon$ sufficiently small and fixed so the $O(\varepsilon)$ loss is below $.00000035$, then all even $N$ sufficiently large depending on that choice so the remaining normalized error is below $.00000035$. At a genuine miss every $a_p$ vanishes. Thus $\mathcal M\ge.000035\Pi$ there. The proposed $.000034\Pi$ upper bound would contradict a miss for this same rule. No averaging over the even number or change of coefficient after inspecting primes occurs. No effective $\varepsilon$ or threshold for $N$ follows.


## 6. Supplementary single-inequality rule

One can keep the same exponent $\nu=.14977$ and replace the price grid in the actual divisors by
\[
 \boxed{g_{\rm line}(a,b,c)=3\,1_E\,1_{\{2000m\le1540t-403\}}.}
\]
This gives a distinct signed sum $\mathcal M_{\rm line}$. The grid below only certifies its value in the lower-bound functional. It does not enter the definition of the rule.

### 6.1. A sign proof on the whole selected region

Set $h(t)=.77t-.2015$. Since $A$ decreases with $m$, it suffices to lower-bound
\[
 D_*(t)=k\log\frac{.7015-.77t}{.2985-.23t}-B(t)
\]
on $3\nu\le t\le1/2$. Both log arguments are positive after substituting $m=h(t)$, even where this boundary lies outside the feasible triangle. The log ratio is strictly concave since
\[
 \frac{.77}{.7015-.77t}>\frac{.23}{.2985-.23t}>0.
\]
On the other hand,
\[
 B(t)=1+\log\frac{s-\nu}{\nu}
            +\int_{2\nu}^{s-\nu}\frac1v\log\frac{v-\nu}{\nu}\,dv,\qquad
 B''(t)=\frac{1/r-\log r}{(s-\nu)^2},\qquad r=\frac{s-2\nu}{\nu}.
\]
Here $1<r<1.68<\sqrt3$. Since $\log r\le(r-r^{-1})/2$ by differentiation, $B''(t)>0$. Thus $D_*$ is concave. The following endpoint enclosures imply positive price everywhere selected, including any slivers omitted from the quadrature:
\[
 D_*(3\nu)\ge.002152816803533,\qquad D_*(1/2)\ge.003977539000341.
\]

### 6.2. Reproducible positive lower sum

[Independent integer certificate](audit-local-triple-line.py), SHA-256 e6ab2f4b5c2c1f763a7f010ec3c3832719e5d27edd943bda29a40838a135b8ad. Run from this directory with Python 3. It imports no project modules. The only numerical input from the draft is its lower bound for $C_2$ in the final addition.

The scale is $Q=10^{15}$. For each log argument $b/c\in[1,3]$ the checker evaluates the first 14 positive odd terms in $2\operatorname{atanh}((b-c)/(b+c))$ with outward rounding. With $z=(b-c)/(b+c)\le1/2$, the omitted upper tail is at most $2z^{29}/(29(1-z^2))\le 8/(3\cdot29\cdot 2^{29})$. For $B$ use 512 equal right-endpoint rectangles on $[2\nu,s-\nu]$ with the log rounded up, since the integrand $F_2(v)/2$ is increasing by §4. This also verifies the two endpoint values in §6.1.

Take $n=384$ equal subdivisions in each of $[3\nu,1/2]$ and $[1/3,2/3]$ in $(t,u)$. All uncovered selected points, including those with $u>2/3$, have positive price by §6.1 and can be skipped. Include a cell only if both endpoints in $t$ at the larger $u$ satisfy the line inequality. This suffices by affinity in $t$ and monotonicity in $u$. Use §4 for all cell bounds, with the above independent upper bound on $B$ and a factor $1/n$ in place of $2/n$ from the halved $u$ interval. Only use cells with positive certified price. The numerical output in units of $1/Q$ is

| quantity | result |
|---|---:|
| lower endpoint price | 2152816803533 |
| upper endpoint price | 3977539000341 |
| contributing cell count | 80437 |
| lower increment | 405971936981 |
| imported lower $C_2$ | −362862921594 |
| conditional lower total | 43109015387 |

Consequently this rule yields the conditional main coefficient $.000043109015387$ or larger. With each of the two losses below $.00000005$ in the same order of limits as §5, a genuine sufficiently large miss forces $\mathcal M_{\rm line}\ge.000043\Pi$. This supplementary computation is my own and has no independent review in this report. It demonstrates a simpler choice with a certified increment. It gives no comparison of the true prime sums between rules and supplies no cancellation estimate.
