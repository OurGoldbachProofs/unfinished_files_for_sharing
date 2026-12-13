# R3. A one-sided factorial-moment criterion; local terms and removable collisions

**Status.** Paper argument for independent review. Sections 2–6 give unconditional estimates. The real off-diagonal inequality (T) is a **missing input**, not established by the singular-series average. No claim to solve twin primes.

## 1. Normalization and threshold

Set $a=7/40$, $L=\log X$, $I=(X,2X]$, $\mathfrak S=2\prod_{\ell>2}(1-1/(\ell-1)^2)$, $M_0=X/L$, $t=\mathfrak S/L$, $H=tM_0$. A lower-case $\ell$ in a local product is prime. Let $E_k=\{m\in I:P^-(m)>X^a,\Omega(m)=k\}$, $N(E)=\#\{m\in E:m+2\text{ prime}\}$. The only possible $k$ are $1,\ldots,5$ eventually. For **prime** $X^a<q\le\sqrt{2X}$ write
$$
Y=Y_q=X/q,\quad
\mathcal H_q=\{Y<h\le 2Y:P^-(h)\ge q,\ \Omega(h)\in\{1,2\}\},\quad M_q=|\mathcal H_q|.
$$
Here and below $h$ is an integer. Skip empty rows whenever dividing by $M_q$. Each $m\in E_2\cup E_3$ occurs once as $m=qh$ with $q=P^-(m)$, even in case of tied factors. Put $A_q(h)=\Lambda(qh+2)$, $T_q=\sum_{h\in\mathcal H_q}A_q(h)$, where $\Lambda$ is von Mangoldt, and define the **ordered** factorial sum
$$
\mathcal F=\sum_q\frac{1}{M_q}\sum_{\substack{h,h'\in\mathcal H_q\\h\ne h'}}A_q(h)A_q(h').
$$
The following input on an unbounded sequence of $X$ would suffice:
$$
\mathcal F\le (3.25+o(1))\mathfrak S^2 X/L .\tag{T}
$$
Indeed the diagonal in $\sum T_q^2/M_q$ is $O(\sqrt X L^2)$ by $A_q\ll L$. Each prime hit has weight at least $L$, so
$$
L N(E_2\cup E_3)\le\sum_q T_q\le\sqrt{\Big(\sum_q M_q\Big)\big(\mathcal F+O(\sqrt X L^2)\big)}.
$$
Use [the .175 shell constants](../../round02/sieve/r2-175.md), [BFI lower argument](../../round02/sieve/r2-bfi.md), and [the elementary level-1/2 upper transfer for products](../../round01/repository/two-shell.md). Their inputs are $\sum M_q\le (2.155056+o(1))M_0$, $N(\bigcup E_k)\ge(2.8618+o(1))H$ and $N(E_4\cup E_5)\le(4(.053213413+.000271759)+o(1))H$. Thus (T) implies
$$
N(E_1)\ge [2.8618-4(.053213413+.000271759)-\sqrt{3.25\cdot2.155056}+o(1)]H
\ge (.001365+o(1))H .
$$
This threshold does **not** need the stronger Pascadi transfer. If [that transfer](../../round02/repository/pascadi-upper.md) is applied with $a=.175$ (all coordinates still meet its lower roughness bound, and the least exponent on $k\ge4$ is still at most $1/4+o(1)$), then the residual before $E_2\cup E_3$ is at least $(2.683516+o(1))H$, with squared admissible threshold $2.683516^2/2.155056=3.34156\ldots$.

## 2. The deterministic denominator

For $q\le\sqrt X$ let $u=\log q/L$ and
$$
V_q=\frac{Y}{(1-u)L}\Big(1+\Big[\log\frac{1-2u}{u}\Big]_+\Big),\qquad [v]_+=\max(v,0),
$$
interpreting the positive part as zero throughout $u\ge1/3$, including $u=1/2$. Uniformly over the indicated $q$,
$$
M_q=V_q+O_a(Y/L^2)=V_q(1+O_a(1/L)).\tag{D}
$$
The prime component is $Y/\log Y+O(Y/L^2)$ by the prime number theorem, since $Y\ge q$. For $h=rs$ with primes $q\le r\le s$, rows with $\sqrt Y<r\le\sqrt{2Y}$ contribute $O(Y/L^2)$ since both factors are $O(\sqrt Y)$. For $q\le r\le\sqrt Y$ the condition on $s$ is exactly $Y/r<s\le2Y/r$. Prime number estimates and $\sum_{X^a<r\le\sqrt{2X},\,r\ {\rm prime}}1/r\ll_a1$ give
$$
\sum_{\substack{q\le r\le\sqrt Y\\r\ {\rm prime}}}\frac{Y}{r\log(Y/r)}+O_a(Y/L^2)
=Y\int_q^{\sqrt Y}\frac{dv}{v\log v\log(Y/v)}+O_a(Y/L^2),
$$
where an empty interval gives zero. The last step follows by partial summation with $\pi(v)=\operatorname{Li}(v)+O(v/\log^3 v)$; the endpoint atom is $O(Y/(qL))$. With $w=\log v/\log Y$ the integral including $Y$ equals $Y[\log((1-2u)/u)]_+/\log Y$. This proves (D). For $q>\sqrt X$ the allowed $h$ must be prime and lie in $[q,2Y]$, apart from endpoint conventions. Those rows have $\sum M_q\ll X/L^2$ by prime counting, which by itself is **not** enough to bound a true $\Lambda$-weighted second moment.

## 3. An elementary uniform upper bound, including thinning and short intervals

In any subinterval of $(Y,2Y]$ of length $W\le Y$, in a class $h'\equiv b\bmod d$, $1\le d\le L^{10}$, we claim
$$
\sum_{\substack{h'\in\mathcal H_q\ {\rm in\ the\ interval}\\ h'\equiv b\bmod d}}
 A_q(h')
\ll \frac{W}{dL}\Big(\frac{d}{\varphi(d)}\Big)^2+
R_q,\qquad R_q=L^3\left(X^{.04}+1+\sqrt{3X}/q\right).\tag{U}
$$
An additive $O(1)$ change in length or endpoints is harmless. This is an upper bound, with no sharp leading constant.

For genuine prime hits apply the Selberg upper-bound square in the variable $j$ with $h'=b+dj$. Use only primes $\ell<D=X^{.02}$ not dividing $d$. These primes are below $q$. The number $\nu(\ell)$ of excluded classes for $(b+dj)(q(b+dj)+2)$ is 1 at 2, 2 otherwise. The survivors include the desired hits since $P^-(h')\ge q$ and $qh'+2>X$. For squarefree products $r$ of the active primes let $g(r)=\prod_{\ell\mid r}\nu(\ell)/\ell$, $f(r)=\prod_{\ell\mid r}g(\ell)/(1-g(\ell))$. The count for divisibility by $r$ is $(W/d)g(r)+O(2^{\omega(r)})$ by CRT.

For completeness let $G=\sum_{r<D} f(r)$ with all sieve sums over such squarefree products, and $G_m(s)=\sum_{r<s,(r,m)=1}f(r)$. The coefficients
$$
\lambda_m=\mu(m)\prod_{\ell\mid m}(1-g(\ell))^{-1}G_m(D/m)/G\quad(m<D)
$$
satisfy $\lambda_1=1$ and $|\lambda_m|\le1$ by including in $G$ all products of a divisor of $m$ and a summand of $G_m(D/m)$. Their quadratic main term is $1/G$: expand $g([m,n])=g(m)g(n)\sum_{r\mid(m,n)}1/f(r)$ and use $\sum_{m<D:r\mid m}\lambda_m g(m)=\mu(r)f(r)/G$ by Möbius inversion. The divisor-square majorant consequently counts at most
$$
(W/d)/G+O\left(\big(\sum_{m<D}2^{\omega(m)}\big)^2\right)
\ll (W/d)/G+D^2L^2.
$$
Restrict the product defining the unconstrained mass $\prod(1+f(\ell))$ to active primes below $D^{1/8}$. Under this mass normalized to total 1, $\mathbb E\log r=\sum g(\ell)\log\ell\le\frac14\log D+O(1)$ by Mertens. A positive fraction therefore has $r<D$. Mertens' product formula gives $G\gg L^2(\varphi(d)/d)^2$: removing primes dividing $d$ costs a factor $\prod_{\ell\mid d}(1-\nu(\ell)/\ell)$, bounded below by a constant times $(\varphi(d)/d)^2$ since the ratios for odd $\ell$ are $1-1/(\ell-1)^2$. Multiplying by the prime log weight costs $O(L)$.

For powers $qh'+2=p^k$, $k\ge2$, the congruence $p^k\equiv2\bmod q$ has at most $k$ roots in the prime field. The whole row contains $O(L^2(1+\sqrt{3X}/q))$ such hits, sufficient for (U) even after a factor $O(L)$. This proves (U). In particular $T_q\ll Y/L$ and $T_q/M_q\ll1$ for $q\le\sqrt X$ by (D), since $R_q\ll Y X^{-1/3}$ there. The same last power bound holds for $q\le\sqrt{2X}$ by $Y\gg\sqrt X$.

## 4. Thin endpoint, exact error of denominator substitution, and collisions

When $q>\sqrt X$, let $W=2Y-q$. If $W\ge\sqrt X/L^4$, the prime number theorem with log-power savings gives $M_q\gg W/L$, and (U) gives $T_q\ll W/L$. Thus $T_q^2/M_q\ll W/L$. For smaller $W$, use only $T_q^2/M_q\ll L^2(W+1)$. Summing over these primes gives
$$
\sum_{q>\sqrt X}T_q^2/M_q\ll X/L^2.
$$
In particular endpoint issues do not require uniform relative asymptotics for tiny $M_q$. For $q\le\sqrt X$ the bound $T_q^2/M_q\ll Y/L$ gives $\sum T_q^2/M_q\ll X/L$ over that range. By (D), substituting $V_q$ there changes either the full or distinct-pair sum by $O(X/L^2)$.

Below, work only with $q\le\sqrt X$. The following deletions from the **true** moment are harmless:

* **Common factor.** A given $h$ has at most two prime divisors, both at least $q$. At most $O(Y/q)$ possible $h'$ share one, even counting all integers; $Y/q\ge1$. Hence the contribution of pairs with $(h,h')>1$ is $O(L^2\sum Y/q)\ll X^{1-a}L^2$ using $M_q$ to absorb the first slot. The same bound applies if $q$ divides either slope, since there are $O(Y/q)$ choices of that slope. The slopes divisible by some square of a prime $\ge q$ likewise number $\ll \sum_{r\ge q} 2Y/r^2\ll Y/q$. Repeated factors require no asymptotic for primes in thin ranges.
* **Prime powers in a shifted slot.** Each $m=qh$ belongs to one row. There are $O(\sqrt X\log X)$ proper prime powers up to $2X+2$. Absorbing the other slot by $M_q$ therefore costs $O(\sqrt X L^3)$. The remaining weights are exactly $\log(qh+2)$ on primes, or $L(1+O(1/L))$ relatively.
* **Short difference.** Uniformly in $0\le W_q\le Y$, the contribution for $0<|h-h'|\le W_q$ is
$$
\ll\sum_q(T_q/M_q)(W_q/L+R_q)
\ll\frac1L\sum_q W_q+O(X^{2/3}).
$$
This follows by (U) on the two intervals on either side of $h$. Thus any $\max_q W_q/Y=o(1)$ is allowed, without a minimum log saving. For $W_q=Y X^{-\delta}$ the simpler integer count alone gives $O(X^{1-\delta}L^2)$ since there are at most $2\lfloor W_q\rfloor$ nonzero differences per first slot.

The estimates hold for ordered pairs, so no half-factor is needed. The discarded bounds also apply with $V_q$ in place of $M_q$. Removing nonnegative terms in an upper-bound target requires these bounds, not just an assertion that the discarded set is sparse.

## 5. Exact singular-series mean in the restricted slope population

The natural local model **when averaging an outer prime variable** $x$ for two slopes is
$$
\mathfrak S(h,h')=\prod_\ell
\frac{1-\nu_\ell(h,h')/(\ell-1)}{(1-1/\ell)^2},\qquad
\nu_\ell(h,h')=\#\{x\in(\mathbb Z/\ell)^\times:(hx+2)(h'x+2)=0\bmod\ell\}.
$$
This is the local density for the three forms $x,hx+2,h'x+2$ divided by the density normalization of the first prime. The letter $x$ here denotes a **residue variable**, not the specific $q$ in a fixed row. At $\ell=2$ the factor is 4 for our odd slopes. For $\ell>2$ not dividing $hh'(h-h')$ there are two roots and the factor is $1+O(\ell^{-2})$. A zero factor (possible at 3) is retained. Only distinct slopes enter this infinite product. We prove
$$
\sum_{q\le\sqrt X}\frac1{M_q}
\sum_{\substack{h,h'\in\mathcal H_q\\h\ne h'}}\mathfrak S(h,h')
=\mathfrak S^2\sum_{q\le\sqrt X}M_q+o(X/L).\tag{S}
$$
One may equivalently include the thin endpoint, because $\mathfrak S(h,h')\ll(\log L)^2$ uniformly: up to $L^2$ bound by $\prod_{\ell\le L^2}(1-1/\ell)^{-2}$, and above $L^2$ use $\omega(hh'|h-h'|)=O(L)$ and the generic $O(\ell^{-2})$ estimate. The sum of $M_q$ over the endpoint is $O(X/L^2)$. At the special prime $\ell=q$ the fixed integer $qh+2$ is automatically coprime to $q$, whereas the variable-residue model typically excludes one or two classes. Replacing that one local numerator by 1 changes the product relatively by $O(1/q)$ if nonzero, and preserves any zero at 3; it is asymptotically immaterial.

**Small factors.** Set $z=\log L$, $P=\prod_{\ell\le z}\ell\le L^2$ for large $X$. For every fixed $A,B>0$, uniformly for $b$ a unit modulo $d\le L^B$,
$$
\#\{h\in\mathcal H_q:h\equiv b\bmod d\}=\frac{M_q}{\varphi(d)}+O_{A,B,a}(Y/L^A).\tag{SW}
$$
For primes this is Siegel–Walfisz. For semiprimes sum over primes $q\le r\le\sqrt{2Y}$ and count primes $s$ between $\max(r,Y/r)$ and $2Y/r$ in the class $br^{-1}\bmod d$, with the correct choice of closed lower endpoint when $r>Y/r$. Endpoints are $\gg\sqrt Y$, so the same theorem applies with adjusted log powers. Errors sum using $\sum1/r\ll_a1$ and even an endpoint cost $O(\sqrt Y)$ is harmless. Every slope is a unit modulo every such $d$ for large $X$. The quoted AP theorem is for individual slope factors, **not** for the prime status of $qh+2$.

Let $\mathfrak S_z$ denote the product restricted to $\ell\le z$. It is bounded by $O((\log z)^2)$ by Mertens. By (D), (SW) implies that the empirical distribution of slopes modulo $P$ differs from uniform on units by $O_A(L^{3-A})$ in total variation. Therefore in two independent draws **with replacement from the finite row**, the average of $\mathfrak S_z$ differs by $o(1)$ from the uniform two-unit average. For odd $\ell$, fixing a unit $x$, each slope avoids one forbidden class among $\ell-1$ units. The mean local factor is
$$
\frac{(1-1/(\ell-1))^2}{(1-1/\ell)^2}=(1-1/(\ell-1)^2)^2.
$$
It is 4 at 2. CRT thus gives $\mathfrak S^2+o(1)$, uniformly in the row. Removing diagonal terms in the truncated product costs $O((\log z)^2)$ per normalized row. Independence in this calculation describes only the two **draws of slope**, not prime values of the shifted forms.

**Large factors and short differences.** For $z>5$ the generic product over $\ell>z$ is $1+O(1/z)$. Primes dividing $hh'$ are each at least $q$ and at most four in number; their corrections are $1+O(1/q)$ in total. Any other $\ell>z$ dividing $h-h'$ reduces the number of roots from two to one, a ratio $1+1/(\ell-3)\le 1+3/\ell$. Hence, also when the small product vanishes,
$$
|\mathfrak S(h,h')-\mathfrak S_z(h,h')|
\ll(\log z)^2\bigg(\frac1z+
\sum_{\substack{d\mid |h-h'|,\ d>1\\P^-(d)>z}}
\frac{\mu^2(d)3^{\omega(d)}}d\bigg).\tag{C}
$$
For $0<|h-h'|\le W_q\le Y$ the number of possible $h'$ in a fixed nonzero-difference congruence $d\mid(h-h')$ is at most $2\lfloor W_q/d\rfloor$, with **no additive 1**, even if $W_q<d$. The terms $d>L^{10}$ in (C) therefore cost, per fixed $h$ before the $(\log z)^2$ multiplier,
$$
\ll W_q\sum_{d>L^{10}}\frac{\mu^2(d)3^{\omega(d)}}{d^2}\ll W_q L^{-5},
$$
since the Euler product at exponent $3/2$ converges. For $z<d\le L^{10}$, the full-row (SW) gives a cost
$$
\ll M_q\sum_{d>z}\frac{\mu^2(d)3^{\omega(d)}}{d\varphi(d)}+O_A(YL^{-A+11})
\ll M_q z^{-1/2}+O_A(YL^{-A+11}).
$$
The convergence used here is $\sum_d\mu^2(d)3^{\omega(d)}/(\sqrt d\,\varphi(d))<\infty$. Take $A=30$. For the full row these bounds prove (S) after applying (D) and summing. For a short strip, an optional sharper small-$d$ estimate follows by applying (SW) with subinterval endpoints: its main term uses the actual number of slopes in the two subintervals, $O(W_q/L+Y/L^A)$ by the same prime-factor count. Indeed, summing over $r\le\sqrt{2Y}$ gives prime intervals of length at most $2W_q/r$ with possible endpoint losses $O(\sqrt Y)$ and log-power PNT errors; the prime slope term is direct. Thus the short-strip model mass is $O(\sum_q W_q/L)+o(X/L)$ and removal of the same short differences as in §4 does not change the leading constant. Common or repeated factors also cost $o(X/L)$ by the bare counts in §4 and the uniform bound on $\mathfrak S(h,h')$.

## 6. The large-factor truncation is harmless even on the true weighted sample

One can strengthen the truncation estimate without proving (T). In the following **auxiliary** expression the additional singular weight is inserted merely to test that large-prime coincidences do not produce an uncontrolled tail; **it is not a factor in (T)**. Uniformly in $0\le W_q\le Y$,
$$
\sum_{q\le\sqrt X}\frac1{M_q}\sum_{\substack{h,h'\in\mathcal H_q\\0<|h-h'|\le W_q}}
 A_q(h)A_q(h')|\mathfrak S(h,h')-\mathfrak S_z(h,h')|=o(X/L).\tag{C'}
$$
Indeed for $z<d\le L^{10}$ (U) on either side of the first slot bounds the sum over second slots with $d\mid h-h'$. Including the multiplier of $d$ from (C), the cost for each fixed $h$ is at most
$$
\ll\frac{W_q}L
\sum_{d>z}\frac{\mu^2(d)3^{\omega(d)}}{d^2}\left(\frac d{\varphi(d)}\right)^2
+O(L^{11}R_q)\ll\frac{W_q}{L\sqrt z}+O(L^{11}R_q).
$$
Here $\sum_d\mu^2(d)3^{\omega(d)}\sqrt d/\varphi(d)^2<\infty$. The $d>L^{10}$ part is $O(W_q/L^4)$ after the trivial $A_q(h')\ll L$ and the nonzero-difference bound. The $1/z$ term uses (U) with $d=1$. Restoring the $(\log z)^2$ factor in (C), using $T_q/M_q\ll1$ for the first slot and summing proves (C') because $\sum R_q\ll X^{2/3}$ and $(\log z)^2/\sqrt z\to0$. This proof is uniform even in arbitrarily shortened strips; it does not assert a relative asymptotic for a strip containing very few pairs.

## 7. What is still missing

Equations (D), (S) and (C') only justify deterministic row weights, true collision removal, and the **local model**. They give neither $\mathcal F$ nor a comparison of $A_q(h)A_q(h')$ with its model at the needed constant. A concrete sufficient next input, with the endpoint and the deletions of §4 made identically on both sides and $V_q$ in both denominators, is the upper bound
$$
\sum_{q\le\sqrt X}\frac1{V_q}\sum_{h,h'\ {\rm retained}}
  \left[A_q(h)A_q(h')-\mathfrak S(h,h')\right]
 \le (1.09494+o(1))\mathfrak S^2 X/L .
$$
The inner sum is over the retained **ordered pairs** of the row, not arbitrary slopes. This budget works since $2.155056+1.09494<3.25$. Equivalently, a multiplicative upper comparison of factor $1.508$ against the model suffices, since $1.508\cdot2.155056<3.25$. These are proposals for further work, **not** current estimates. Even an asymptotic for $\sum_{x\le Q,\ x\ {\rm prime}}\Lambda(hx+2)\Lambda(h'x+2)$ for each fixed tiny $h,h'$ would not be uniform in the moving slopes and the constraints here. Ordinary shifted-prime BV or BDH estimates do not provide it.
