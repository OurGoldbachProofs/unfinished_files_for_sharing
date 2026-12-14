# R97-L7 · Make every prescribed low order nonpositive by a two-largest-factor test

**Paper scope.** This is an alternative to [R97g](../lead/recursive.md) with the same unconditional inputs, including ordinary BV and LD12. It agrees with neither the sharp middle test nor [L5](selberg.md) on the high orders. There is no proof of twins. A fixed-order true credit below uses the additional [L1](forced.md) inputs; the all-large-k calculation in [L8](sloping-price.md) will not need them.

## 1. Pointwise sign, including non-squarefree rows

Use the integer normalization of [L4](three.md): \(h=+2\) or \(h=-2\) individually, \(X<n\le2X,\ n+h\) prime,
\(H=\mathfrak S_2 X/L^2,\ L=\log X,\ [g]=\sum 1_{\mathbb P}(n+h)g(n)/H,\ B_X=[1_{\mathbb P}]\), and \(F=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\). Fix \(k\ge1\) an integer **before** sending X to infinity. Define \(\alpha_y(1)=1\); for a prime power d set \(\alpha_y(d)=1_{P^+(d)\le\sqrt y}\); for d with at least two distinct prime divisors, call the largest two \(r>s\) and set
\[
                   \alpha_y(d)=1_{rs^k\le\sqrt y}.
\]
Only squarefree d will survive multiplication by \(\mu(d)\); the prime-power convention includes a square endpoint. Write \(p=P^-(n)\). Put
\[
  A_k^\circ(n)=\sum_{d\mid n,\ d\le\sqrt n}\mu(d)\alpha_n(d),\qquad
  N_k(n)=\#\{q\text{ prime}:q\mid n,\ p<q\le\sqrt n,\ qp^k>\sqrt n\}.
\]
Then
\[
             A_k^\circ(n)=1_{\mathbb P}(n)-N_k(n)
               \qquad(2\le n,\ \Omega(n)\le k+1).                 \tag{1}
\]
Indeed a nonempty squarefree product with greatest factor r has at most k others. Given \(r\le\sqrt n\), **all subsets** of the smaller prime divisors \(s<r\) satisfying \(rs^k\le\sqrt n\) are allowed: their product times r is automatically at most \(\sqrt n\). Conversely these are all the allowed products with this r. Their signed sum including r is zero if any such s is available, otherwise \(-1\). On a composite the smallest prime p always contributes \(-1\), canceling the unit contribution; each further nonzero group is exactly one counted q. Powers do not count as extra labels, and if n is prime the unit survives. This proves (1). In particular every semiprime gives 0, whereas at orders five and higher the old sharp sum could have a positive part (e.g. five comparable distinct primes give \(1-5+10=6\); here at \(k\ge4\) and ratios sufficiently close to equality the value is \(-4\)).

## 2. Exact centering and the cost of the moving edge

Use the notation \(\mathcal D,D,\delta,h_d,Z_d,\ell_d,W_d,C_d,c_{d,j},f_y,V=1+\log(1/\delta)\) of [R97g §§1–2](../lead/recursive.md) **without** changing those kernels: \(D=X^{1/2-\delta},\ 1000\log L/L\le\delta\le1/8\), the odd d in \(\mathcal D\) have \(1<d\le D,\Omega(d)\le k\), \(h_d=1/2-\log_X d,\ Z_d=X^{h_d/4}\). Replace its (5) by
\[
 a_d(y)=\mu(d)(f_y(d)-\alpha_y(d))-
           \sum_{1<e<d,\ e\mid d} a_e(y)c_{e,d/e},
 \qquad M_k^\circ(n)=\sum_{d\mid n,\ d\in\mathcal D}a_d(n)C_d(n/d).       \tag{2}
\]
The largest-two condition depends on the real y (ultimately n), not on a rounded shape. Every \(\alpha_y(d)\) is a step of variation at most one, so the bounded-\(k\) norm and dyadic total variation in R97g (5) remain valid. Collapsing divisors gives, for \(d\in\mathcal D\),
\[
 a_d(y)=\sum_{j\mid d}\mu(j)(f_y(j)-\alpha_y(j))
             -\sum_{1<e<d,\ e\mid d}a_e(y)C_e(d/e).                      \tag{3}
\]
Here \(f_y(1)=1\). Again a nonsquarefree d has \(a_d=0\) by (2) since supported external factors in \(c_{e,j}\) are squarefree and coprime to e.

For any prime \(p'>P_k\) dividing d, the first sum in (3) pairs j and \(p'j\), \(p'\nmid j\), in squarefree divisors. The change of f is \(O(v_{p'})\), \(v_{p'}=\log_X p'\). A change of \(\alpha\) from 1 to 0 requires \(r s^k>\sqrt y\) with \(s\le p'\) in the new top pair (if \(p'\) is smaller than both no change occurs). As \(r\le d\), this forces \(h_d<k v_{p'}\); adding a prime cannot cause the reverse change. Singletons are always allowed for divisors of d. Thus the first sum is \(O_k(\min(1,v_{p'}/h_d))\). R97g (8) and induction on e now imply **the same** (9) bound on \(a_d\). The signed cancellation, the absolute model at most \(2/(\phi(d)S_d)\) per d before division by H and multiplication by the prime main term, and the dyadic sum in R97g §3 therefore give
\[
 \sum_d |[1_{d\mid n} a_d C_d]|=o(1),\qquad
 \sum_d [1_{d\mid n}|a_d C_d|]\ll_k V^k.                                \tag{4}
\]

On \(\Omega(n)\le k+1\) outside the edge \(D<b\le\sqrt{2X},\ b\mid n\), (2) collapses to \(F-M_k^\circ=A_k^\circ\) since every contributing product is proper. On the edge, \(F-M_k^\circ\) costs \(O_k(\delta V^{k-1})\) exactly as in [R97g §4](../lead/recursive.md) by the bound just proved. For (1), a prime never lies on the edge. Write \(\epsilon_0=1/(10(k+1))\). On edge rows with \(v_p\ge\min(\delta,\epsilon_0/k)\) the same two-large-prime count over b and \(n/b\) costs \(O_k(\delta V^{k-1})\) unweighted. Otherwise a nonzero \(N_k\) forces
\(\sqrt n/p^k<q\le\sqrt n\), a log-X strip of width \(O_k(v_p)\) with both q and \(n/q\) above \(X^{1/3}\). Here p cannot be either chosen large prime in the count. Even without the edge restriction, for \(3\le j=\Omega(n)\le k+1\) this costs at most
\[
 O_k\!\left(\sum_{v_p<\min(\delta,\epsilon_0/k)}
      \frac{v_p}{p}(1+\log(1/v_p))^{j-3}\right)
       \ll_k\delta V^{j-3}.
\]
This includes small repeated primes. The same argument (or the two-root sieve at a fixed least-factor cutoff) gives bounded absolute mass for each fixed low layer. Therefore with \(D_k=[1_{\Omega\le k+1}N_k]\),
\[
 B_X-D_k+T_k^\circ=4+o(1),\qquad
 T_k^\circ=[1_{\Omega\ge k+2}(F-M_k^\circ)],                            \tag{5}
\]
for any such \(\delta\to0\), by LD12. As in R97g the edge error before taking that limit is \(O_k(\delta V^{k-1})\) in addition to \(o(1)\). All new coefficients depend on k, also on the high rows. In particular **neither** a bound on a previous T **nor** an E deletion from it can simply be used on this T.

## 3. A real lower bound for the new low debit

As a first explicit check of scale take \(k\ge4\), \(\ell=1/(2(k+1))\). For each squarefree \(d=\prod_{i=1}^j p_i\) with
\[
 j\ge2,\qquad \ell<x_i=\log_X p_i<1/8,\qquad \beta=\sum_i x_i<1/4 ,
\]
apply [L1 (1)](forced.md) with its cited sieve and distribution inputs to \(n=dm\). Its forced m has one or two prime factors, all \(>X^{.135}\) (in A the cutoff is \(X^{.17}\), in B/C it is \(X^{.19(1-\beta)}\), and in D \(X^{.18(1-\beta)}\)). Thus the d is uniquely recovered from n, and \(j<(k+1)/2\) gives \(j+2\le k+1\). Every factor of d except the smallest contributes to \(N_k\) on compact interior boxes: \(x_i+k\min x_j>1/2\), hence \(p_i p^k>\sqrt n\) eventually. Exhaust by boxes, using nonnegativity. By the summed deficit of L1 and reciprocal-prime sums,
\[
 \liminf_X D_k\ \ge
  \sum_{j\ge2}\frac{j-1}{j!}
     \int_{\ell<x_i<1/8,\ \beta<1/4}
        \frac{c(\beta)}{1-\beta}\prod_{i=1}^j\frac{dx_i}{x_i}.            \tag{6}
\]
For \(k=4\) the pair alone gives at least
\(.336\,\log^2(5/4)/(2\cdot .8)>.01045\). In general put \(z=\log((k+1)/4)\). Ignoring the denominator, using \(c(\beta)\ge.336\), and subtracting the excluded region by \(1_{\beta\ge1/4}\le4\beta\), (6) gives at least
\[
 .336\{(z-1)e^z+1-4(1/8-\ell)ze^z\}
 \ \ge\ .336\{(z/2-1)e^z+1\}.
\]
This is an actual **lower bound on a debit**, not a twin lower bound. It uses no assumed ordinary value of a fixed shifted prime-product layer. In [L8](sloping-price.md) the growth is pinned more sharply using only ordinary-distribution inputs on the short modulus and a two-root upper sieve on the long axis. Neither estimate is added to the other.

[sloping97.py](sloping97.py) checks the pointwise identity including repeats, the edge-free recursions and the toy two-mark credit. It checks 108086 order-point pairs, 1034/1001 off-edge integer recursions (toy radii and bit lengths) and eight three- or four-prime examples with a prime neighbour. Such checks do not prove (4)–(6).
