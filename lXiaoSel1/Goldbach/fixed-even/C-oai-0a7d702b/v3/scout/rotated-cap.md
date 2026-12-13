# Changing the position of the prescribed prime in the lower sieve

12 December 2026. Paper deduction using [K5 Proposition 7.1, pp. 17–18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) at the evidence level of [the paired-prime estimate](paired-prime-cap.md). The source is a preprint with a stated unconditional proposition. This application is conditional on that proposition pending independent verification. The [integer calculation](rotated-cap.py) uses only standard Python integer arithmetic. No new hypothesis on a signed sum is proved.

## 1. Statement

On the simplex $t_i\ge.148,\ \sum_{i=1}^5 t_i=1$, use the same notation and domains as in [the five-prime upper bound](k5-window.md). For all its fixed symmetric regions $U$,
\[
 \sum_{\substack{x/2<n\le x,\ \mu^2(n)=1,\ \Omega(n)=5\\ t(n)\in U}}a_n
       \le (3.429 V_5(U)+o_U(1))\Pi.                                   \tag{1}
\]
One can use the pointwise minimum of this coefficient, the paired-prime coefficients, and the following upper bounds, integrated against $dV_5$. The entries apply to the full simplex, so imposing $R=0$ or any other fixed polytope restriction is permitted.

| coordinate | interval | upper bound |
|---|---:|---:|
| smallest | $[.148,.160]$ | 3.419 |
| smallest | $[.160,.166]$ | 3.424 |
| largest | $[.220,.225]$ | 3.426 |
| largest | $[.225,.230]$ | 3.416 |
| largest | $[.230,.235]$ | 3.409 |
| largest | $[.235,.240]$ | 3.404 |
| largest | $[.240,.250]$ | 3.400 |
| largest | $[.250,.260]$ | 3.402 |
| largest | $[.260,.270]$ | 3.410 |
| largest | $[.270,.280]$ | 3.419 |
| largest | $[.280,.290]$ | 3.428 |

## 2. The two lower sieve levels

Recall the Buchstab subtraction in [the earlier calculation §2](k5-window.md). Use disjoint prime intervals for the five ordered factors on each retained box. Boxes with two factors in the same interval can be discarded for this argument at $o(\Pi)$ cost in the final weighted sum, by applying the previous 3.443 bound on a fixed strip $|t_i-t_j|\le\delta$ and then sending $\delta$ to zero. Thus the product set of a box is unchanged on choosing any one factor as the prime variable, and every product has at most one representation in the box.

Write $P$ for the lower endpoint of the chosen prime interval, $M$ for the product of the other four lower endpoints, $X=PM\asymp x$, $p=\log P/\log X$. Let $\ell$ denote a prime to be subtracted, $\ell\nmid N$, in an interval $[Q,(1+L^{-4})Q)$, and put $t=\log Q/\log X$, $u=1/t$. We improve only $128/25\le u\le9$, a subset of the old range up to immaterial endpoints as $X\asymp x$. The old level for a lower sieve at $Q$ has limiting exponent $d_0=(1-t)/2$. It gives a lower sieve function $f((u-1)/2)$ in the integrand for that subtraction.

In K5 (7.1) lines 1655–1698 let the modulus variables be bounded by $X^i,X^j,X^k$, respectively. Before the small losses, the conditions are
\[
 i\le p,\qquad
 2p+j+2k\le1,\qquad
 7/32+p+i+5j+2k\le2,\qquad
 2p+i+4j+3k\le2.                                                       \tag{2}
\]
The factor $N^{7/32}$ costs $X^{7/32+O(1/L)}$. We can put the prescribed prime $\ell$ at any one of the three positions. Its position contributes $t+O(1/L)$ to (2). The other two positions form the available lower sieve level $X^d$. The limiting choices used here are
\[
 \begin{array}{c|c|c}
 \text{prime position}&d& (i,j,k)\\ \hline
 1&d_1=\dfrac{153}{256}-\dfrac{7p}{8}-\dfrac{t}{8}
      &(t,2p+2d_1-1,1-2p-d_1)\\[3pt]
 3&d_3=\min\left(1-p-2t,\dfrac{57}{160}+\dfrac{3p}{5}-\dfrac{2t}{5},
                         \dfrac12+\dfrac p4-\dfrac{3t}4\right)
      &(p,d_3-p,t).
 \end{array}                                                           \tag{3}
\]
In position 1, require $t<p$ and use only $.148\le p\le.1775$. The middle two inequalities of (2) are equalities. The last left side is $509/256-3(p-t)/8<2$. Here $j=25/128+(p-t)/4$, and $k=1-2p-d_1$ is positive. In position 3 use $.220\le p\le.314$. Substituting $i=p$ gives precisely the three bounds defining $d_3$. The old choice is retained if the new level gives no improvement.

For either new choice cap $d$ at $4t$ by decreasing $j$ if necessary. This leaves both free exponents positive. Indeed, in position 1 the old $k$ is $103/256-9p/8+t/8<.27$, whereas $4t\ge4/9$. In position 3 the retained level before small losses is at least $d_0\ge.402$ and $i\le.314$. Now decrease the capped $d$ by $40\eta$ for a sufficiently small fixed $\eta>0$. In position 1 decrease $j$ by that amount, retaining $i=t$ and $k$. In position 3 decrease $i$ by $2\eta$ and $j$ by $38\eta$. These changes give the three required margins $8\eta,15\eta,15\eta$ and more. Position 1 is used only when the numerical cell forces $p-t$ above a fixed positive lower bound. Thus $i\le p-\eta$ as well. All $O(1/L)$ changes of exponents, including from the actual prime boxes, are harmless for large $x$. The lower sieve threshold obeys $Q\le X^{d/2}$ after the losses because $d_0/t\ge2.06$ and $u\le9$.

### Applying the separated remainders

At each fixed $Q$ apply [Iwaniec Theorem 1 (8), (9), p. 309](https://matwbn.icm.edu.pl/ksiazki/aa/aa37/aa37127.pdf#page=3) to the multiset $\mathcal B_\ell$ of multiples of $\ell$ among $N-vw$, with $v$ the selected prime and $w$ the product of the four other primes. The main mass is $C/(\ell-1)$ for $C$ products in the box. The local sieve fractions at primes $r<Q,\ r\nmid N$ remain $1/(r-1)$. This uses $\ell\ge Q$ and the same hypotheses on the dimension and prime powers as in [the paired-prime argument §3](paired-prime-cap.md). The two free exponents in (3) prescribe the two ranges of Theorem 1. Its weights are independent of $\ell$ and of the sequence. At each fixed accuracy there are only a bounded number of products of 1-bounded weights. Use its final clause imposing $mn\mid P_{\mathcal P}(Q)$ on the two free variables. Then $(mn,\ell)=1$.

Summing the signed remainders in $\ell$, the main term $C/((\ell-1)\varphi(mn))$ can be replaced by the coprime main term with denominator $\varphi(\ell mn)$ at cost $O(X L^3 x^{-.14})$ per interval and box. Indeed each prime divisor of $vw$ exceeds $x^{.14}$, and summing $1/\varphi(\ell mn)$ over multiples of any one such prime in any one position loses this factor. Impose the free variables' squarefree restriction separately with $\sum_{e\mid(m,n)}\mu(e)$. For a fixed $e$ the three variables now carry separated weights, with the $\ell$-weight supported in its given prime interval. The dyadic argument using (2)–(3) gives any fixed logarithmic saving by K5 Proposition 7.1. The selected prime sequence satisfies the uniform Siegel–Walfisz and roughness hypotheses by K5 pp. 17–18. No prime factor of the other four is small. For $e>L^{A+8}$ use $|\Delta(q)|\ll X/\varphi(q)$ exactly as in [the paired-prime argument §3](paired-prime-cap.md), since $q\ll X^{.6}$ by (2) or (3), and the multiplicity is bounded. This costs
\[
     \ll XL^3\sum_{e>L^{A+8}}1/(e\varphi(e)) \ll_A XL^{-A}.
\]
Increasing the saving exponent in K5 absorbs the other values of $e$ and all the boxes and intervals. This argument uses the original remainder sign up to the separated estimate. The extra prime positions do not require an estimate summed absolutely over sieve moduli.

Take the same limits in the sieve accuracy, level losses and lower endpoint as in [the earlier calculation §2.3](k5-window.md). The old coefficient $K_0<3.443$ is reduced by the integral of the increase of $e^{-\gamma}f$ on the indicated $u$-interval. Arbitrarily small boundary strips at the fixed cell endpoints may be discarded. For a fixed prime box one may change the selected prime and its position at each $Q$. The same product set is counted for every choice, so their improvements enter by a pointwise maximum, never by adding competing subtractions on one cell.

## 3. Integer certificate

For $2\le s\le4$ write
\[
       G(s)=e^{-\gamma}f(s)=2\log(s-1)/s.
\]
It is increasing there since $s/(s-1)-\log(s-1)\ge4/3-\log 3>0$. The old argument $s_0=(u-1)/2$ lies in $[2,4]$ throughout $128/25\le u\le9$. The new arguments, capped at 4, are
\[
 \begin{split}
 s_1&=\left(\frac{153}{256}-\frac{7p}{8}\right)u-\frac18,\qquad t<p,\\
 s_3&=\min\left((1-p)u-2,\
            \left(\frac{57}{160}+\frac{3p}{5}\right)u-\frac25,\
            \left(\frac12+\frac p4\right)u-\frac34\right).
 \end{split}
\]
Only improvements over $s_0$ are used. A negative or small new argument may be clipped at 2.

In [rotated-cap.py](rotated-cap.py) the integers $T=20000,\ U=1000,\ B=4000$ provide the grid denominators for prime exponent, $u$ and $s$. Write $p_{\min},p_{\max}$ for the smallest and largest coordinates. In the routine for a cell, assume
\[
 p_{\min}\in[a,b]/T,\qquad p_{\max}\in[c,d]/T,\qquad
 u\in[n,n+1]/U .
\]
A zero interval disables its option. For $s_1$ require $na>TU$ and use $p=b/T$. For $s_3$ use $d/T$ in the first term and $c/T$ in the other two terms. Both new choices use $u=n/U$ and round $s$ down to the grid. For $s_0$ take the right endpoint, exact on the grid. The positive part of the resulting difference, after rounding the new $G$ down and the old $G$ up, is a lower bound on the gain everywhere on the cell.

To bound $G(k/B)$, set $z=(k-2B)/k\in[0,1/2]$. Then
\[
   G(k/B)=\frac{4B}{k}\sum_{j\ge0}\frac{z^{2j+1}}{2j+1}.
\]
The function named lower uses 24 terms at scale $10^{12}$. Rounding down the initial $z$ and multiplying by the exact $z^2$ with downward rounding at each step loses less than $4/3$ scale units on any power. Division by $2j+1$ loses less than one more unit beyond this bound. The prefactor is at most 2, its final rounding loses less than one unit, and the scaled remaining tail is at most $2\cdot10^{12}2^{-49}/(49(1-1/4))<1$. Therefore adding 256 units suffices for the upper bound. The calculation uses only integer operations, with the final integral rounded down after summing the cells.

The script SHA-256 is 7D230A54FEB9EB8F362AC193FF8F7C328273701FD0FBCC3F469BE1D751F5AF79. Run it with Python 3. The minimum certified gains are

| case | lower bound |
|---|---:|
| $.148\le p_{\min}\le.1715$ | .014416918738 |
| $.220\le p_{\max}\le.290$ | .015159930479 |
| $.1715\le p_{\min}\le.1775,\quad p_{\max}\ge.290$ | .016843644523 |

The last line uses $p_{\max}\le1-4p_{\min}$ and both rotations, taking the maximum at each $u$. If $p_{\max}\ge.290$ then necessarily $p_{\min}\le.1775$. In every remaining case $p_{\min}\ge.1715$ and $p_{\max}\le.220$. Their sum $s$ satisfies
\[
       .378625=.25+.75\cdot.1715\le s\le .25+.75\cdot.220=.415
\]
by bounding the mean of the other four coordinates between the appropriate extremes. Hence [the paired-prime bound](paired-prime-cap.md) gives
\[
   2/h(s)\le 2/.583425 < 3.429.
\]
Together with $3.443-.014=3.429$ and the strict certified gains above .014, this proves (1). The same script prints the interval gains used in §1. Each listed coefficient is rounded upward from 3.443 minus the certified gain. A fixed partition on the simplex combines these options with the paired-prime estimate as in its §3.
