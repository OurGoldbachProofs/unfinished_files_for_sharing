# R8 | A positive lower test supported only on inputs with at least three prime factors

This variant of the [composite marker](../repository/composite-marker.md) replaces its signed strip by a different **nonnegative**, data-independent weight, excludes every prime and every semiprime, and uses just ordinary Bombieri--Vinogradov, elementary Selberg squares and the standard one-dimensional sieve. It does not assert the required lower comparison.

## 1. Sign audit of the strip and a warmup

The strip paper's two-sided calculation and [numeric bounds](../repository/marker-check.py) were replayed independently. In particular \(g(8)\le2e^{\gamma_E}/7!\) by its integral recurrence, the loss for a **negative** label in the lower bound uses \(F-1\), and the reverse uses \(1-f\). Two distinct marks in \((X^{.34},X^{.4675}]\) cannot exhaust m because \(2(.4675)<1\); repetitions of one mark count only once. At the upper cutoff \(3(.34)>1\) precludes triples in \(R_{.34}\). The lower margins from its replay are .54176748 and 1.06251748.

A first positive variant takes all distinct marked primes \(X^{.01}<p\le X^{.4675}\) in \(R_{.01}\), putting \(Q_0=(\#\text{marks}-1)_+\) there and zero elsewhere. Then \(1-\#\text{marks}\) on that rough set equals the prime indicator plus the \(R_{.4675}\) semiprime indicator minus \(Q_0\). This uses \(2(.4675)<1\), so \(Q_0\) is supported only on \(\Omega\ge3\). The extra marked-prime cost in either direction of that proof, extending from .34 down to .01, is at most \(200/16!\), by \(s\ge16\), the tail identity and \(1/u\le100\); in the BV modulus pd, p remains the unique prime above \(X^{.01}\). Thus the same rounded inequalities hold with \(\Delta=M(Q_0)/M_0-N(Q_0)/H\) (note the sign reversal). Hereafter we work with a different, smaller benchmark.

## 2. A nonnegative reduced test

Keep the notation \(I=(X,2X],\ L=\log X,\ M_0=X/L,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\). For weights \(W\) on I let \(M(W)=\sum_I W(m)\), \(N(W)=\sum_I W(m)1_{\mathbb P}(m+2)\). Write \(R_t=\{m\in I:P^-(m)>X^t\}\), \(B\) for true twins (smaller entry in I), and let
\[
 a=1/8,\qquad b=.47,\qquad A=R_b\cap\{\Omega=2\}.
\]
For each prime \(X^a<q\le X^b\) let
\[
 u=\log q/L,\qquad r(u)=\min(u,(.5-u)/2),\quad
 z_q=\exp(Lr(u)-\sqrt L),\qquad y=L^8.
\]
So \(z_q<q\) and \(qz_q^2\le X^{1/2}e^{-2\sqrt L}\) uniformly. On the squarefree d with \(d\le z_q,\ P^-(d)>y\), including 1, use the Selberg coefficients of section 3. Define
\[
 U_q(h)=1_{P^-(h)>y}\left(\sum_{d\mid h}\lambda_{q,d}\right)^2,\quad
 W(m)=\sum_{\substack{q\mid m\\X^a<q\le X^b}}U_q(m/q),\quad
 Q(m)=\sum_{\substack{q\mid m\\X^a<q\le X^b\\q>P^-(m)}}U_q(m/q).        \tag{1}
\]
Both sums are over distinct primes. These weights are nonnegative and depend on the input integer only.

For every m the exact identity is
\[
 W(m)-Q(m)=1_{R_a}(m)-1_{\mathbb P}(m)-1_A(m).                      \tag{2}
\]
Indeed the omitted term, when present, has \(q=P^-(m)\), so \(P^-(m/q)\ge q>z_q>y\), even when \(q^2\mid m\), and hence is exactly one. Its support is \(R_a\setminus R_b\). Since \(3b>1\), \(R_b\) consists solely of primes and A for large X. On the other hand, a contributing q in Q is **not** least, so if m were semiprime then \(m<q^2\le X^{.94}<X\), impossible. Thus Q vanishes identically unless \(\Omega(m)\ge3\). The upper cutoff b and the strict nonleast test are both essential.

## 3. Full payment of W in both measures

With \(z=z_q\) let \(\mathcal D\) denote the preceding downward-closed support and put
\[
 G=\sum_{d\in\mathcal D}1/\varphi(d),\qquad
 \lambda_{q,d}=\frac{\mu(d)d}{\varphi(d)G}
   \sum_{\substack{r\le z/d,\ r\in\mathcal D\\(r,d)=1}}\frac1{\varphi(r)}
 \quad(d\in\mathcal D).
\]
Use zero off this support. Then \(\lambda_{q,1}=1\), and \(|\lambda_{q,d}|\le1\) by pairing every r in the inner sum with all divisors of d. The identity \((d,e)=\sum_{k\mid(d,e)}\varphi(k)\) gives
\[
 \sum_{d,e}\frac{\lambda_{q,d}\lambda_{q,e}}{[d,e]}
   =\sum_{k\in\mathcal D}\varphi(k)
          \left(\sum_{k\mid d}\frac{\lambda_{q,d}}{d}\right)^2
   =1/G.
\]
For the second equality the inner sum is \(\mu(k)/(\varphi(k)G)\), by grouping the defining pair d,r by dr and using divisor cancellation.

Put \(V(y)=\prod_{p\le y}(1-1/p)\). Uniformly in q,
\[
 G=V(y)\log z+O((\log y)^2),\qquad
 \sum_{d,e}\frac{\lambda_{q,d}\lambda_{q,e}}{\varphi([d,e])}
       =1/G+O(L^3/y).                                             \tag{3}
\]
For the first formula convolve the coefficients \(\mu^2(n)1_{P^-(n)>y}/\varphi(n)\) as \(1/n\) convolved with c. At primes up to y the local polynomial for c is \(1-Z/p\); above y it is \((1+Z/(p-1))(1-Z/p)=1+(Z-Z^2)/(p(p-1))\). At \(Z=1\) the product is \(V(y)\), while \(\sum|c(n)|\ll\log y,\ \sum|c(n)|\log n\ll(\log y)^2\) by Mertens. Sum the harmonic convolution, absorbing the omitted tail of c by its log moment. For the second formula group by the squarefree lcm l. At most \(3^{\omega(l)}\) pairs have that lcm. The difference is bounded by
\[
 \prod_{y<p\le z}(1+3/(p-1))-\prod_{y<p\le z}(1+3/p)
 \ll L^3\sum_{p>y}1/p^2\ll L^3/y.
\]
The inclusion of the complete small-prime condition in (1) is intentional: without it the two local densities in (3) cannot simply be interchanged.

For true hits sieve the small primes on h by Bonferroni through consecutive orders \(2J,2J+1\), \(J=\lceil C\log L\rceil\) with a sufficiently large fixed constant C. The prime 2 is automatic. Multiply these *pointwise* lower and upper bounds by the nonnegative square before expanding. For the integer population include 2 as well. Every resulting modulus is \(q l e\) with \(l=[d,d']\), e the small-prime product. It satisfies
\[
 qle\le X^{1/2}\exp(-2\sqrt L+O((\log L)^2)).
\]
It recovers q as its largest prime, e as its y-smooth part, and l as the rest; hence the coefficient is at most \(3^{\omega(l)}\) in absolute value. In the prime case the class is \(2\bmod qle\), reduced. Ordinary BV for the shifted prime variable, at the two endpoints, allows the divisor weight: by Cauchy use the unweighted sum of absolute discrepancies and the trivial discrepancy \(\ll XL^2/n\) at each modulus n, with \(\sum_{n\le X}9^{\omega(n)}/n\ll L^9\). In the integer case weighted rounding is \(O(X^{1/2}L^{O(1)})\). The Bonferroni main-term tails are smaller than any prescribed fixed inverse log power by choosing C first, since \(\sum_{p\le y,\ p>2}1/(p-1)=O(\log L)\); the same works for the integer products. The absolute large-divisor main factors cost at most \(O(L^3)\).

Consequently, writing \(S_y=2\prod_{2<p\le y}(1-(p-1)^{-2})\), we have
\[
 \frac{M(W)}{M_0}=L\sum_q\frac{V(y)}{qG_q}+o(1),\quad
 \frac{N(W)}H=(1+o(1))\frac{S_y}S
           L\sum_q\frac{V(y)}{q-1}\left(\frac1{G_q}+O(L^3/y)\right)+o(1).
\]
These tend to the **same** number by (3), \(r(u)\ge.015\) and prime harmonic summation:
\[
 \mathcal U=\int_a^b\frac{du}{u\,r(u)}
   =\int_a^{1/6}\frac{du}{u^2}
        +\int_{1/6}^b\frac{2\,du}{u(.5-u)}
   =2+4\log(94/3)=15.77872997\ldots .                              \tag{4}
\]
No distribution assertion for a single growing q is needed.

## 4. An actual lower comparison and the missing one

The [ordinary linear sieve](../../round01/sieve/r1-bv.md) has limiting parameter 4 for the true \(R_a\) count and 8 for the integer count. It gives
\[
 4\log 3+o(1)\le N(R_a)/H<4.592,\qquad
 4.48<M(R_a)/M_0<4.50.
\]
For the upper use \(4(1+\int_0^1\log(1+t)/(2+t)\,dt)\). For the integer bounds use \(8e^{-\gamma_E}\) with error at most \(16/7!\) from the [sieve gap](../repository/composite-marker.md). The balanced semiprimes have \(M(A)/M_0\to c=\log(53/47)\), \(0\le N(A)/H\le4c+o(1)\), by [the product-BV upper sieve](../../round01/repository/two-shell.md). All constants below are deliberately weakened; see the [rational replay](positive-check.py), with 256 upper rectangles and positive logarithm series.

Equations (2)--(4), the prime number theorem and \(B\ge0\) prove for sufficiently large X
\[
 12.3988<M(Q)/M_0<12.4189,\qquad N(Q)/H>11.1867,\qquad
 \boxed{\frac{N(Q)/H}{M(Q)/M_0}>.9007.}
\]
In the opposite direction,
\[
 B/H=N(R_a)/H-\mathcal U+N(Q)/H-N(A)/H+o(1)
    \ge N(Q)/H-11.86487+o(1).
\]
Thus **either** \(N(Q)/H\ge11.865\) **or**
\[
 \boxed{\frac{N(Q)/H}{M(Q)/M_0}\ge .958}
\]
on unbounded scales would suffice. The latter leaves more than .013 in H units. These are **open** tests, not claims about observed data, proof probabilities, or the fraction of the original conjecture solved. The proven .9007 uses the full W, a rough upper bound and bare \(B\ge0\); a genuine advance would have to lower-bound the nonleast contribution beyond that, without inserting the desired twin count into the proof. In particular (2) preserves rather than eliminates a parity-sensitive boundary.
