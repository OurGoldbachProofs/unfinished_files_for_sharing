# R5: positive occupancy of the true two/three-factor rows on a fixed band

**Paper candidate for independent review.** Input: [prime-support-transfer.md](prime-support-transfer.md), [adaptive signed upper sieve](../../round04/repository/adaptive-double-hit.md) and [joint cutoff](../../round04/repository/joint-cutoff.md). [Exact arithmetic](occupancy.py), [outward-rounded output](occupancy.json). Run locally with **py -3 -B occupancy.py**. No claim about an individual row, a true-pair asymptotic, or a twin prime.

## 1. True lower occupancy for selectors

Write $u_q=\log q/\log X$, $Y_q=X/q$, $L=\log X$, $M_0=X/L$, $S$ the twin singular series and $H=SM_0/L$. Use the R3/R4 rows $M_q=|\mathcal H_q|$, $T_q=\sum_{h\in\mathcal H_q}\Lambda(qh+2)$, where $X<qh\le2X,\ P^-(h)\ge q,\ \Omega(h)=1$ or 2. Set $A_q=N(\{qh:h\in\mathcal H_q\})$. All $q$ below are prime. For $.175\le l<u\le.185$ put $B(l,u)=\{q:l<u_q\le u\}$. For every selector $0\le\xi_q\le1$ in that band,
$$
\sum_{q\in B(l,u)}\xi_q A_q\ge
 H\left(b(u)-\frac{10}3\frac{c_3(l/(1-l))+c_4(l/(1-l))}{1-u}\right)
 \sum_{q\in B(l,u)}\frac{\xi_q}q-o(H).\tag{1}
$$
Here $b(u)=2\log((.6-2u)/u)/(.6-u)$ and $c_j$ are the continuum simplex coefficients of [R1](../../round01/repository/two-shell.md). We give the details justifying the subtraction.

By the weighted version of [R5 (2)](prime-support-transfer.md), all the hits in that subpopulation contribute at least the term with $b(u)$, since $\varphi(q)=q-1$. To restrict to $\Omega(h)\in\{1,2\}$ it suffices to subtract the hits with $h$ rough only at $q$ and $\Omega(h)=3,4$. Larger multiplicity is impossible since $q^6>X^{1.05}>2X$. For each of these shells separately the true shifted counts with signed selector have upper coefficient $10/3$ on their corresponding capacities in $S/L$ units, for **nonnegative** selectors. To see this take the **least prime factor of $h$**, say $r$, as the SW coordinate in [R4 §3](../../round04/repository/adaptive-double-hit.md). Then $X^{.175}<r\le (2X/q)^{1/3}<X^{.28}$ eventually. All other ordered prime coordinates carry one bounded coefficient including $\xi_q$; factorization determines the coordinates across distinct ordered geometric cells. Equal cells and product endpoints cost $O(X L^{1-K}+X^{1-.175})$ integers by the same pair-count and endpoint argument as in R4 §§4b–5, with bounded tuple multiplicity. The signed discrepancy pays these by Cauchy with divisor moments. The three-group branch applies for every $\theta<.6$ sufficiently close to .6; no unconditioned SW property of $\xi_q$ is needed.

For fixed $q$ and $j=3,4$ the number of such $h$ is
$$
\left(c_j\left(\frac{u_q}{1-u_q}\right)+o(1)\right)\frac{Y_q}{(1-u_q)L},
$$
uniformly on the band. This is the [R1 mass argument](../../round01/repository/two-shell.md) at scale $Y_q$, threshold $Y_q^{u_q/(1-u_q)}=q$; the non-strict endpoint costs $O(Y_q/q+1)$. Uniformity follows by monotone sandwich at finitely many fixed thresholds on the compact exponent interval, continuity of $c_j$, and then mesh tending to zero. These coefficients decrease with the lower factor cutoff. Thus the upper cost is at most the term subtracted in (1); enlarging the population being subtracted can only make the lower bound weaker.

## 2. Explicit coefficient bounds

Put $b=l/(1-l)$ in this paragraph only. From the symmetric simplex formula,
$$
c_3(b)=\frac12\int_b^{1-2b}\log\frac{1-b-y}{b}\,\frac{dy}{y},\qquad
c_4(b)\le\frac{(1-4b)^3}{36 b^3}=\frac{(1/l-5)^3}{36}.
$$
The latter follows by bounding the three inverse factors by $1/b$ and integrating the translated simplex. With $s=(1-3b)/(1-b)=(1-4l)/(1-2l)<1/2$, the substitution $y=(1-b)(1+t)/2$ gives
$$
c_3(b)=\frac12\int_{-s}^s\frac{\log(1-t)-\log(1-s)}{1+t}\,dt
=\sum_{j\ge0}\left(\log\frac1{1-s}+H_{2j}-H_j\right)\frac{s^{2j+1}}{2j+1},
$$
where $H_j=\sum_{i=1}^j1/i$ in this formula only. The even coefficients in the series product give the alternating harmonic differences; the odd coefficients integrate to zero. Each bracket is at most 2. Thus the remainder after $n$ terms is at most $2s^{2n+1}/((2n+1)(1-s^2))$.

For $u_q\in(l,u]$, the row capacity is
$$
M_q=(g(u_q)+O(1/L))Y_q/L,\qquad g(v)=\frac{1+\log((1-2v)/v)}{1-v}
$$
by [R3 §2](../../round03/repository/factorial-moment.md). The simple lower and upper envelopes on one cell are
$$
g_-=\frac{1+\log((1-2u)/u)}{1-l},\qquad
g_+=\frac{1+\log((1-2l)/l)}{1-u}.
$$
Writing $c_{l,u}$ for the parenthesized lower coefficient in (1), the guarantee on normalized rows $y_q=T_q/(S M_q)$ is
$$
\sum_{q\in B(l,u)}M_q(c_{l,u}/g_+-y_q)_+=o(M_0)
$$
whenever $c_{l,u}>0$. Indeed choose $\xi_q$ as the indicator of the deficit and use $T_q\ge L A_q$. This is a weighted aggregate positive-part result, **not** pointwise in $q$.

The script partitions $.175<u_q\le.185$ into 200 equal subcells and uses the upper envelopes of $c_3,c_4$ there. Each subcell has strictly positive certified lower coefficient. The output summarizes groups of 20 by the minimum guaranteed coefficient in that group. Prime harmonic measure and the unit selector give
$$
\liminf\frac{1}{H}\sum_{.175<u_q\le.185} A_q\ \ge\ .010059019720 .
$$
This is an actual lower bound on shifted-prime hits of the **composite** input population, not on $E_1$. It gives information about where some hits must be, not a direct improvement of a first-moment upper estimate.

## 3. An admissible second-moment use

For any of those subcells one also has
$$
\sum_{q\in B(l,u)} \xi_q A_q/H\le
 \frac{2}{4/7-u}\sum_{q\in B(l,u)}\xi_q/q+o(1).\tag{2}
$$
Proof: on primes $p\in(X+2,2X+2]$ take the nonnegative weighted multiset $(p-2)/q$ for $q\mid p-2$ in the subcell. Sieve only below $\lfloor X^l\rfloor+1$ on this quotient, giving a superset of the actual slopes (or choose the greatest integer at most $X^l$ as cutoff to avoid a possible boundary). Take total depth $X^\theta$ with $\theta<4/7$ sufficiently close to $4/7$ and quotient depth $X^{\theta-u}$. Each well-factorable summand of the upper Iwaniec remainder, convolved with the prime selector, is well-factorable up to a fixed normalization at total depth: for any two-slot split, put the selector in the larger slot of capacity $\ge X^{\theta/2}>X^u$ and split the given quotient sequence with that capacity reduced by $X^u$. The combined slot has bounded multiplicity since at most $O(1/l)$ distinct primes $>X^l$ divide any integer below $X$. The small-prime cutoff prevents $q\mid d$, so the principal denominator factors. Smoothness and squarefree restrictions on the **quotient** sequence use the same completely multiplicative masks, Fourier valuation filters and large-square tail as in [the BFI application](../../round02/sieve/r2-bfi.md); for the latter, sum the bound $O(XL/(qd))$ over the marked prime using its bounded harmonic mass. The total modulus error is therefore negligible by BFI Thm. 10. The multiset mass itself uses the same result with the unit divisor sequence (or ordinary BV). Finally $1<(\theta-u)/l<3$ here, so $sF(s)=2e^\gamma$ gives (2). This is a **different sign and depth** from the .6 marked lower bound.

Replacing prime indicators by $\Lambda$ costs only $o(M_0)$ at the first-moment scale by prime powers and log variation. By nonnegativity, the same choice of a deficit or surplus indicator as before shows
$$
\sum_{q\in B(l,u)} M_q(y_q-f_{l,u})_+=o(M_0),
\qquad f_{l,u}=\frac{2}{(4/7-u)g_-}<10/3 .
$$
As $y_q\ll1$ on the band by [R3 §3](../../round03/repository/factorial-moment.md), replacing the adaptive coefficient $10/3$ of [R4](../../round04/repository/joint-cutoff.md) by $f_{l,u}$ on this band is legitimate for the second moment. This saves at least
$$
\sum_{\rm subcells} (10/3-f_{l,u})\, c_{l,u}\log(u/l)
\ge .015073048555
$$
in $S^2M_0$ units. On all other rows retain the R4 estimate. With $U_{.6}$ from (1) of the [prime transfer](prime-support-transfer.md) the resulting joint bound is
$$
\limsup\frac{\mathcal F}{S^2 M_0}
\le \frac{10}3 U_{.6}
 +\frac{14}9-\frac83\log(3/2)-.015073048555
<11.965484.
$$
The last comparison only debits the forced occupancy once. In particular, differentiating the rough-total upper envelope at fixed depth gives exactly the kernel $b(v)/v$ used for the unconditional full-band lower comparison. It would be incorrect to subtract the same raw lower integral from the global upper cap **again**. Here the saving is instead the **difference in the second-moment multiplier** on those rows.

## 4. Limits for the first-moment route

The improvement of the raw global cap alone gives at most $N(E_2\cup E_3)\le (3.451873+o(1))H$ by containment. This misses the R2 sufficient bound $2.6479H$ by about $.804H$ in upper-bound units. Knowing a lower count of $E_2\cup E_3$ does not close that gap. The additional second-moment information remains far above the target $3.25$; any subsequent stronger sign-sensitive estimate must preserve the distinction between a true shifted-prime event and local model independence.
