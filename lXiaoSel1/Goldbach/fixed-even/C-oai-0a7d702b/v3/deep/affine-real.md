# Two genuine prime values under the original short-list law

Batch 53, second item, dioph. Local paper deduction, 12 December 2026. All seven fixed inputs matched. Use the exact law, trimming and normalizers of [short-list](short-list.md), [its audit](audit-short-list.md), [joint](../slopes/joint.md) and [marked-prime-errors](../scout/marked-prime-errors.md). I use the same range and elementary sieve ideas as [rough-prime-graphs](../scout/rough-prime-graphs.md). This argument only needs single-row arithmetic before the randomization.

## 1. Statement

Let $N$ be sufficiently large and even, $L=\log N$, $H=N/2$, $S=\mathfrak S(N)$, $0<a<.01$ sufficiently small and fixed, $\rho=1/4-a$. Keep $1\le W\le L^4$, $D=L^4W/S^2$, the original prime $N/Q<p<2N/Q$ on each dyadic block, independent uniform slopes $0\le A,C<s=\lceil pD/Q\rceil$ and independent uniform intercepts $b,d\bmod p$, independently across blocks. Write
\[
 k_q=[Aq+b]_p,\qquad j_q=[Cq+d]_p,\qquad x_k=N-qk .
\]
Use every complete dyadic block in the band
\[
                 N^{.13}\le Q,\qquad 2Q\le N^{2/15}.                 \tag{1}
\]
There are $(2/15-.13)L/\log 2+O(1)$ such blocks. The $q$ are primes in $[Q,2Q)$ with $q\nmid N$.

For an **absolute** $\xi>0$, let $C_Q$ count those labels on retained common arcs of length at least $Q/(DL^9)$ with $k_q\ne j_q$ such that for each $k\in\{k_q,j_q\}$

* $x_k$ is a prime in $[N/4,3N/4]$,
* $k$ is squarefree with $P^-(k)>q$ and $(k,N)=1$,
* the original mark satisfies $w_{qk}\ge\xi^2$.

Put $Y=\sum_{Q\text{ in (1)}} L^4 C_Q/(QS^2)$. There are absolute $c,C_0>0$ such that for every such $N$,
\[
 \begin{aligned}
 \mathbb E Y&\ge c,\quad
 \Pr(Y\ge c/2)\gg 1,\qquad \Pr(Y<c/2)\le C_0/W,\\
 \Pr\left(C_Q\ge c S^2 Q/L^5\ \text{for every block in (1)}\right)
      &\ge 1-C_0 L^2/W .                                           \tag{2}
 \end{aligned}
\]
Decrease $c$ in the block assertion if necessary. In particular $W=L^4$ gives simultaneous success except with probability $O(L^{-2})$. All these events may require $A,C$ nonzero and distinct in the blocks in (1) at an additional $N^{-.7}$ probability cost for large $N$.

The triples counted contribute $\gg Y$ to the **positive sub-sum** of the original sampled variable
\[
 \sum_Q\sum_q\frac{p^2}{BB_q}1_{k_q\ne j_q}G_{q,k_q}G_{q,j_q}
\]
restricted to those long arcs, also to its genuine prime times prime term with the same weights. Constants are independent of $a$, with the large-$N$ threshold allowed to depend on $a$. The band in (1) suffices for a lower bound on the positive sub-sum over all eligible blocks. No distribution assertion for every block outside (1) is needed.

## 2. Row count with the full reflected interval

Write $K=K_q=H/q$, $t=\log q/L$ and $P(x)=1_{\mathbb P}(x)\log x$. In the full central interval let $M_q$ count the $k$ satisfying the three bullets, before graph selection. I claim
\[
 M_q\ll S K/L^2\ \text{for every }q,\qquad
 M_q\ge S K/L^2\ \text{outside }O_J(QL^{-J})\text{ labels per block}       \tag{3}
\]
for every fixed $J$. Here and below the ranges in (1) are essential.

First count $k$ with $x_k$ prime and $P^-(k)\ge q$. For squarefree $d$ composed of primes below $q$ and coprime to $N$,
\[
 \sum_{k:\ d\mid k,\ x_k\in [N/4,3N/4]} P(x_k)
       = H/((q-1)\varphi(d))+O(E(qd)),
\]
where $E(m)$ is maximal prime-log progression error on that interval in reduced classes. Primes dividing $N$ need no sifting, since a prime divisor of $(k,N)$ would divide $x_k>k$. Use the ordinary linear lower sieve at cutoff $q$ and level $q^{2.7}$, as in [rough-prime-graphs §2](../scout/rough-prime-graphs.md) with the Iwaniec scan, Lemmas 2–3, now with density $g(\ell)=1/(\ell-1)$ at $\ell\nmid N$ and zero otherwise. The dimension-one condition follows by comparison with all odd primes. The product equals $(1+o(1))Se^{-\gamma}/\log q$ uniformly by Mertens, including the missing factor 2 and omitting only a negligible tail at divisors of $N$ above $q$. Since $f(2.7)=2e^\gamma\log(1.7)/2.7$, the main lower bound after division by $L$ is
\[
 (1+o(1))\frac{2\log(1.7)}{2.7t}\frac{SK}{L^2},\qquad
           \frac{2\log(1.7)}{2.7t}\ge 2.9479 .
\]
Indeed $P(x_k)\le L$ here. The total absolute remainder before division is $\ll_J NL^{-J}$ in each block by ordinary maximal Bombieri–Vinogradov, since $qd\le N^{37/75}$, $\ell=q$ was omitted, and the number of possible prime divisors $q\ge N^{.13}$ of a modulus in this range is bounded. The same conclusion for prime-log weights follows from the von Mangoldt version by the trivial proper-power count at each modulus. Increasing $J$ gives the stated exceptional size even if we require the row remainder to be $\le K/L^3$. Removing $q\mid k$ and squares $\ell^2\mid k$, $\ell>q$, costs $O(K/q)$ by counting on $1\le k\le 3K/2$. This leaves at least $2.94SK/L^2$ squarefree rough candidates on each good row.

## 3. An absolute cutoff on the mark

For such a candidate write $k=dr$, with $r$ its largest prime, and $U=N/(qd)=2K/d$, $z=\log U/L\ge .13$. I use the following explicit two-root bound.
\[
 \#\{U/4\le r\le3U/4:\ r,\ N-qd r\ \text{prime}\}
               \le 10\,\frac{S K}{d z^2 L^2}.                       \tag{4}
\]
Here $(qd,N)=1$ and the factors of $qd$ are at least $N^{.13}$. To verify the constant, use the upper Selberg square of radius $R=U^{.46}$ for the integer variable $r$ with one forbidden class at each prime dividing $Nqd$, two otherwise. Put $\nu_\ell$ equal to this number. The quadratic minimum is $1/G_R$ with
\[
 G_R=\sum_{m\le R}\mu^2(m)\prod_{\ell\mid m}\frac{\nu_\ell}{\ell-\nu_\ell}
        =(1+o(1))\frac{(\log R)^2}{2S}.
\]
Indeed diagonalizing the square with $h(\ell)=\nu_\ell/\ell$, $g=h/(1-h)$ on primes gives $\sum_m g(m)^{-1}(\sum_{m\mid n}\lambda_n h(n))^2$ on squarefree indices. The inner sums equal $\mu(m)g(m)/G_R$ at the minimum with $\lambda_1=1$. Inversion gives $|\lambda_n|\le\prod_{\ell\mid n}(1-h(\ell))^{-1}\le U^{o(1)}$, so the CRT remainder costs $R^2U^{o(1)}$. Both prime values exceed $R$ in the specified interval.

For the asymptotic, convolve the summand with the inverse of $\tau(n)/n$. The resulting coefficients $b$ have local polynomial $(1-T/\ell)^2(1+g(\ell)T)$. Away from $Nqd$ the nonconstant coefficients are $O(\ell^{-2})$ in total absolute value. At divisors of $Nqd$ they are $O(1/\ell)$. Consequently $\sum |b(m)|(1+\log^2 m)\ll(\log L)^{O(1)}$ by expanding the first two logarithmic moments and splitting prime divisors at $L$, using $Nqd\le N^2$. Also $\sum b(m)=1/\mathfrak S(Nqd)=(1+o(1))/S$ since $qd$ is rough. Now use $\sum_{n\le v}\tau(n)/n=\frac12\log^2v+O(1+\log v)$, bounding the omitted tail by the second logarithmic moment. This proves the asymptotic uniformly. The interval length is $U/2=K/d$ and $2/.46^2<10$, proving (4). Summing (4) over $d$ gives the upper half of (3), because $\sum_d1/d\ll1$ by the prime harmonic sum on $[N^{.13},N]$.

Since $2t>\rho$, write $w_{qk}=\Xi^2$ with
\[
       \Xi=1-\sum_{\ell\mid qk,\ \ell<N^\rho}
                         (1-\log\ell/(\rho L)).
\]
If $r\ge N^\rho$, then the near-zero set $|\Xi|\le\xi$ costs $O((\xi+1/L)SK/L^2)$ with an absolute constant. Indeed with only $q$ entering one has $\Xi=t/\rho\ge .52$. Otherwise fix an entering prime $\ell\mid d$ and write $d=\ell d'$. For each $d'$ the allowed interval in $\log\ell/L$ has length at most $2\rho\xi$, giving reciprocal mass $O(\xi+1/L)$ by Mertens. Apply (4) with $z\ge .13$ and sum the bounded harmonic mass of $d'$.

If $r<N^\rho$, write $m=\omega(qk)$. Then $\Xi=1-m+1/\rho+O(1/L)$. For $m\ne5$ this is bounded away from zero absolutely. The $m=5$ case could cost uniformity as $a\downarrow0$. I discard this whole case using its volume. Write $k=r_1r_2r_3r$ with increasing prime factors, $d=r_1r_2r_3$, $u_i=\log r_i/L$ and $z=1-t-u_1-u_2-u_3$. We have
\[
 .13\le u_1\le u_2\le u_3\le z\le .25+(\log 4)/L<.251 .
\]
The four deficits from $.251$ are nonnegative, nonincreasing and have sum $.004+t<.14$. Thus $u_2>.18,\ u_3>.20,\ z>.216$. In the first three deficit coordinates the volume with fixed total is at most $.14^3/(6\cdot24)$. Indeed the unrestricted simplex has volume $(.004+t)^3/6$, and the 24 orderings have equal volume, since swapping a coordinate with the omitted fourth has Jacobian of modulus one. Prime harmonic summation in $u_1,u_2,u_3$ gives the measure $\prod_i du_i/u_i$ with $o(1)$ error. This holds uniformly in $t$ by inner and outer meshes of fixed small width, since the finitely many boundary planes have bounded area and each fixed box has the Mertens limit. Applying (4) yields a total at most
\[
 \left(\frac{10(.14)^3}{144(.13)(.18)(.20)(.216)^2}+o(1)\right)
                   \frac{SK}{L^2}<.88\,\frac{SK}{L^2}.
\]
Hence an absolute $\xi>0$ small enough leaves (3). In particular this step does not use an $a$-dependent lower bound for $|1/\rho-4|$.

## 4. Transfer to the exact intercept law and long arcs

Each fixed label has two independent uniform samples in $[0,p)$ even conditional on the two slopes. The entire row lies inside this interval since $k\le 3N/(4q)<p$. If $C_Q^0$ is the count before trimming, then
\[
 \mathbb E[C_Q^0\mid A,C]=\sum_{q\ {\rm in\ block}}\frac{M_q(M_q-1)}{p^2}
                         \asymp \frac{S^2 Q}{L^5}.                    \tag{5}
\]
This follows from (3), $K_q\asymp p$, the prime number theorem and the negligible deletion of $q\mid N$. The diagonal subtraction is exact. In particular one need not condition both slopes to fall in the smaller no-wrap boxes of the earlier proof. Such conditioning would lose a factor of order $D^{-2}$ in probability.

Apply the nonzero-coordinate completion of [audit-short-list §2](audit-short-list.md) to the indicator of the two good slope sets with the diagonal removed. Its row second moment equals its mean. After intercept orthogonality one extends just a slope with nonzero frequency in the nonnegative square, at cost $p/s$, and the labels are distinct modulo $p$. Thus
\[
 \operatorname{Var} C_Q^0\le (p/s)\,\mathbb E C_Q^0
              \le (Q/D)\,\mathbb E C_Q^0,\qquad
 \frac{\operatorname{Var} C_Q^0}{(\mathbb E C_Q^0)^2}\ll L/W .
\]
This uses the full random slopes for the variance. Formula (5) alone does not yield concentration for a prescribed pair of slopes.

There are $O(1+D)$ common arcs. Trimming loses at most $O(Q/L^9+D)$ integer labels per block for every seed, hence $o(S^2 Q/L^5)$ uniformly. With $Y^0$ the version of $Y$ before trimming, independence of blocks gives
\[
 \mathbb E Y^0\asymp1,\qquad
 \operatorname{Var}Y^0\ll \sum_{Q\text{ in (1)}}1/(LW)\ll1/W,\qquad
               0\le Y^0-Y\ll L^{-4}.
\]
Chebyshev, the second-moment lower bound for a nonnegative variable and the block union bound give (2). In fact for some absolute $c_1>0$ and **each fixed** $J$,
\[
                           \Pr(Y<c_1)\ll_J W^{-J}.                     \tag{6}
\]
Partition the blocks in advance into $2J$ groups of nearly equal size for integer $J\ge1$. Each group's untrimmed contribution has mean at least $c_2/(2J)$ for an absolute $c_2>0$ and variance $O(1/(JW))$. A group falling below half that lower mean has probability $O(J/W)$. If the total after trimming is below $c_2/8$, at least $J$ groups must fail for all sufficiently large $N$. Independence gives (6).

In (1), $s\ge pD/Q\gg N^{1-4/15}$, so a union bound for $A=0$, $C=0$ or $A=C$ gives the claimed negligible probability. With those degeneracies removed, one can further keep **primitive, irreducible, distinct** quadratics
\[
 F(v)=N-A v^2-(b-mp)v,\qquad F'(v)=N-C v^2-(d-m'p)v ,
\]
where $F'$ here denotes the second polynomial, with the two fixed wrap indices on the arc. Indeed positive prime values of a polynomial with content greater than one must equal that content, giving at most two labels. A primitive reducible quadratic factors into two integral linear factors. At a prime value one of these equals $\pm1$, giving at most four labels. These deletions lose $O(D)$ labels per block. The leading coefficients distinguish the polynomials and their equal nonzero constants exclude proportionality. On a retained arc with a hit the three polynomials $v,F(v),F'(v)$ have no joint local obstruction to primality. For primes up to 5 the hit itself supplies a unit class, and at every larger prime the product is a nonzero polynomial modulo that prime of degree at most 5. In particular on every successful block some retained arc contains $\gg S^2Q/(D L^5)$ genuine hits for such a pair, allowing a constant reduction. No predetermined polynomial pair is being estimated.

## 5. What this does for the original question

On (1), $B_q\ll K_q/L$ with an absolute constant by the same last-prime count as [joint (3)](../slopes/joint.md), since all marked prime factors exceed $N^{.13}$ and the mark is absolutely bounded there. Also $B\le 4H/L$ for sufficiently small fixed $a$ and sufficiently large $N$ by joint (4). At either hit $G_{qk}=w_{qk}(\log x_k-C_y)/S\gg L/S$ since $C_y\ll L^{1/10}$. Thus the product times $p^2/(BB_q)$ is $\gg L^4/(Q S^2)$, establishing the claimed absolute scale with the original denominators. The same is true if the two factors use genuine prime logs alone. For the original centered marks $c_{qk}=w_{qk}-A_q/V_q$, the correction is $O(S/L)=o(1)$ in this band, so these hits are positive there too.

This supplies a local calibration test for any proposed bound on the graph sum. It rules out discarding all genuine double-prime entries at $o(1)$ cost in absolute value, even on the retained long arcs and uniformly as $a$ decreases. Its proof uses one-prime estimates and the original intercept average, exploiting the row product in (5). Both complements $qk_q,qj_q$ are composite, so these hits are consistent with a central Goldbach miss. The mixed prime/model terms can cancel this positive part. The upper estimate on the **net** sampled discrepancy or a sufficiently likely low seed from [short-list §4](short-list.md) remains open. In particular this isolates actual polynomial prime values without supplying a reduction in the signed arithmetic difficulty of the original question.
