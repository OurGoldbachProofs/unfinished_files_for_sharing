# Paper audit of the three-large-prime coefficient and the ordered-pair transfer

12 December 2026. Reviewer nt_scout. Audit 45, first assignment. All four fixed input hashes matched. The reviewed [triple deformation](triple-deformation.md) has SHA-256 8d709d94ca58d9de442b7079a14003285aded997043cc5e0bc9250f61153d3a9. I take the arithmetic inputs of [the Möbius window](../scout/mu-window.md) and [its independent review](../scout/audit-mu-window.md), and the transfer estimates reviewed in [the window addenda](audit-window-addenda.md). The numerical certificate is assigned to a separate reviewer. My uses of its tabulated values below are conditional on that verification.

**Verdict.** The paper argument passes. The five-factor price, the four- and six-factor costs, the boundary treatment and the transfer with denominator $4D_*$ have the claimed directions. The fixed margins follow from the displayed lower endpoints if verified. Section 5 gives a separate improvement of the Cauchy bound, which can be checked independently. I wrote the earlier [variance addendum §§5–6](audit-ford-variance.md) and use its already reviewed inequalities here.

## 1. Exact least-prime pairing and the limiting simplex

Let $x=N/2$, $L=\log x$, $\Pi=x/(2L)$, $\nu\in\{.1511,.1515\}$, $0<\varepsilon<10^{-4}$, $\zeta=\nu-2\varepsilon$, $z=x^\zeta$, $Y=x^{1/2-2\varepsilon}$ and $D=x^{1/2-\varepsilon}$. All sums use $x/2<n\le x$ unless otherwise indicated. In particular $.15<\zeta<1/6$ and $\zeta>1/7$.

The coefficient factors as
\[
 \lambda'(d)=\mu(d_-)g'(d_+),\qquad
 g'(h)=\mu(h)1_{h\le Y}(1+1_{\Omega(h)=3}).
\]
It has modulus at most two. If $p=P^-(n)<z$ and $d\mid n$ with $p\nmid d$, then $pd\mid n$ and $\lambda'(pd)=-\lambda'(d)$. This holds for repeated least factors as well, since divisors containing $p^2$ contribute zero. The hard sum retains exactly $D/p<d\le D$, including $d=D$ when integral and excluding $d=D/p$. Thus the least-prime contribution is precisely $\mathcal M'$.

The distribution estimate [signed window (4)](../scout/ford-window.md) gives $\sum_n w_nH'(n)=o_\varepsilon(\Pi)$ with the bounded coefficient. For prime $n$ only the divisor 1 contributes. Therefore
\[
 \sum_p a_p+\mathcal M'
   =\Pi-\sum_{\substack{n\ \mathrm{composite}\\P^-(n)\ge z}}w_nH'(n)
          +o_\varepsilon(\Pi),
 \qquad w_n=a_n-b_n,
\]
using the prime model sum $\sum_p b_p\sim\Pi$. On this rough region $d=d_+$ for every divisor and the cutoff is effectively $Y<D$.

Rough $n$ have at most six prime factors with multiplicity. Those with a repeated factor number $\ll\sum_{m\ge z}x/m^2\ll x^{1-\zeta}$, and $|H'|\le2\cdot2^6$, $a_n+b_n\ll L$, so their total cost is $o(\Pi)$. For squarefree $n$ write $t_i=\log p_i/\log n$ and $t_A=\sum_{i\in A}t_i$. Every coordinate of a rough product is at least $\zeta>.15$. Remove width $10\varepsilon$ strips at $t_i=\nu$ and at $t_A=1/2$ for all nonempty proper subsets. Since $\log n/L=1+O(1/L)$, away from these strips, for fixed $\varepsilon$ and sufficiently large $x$, the rough cutoff agrees with $t_i\ge\nu$ and the surviving divisor subsets are precisely those with $t_A<1/2$. The empty and full subsets require no strips.

There are only finitely many symmetrized strips for $2\le k\le6$. The simplex density $1/(k!\prod t_i)$ is bounded on $t_i\ge.15$, and each defining coordinate or proper subset sum is nonconstant on the simplex. Their volume is $O(\varepsilon)$. The upper bound on the true mass and the asymptotic for the model in [Möbius window (4)](../scout/mu-window.md) give $O(\varepsilon\Pi)+o_\varepsilon(\Pi)$ for deletion and filling back, even with the factor $2\cdot2^6$. The bounds apply to these fixed symmetric regions at either value of $\nu$. Any auxiliary power loss for the fourfold upper estimate is sent to zero after the large-$x$ limit at fixed regions. This accounts for ties without needing a pointwise bound for prime pairs on individual faces.

## 2. The five-factor graph and all signs

Off the strips the pure coefficient is the alternating subset sum with $t_A<1/2$. For even $k$ it is zero because each complementary pair has equal signs and exactly one member below half. The deformation subtracts the number of triples below half. A subset of size four or larger cannot contribute since $4\nu>1/2$.

* For $k=2$ there is no change. For $k=3$ the only triple has sum 1, and the coefficient is $-2$ if all coordinates are less than half, zero otherwise. This gives $B_3$ with the leading 1.
* For $k=4$ a triple below half corresponds to one complementary singleton above half. There is at most one. The new coefficient is nonpositive. Its negative model cost is $W_4=4\int_{3\nu}^{1/2}F_3(s)F_1(1-s)\,ds/4!$ with the ordered densities of the window.
* For $k=6$ the twenty triples split into ten complementary pairs, hence there are ten below half. The new coefficient is $-10$ with model cost $W_6=10F_6(1)/6!=F_6(1)/72$.

For $k=5$ all singletons are below half. Take as edges the $R$ pairs above half. No two edges are disjoint. If two edges meet at $c$ and another avoids $c$, it has to join their two other ends. This creates a triangle, whose coordinates would sum to more than $3/4$ by addition of its three strict pair inequalities. The other two coordinates sum to at least $2\nu>.30$, a contradiction. Thus at $R\ge3$ there is a unique common center and $R\le4$. There are $10-R$ contributing pairs and $R$ contributing triples by complementation. This gives $H'=1-5+(10-R)-2R=6-3R$.

The inequality for the actual mass is
\[
 -w_nH'=b_nH'-a_nH'\ \ge\ b_nH'-a_n(H')_+ .
\]
For all other counts $H'\le0$. At five factors apply the fourfold theorem to the nonnegative symmetric step function $(H')_+$ itself. Only after this upper estimate may the resulting integral be expanded with signed coefficients. With $H=6-2R$ for pure Möbius, the separate prices are

| $R$ | $H'$ | $(H')_+$ | $H'-4(H')_+$ | $H-4H_+$ |
|---:|---:|---:|---:|---:|
| 0 | 6 | 6 | −18 | −18 |
| 1 | 3 | 3 | −9 | −12 |
| 2 | 0 | 0 | 0 | −6 |
| 3 | −3 | 0 | −3 | 0 |
| 4 | −6 | 0 | −6 | −2 |

Let $V_j^*$ be the five-factor measure at $R=j$. Since $J=2\int R\,dV_5$, the new integral is $-18I_5+\frac92 J-12V_3^*-24V_4^*$. The identity $T_3=V_3^*+4V_4^*$ counts triples of edges with the same center, and $T_4=V_4^*$ counts quadruples. Substitution yields $-18I_5+\frac92 J-12T_3+24T_4$, so the manuscript's $C'$ follows on adding $B_3-W_4-W_6$. The pure price is $-18+6R-8\,1_{R=4}$, giving precisely $B_3-18I_5+3J-8T_4$. A negative upper enclosure for this last numerical coefficient only excludes positivity by that lower-bound calculation.

## 3. Directions of the star bounds

For a specified center $c$ and $j$ specified leaves giving edges, take the lower coordinates $b=\max(\nu,1/2-c)$ for those leaves and $\nu$ for the rest. The other leaves can also give edges. This is needed for the four occurrences of a four-edge star in $T_3$. The center is at most $1-4\nu$ and must exceed $1/4$, since otherwise the center and three incident leaves already have sum greater than or equal to 1. After translation the projection volume is $d_j^3/6$ for $d_j=(1-c-jb-(4-j)\nu)_+$. Coordinates may be permuted without any factor in the projection measure.

For $j=3$, write the four increments $x_i\ge0$ with sum $d_3$ and bases $b_i\le b$. Their product is bounded below by
\[
 b^3\nu\prod_i(1+x_i/b_i)\ \ge\ b^3\nu(1+d_3/b).
\]
This gives an upper bound on the reciprocal density. For $j=4$ the product is at most $((1-c)/4)^4$, giving a lower bound on the reciprocal. The multiplicities divided by $5!\,3!$ are $5\binom43/720=1/36$ and $5/720=1/144$. Hence the two integrals in the paper have the correct constants and directions. Because the price uses $-12T_3+24T_4$, these are the directions needed for a lower certificate. The same lower estimate of $T_4$ also gives an upper estimate on the pure comparator. The numerical implementation and its outward rounding are outside this review.

## 4. Transfers and the stated constants

### 4.1. Separated coefficients

In the Type II proof, $H'(n)$ vanishes for $1<n_-<x^\varepsilon$ since $Yx^\varepsilon=D$ and the small-prime divisor sum of $\mu$ then cancels. The factor $1+1_{\Omega(d_+)=3}$ depends only on the large part. The prefix rule and the shared-prime convention in [Möbius window §5](../scout/mu-window.md) are unchanged. The separated right coefficient is bounded by $2\tau(r)$, so rescaling it once incurs a fixed factor two in the final estimate. The three Fourier comparisons still cost $O(L^3)$ and $o_\varepsilon(x/L^4)$ suffices. For $\nu=.1511$ the prefix range ends at $x^{.1511-\varepsilon}$, contained in the previous range.

### 4.2. Compact test

Choose a smooth $\Phi$ as in [the compact paper](ford-compact.md), decreasing on the positive transition interval, equal to one through $1/2-7\varepsilon/4$ and zero from $1/2-5\varepsilon/4$ onwards. Its smoothed divisor sum $H'_\Phi$ agrees with $H'$ on the rough region. Thus before any deletions,
\[
 \sum_{P^-(n)<z}w_n(H'(n)-H'_\Phi(n))
  =\sum_{d\le D}\lambda'(d)(1-\Phi(\log d/L))\sum_{d\mid n} w_n
  =o_\varepsilon(\Pi).
\]
The large-prime part in Fourier inversion costs at most $2\cdot2^6$ and the product on distinct small primes is unchanged. The deletion below $x^\eta$ still costs $O_\Phi(\eta x/L)$ by [the compact review](audit-ford-compact.md). Choose fixed $0<\eta<\zeta/2$ after the cutoff. Repeated factors above that threshold now cost $O_\eta(x^{1-\eta}L)=o_\eta(\Pi)$. On the remaining squarefree products $n=pr$ use $\lambda'(pd)=-\lambda'(d)$ for $d\mid r$ and $p=P^-(n)<z$. The derivative estimate for replacing $t(p)=\log p/L$ by the left endpoint $u_j$ still costs $O_{\eta,\Phi}(\Delta)\Pi$. The same-band collision uses $e=pp'<x^{2\zeta}<x^{.34}$ in the sieve bound (A) of the compact review. The fixed factor two changes only the implied constants.

The order of choice is $\varepsilon$, $\Phi$, $\eta$, finite partition, then sufficiently large $N$. At a loss of $.000003\Pi$ each for the thin strips, small factors, and combined mesh errors, the tabulated lower bounds leave $.00030378\Pi$ and $.00456104\Pi$ before the vanishing terms. Even a separate fourth allowance of that size leaves $.00030078\Pi$ and $.00455804\Pi$. This covers the claimed $.00030$ and $.00450$ fixed margins at the respective parameters. If the finite grouping is stated only for unit coefficients, apply it to $\lambda'/2$ with its entire signed sum divided by two, then multiply back. All fixed losses can be chosen before that step with the same rescaling.

### 4.3. Ordered pairs as stated

Use the notation of [the variance test](ford-variance.md). Here $K=\lfloor1/\eta\rfloor$, $V_0=\log(\zeta/\eta)/(\eta/2)$ and $\mathscr A$ is the retained right support after removing rows touching a band boundary. The enlarged square weight $W(r)$ is one there. These boundary removals have $o(\Pi)$ cost with any fixed bound on $|A|$, since all the parameters are fixed. For $r\in\mathscr A$, $t(d)=\log d/L$ and the appropriate left band endpoint $u_j$, put
\[
 A'(r)=\sum_{d\mid r}\lambda'(d)
           [\Phi(t(d))-\Phi(t(d)+u_j)],\qquad
 \mathcal D'_N=\frac1\Pi\sum_{r\in\mathscr A}m_r|A'(r)|^2.
\]
A miss forces $\sum_{\mathscr A}A'(r)(F_r-m_r)\ge(c-o(1))\Pi$. The model replacement, ordered off-diagonal count $Q$, and variance identity in [the variance review §4](audit-ford-variance.md) do not change. Thus
\[
 (c-o(1))^2 \le \mathcal D'_N\left(\frac{Q-V}{\Pi}+o(1)\right).
\]
Let $D_*$ denote the **unscaled** minimum of $4^K V_0$, $(1-\eta)^4/\eta^5$ and $B_{\Phi,\zeta}^2$ in the [reviewed addendum](audit-window-addenda.md). Using $|g'|\le2$ directly costs at most four in each of the three squared upper bounds. Hence the manuscript's lower threshold $c^2/(4D_*)$ is valid with one factor four total. At $.1515$, $.00450/2=.00225<.0029$ so the comparison made there for that coarse rescaling is correct.

## 5. Supplementary bound from the actual support

This is an additional paper deduction for separate checking. With the same parameters one can use
\[
 \boxed{\displaystyle
 \limsup \mathcal D'_N\le D_*/4,\qquad
 \liminf_{\rm misses}(Q-V)/\Pi\ \ge\ 4c^2/D_* .}                    \tag{A}
\]
Here the lower bound concerns any unbounded sequence of misses. The improvement uses both the actual number of prime factors and the individual upper size of the large factors. It is available also for pure Möbius under the same cutoff assumptions.

### 5.1. First term of the minimum

For a retained row with $m_r>0$, one can choose a band prime $p$ with $n=pr\le x$ squarefree and all factors at least $x^\eta$. Thus $\omega(r)\le K-1$. Also $r>x^{1-\zeta}/2>1$. Since $r$ is squarefree, precisely $2^{\omega(r)-1}$ divisors have each Möbius sign. The cutoff differences are in $[0,1]$ by monotonicity. After any large-part deletions, the total in either sign is therefore bounded above by $2\cdot2^{\omega(r)-1}$. Taking the absolute value of the difference gives $|A'(r)|\le2^{\omega(r)}\le2^{K-1}$. Because $\sum_{\mathscr A}m_r\le V$, this proves $\limsup\mathcal D'_N\le4^{K-1}V_0$.

### 5.2. A shared bound for the other two terms

Let $h=r_+$, $s=\omega(h)\le6$. Since $z^4>Y$, the absolute large-divisor sum is at most
\[
 \sum_{d\mid h}|g'(d)|\le b_s=1+s+\binom{s}{2}+2\binom{s}{3},
 \qquad (b_0,\ldots,b_6)=(1,2,4,9,19,36,62).
\]
For $s\ge4$ every prime factor of $h$ is at most $x/z^3=x^{1-3\zeta}$, since the other three factors are at least $z$ and $h\le r\le x$. Therefore the large-factor harmonic cost satisfies
\[
 G_x=\sum_{\substack{h\le x,\ h\ {\rm squarefree}\\P^-(h)\ge z}}
                  \frac{b_{\omega(h)}^2}{h},\qquad
 \limsup G_x\le\sum_{s=0}^6 b_s^2 H_s^s/s!
             =\frac{8924521}{32805}<324,
 \qquad H_s=\begin{cases}2&s\le3,\\4/3&s\ge4.\end{cases}
\]
The term $h=1$ is included. For each $s$ the unordered distinct product sum is bounded by the $s$th power of the allowed prime harmonic sum divided by $s!$. Mertens gives limits $\log(1/\zeta)<2$ and $\log((1-3\zeta)/\zeta)<\log(11/3)<4/3$, respectively. For the last inequality the first five terms of $\exp(4/3)$ sum to $911/243>11/3$. The stated rational sum uses only these seven terms. Since $\zeta\le.1515$ and $\eta<\zeta/2$,
\[
 \frac1\zeta>\frac{1-\eta}{\zeta}>
 \frac1{.1515}-\frac12=\frac{3697}{606}>6,
 \qquad 324=6^4/4.
\]

For the second term, $|A'(r)|\le 2^{\omega(r_-)} b_{\omega(r_+)}$ by absolute summation. Use $m_r\le(1+o_\eta(1))\Pi/(\eta r)$ and allow all small-prime subsets independently of $h$. Then
\[
 \mathcal D'_N\le \frac{1+o_\eta(1)}{\eta}\,G_x
                     \prod_{x^\eta\le\ell<z}(1+4/\ell),
 \qquad
 \limsup\mathcal D'_N\le \frac{324}{\eta}(\zeta/\eta)^4
                    < \frac{(1-\eta)^4}{4\eta^5}.
\]

For the last term, let $T'_\xi(r)$ be the Fourier integrand for $A'(r)$ after removing $\widehat\Phi(\xi)/(2\pi)$. It equals
\[
 (1-e^{i\xi u_j})\prod_{\substack{\ell\mid r\\\ell<z}}
    (1-e^{i\xi t(\ell)})\sum_{d\mid r_+}g'(d)e^{i\xi t(d)} .
\]
The last factor is bounded by $b_s$ at every frequency. For $v_r=\log(x/r)/L\ge u_j$ the square of the shift divided by $v_r$ is at most $M(\xi)=\min(\zeta\xi^2,2|\xi|)$. Hence the squared row norm is bounded by
\[
 \frac{1}{\Pi}\sum_{\mathscr A}m_r|T'_\xi(r)|^2
 \le (1+o_\eta(1))M(\xi)G_x
 \prod_{x^\eta\le\ell<z}
          \left(1+\frac{2-2\cos(\xi t(\ell))}{\ell}\right).
\]
With $I(t)=\int_0^t (2-2\cos v)\,dv/v$, the product has limsup at most $e^{I(\zeta|\xi|)}$ by Mertens. At fixed $\eta$ it is bounded uniformly in $\xi$ by the product with numerator 4. Thus taking the norm of the Fourier integral and using dominated convergence on the majorant as in the variance addendum gives
\[
 \limsup\sqrt{\mathcal D'_N}
 \le \frac{\sqrt{324}}{2\pi}\int_{\mathbb R}
       |\widehat\Phi(\xi)|\sqrt{M(\xi)}\,e^{I(\zeta|\xi|)/2}\,d\xi
 =18\zeta^2 B_{\Phi,\zeta}<B_{\Phi,\zeta}/2.
\]
The three estimates have exactly the same fixed-parameter support and establish (A). The ordered-pair upper estimate required for a contradiction is still open. No GRH, Lean run, original-certificate rerun or submission was used in this paper review.
