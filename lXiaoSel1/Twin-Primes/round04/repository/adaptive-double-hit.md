# R4. A true shared-prime moment bound by switching the SW coordinate

**Paper candidate for independent review.** This improves an upper bound for the actual weighted double-hit moment in our own ledger. It is **not** an asymptotic, a near-sharp comparison or a twin-prime proof. It does not rely on any inferred uniformity of the row weights. No priority claim.

## 1. Result and where the saving occurs

Use [R3 notation](../../round03/repository/factorial-moment.md): $L=\log X$, $M_0=X/L$, $S=2\prod_{\ell>2}(1-(\ell-1)^{-2})$, $H=SX/L^2$, $a=7/40$, $X<m\le2X$, $q=P^-(m)>X^a$ prime. For $m=qh$ in $E_2\cup E_3$ let $\mathcal H_q$ denote the allowed slopes, $M_q=|\mathcal H_q|$ and $T_q=\sum_{h\in\mathcal H_q}\Lambda(qh+2)$. Empty rows are ignored. Write $u=\log q/L$ and
$$
b(u)=\min\{3/5,(1+u)/2,1-u\},\qquad f(u)=2/b(u).
$$
The main intermediate claim is a **row-adaptive** upper sieve. On a fixed closed exponent interval $J=[u_0,u_1]\subset[a,1/2)$, with arbitrary weights $0\le \xi_q\le1$ supported there, we have
$$
\sum_q \xi_q T_q \le S\,\max_J f\,\sum_q\xi_q M_q+o(M_0).\tag{1}
$$
The error is uniform even for outcome-dependent choices. The same holds for either shell individually. For $E_2$, the prime $q$ carrying $\xi_q$ **cannot** be assumed to satisfy SW; the long prime $h$ alone is too long to be the short SW coordinate of Pascadi's Proposition 4.4. The main step below is an exact Buchstab stopping decomposition of $h$ to get around that restriction. This permits $b(u)=.6$ throughout $[.2,.4]$, and $b(u)>.5$ at every fixed $u<.5$.

Combining (1) with a separate *unweighted* first-moment bound gives the ordered-pair conclusion
$$
\limsup_{X\to\infty}\frac1{S^2M_0}\sum_{q:M_q>0}\frac1{M_q}
  \sum_{\substack{h,h'\in\mathcal H_q\\h\ne h'}}\Lambda(qh+2)\Lambda(qh'+2)<12.36.\tag{2}
$$
The comparison using the ordinary product-BV adaptive coefficient 4, with the same BFI rough-total upper bound, gives $14.209$. The open target is **3.25**, not 12.36. Both upper bounds are on actual prime-power weighted hits and include the prime hits; neither counts local-model surrogates. Dropping prime powers costs $o(M_0)$ by R3.

## 2. A single nonnegative sieve majorant

Fix $1/2<\theta<\min_J b$, then choose $0<\beta<1/20$ so small that $u_1+\theta+\beta<1$. Take $0<\delta<10^{-5}$ much smaller than $\beta$, the latter slack, and $\min_J b-\theta$, in particular $50\delta<3/5-\theta$ and $4\delta<\beta$. Let $D=X^\theta$, $D_0=X^{\delta/10}$, $z'=D^{1/2}$, $v=X^\eta$, $0<\eta<\delta/30$.

On $n=qh+2$ use **one and the same** nonnegative upper sieve divisor sum $U(n)=\sum_{d\mid n}\lambda(d)$ as in [R2 §§3–5](../../round02/repository/pascadi-upper.md), with level $D$ and separate small-prime level $D_0$. Precisely: multiply an upper sieve divisor sum on odd primes below $v$ by the ordinary Rosser upper divisor sum on $v\le p<z'$, with decreasing large primes $p_1>\cdots>p_j>\cdots$ and $p_1\cdots p_{j-1}p_j^3<D$ for every odd index $j$. Both factors are nonnegative pointwise. Their supports are disjoint in primes, hence $|\lambda(d)|\le1$, $d\le D_0D$ odd, and $U(n)\ge 1$ at prime $n>X$. Their divisor main term obeys
$$
\sum_d \lambda(d)/\varphi(d)\le
\frac{S}{L}\left(\frac2\theta F((\delta/10)/\eta)+o(1)\right),
$$
where $F$ is the upper linear sieve function, $F(s)\to1$. This uses the conditional-product argument in R2 §3, not a claim that the ordinary Rosser sequence itself is well-factorable. All limiting choices are sequential: take $X\to\infty$ first, then $\eta\downarrow0$, then $\theta$ to its admissible supremum with its own $\beta,\delta$. A statement with uniform $o(M_0)$ at the endpoint follows by taking a limsup of the positive part normalized by $M_0$ and a supremum over the allowed weights.

We need the following signed convolution discrepancy for the actual $\lambda$:
$$
\sum_d\lambda(d)\sum_{q,h}\xi_q
\left(1_{qh\equiv-2\bmod d}-\frac{1_{(qh,d)=1}}{\varphi(d)}\right)
=O_A(XL^{-A})\qquad(A>0).\tag{3}
$$
Here signs $|\xi_q|\le1$ are allowed. With (3) established, replace the coprime mass by the unrestricted signed mass **after recombining the original rows**. The correction is $O(X^{1-a}L)$ by the count of multiples of primes $>X^a$ in [R1 §2](../../round01/repository/two-shell.md). At that point use $\xi_q\ge0$ and bound $\Lambda$ on primes by $L+O(1)$. Proper powers cost $O(\sqrt X L^2)$ altogether. This proves (1).

## 3. How a SW coordinate pays (3)

Suppose on a separated cell $qh=nm$ with $n$ at scale $N=X^\rho$ carrying 1-bounded SW coefficients supported on $P^-(n)\ge X^{1/(\log\log X)^3}$ and the other factor carrying arbitrary bounded coefficients. Suppose
$$
\beta/2\le\rho\le (1-u_0)/2+o(1).
$$
Use [Pascadi v2, Def. 4.3, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4) at fixed residue $-2$. For the large-prime part of each modulus in our single weight the following assignments work.

* $N\le X^{1/3+\delta}$. The support at $D$ is contained in the upper support at $X^{3/5-50\delta}$ by the prefix inequalities. Thus [Pascadi Prop. 5.2](https://arxiv.org/html/2505.00653v2#S5.SS1) provides three groups $d_i$ with $d_1\le NX^{-\delta}$, $N^2d_2d_3^2\le X^{1-\delta}$, $N^2d_2^5d_3^2\le X^{2-\delta}$. We need only containment, not equality of the two supports.
* $N>X^{1/3+\delta}$. Use two capacities $D_1=NX^{-\delta}$, $D_2=D/D_1$ and $d_3=1$. Every large-prime support tuple satisfies $p_1\cdots p_{j-1}p_j^2<D$ for **all** $j$: for even $j$ use the preceding odd condition and $p_j\le p_{j-1}$. Greedily insert the decreasing primes into either remaining capacity that can fit them, since their remaining capacity product is at least $p_j^2$. With $d_i\le D_i$, the exponents of $N^2d_2$ and $N^2d_2^5$ are at most $\rho+\theta+\delta$ and $5\theta-3\rho+5\delta$. Both meet the preceding bounds with slack: $\theta<(1+u_0)/2$ and $\theta<.6$ with margins much larger than $\delta$.

Freeze a witness assignment for each ordered dyadic cell of the large modulus primes. Their number per tuple is bounded in terms of $\eta$ alone. Append $d_0\le D_0$ to the first group. The same dyadic stability and exact Fourier separation of cross-group prefix and order tests as in [R2 §4](../../round02/repository/pascadi-upper.md) now apply, costing $L^{O_\eta(1)}$. Concretely, strict integer cutoffs are moved to half-integers, logs rounded on a grid $X^{-10}$, interval indicators Fourier-expanded on a cyclic group of size $O_\eta(X^{10}L)$. The gap is $\gg_\eta X^{-5}$ before rounding; each expansion has coefficient norm $O_\eta(L)$. Within each group maintain strict descending order; its product determines its prime list and the first group's subproduct below $v$ determines $d_0$. Singleton 1 uses dyad $(1/2,1]$. Proposition 4.4 allows the resulting three separately bounded coefficients, with $\epsilon=\delta/100$ absorbing the fixed factors and the appended $d_0$. This proves (3) on each such separated cell, with any fixed log precision. Which grouping is used can depend on the cell: the underlying signed divisor weight **does not** change.

## 4. Actual prime slopes: Buchstab stopping at the first selected product

Suppose $h$ is prime. Since $u_1<1/2$, $h>q$ automatically. Put
$$
Z=\sqrt{2X^{1-u_0}},\quad R=X^\beta,\quad w=X^{1/(\log L)^2}.
$$
All allowed integers $h$ satisfy $Z<h\le Z^2$ for large $X$, so primality is equivalent to $P^-(h)>Z$. Write $\Phi(s,y)=1_{P^-(s)\ge y}$ with $P^-(1)=+\infty$, and $P^+(1)=1$. The following is an exact identity:
$$
1_{P^-(h)>Z}=
\sum_{\substack{r\mid h,\ r<R\\ r\ {\rm squarefree}\\ p\mid r\Rightarrow w\le p\le Z}}
\mu(r)\,\Phi(h/r,w)
+\sum_{\substack{r\mid h,\ r\ge R,\ r/P^-(r)<R\\r\ {\rm squarefree}\\p\mid r\Rightarrow w\le p\le Z}}
\mu(r)\,\Phi(h/r,P^-(r)).\tag{4}
$$
Indeed start from $\Phi(h,w)$ minus the terms indexed by the least prime $p\in[w,Z]$ dividing $h$, with quotient rough at $p$. To expand a remaining quotient rough at $p$, use the same rule with next prime strictly below $p$. Before stopping, the selected primes are strictly decreasing; every squarefree selected product admits exactly one such ordering. Stop at the first product $\ge R$ and keep its residual condition unchanged. It can include equality at the smallest selected prime: repeated factors do not invalidate (4). This proof is also obtained by grouping ordinary inclusion-exclusion by its initial descending segment up to the first crossing. No sampling interpretation is used.

### 4a. Prefix below $R$: an elementary, genuinely long variable

Here $h=rs$ and $s$ only has the test $\Phi(s,w)$. Fix $q,r,d$. If $(qr,d)>1$ the two terms of (3) are both zero since $d$ is odd. Otherwise the residue for $s$ is reduced. Truncate inclusion-exclusion for $\Phi(s,w)$ at consecutive Bonferroni orders $k,k+1$ with $k=\lceil C_A\log L\rceil$. The squarefree subproducts $j$ of primes below $w$ obey $j\le w^{k+1}=X^{o(1)}$. If $(j,d)>1$, both terms again vanish. Otherwise, in the interval for $s$ of length $Y'=X/(qr)$, each $j\mid s$ contributes on the progression side $Y'/(jd)+O(1)$, and on the coprime side after division by $\varphi(d)$ it contributes $Y'/(jd)+O(\tau(d)/\varphi(d))$. The two truncated main terms thus agree order by order.

For the Bonferroni gap use the same bounds for the next order, with total main error at most
$$
\frac{Y'}d\,\frac{(\sum_{p<w}1/p)^{k+1}}{(k+1)!}.
$$
The prime harmonic sum is $O(\log L)$; choosing $C_A$ sufficiently large makes this $O_A((Y'/d)L^{-A-5})$. Across all $q,r,d$, the main-error scale sums to $O(XL^3)$ before the saving. The total rounding error, including the extra order, is
$$
\ll X^{u_1+\beta+\theta+\delta/10+o(1)}=o_A(X L^{-A}),
$$
by simply counting $q,r,d$ and $j$, using $\tau(d)=X^{o(1)}$. This is why the restriction $u_1+\theta+\beta<1$ is imposed. No SW hypothesis on $\xi$ or on the long unrestricted variable is needed here.

### 4b. First-crossing terms: a rough SW product and a bounded complementary weight

Let $p=P^-(r)$. Either $r=p\le Z$ or $r/p<R$ includes a prime at least $p$, so $p<R$ and $r<R^2$. Thus $R\le r\le\max(Z,R^2)$, precisely the range needed for §3. The factors of $r$ exceed the required rough threshold since $w=X^{1/(\log L)^2}$.

Partition $q,r,s,p$ into half-open multiplicative cells of ratio $1+L^{-K}$ using common refinements and the given exact cutoffs. Retain complete cells for the product interval $X<qrs\le2X$. On each $p$ cell replace $P^-(s)\ge p$ by the stronger condition $P^-(s)$ above the cell's upper edge. The lost terms are controlled below. The separated SW coefficient at $r$ is
$$
\mu(r)1_{r\ {\rm in\ its\ cell},\ r\ge R,\ r/P^-(r)<R,\ P^-(r)\ {\rm in\ its\ cell},\ P^+(r)\le Z},
$$
with the $p$ cell clipped to $[w,Z]$. The complementary coefficient on $qs$ is the sum of $\xi_q$ over admissible representations with $q$ in its cell, $s$ in its own cell and satisfying the now fixed roughness cutoff. It is $O_a(1)$ because there are boundedly many prime divisors $q>X^a$ of $qs\ll X$. Normalize by this constant if needed.

**SW proof for the moving product.** For the single-prime case use SW directly. Otherwise fix $t=r/p<R$ squarefree; the allowed $p$ form an interval of primes (intersect $p<P^-(t)$, the clipped cell and the scaled $r$-cell; require $P^+(t)\le Z$). The sign is $-\mu(t)$. For a progression modulus $b\le L^B$ and an auxiliary excluded divisor $d'$, both compared sums vanish if $t$ shares a factor with $b d'$. Otherwise SW applies to $p$ in one reduced class, removing primes dividing $d'$ at cost $O(\tau(d'))$ per $t$. With $r\asymp N$, every relevant $t\le 2N/w$, and the prime endpoints have log at least $L/(\log L)^2$. Thus the resulting bound is $O_{A,B}(\tau(d')NL^{-A})$: use sufficiently many log powers in SW and $\sum_{t\le2N/w}N/t\ll NL$. This is a bound in the surrounding dyadic scale, not a short-interval asymptotic. For $b>L^B$ use $O(N/b+1+N/\varphi(b))$ with $B$ large. This verifies precisely Def. 4.3. No arbitrary weight is placed on $p$ or $r$.

**Boundary cost in the signed estimate.** At a product endpoint the discarded integers $m$ lie in strips of length $O(XL^{-K}+1)$. For a roughness comparison loss, $m$ has two prime factors in one $p$ cell, possibly the same prime twice. Counting multiples of the product gives at most
$$
O\left(X\sum_{w\le p\le Z}\frac{L^{-K}+1/p}{p}\right)
=O(XL^{1-K}+X/w)
$$
such integers, even if summing over all integers $p$ in the bound. Each $m$ carries at most $\tau(m)^2$ labels and the absolute sum over divisors in (3) costs $O(\tau(m+2)+L)$ per label. Two applications of Cauchy, with $\sum_{m\le 3X}\tau(m)^j\ll_j X L^{2^j-1}$ for fixed $j=4,8$ (via $\tau^j\le\tau_{2^j}$), give an arbitrary log saving by choosing $K$ large after $A$. The number of retained cells remains a fixed log power. Apply §3 to each cell with sufficient precision, then sum and restore the boundaries. This proves (3) for the exact prime slope; it has not been replaced by a rough model.

## 5. Semiprime slopes

For $h=rs$ primes with $q\le r\le s$, let $r$ carry SW and the product $qs$ carry the arbitrary weight $\xi_q$. Impose the ordering via disjoint ordered geometric cells as in [the signed-row reduction §4](../../round03/lead/true-row-moment.md); the same close-prime and endpoint bounds just proved apply with $w$ replaced by $X^a$ in the comparison cost. Thus the complementary coefficient is bounded, and $r\le\sqrt{2X/q}\le Z$ with $r>X^a$. Section 3 applies directly. This proves the claim (3) for both shells, hence (1). In particular there is no need to assume independently sifted shifted outcomes for $h$ and $h'$.

## 6. Turning the signed estimate into a true pair estimate

By [R3 §§2–4](../../round03/repository/factorial-moment.md), $T_q/M_q\le C_a$ uniformly on $q\le\sqrt X$, and the remaining endpoint contributes only $O(X/L^2)$ to the true second moment. Use $\xi_q=T_q/(C_a M_q)$ in (1), multiply back by $C_a$, and sum over a fixed fine exponent partition. Let its mesh tend to zero after $X\to\infty$. The range $1/2-\epsilon<u\le1/2$ can be omitted then restored: $T_q^2/M_q\ll M_q$, and that range has mass $O(\epsilon M_0)+o(M_0)$ by (D) of R3. We obtain in limsup form
$$
\frac{\mathcal F}{S^2 M_0}
\le \frac{1}{S M_0}\sum_{q\le\sqrt X} f(u)T_q+o(1)
\le\frac{10}3\,\frac{N(R_a)}H+
\frac1{SM_0}\sum_{q\le\sqrt X}(f(u)-10/3)T_q+o(1),\tag{5}
$$
where $R_a$ is **all** $X^a$-rough $m$ in the interval and $\mathcal F$ is the distinct-pair numerator in (2) including the denominator $1/M_q$. In (5), the genuine prime logs may be replaced by $L$ up to relative $O(1/L)$, and proper powers are negligible. The use of $R_a$ in the constant part only enlarges a nonnegative first moment. No estimate of the sign of a centered term was used.

For an explicit baseline, the **upper** version of the [BFI application](../../round02/sieve/r2-bfi.md) at $s\to(4/7)/(.175)=160/49$ gives
$$
\limsup N(R_a)/H \le U_*=\frac72\left(1+\int_0^{13/49}\frac{\log(1+y)}{2+y}\,dy\right)<3.55225.
$$
Here one uses the actual well-factorable upper linear sieve in [Lichtman, Thm. 2.10, eqs. (2.3)–(2.5)](https://arxiv.org/pdf/2109.02851#page=8) and BFI Thm. 10 as in that note, with residue $+2$ for $p-2$, and with the same smoothness/squarefree restrictions on the authorized signed remainder. This is **separate** from the ordinary Rosser product used in (3). The total upper constant follows from $sF(s)=2e^\gamma$ up to 3 and $(sF(s))'=f_{\rm lower}(s-1)=2e^\gamma\log(s-2)/(s-1)$ for $3<s<5$. Let the admissible fixed exponent rise to $4/7$ from below; the endpoint itself is not required.

For the nonnegative surcharge use the unweighted [low-$q$ bound](../../round02/repository/pascadi-upper.md) and [high-$q$ bound](../../round02/correlation/high-semiprime-band.md). Explicitly put
$$
g_2(u)=\begin{cases}
10/3,&u\le1/3,\\
\max(2/(1-u),10/(2+3u)),&u>1/3,
\end{cases}\qquad
k(u)=\begin{cases}\log((1-2u)/u),&u<1/3,\\0,&u\ge1/3.\end{cases}
$$
These give leading first-moment upper densities $g_2(u)/(u(1-u))$ and $(10/3)k(u)/(u(1-u))$ in $SM_0$ units for $E_2$ and $E_3$. For the latter assertion, use $q$ itself as SW in the unsigned product estimate, with $q\le(2X)^{1/3}$; its fixed-band mass follows by integrating (D) of R3 over prime $q$ using prime harmonic measure. The same proof works with $a=.175$ since the roughness bound is stronger. For $E_2$ the medium band can also be handled by the two-group argument of §3 with SW coordinate $q$ and any level strictly below $\min(1-u,(2+3u)/5)$; there one need not use the three-group branch or impose the cap .6. Bounds on fixed intervals imply upper integrals against the continuous nonnegative surcharge by finite upper sums. Thus
$$
\limsup\frac{\mathcal F}{S^2M_0}\le
\frac{10}3 U_*+
\int_a^{1/2}
 (f(u)-10/3)\left(g_2(u)+\frac{10}3 k(u)\right)\frac{du}{u(1-u)}.
$$
The integral is supported only on $u<.2$ and $u>.4$. The [exact-rational upper-sum script](constant-bound.py) and [its output](constant-bound.json) bound this integral by .518433 and the resulting total by **12.359237**. The script uses alternating upper Taylor polynomials for the two positive functions in the BFI integral and an atanh series with geometric remainder for $k(u)$. All decimal outputs are rounded upwards. For comparison using only the independent shell-wise first-moment bounds in both bands, the less efficient bound is $18.079060+6.739973<24.82$; the first term alone is also valid for the prime-slope-only moment with its own prime-slope denominator. The absolute constant is improved in (2) by using the rough-total cap once rather than saturating both independent first-moment estimates simultaneously.

The remaining gap from 12.36 to 3.25 is substantial. The proof uses upper sieves and row signs; it supplies no mechanism that by itself breaks parity or yields the required one-sided first moment.
