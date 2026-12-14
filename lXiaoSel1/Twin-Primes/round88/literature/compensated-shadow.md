# R88d · What a new two-scale shadow tests, and a local Boolean extension

**For diagnosis, not a prime lower bound.** We transfer the two-band cancellation in [J. Reichardt, Theorem A′, pp. 4–5](https://hexagonmath.org/pdf/2612.01296v1#page=5) to the actual odd local factors of the shifted-prime problem. The bridge uses [R3](../../round03/literature/liouville-short-divisor-barrier.md), [LD2](../../round86/long-divisors/rough.md) and the input/output separation in [R88c](both-signs.md). It gives a stronger **countertest** than any of these substitutions on its own. It simulates neither an output primality predicate nor the multiplicative identities of true output primes. No priority claim.

## 1. Source and size conventions

Read-only master pin [gewure/parity@96361ccb4daa96da4f054193d67df91a2519cb7a](https://github.com/gewure/parity/tree/96361ccb4daa96da4f054193d67df91a2519cb7a). The [exploration note, lines 9–25 and 31–46](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/explore/twin-shadow/note.md#L9-L46) (blob b048ff9a) is **not** Theorem A′. It proposes an odd divisor model \(b(n)=\prod_{p|n}(p-1)/(p-2)\), zero on evens, with blockwise rough parity modulation and nonrough compensation. Its main density is \(1/\mathfrak S\), for \(\mathfrak S=2\prod_{p>2}(1-(p-1)^{-2})\). Multiply by \(\mathfrak S\) to compare with the genuine log-weighted shift. Its [addendum, lines 94–116](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/explore/twin-shadow/note.md#L94-L116) proposes a separate Liouville analogue; simultaneous compensation there is a sketch. We do **not** need to assume that sketch. The actual two-scale input is [joint-barrier lines 246–302](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/paper-joint-barrier/main.tex#L246-L302) (blob ba72eb42, **flat** \(1/d\) data); below we use its design and reprove the required estimates.

| Test | twin-shadow | R88c | Extension below |
|---|---|---|---|
| Output support | abstract nonnegative weights \(O(\log\log n)\); no \(n+h\) primality condition | one common Boolean output on \(P^-(n+h)>w_0\), input factorizations genuine | same presieve and Boolean sampling; single orientation unfiltered or a common two-orientation version with an extra \(3\nmid n\) restriction |
| Unsigned tests | all \(\nu<1\), pseudo Type I, not real EH | genuine-prime comparison for rough inputs to \(D=X^{1/2-o(1)}\) | retains the latter and adds all \(\nu<1\) with the predicted odd local main term, **not** a comparison with actual primes at that level |
| Signed tests | one global \(\mu\) or \(\lambda\) at a time in the worked argument | no global cancellation constraint | both \(\mu,\lambda\) together on every \(d\le Z\); the first compensating band detects the table |
| Prime rows | no genuine shifted output; zero on input primes | true \(a q,\ q\) prime, same two signs in the vector, \(V_1^*=0\) | same vector, no residue-averaging of input primes, \(V_1^*=0\) |
| Quantifiers | single sequence, varying x | one table per dyad | one table per dyad; **not** a single infinite realization here |

Write \(I=(X,2X], L=\log X, H=\mathfrak S X/L^2, h\in\{-2,2\}\), \(u=\log L,\ Y=X^{1/u}, Z=Y^{1/3}, J_z(n)=1_{P^-(n)>z}, V(z)=\prod_{p\le z}(1-1/p)\). Put \(w_0=e^{L^{1/3}}\) and \(W(k)=J_{w_0}(k)/V(w_0)\). In a signed sum with an extra output logarithm the natural main-term scale is \(HL\). With ordinary prime indicators it is \(H\).

## 2. Paired and unpaired versions

Put
\[
 c={V(Y)\over V(Z)-V(Y)}=\tfrac12+o(1),\qquad
 r(n)=(1+c)J_Y(n)-cJ_Z(n).
\]
It takes values \(1,-c,0\) on the two rough bands and the rest. For one fixed h prescribe the marginal
\[
 \mathbb E P^*(k)=\frac{W(k)}{\log k}\{1+\lambda(k-h)r(k-h)\}.
 \tag{1}
\]
On the dyad plus a fixed collar, \(0\le \mathbb E P^*(k)\ll L^{-2/3}\); in each pair \(6j-1,6j+1\) choose left, right or neither with those marginals, independently across pairs. Other residues never occur. There are no two starred hits at distance 2, and \(P(n)P^*(n+h)=0\) identically for the selected h. This single-orientation assertion does **not** rule out the other orientation of a true input against the same table.

For **one common table** define the marginal at each \(k=6j\pm1\) using its partner \(n=6j\mp1\) instead of \(k-h\). Now (1) holds simultaneously for both h **whenever \(3\nmid n\)**, because either \(3\mid n+h\) or n is its partner. This table also avoids *every* true prime at either distance 2, as in R88c. The unfiltered signed assertions below for the single-h table are only asserted after that coprimality restriction for the common table. On \(J_Y(n)=1\) the mean, sampling structure and all prime-axis tests of [R88c §§2–4](both-signs.md) are unchanged, so its (1), (2), \(V_1^*=0\), \(E_1^*=-2+o(1)\), \(R^*=2+m_*+o(1)\) still hold. The construction does not impose on the output the identity of being a prime, a Sidon property or correlations with its own factorization.

## 3. Strengthened tests and the first failing band

Let \(A_h(n)=P^*(n+h)\log(n+h)\), \(g(d)=1_{2\nmid d}/\phi(d)\). With one h, for every fixed \(\eta>0,B>0\), every interval \(I'\subseteq I\), simultaneously
\[
\begin{split}
 \sum_{\substack{n\in I'\\d\mid n}}A_h(n)
 &=g(d)|I'|+O_{\eta,B}((X/d)L^{-B}),\qquad 1\le d\le X^{1-\eta};\\
 \sum_{\substack{n\in I'\\d\mid n}}A_h(n)f(n)
 &=O_B((X/d)L^{-B}),\qquad f=\mu,\lambda,\quad 1\le d\le Z .
\end{split} \tag{2}
\]
For the common version insert \(3\nmid n\) on both left sides and replace \(g(d)\) by \(1_{(d,6)=1}/(2\phi(d))\). Compare by subtraction at d and \(3d\); for the signed part with \(d=1\) the correction at \(3\mid n\) is zero, and for other \(d\le Z\) the same argument works for \(3d\). These are *local main-term* tests, not a proof of true EH. Summing their errors costs at most an extra power of L for ordinary moduli, or a fixed power for fixed divisor weights.

Despite (2), for either f, either variant with the indicated input restriction, and the same realization,
\[
 \sum_{Z<p\le Y,\ p\ {\rm prime}}
      \left|\sum_{\substack{n\in I\\p\mid n}} f(n) A_h(n)\right|
 =(\tfrac32 e^{-\gamma}\log 3+o(1))\,uHL .                              \tag{3}
\]
Without the output logarithm replace \(HL\) by H in (3). In particular any fixed \(X^\delta,\ \delta>0\), contains an obstruction in this table of size \((.9252394\ldots+o(1))uH\) on ordinary counts. This is a discriminator, **not** a lower bound for the analogous absolute sum on the true primes.

### Proof

For every \(M\le X^{1-\eta}\), uniformly in subintervals, [R3 (3) and R88c (4)](both-signs.md#3-the-short-measurements) give
\[
 \sum_{M\mid n} W(n+h)=|I'|g(M)+O_{\eta,B}((X/M)L^{-B}),\qquad
 \sum_{M\mid n}\lambda(n)W(n+h)\ll_{\eta,B}(X/M)L^{-B}.
\]
The second uses a small-modulus expansion on \(n+h\) **after** scaling \(n=Mt\), not an unproved large-modulus BV. For \(\mu(n)\) and \(M\le 3Y\) expand \(\mu(n)=\lambda(n)\sum_{a^2|n}\mu(a)\), using the Liouville estimate at \([a^2,M]\) for \(a\le X^{1/10}\) and trivial size \(O(XL^{1/3}/X^{1/10})\) beyond. In the first part \(\sum_{a\ge1}1/[a^2,M]\le \zeta(2)\tau(M)/M\) by splitting common divisors, but a pointwise power of L is needed. For precision, use the Euler product: for \(p^\beta\Vert M\) the factor of \(M\sum_a 1/[a^2,M]\) is \(1+1/p+O(1/p^2)\) when \(\beta=1\). For squarefree M this costs \(O(\log(2M))\); nonsquarefree M have zero Möbius sum so require no estimate. This proves the requisite pointwise bound.

For \(z=Y,Z\), fix a divisor M first. If \(M>1\) has a prime \(\le z\), its \(J_z\)-sum is zero. Otherwise use [LD2 (5)–(6)](../../round86/long-divisors/rough.md) on the odd small primes with \(r_0=\lfloor\eta u/20\rfloor\). Expanded moduli are \(Me\le X^{1-\eta/2}\) for large X; \(e\le z^{4r_0+4}\) is coprime to M, with coefficients \(O(1+u)\). The block remainder is at most
\(O(\sum_{i\ge0}e^{12}6^{2(r_0+i)}/(2r_0+2i)!)=\exp(-\Omega_\eta(u\log u))\), smaller than every fixed inverse power of L. The upper-minus-lower cost is taken against **unsigned** W; this bounds the signed replacement by \(|\lambda|=1\). Expanded discrepancy sums use \(\sum_{e\le X}1/e\ll L\). Thus the Liouville bound persists under \(J_z\) and, for \((M,\prod_{p\le z}p)=1\), the unsigned expectation is
\[
 |I'|g(M)\prod_{2<p\le z}(1-1/(p-1))
     = |I'|g(M)V(z)\,2\prod_{2<p\le z}(1-(p-1)^{-2})
\]
to the same precision. Here the prime product on the right is \(\mathfrak S+O(1/z)\). This proves the first line of (2) in expectation.

For the second, if \(1<d\le Z\) then \(r(n)=0\) on its multiples. For \(d=1\), \(f(n)\lambda(n)\) is either 1 or \(\mu(n)^2\). The two differ on \(J_Z\) by a total price \(O(XL^{1/3}/Z)\) from prime squares above Z. Hence the new part cancels because \((1+c)V(Y)-cV(Z)=0\). This simultaneously pays the two signs, without solving two nearly singular small-prime compensation equations.

For \(Z<p\le Y\) the new part is instead exactly \(-c J_Z(n)f(n)\lambda(n)\) times W on the multiples of p. The old signed part is negligible. Its full-band main term in absolute value is
\[
  c\,\mathfrak S X V(Z)\sum_{Z<p\le Y}\frac1{p-1}.
\]
Square exceptions cost \(O(X L^{1/3}(\log(2X))/Z)\) even after repeating by divisors in the band, since there are at most \(\log_2(2X)\) such prime divisors. The input is automatically coprime to 3 in this part. Mertens gives \(V(Z)\sim3 e^{-\gamma}u/L\) and the prime sum tends to \(\log 3\), proving (3) for the means. Partial summation with \(1/\log(n+h)\) gives the ordinary version, using interval estimates before taking absolute values.

Finally, Hoeffding on independent pairs, bounded in magnitude by \(O(L)\), and a union bound for all d and interval endpoints give deviations \(O(L^{3/2}\sqrt{X/d})\), simultaneously, with probability tending to one. This is absorbed for any fixed \(\eta,B\); use the same realization with the high-probability prime-vector tests in R88c. A diagonal choice handles all fixed parameters. This finishes the extension.

## 4. What Proposition B does and does not buy on the true axis

[Proposition B, lines 305–384](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/paper-joint-barrier/main.tex#L305-L384) assumes \(0\le a_n\le 2\), flat \(x/d\) in [R(ν) for **all** \(\nu<1\)](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/paper-joint-barrier/main.tex#L43-L50), and [absolute signed sums over \(d\le x^\delta\)](https://github.com/gewure/parity/blob/96361ccb4daa96da4f054193d67df91a2519cb7a/research/paper-joint-barrier/main.tex#L217-L225) totalling \(o(x/\log x)\) for a fixed \(\delta>0\). Directly substituting \(P(n+h)\log(n+h)\) fails boundedness, and at \(d=2,3\) gives \(0\) and \((1/2+o(1))X\), not \(X/2,X/3\). Dropping the logarithm instead fails at \(d=1\). Normalizing the global density does not repair both local ratios. Even after a possible generalization, the whole ordinary EH hypothesis and the **signed** power-level input are unpaid. We do not assert the latter is logically equivalent to twins.

One real step transfers: for \(0<\delta<1/2\), a large fixed u and \(r_0=\lfloor\delta u/8\rfloor\), \(4r_0+4\le\delta u\). Let \(U=\sum_{d|n}\theta_d\) be the upper block polynomial [LD2 (5)](../../round86/long-divisors/rough.md), \(|\theta_d|\le1,\ d\le X^\delta\). Ordinary BV and (6) there pay
\[
 \left|[J_{X^{1/u}}\mu]-\sum_{d\le X^\delta}\theta_d[\mu\,1_{d\mid n}]\right|
 \le(e^{-\gamma}+o(1))u\,b_{r_0}/(1-b_{r_0})+o(1).
\]
Here \([f]=H^{-1}\sum_{n\in I}P(n+h)f(n)\) is **genuine**. This is a noncircular reduction to explicit data, not payment of those data. The signed power-level bound would control this combination. The last comparison in Proposition B instead imports a simplex law at *all* ordinary levels; it cannot be obtained from this inequality alone. For \(1<u<2\), simply using the true rough signed sum as an input would be circular, since \(J_{X^{1/u}}\) on this dyad then singles out the primes for large X.

## 5. Finite test

Run **py -3 -B compensation_check.py**. At \(X=2^{18},Y=125,Z=5,w_0=3\) (diagnostic choices), exact rational arithmetic verifies the compensation factor and the sign of every correction for the 27 prime moduli in \((5,125]\). Genuine log densities at \(d=1,2,3\) are 1.00027127, 0, .49929624 for +2 and 1.00022103, 0, .50092479 for −2. Genuine twin counts are 2071 each; all corresponding model rows have zero probability. For \(\mu\), the band absolute sums on the model means in units \(HL\) are 2.10494 / 2.14232 versus .20338 / .16457 on true data. This last comparison is a small finite **diagnostic**, not evidence of an asymptotic upper bound. The test uses no external code and does not assert that averaging before the absolute value is exact for a random finite realization.
