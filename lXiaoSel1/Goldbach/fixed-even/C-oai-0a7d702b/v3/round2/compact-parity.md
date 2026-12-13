# Full Möbius coefficients and the even least-prime layers

Batch 22, paper calculation, 12 December 2026. All six input digests there match. The notation and fixed-even estimates are those of the [signed window](../scout/ford-window.md), [its audit](../scout/audit-ford-window.md) and the [compact reduction](ford-compact.md). The signed upper bound needed to prove Goldbach remains open.

## 1. What can be removed

Write $x=N/2$, $L=\log x$, $\Pi=x/(2L)$, $\nu=.1663$, $z=x^{\nu-2\varepsilon}$, $Y=x^{1/2-2\varepsilon}$, $t(d)=\log d/L$, $x/2<n\le x$. Use the same $a_n=P(N-n)/S$, $b_n=P^\sharp(N-n)/S$, $w_n=a_n-b_n$ as in the window. In particular $P$ is the prime indicator times the logarithm, and $P^\sharp$ is $C_y$ on numbers coprime to all primes below $y=\exp(L^{1/10})$ and zero elsewhere. Let
\[
 h=\log(1/\varepsilon),\qquad \eta=\varepsilon^4,\qquad
 H(n)=\sum_{d\mid n}\mu(d)\Phi(t(d)),\qquad
 \Psi(u)=1-\Phi(u)-\Phi(1-u)\quad(0\le u\le1).
\]
The cutoff $\Phi$ obeys the compact paper's conditions. A choice independent of the observed data is given in §2. Thus $\Psi$ is supported in $|u-1/2|\le7\varepsilon/4$ and equals one for $|u-1/2|\le5\varepsilon/4$. Let $\mathcal W$ be the squarefree $n$ with $x^\eta\le P^-(n)<z$. Define
\[
 T_{\rm odd}=\sum_{\substack{n\in\mathcal W\\ \Omega(n)\ {\rm odd}}} w_n H(n),
 \qquad
 R_{\rm even}=\sum_{\substack{n\in\mathcal W\\ \Omega(n)\ {\rm even}\\
                          .373h<\Omega(n)<4.32h}} a_n H(n).
\]
For all sufficiently small fixed $\varepsilon>0$, then every sufficiently large even $N$,
\[
 \boxed{\displaystyle\sum_{x/2<p\le x} a_p
            \ \ge\ .020\,\Pi-T_{\rm odd}-R_{\rm even}.}                 \tag{1}
\]
In particular we may remove all even layers of bounded order, and the whole even **model** term. In the remaining actual even sum an equivalent expression, up to $o_*(\Pi)$, is
\[
 -\frac12
 \sum_{x^{1/2-\varepsilon^4}<d\le x^{1/2+7\varepsilon/4}}
       \mu(d)\Psi(t(d))\sum_{\substack{x/2<n\le x\\d\mid n}}w_n.         \tag{2}
\]
Here $o_*(\Pi)$ means that the limsup in large even $N$ of the absolute value divided by $\Pi$ tends to zero as $\varepsilon\downarrow0$. The free progression variable in (2) comes with moduli crossing the square root. The original Bombieri–Vinogradov estimate does not pay for that range.

The survival of a central strip is substantive. On a **single** retained even layer $k=2\lfloor .4h\rfloor+2$, the positive and negative parts of $w_n H(n)$ each have mass $\gg\varepsilon^{-.4}\Pi$ for the indicated order of limits. This also holds with the extra factor $1_{d_+\le Y}$ in the divisor coefficient. Here $d_+$ contains the primes at least $z$. In particular there is no uniform absolute thin-strip deletion of the even terms. The result does not exclude additional arithmetic cancellation. Section 6 identifies the onset of this obstruction more precisely.

## 2. The order of the smooth and rough cutoffs

Take $M=\lceil 24h\rceil$. Convolve the decreasing step at $1/2-3\varepsilon/2$ with a smooth nonnegative probability density of width $\varepsilon/4$ and $M$ uniform probability densities of width $\varepsilon/(4M)$, all centered at zero. The smooth density is a scaling of one fixed bump supported on $[-1/2,1/2]$. Extend to a compactly supported smooth function using a fixed cutoff on the negative axis. The total transition width is at most $\varepsilon/2$. On the positive axis,
\[
 \|\Phi^{(j)}\|_\infty\le(8M/\varepsilon)^j\qquad(0\le j\le M)
\]
by differentiating separate uniform densities as finite signed measures. Also, for $F=\Phi$ or the extension of $\Psi$ by zero,
\[
 \int_{\mathbb R}|\widehat F(\xi)|(1+|\xi|)^3\,d\xi\ll\varepsilon^{-3}.
\]
Indeed $\|F\|_1+\|F'\|_1\ll1$, $\|F^{(5)}\|_1\ll\varepsilon^{-4}$ by differentiating the smooth density four times after the step, and we split at $|\xi|=1,\varepsilon^{-1}$.

Here is the small improvement to [compact §2](ford-compact.md) which permits this explicit $\eta$. Put $R=1+|\xi|$, $V=x^{.01}$, $U=x^{.01/R}$. The fractional sieve (5) there remains valid up to $e\le x^{.51}$. The same Selberg level $x^{.07}$ retains a fixed fraction of the Euler weights. Its $O(x^{.42})$ remainder, even after multiplication by $O(L)$, is absorbed by $x/(e\log U)$ uniformly for $2\le U\le V$. See also the [independent calculation](audit-ford-compact.md#3-the-fractional-sieve-including-true-prime-weights) for the smaller range. For the $m$ distinct prime divisors of $n$ in $(U,V]$, pair each subset with its complement. Their total product is at most $x$, so
\[
 2^m\le 2\!\!\sum_{\substack{d\mid n,\ d\le\sqrt x,\ d\ {\rm squarefree}\\
                           U<\ell\le V\ (\ell\mid d)}}1 .
\]
Use $e=d$ or $pd$ for one marked prime $p\le U$. The Euler cost of this display is
$\ll\prod_{U<\ell\le V}(1+(1-1/\ell)^{-2}/\ell)\ll R$.
The sieve denominator costs $1/\log U=100R/L$. Marking $p<x^\eta$ costs $O(R\eta)$ by $\sum_{p<x^\eta}R\log p/(pL)$ if $\eta\le.01/R$, and by dropping the condition otherwise. The bounded number of factors above $V$ costs an absolute constant. Thus the frequency estimate is $O(\eta R^3 x/L)$ in place of $O(\eta R^{17}x/L)$. If $U<2$ then $R\gg L$. Integrate the crude $O(xL^2)$ estimate directly against the rapidly decaying Fourier tail to get $o_\varepsilon(\Pi)$ separately. The finite large-prime divisor sum is still absolutely bounded if the $Y$ cutoff is imposed.

Consequently
\[
 \sum_{P^-(n)<x^\eta}(a_n+b_n)
      \left|\sum_{d\mid n}\mu(d)F(t(d))\right|
       \ll\eta\varepsilon^{-3}\Pi=O(\varepsilon\Pi).                  \tag{3}
\]
This bound also holds with $1_{d_+\le Y}$ inserted. On $P^-(n)\ge x^\eta$, nonsquarefree $n$ cost $o_\varepsilon(\Pi)$ by the square-divisor bound and the fixed bound on $\Omega(n)$. On squarefree inputs here we may replace $t(d)$ in the smooth functions by $\log d/\log n$ for $o_\varepsilon(\Pi)$ total cost. Indeed the difference is $O(1/L)$, and the retained $(a+b)$ mass is $O_\eta(\Pi)$ by compact §3.

## 3. The rough sign change and its cost

Both versions of $H$ have coefficient bounded by one and supported below $x^{1/2-\varepsilon}$. The [window estimate (4)](../scout/ford-window.md#2-what-the-distribution-theorem-pays-for) gives $\sum w_n H(n)=o_\varepsilon(\Pi)$ and $H(p)=1$ on the prime range. Delete the $O(\varepsilon)$ rough strips as in window §4. For rough squarefree composites the limiting weight is the full alternating subset sum below half. It vanishes for even $k=\Omega(n)$ by complements. For $k=3$ it is $-2$ when all coordinates are below half and zero otherwise. For $k=5$ it is $6-2N_+$, where $N_+$ counts pairs above half. This can be positive, and we only use that it is between $-14$ and $6$.

For any fixed symmetric polytope region of these five factors with exponents at least $\nu$, its $a$-mass is at most $(20+o(1))$ times the model main term, with additive $o(\Pi)$ allowed. Here and below one may use a finite union of such regions. To verify the constant, write $n=jq$ with $q$ the largest prime and fix the other four. Ties cost $o(\Pi)$. Set $X=x/j$ so $q\in(X/2,X]$ and $\log X\ge(L-\log 2)/5$. The shape and ordering give a bounded number of subintervals. When $(j,N)>1$ the prime weight vanishes. Otherwise sift $N-jq$ on the sequence of primes $q$ in each subinterval, ignoring primes dividing $Nj$. The Selberg square of level $T=X^{1/4}/(\log X)^B$ for large fixed $B$ has density $g(\ell)=1/(\ell-1)$ at $\ell\nmid Nj$. Its main multiplier is $1/G$ for
\[
 G=\sum_{\substack{d\le T\\(d,Nj)=1}}\mu^2(d)\prod_{\ell\mid d}(\ell-2)^{-1}
       \ \ge\ (1-o(1))\,\log T/S .
\]
Indeed, with only $2$ excluded, this sum is asymptotic to
$\log T/[2\prod_{\ell>2}(1-(\ell-1)^{-2})]$ by convolution with $1/d$. The correction has local polynomials $(1-X_\ell/\ell)(1+X_\ell/(\ell-2))$ at odd primes, $1-X_2/2$ at 2, and absolutely summable coefficients. Excluding the odd primes of $Nj$ loses at most $\prod_{\ell\mid Nj,\ell>2}(\ell-1)/(\ell-2)$ by positivity. The four prime factors of $j$ contribute $1+o(1)$.

The Selberg coefficients are bounded by $\prod_{\ell\mid d}(1-g(\ell))^{-1}\ll\log X$ by the same inversion as in compact (5). The error per least common multiple $d\le T^2$ has multiplier $O((\log X)^2 3^{\omega(d)})$. The maximal Bombieri–Vinogradov estimate for prime counts from window §3 handles these errors with total $O_A(XL^{-A})$ for arbitrarily large fixed $A$ by increasing $B$. Explicitly, apply Cauchy–Schwarz to the absolute progression errors, using their trivial bound $O(X\log X/d)$ in the factor with $9^{\omega(d)}$, and $\sum_{d\le X}9^{\omega(d)}/d\ll(\log X)^9$. All relevant residue classes are reduced. Thus after weighting by $\log(N-jq)/S$ the multiplier on the unrestricted prime count is at most $(4+o(1))L/\log X\le20+o(1)$. Summing errors costs $\sum_j1/j=O(1)$ and the ordinary prime product count gives the model main term by [window (6)](../scout/ford-window.md#3-rough-products-at-a-fixed-even-integer). This proves the claim.

Apply that estimate on the part where $H>0$, paying at most six times the $a$-mass. On the part with $H\le0$ pay at most fourteen times the model mass. The total loss is at most $120 V_5\Pi+o(\Pi)$, where
\[
 V_5\le\frac{(1-5\nu)^4}{4!\,5!\,\nu^4(1-4\nu)}<.001093082.
\]
This uses the simplex volume and the product minimum at a vertex. The three-factor model contribution is the old $I_3$ plus $J_{21}(2\nu,b)/2$ from [window §5](../scout/ford-window.md#5-enclosing-the-constant-without-a-numerical-integration-assumption), where $b=(1-\nu)/2$. We have $I_3\ge-.921375306$. With $v=b-2\nu$,
\[
 \frac{J_{21}(2\nu,b)}2
 =\int_{2\nu}^b \frac{\log(1+(t-2\nu)/\nu)}{t(1-t)}\,dt
 \ \ge\ 4\sum_{i=1}^4\frac{(-1)^{i+1}v^{i+1}}{i(i+1)\nu^i}
 >.073490529 .
\]
The two decimals follow by rational substitution, using the alternating lower polynomial for the logarithm. The prime model plus these contributions therefore leaves more than $.02094\Pi$ before vanishing errors. This calculation uses the full Möbius coefficient on the rough part. The favorable sign in the original window cannot simply be inherited.

## 4. A uniform deletion by number of factors

For a retained squarefree $n$ of even order $k\ge2$, write $u_i=\log p_i/\log n$, $u_A=\sum_{i\in A}u_i$. Temporarily evaluate smooth functions at these normalized exponents. The complement identity is
\[
 H(n)=-\frac12\sum_{A\subseteq[k]}(-1)^{|A|}\Psi(u_A).                  \tag{4}
\]
This uses $\sum_{d\mid n}\mu(d)=0$ and $\mu(n/d)=\mu(d)$. With the $Y$ truncation there is one further subtraction, namely $\sum_{d\mid n,\ d_+>Y}\mu(d)\Phi(\log d/\log n)$. Whenever its smooth factor is nonzero, its exponent too lies within $3\varepsilon$ of half for large $N$.

Put $\delta=\varepsilon/h^3$ and initially take $k\le M$. Designate all coordinates $u_i<\delta$ as tiny. For each subset $A$ of the other coordinates, sum over all tiny subsets before taking absolute values. That sum is an iterated finite difference of a smooth function, bounded in modulus by
\[
 C\prod_{i\ {\rm tiny}}(8M u_i/\varepsilon).
\]
For the additional $Y$ subtraction its indicator is independent of the tiny choices because all those primes are below $z$. A contribution requires $|u_A-1/2|\le4\varepsilon$ since the tiny coordinates total at most $M\delta=o(\varepsilon)$. Both $A$ and the non-tiny complement have mass at least $.4$. Each therefore has a pivot coordinate $\ge .4/k$.

Let $E_k$ be the sum of $(a_n+b_n)|H(n)|$ on retained squarefree inputs of this order, allowing all $P^-(n)\ge x^\eta$. Then for $k\le M$
\[
 \limsup_{N\to\infty} E_k/\Pi
 \ \ll\ \varepsilon k^3
  \frac{(2\log(1/\delta)+8M\delta/\varepsilon)^{k-2}}{(k-2)!}.          \tag{5}
\]
The leading constant here is absolute. To see this, take ordered coordinates and divide by $k!$. Choose the two ordered pivots in at most $k(k-1)$ ways. Fix all primes except the outside pivot $q$ and write $n=jq$, $X=x/j$. Its scale has $\log X\ge .39L/k$ for sufficiently large $N$ at fixed parameters. The two-root upper sieve on $q,N-jq$ as in window (7), with the level a fixed small power of $X$, gives $O(SX/\log^2 X)$ before prime weighting. The factors from $j$ are $1+o_\varepsilon(1)$ since its primes are at least $x^\eta$. Thus the cost is $O(k^2\Pi/j)$. For the model use the ordinary symmetric density (6) there, with the fixed positive exponent floor $\eta$ in place of $.16$. Its proof works for each fixed $k,\eta$ and for bounded piecewise continuous multipliers by approximation. The outside coordinate then contributes at most $k/.4$ in the density.

In the harmonic sums over the fixed primes, all normalized coordinates can be replaced by $t(p_i)$ up to $O(1/L)$ with fixed parameters. The inside pivot lies in an interval of length at most $8\varepsilon+O(k/L)$ above $.39/k$, giving $O(k\varepsilon)$ in the limit. Every other coordinate is either non-tiny with two subset choices, or tiny with the displayed derivative saving, giving at most
\[
 2\int_\delta^1 du/u + (8M/\varepsilon)\int_0^\delta du
\]
by Mertens' formula. The replacement can be made by enlarging each interval by $O(k/L)$ and bounding the smooth factors using the enlarged coordinates before taking the limit. This proves (5). No constant uniform in $k$ is required in the vanishing errors since all $k$ are bounded once $\varepsilon$ is fixed.

For $k>M$ use the same proof without extracting any tiny factors. The right side of (5) then has base $2\log(1/\eta)=8h$. For $k\le M$ its base is $2h+O(\log h)$. By the factorial lower bound $(j/e)^j$ at $j=k-2$, the exponential rate for $k/h\to c$ in the latter case is at most
\[
               -1+c\log(2e/c),
\]
using the continuous value $-1$ at $c=0$. It is strictly negative on $[0,.373]$ and $[4.32,24]$. For $k>M$ the rate at $c=24$ with $8e$ in place of $2e$ is also strictly negative and successive terms have ratio less than $1/2$ eventually. Therefore the even layers outside $.373h<k<4.32h$ cost $o_*(\Pi)$ absolutely. This last conclusion also holds for the extra $Y$ truncation.

## 5. The even model and the unrestricted progression formula

Return to the common smooth $\Phi$. In (4) the right side vanishes on odd squarefree inputs by complement symmetry, even for primes. Sum first over all squarefree $P^-(n)\ge x^\eta$. In the model, use the density (6) of the window as in §4. Set $f(u)=1_{u\ge\eta}/u$ and
\[
 B_\pm(u)=\sum_{j\ge1}\frac{(\pm1)^j}{j!} f^{*j}(u)
\]
on the positive axis, with additive convolution. These are finite sums on every compact interval. Because the right side of (4) already kills the odd orders, the normalized model contribution tends to
\[
             -\tfrac12\int_0^1\Psi(u)B_-(u)B_+(1-u)\,du.                \tag{6}
\]
Indeed the chosen divisor has $i\ge1$ factors and its complement has $j\ge1$ factors, with multiplicity $1/(i!j!)$ and sign $(-1)^i$. Empty groups are excluded by support. The projection measure in the change of variables has unit Jacobian.

Multiplying the convolution by the sum of coordinates gives
\[
 u B_\pm(u)=\pm\left(1+\int_0^{u-\eta}B_\pm(v)\,dv\right)
       \quad (u\ge\eta).
\]
Thus $0\le B_+\le1/\eta$ by induction. For $D(s)=1+\int_0^sB_-(v)\,dv$, differentiation and matching at $\eta$ yield
\[
 D(s)=1\quad (0\le s\le\eta),\qquad
 sD(s)=\int_{s-\eta}^{s}D(v)\,dv\quad(s\ge\eta).
\]
A first zero is impossible, so $D$ stays positive and is nonincreasing by the formula for $B_-$. Hence $D(s)\le(\eta/s)D(s-\eta)$, giving $D(s)\ll_A\eta^A$ for every fixed $A>0$ on $[.3,1]$ as $\eta\downarrow0$. This proves that (6) is $o_*(1)$. Removing the rough portion $P^-(n)\ge z$ costs only $O(\varepsilon)+o_\varepsilon(1)$ after normalization by the even rough sign and thin strips of §3. The already discarded orders cost $o_*(1)$ by §4. We may therefore keep only $a_n$ in $R_{\rm even}$. Inserting this and (3) in the prime identity from $\sum w_nH(n)=o_\varepsilon(\Pi)$ proves (1).

Conversely, replace $a_n$ in $R_{\rm even}$ by $w_n$ for $o_*(\Pi)$ cost, restore the discarded orders and the rough portion, and use (4) now summed over all orders. Return to $t(d)$ and extend to all $n$ with (3) for $\Psi$. The result is
\[
 R_{\rm even}=-\tfrac12\sum_{x/2<n\le x}w_n
                \sum_{d\mid n}\mu(d)\Psi(t(d))+o_*(\Pi).
\]
Bombieri–Vinogradov below $x^{1/2-\varepsilon^4}$ at each fixed $\varepsilon$ gives (2). The $Y$-truncated coefficient has the extra term identified in §4. No transfer of (6) or (2) to that truncation is being assumed.

The odd part in (1) also admits the compact finite prime bands of [compact §3](ford-compact.md#3-from-the-signed-window-to-finitely-many-prime-bands). In the right coefficient replace $\lambda(d)$ by $\mu(d)$ and multiply by $1_{\Omega(r)\ {\rm even}}$. The least-prime pairing is exact since $n=pr$ is squarefree. Choose the mesh only after $\varepsilon,\eta$ and the desired loss are fixed. This keeps the odd term on the original compact support.

## 6. Large even mass of both signs

The following lower bound shows why the order of parameters matters. Work on the model simplex of normalized exponents. Fix $0<c<\alpha<1$ and put
\[
 r=\varepsilon^\alpha,\qquad b_0=.01,\qquad
 m=2\lfloor ch/2\rfloor,\qquad k=m+2,\qquad
 J=\log(b_0/r).
\]
There will be $m$ small exponents $s_i\in[r,b_0]$ and two large exponents $v,v'=1-v-\sum s_i$. Use the probability measure $ds_i/(Js_i)$ on the small coordinates independently. For a specified subset $A\subseteq[m]$, write $s_A=\sum_{i\in A}s_i$. With probability at least $.8$ for all sufficiently small $\varepsilon$, both of the following hold:
\[
 \sum_i s_i<.1,\qquad |s_A-s_B|>6\varepsilon\quad\text{for all }B\ne A.
                                                                    \tag{7}
\]
For the first condition use the expectation $m(b_0-r)/J\le .01$ eventually. For a violation of the second, let $I=A\triangle B$ be nonempty and let $i$ have largest coordinate among those in $I$. Conditional on the other coordinates, $s_i$ must lie in an interval of length $12\varepsilon$ above $W=\max(\{r\}\cup\{s_j:j\in I\setminus\{i\}\})$. The probability is at most $12\varepsilon/(JW)$. For a fixed $A$ there is exactly one $B$ for each $I$. Summing over $i$ and the choices of $I\setminus\{i\}$, the union bound gives
\[
 \frac{12m\varepsilon}{J}
 \left(\frac{2^{m-1}}{b_0}+
       \int_r^{b_0}\left(1+\frac{\log(s/r)}J\right)^{m-1}\frac{ds}{s^2}
 \right)
 \ll_{c,\alpha} \varepsilon/r .
\]
Here $1/W=1/b_0+\int_W^{b_0}ds/s^2$. The power in the integrand is at most $(s/r)^{(m-1)/J}$ with exponent bounded away from one, and the first term is also $O(1/r)$ by the same bound at $s=b_0$. This proves (7) uniformly in $A$.

For each nonempty proper $A$ satisfying (7) let
\[
                     |v+s_A-1/2|\le\varepsilon/2 .
\]
The intervals for distinct eligible $A$ are disjoint at fixed small coordinates. Both $v$ and $v'$ lie above $.39$ and below $1/2-r+\varepsilon/2$, so they exceed the rough cutoff and individually lie below the $Y$ exponent. A divisor near half must use exactly one large coordinate. By (7) the only complementary pair in the support of $\Psi$ is $v+s_A,v'+s_{A^c}$, and both give $\Psi=1$. Thus
\[
                           H(n)=(-1)^{|A|}.
\]
The strict margins also give the same exact result with $t(d)$ instead of the normalized exponents for large $N$. With the $Y$ truncation all contributing terms are unchanged since a divisor with both large primes already lies beyond the cutoff. These examples also give the same values for the original window's $\lambda$ with the smooth $\Phi$, since the large part of a contributing divisor is either one or a single prime.

For either parity there are $\gg2^m$ nonempty proper choices before imposing (7), each retaining at least $.8$ of the product measure. The [model formula](../scout/ford-window.md#3-rough-products-at-a-fixed-even-integer) applies for each fixed $\varepsilon$ since these are finite polytope conditions on exponents bounded below by $r$. Divide by $m!2!$ for the ordering within the two scales. Equivalently sum over the fixed labeling and divide by that factor as a lower bound. The large-coordinate density $1/(vv')$ is at least one. Consequently for each sign the model mass is at least
\[
 \gg \Pi\,\varepsilon\,2^m J^m/m!
  =\Pi\exp\!\left(\big[-1+c\log(2e\alpha/c)+o(1)\big]h\right)             \tag{8}
\]
in the iterated limit, where the exponential expression follows from Stirling’s formula. On points where $a_n>0$ we have $b_n/a_n=C_y/\log(N-n)=o(1)$. The total $a_n$ on $P^-(n)\ge x^{r/2}$, which contains the selected region for large $N$, is $O_r(\Pi)$ by the upper sieve. Thus removing all points with $a_n>0$ leaves (8) at the stated scale, and $w_n=-b_n$ on the remainder. This proves the claimed actual signed-parts obstruction by taking $c=.8,\ \alpha=.9$, for which the exponent in brackets tends to more than $.44$. The choice $\eta=\varepsilon^4$ retains these points.

More generally, let $c_0$ be the smaller positive root of $c\log(2e/c)=1$, between $.373$ and $.374$. Each fixed $c\in(c_0,1)$ permits $\alpha$ sufficiently close to one to make (8) diverge after normalization. Below $c_0$ the upper calculation in §4 deletes these even orders absolutely with every fixed strict margin. Thus there is a transition in the absolute cost already at the first root. For any alternative small-prime cutoff, each of the examples in (8) lies either in the discarded small-factor part or in the retained even part. The sum of the two absolute costs still diverges.

This is a failure of absolute deletion. Neither a lower bound on the two signed parts separately nor the small signed model controls the signed prime discrepancy in (2). To reduce (1) to the odd test alone one would still need an upper estimate for that discrepancy, or a different argument exploiting its interaction with the odd term.
