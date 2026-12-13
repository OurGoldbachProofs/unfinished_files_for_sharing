# A positive companion estimate at every target for one family of moduli above the square root

12 December 2026. Batch 31. This paper argument uses the progression input (3) of [the fixed box, §§1–4](direct-box.md), checked [here](audit-direct-factor.md) from Karalis–Cleveland's preprint, Proposition 7.1. It needs nothing from the withdrawn separation claim. The analytic step below uses [Duke, Friedlander and Iwaniec, Invent. Math. 128 (1997), Theorem 2, p. 24](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=2). No GRH or zero-density conjecture is used.

Let $N=2x$ be any large even integer, $J=[x,3x/2)$, $L=\log x$, $\Pi=x/(2L)$. Let $\mathcal H$ consist of products of primes with exponents to base $x$ in $[.149,.14901]$, $[.150,.15001]$, $[.20120,.20121]$, respectively, coprime to $N$. Write $T=\sum_{q\in\mathcal H}1/q$, $A(v)=\sum_{q\in\mathcal H}1_{q\mid N-v}$. Then
\[
  \liminf_{N\to\infty}\frac{\sum_{v\in J,\ v\ {\rm prime}}A(v)}{\Pi T}
                  \ \ge\ .817 .                                            \tag{1}
\]
The corresponding limsup is at most $1.449$ by the earlier calculation. The prime variable here is $v$. Each incidence imposes a composite divisor on $N-v$, so (1) does not count a single Goldbach representation. It estimates one possible source of signed error.

## 1. A divisor comparison at and just above the central point

For arbitrary complex $|c_d|,|b_q|\le x^{o(1)}$, supported on $d\le x^{.5011}$ and $q\in\mathcal H$ respectively, one has
\[
 \sum_{(d,q)=1} c_d b_q
 \left(\#\{v\in J:d\mid v,\ q\mid N-v\}-\frac{|J|}{dq}\right)
                      \ll x^{1-.00005}.                                  \tag{2}
\]
Indeed choose $W$ supported on $[1,1.5]$, equal to one except in the two edge strips of width $\delta=x^{-.0001}$, with $\|W\|_\infty\le1$ and $\|W^{(j)}\|_1\ll_j\delta^{1-j}$ for $j\ge1$. Both the sharp count and its length term incur a total change $O(x^{.9999+o(1)})$. This uses the divisors of $v$ and $N-v$ for the count and the elementary double harmonic bound for the main term. The coprimality assumption lets us count $v=dm$ with $m\equiv N\bar d\bmod q$. Poisson summation cancels the smoothed main term exactly. The remaining sum has frequencies $h\ne0$ and summands
\[
 c_d b_q e(hN\bar d/q)\frac{x}{dq}\widehat W(hx/(dq)).
\]
For $|h|>x^{.002}$ the absolute total is negligible to any power. Indeed $dq\le x^{1.00133}$ and $|h|x\delta/(dq)\ge x^{.00057}$, permitting arbitrarily many integrations by parts and summation of the tail.

On each dyadic rectangle $(D,2D]\times(Q,2Q]$, every partial rectangle exponential sum with coefficients $c_d b_q$ is bounded by DFI with the same norms, using $a=|h|N$ and conjugating as needed. The bound is
\[
 x^{o(1)}(DQ)^{1/2}(|h|N+DQ)^{3/8}(D+Q)^{11/48}
       \le x^{.992+o(1)}
\]
since $1.0014/2+1.002(3/8)+.5011(11/48)<.992$. A bounded singleton range can also be estimated trivially. The cost of two-dimensional partial summation for the omitted Fourier weight is $O(\delta^{-2}/|h|)$. In fact writing $u=hx/(dq)$, for $0\le j\le2$ each $u^{1+j}\widehat W^{(j)}(u)$ is $O(\delta^{-j})$ by $1+j$ integrations by parts on $t^jW(t)$. These terms bound the weight and its first and mixed logarithmic derivatives after division by $h$. The sum over frequencies and dyads is therefore within (2).

## 2. A lower polynomial surviving exact factor deletion

Let $i,j,k$ count distinct factors of $v$ that are primes in the exponent bands $S=[.098,.151]$, $M=[.274,.301]$, $G=[.424,\infty)$, respectively. Let $h$ count only those in $G$ at most $\sqrt{3x/2}$. Define
\[
 B(v)=1-i-j-h+\binom i2-\binom i3+\tfrac13ij.
\]
This is a sum over divisors $d\le\max(\sqrt{3x/2},x^{.453})$ with bounded coefficients whose absolute harmonic sum is $O(1)$. Fix small $\eta>0$ and presieve at $x^\eta$. Use the two [disjoint block weights in §2](audit-direct-sieve.md), with $.02$ in the definition of $m$ replaced by $.001$, so $\log_x e\le .0005+6\eta<.001$ for all sufficiently small $\eta$. Their relative main-term difference is $o(\eta)$ as $\eta\downarrow0$. For each sign of the coefficient of $d$, use the corresponding upper or lower bracket, and reverse the choices for the opposite bound. As $d$ has no prime below $x^\eta$ the products $de$ are disjointly factored and their coefficients are bounded. They satisfy $de\le x^{.5011}$ for large $x$. All remainders in a given bracket are summed together by (2), with $b_q=1$, rather than taking a separate absolute value at each $d,q$. Non-coprime pairs contribute zero to the actual count and dropping their main terms costs $O(x^{1-.149+o(1)})$ as each fixed $d$ has at most three primes, $e$ is coprime to $q$, and the harmonic mass of $q$ divisible by one such prime is $O(x^{-.149})$. The constant sequence $T$ uses elementary counting. Thus
\[
 \lim_{\eta\downarrow0}\limsup_N
 \frac{\left|\sum_{v\in J,\ P^-(v)\ge x^\eta}B(v)(A(v)-T)\right|}{\Pi T}=0
\]
since $T$ tends to a positive constant and the presieve main term divided by $\Pi$ is $O(1/\eta)$ at fixed $\eta$.

By (3) of the earlier test, delete every product with a prime outside $S,M,G$ of exponent at least $\eta$. On squarefree products, the coefficient on $b$ in the sums over $v=pb$ is $B(b)1_{P^-(b)\ge x^\eta}/(1+\#\{\text{good prime divisors of }b\})$. The absolute bound and independence from $p$ are unchanged, including for $h$. The squareful error is $O_\eta(x^{1-\eta})$ at fixed $\eta$. Hence on the support of squarefree products with all factors in $S,M,G$ the signed sum of $B(v)(A(v)-T)$ is $o(\Pi T)$. That support is independent of small $\eta$.

For primes $B=1$. For every composite on the remaining support $B\le0$. If $i=0$ then $j\ge1$ or $k=2$ with $h\ge1$. If $i\ge1$ then $B=-\binom{i-1}3+(i/3-1)j-h$. This is nonpositive for $i\le3$. For $i\ge4$, $j\le2$ and $\binom{i-1}3\ge2(i/3-1)$. Thus (1) follows if the unweighted model loss from these composites, divided by $\Pi$, is at most $.183$ in the limit.

## 3. Outward rational bound for the loss

Use the PNT harmonic simplex measure with separate factorials for unordered primes in each band, as in [the upper bound](audit-direct-sieve.md). All limiting faces used below have zero measure in their respective dimensions. Write $s=.433>\log(151/98)$, $m=.095>\log(301/274)$. Necessarily $0\le i\le10,0\le j\le3,0\le k\le2$. Skip counts if the lower limits add to more than one, or their upper limits (one for $G$) add to less than one. Always $h\le k$, and $h\le k-1$ for $k>0$ when $.151i+.301j+.5k<1$. For two $G$ primes alone their ordered smaller member is below the cutoff, and both fall below it only on a strip of limiting measure zero. They therefore have zero limiting loss.

For $k=0,1$ use the following mass bounds, respectively, from eliminating one coordinate,
\[
 \frac{s^i m^j}{i!j!}\left(\frac i s+\frac j m\right),\qquad
 \frac{s^i m^j}{i!j!\max(.424,1-.151i-.301j)}.
\]
The only remaining $k=2$ case is $(i,j)=(1,0)$. Its exact limiting mass, using the smaller $G$ factor, is
\[
 \int_{.098}^{.151}\frac{\log((.576-t)/.424)}{t(1-t)}\,dt.
\]
Bound on each interval of length $.001$ by using the left endpoint for the logarithm and $t$, the right endpoint for $1-t$. The [integer certificate](direct-minorant.py) bounds the logarithms from above by truncating the atanh series with a geometric tail. Multiplication by the worst permitted $-B$ and addition give total upper bound between $.182703$ and $.182704$. This proves (1). The arithmetic in the certificate is exact, while the analytic statements require separate review.
