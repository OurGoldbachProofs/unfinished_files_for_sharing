# Quarter turns, convenient odd denominators, and the conductor-one cost

**Paper candidate; not a bound on the surviving signed integral.** We work with the exact lists of [R84b](../../round84/lead/quotients.md), using [R82b](../../round82/lead/signed-arcs.md) and [R83](../../round83/lead/conductors.md) as inputs. The rotation below is of **centres**, not of prime transforms. §1 is elementary; §§2–3 give the additional arithmetic argument. The integer h is either 2 or −2. No primality-pair hypothesis, no weight chosen from a sign of the unknown correlation, no Lean.

Let \(X\to\infty,\ L=\log X,\ \ell=\log L,\ N=\sqrt X,\ e(t)=\exp(2\pi i t)\), and
\(S_c(\alpha)=L\sum_{X<n\le2X}c(n)e(n\alpha)\). The separate lists are P (prime indicator) and \(F_I\) (products of two primes \(p<s,\log_X p\in I\)), for
\[
 I=(.161,.170],\quad (.206,.46],\quad (.46,\infty).
\]
Use \(f'=-P+\tfrac12 F_{(.161,.170]}+\tfrac12 F_{(.206,.46]}+F_{(.46,\infty)}\).
In the second and third lists the split between them is at .46, not at the moving square root. We shall prove that, on a family of limiting measure \(9/\pi^2\), the signed integral can be reduced to the same high-conductor product tests as before, with the old major arcs still evaluated separately. This is arc length, **not** mass, energy, or a percentage of the twin-prime argument.

## 1. Geometry and the order of cutoffs

Keep all old \(\mathfrak M,\mathfrak A,\mathfrak E\) of R82b §4, with the same sufficiently large C. Fix \(0<\delta<.01\), \(\eta=.01\). Add the full sets of reduced numerators with denominators
\[
 q=m,\ 2m,\quad m\text{ odd},\quad N/L^\eta<m\le N/4,\quad
 \exists p\mid m\text{ prime with }X^\delta<p\le X^{.05}.              \tag{1}
\]
Give each new row half-width \(b_m=1/(mN)-2/X\). This is positive and below \(L^{12}/X\) eventually. Also keep the R84b prime denominators \(N/8<p\le N/4\) at the old half-width \(1/X\). They are disjoint from (1) by the marker condition; geometrically they are a subset of the added arcs **without** that condition, since \(b_p\ge2/X\).

The rotation by \(1/4\) of the reduced centres \(a/(4m)\), for odd m, gives exactly the union of the reduced m and \(2m\) centres. Indeed \((a+m,m)=1\), the numerator is even, and the two counts are \(\phi(m)\) each. This proves internal disjointness using the old E spacing. Against an old \(4j\) centre the rotated distance is at least \(1/(4mj)\): in denominator \(4mj\) the numerator difference is a nonzero integer. The difference between this bound and the two uncapped widths is
\[
 \frac{(1-4m/N)(1-4j/N)}{4mj}\ge0 .
\]
The smaller old denominators \(q'\le N/L^C\) are separated by at least \(2L^C/X\) from new centres. Ignore shared endpoints.

Without the marker, the added measure tends to \(3/\pi^2\). Indeed
\(\sum_{m\le K,\ m\ odd}\phi(m)/m\sim4K/\pi^2\)
by Möbius expansion, and the sum of \(\phi(m)\) is asymptotic to \(2K^2/\pi^2\). Use \(K=N/4\) and weights \(4\phi(m)b_m\). Removing \(m\le N/L^\eta\) costs \(O(L^{-\eta})\) even at full uncapped widths; no claim is made for integrals over those missing rows. On \(m\le K\), the number of eligible prime divisors has mean \(M_\delta+o(1)\) and variance at most \(M_\delta+o(1)\), where \(M_\delta=\log(.05/\delta)\). Expand two moments over **all** m; floor errors are \(O(X^{.10}/K)\), and use Mertens. Chebyshev and \(4\phi(m)b_m\le4/N\) give loss at most \(M_\delta^{-1}+o(1)\). Thus the old \(6/\pi^2\) and new arcs together give at least \(9/\pi^2-1/M_\delta-o(1)\). After proving the fixed-δ estimates we may take \(\delta_j\downarrow0\) sufficiently slowly by diagonalization. There is no assertion of a uniform rate in δ. Nor does one pass an integral estimate to a limiting set just because measures converge.

## 2. A progression estimate for the actual bands

Use the **propositions** in [Maynard, *Primes in arithmetic progressions to large moduli I*, §7, Props. 7.1–7.4, pp.13–14](https://arxiv.org/pdf/2006.06572#page=13), with fixed residue \(a=h\) or \(-h\), not a replacement of primes by arbitrary coefficients. We give the extraction since neither a prime-count theorem by itself nor the printed numerical comparison \(19/28<2/3\) on p.15 would justify it (in fact \(19/28>2/3\)). We do not use that comparison or need to assess the rest of the paper from it.

For odd d write
\[
 E_c(d;V)=\sum_{X<n\le V} c(n)
 \left(1_{n\equiv a\ (d)}-\frac{1_{(n,d)=1}}{\phi(d)}\right).
\]
For any fixed large B, let \(\mathcal D\) consist of odd \(N/L^B<d\le N\) with the prime marker in (1). We claim, **uniformly in the common** \(X\le V\le2X\),
\[
 \sum_{d\in\mathcal D}|E_c(d;V)|\ll_{\delta,B} X(1+\ell)/L^2.       \tag{2}
\]
The supremum is outside the sum, which suffices by partial summation. This saves one logarithm up to harmless factors, not arbitrary logs.

First work on a single dyad \(Y<n\le2Y,\ X/L^6\le Y\le X\), leaving the band endpoints in powers of the **original** X. Use \(d=q_1q_2\) with \(q_1\) a marker. Dyadic subdivision in the two moduli costs \(O(L^2)\); the exponents in Maynard (1.3)–(1.5) are at most \(1-\delta+o(1),\ 3.75+o(1),\ 9.55+o(1)\) relative to Y. Absolute discrepancy sums over all such pairs dominate the distinct d sum. Choose \(0<\varepsilon<\delta/10000\). We shall use Prop. 7.1 with ε, and 7.2 with \(5\varepsilon\); use 7.3 and 7.4 with \(5\varepsilon\) as well. These choices have fixed slack. Write
\[
 z=Y^{1/7+50\varepsilon},\quad c_-=3/7+2\varepsilon,\quad c_+=4/7-2\varepsilon .
\]
A central prime has log base Y in \([c_-,c_+]\). All factors below are primes above z, unless explicitly stated otherwise. Split designated primes into dyads, starting at z or at \(Y^{1/4}\) as appropriate; use clipped end dyads. There are only log-power many boxes, and all fixed inequalities on products are among the starred cuts of §7. The same is true for strict inequalities by subtraction or cut displacement. Any repeated factor \(p>z\) may be neglected: \(O(Y/z)\) such integers by summing \(Y/p^2\), bounded representation counts, and the sum of absolute progression kernels over d is \(O(\tau(n-a)+L)=Y^{o(1)}\) per integer. End dyads for a central factor have lower endpoint exponent in \([3/7+\varepsilon,4/7-\varepsilon]\) for large X. We call an absolute d-sum **cheap** when \(O_A(YL^{-A})\) for every A; each use of the propositions below is cheap.

* Exact products of 4–6 factors are cheap by 7.3; seven are impossible. Three factors all in \((Y^{1/4},Y^{c_-}]\) are cheap by 7.4. Exact products of 2 or 3 factors with a central one are cheap by 7.1: take every prime as a displayed axis and impose the full dyad on their product so the residual cofactor is just 1. These charges allow extra labelled monomial constraints, hence also bounded linear ramps in \(\log_Y\) of a monomial by integrating a threshold. The number of ramps used is bounded. With repeated labels removed, sorting and breaking overlaps involve only finitely many partitions.
* The rough total, and the rough sums with one displayed prime \(p\le Y^{c_-}\), are cheap by 7.2 (the residual cofactor has least prime \(>z\)). For two displayed primes \(a_1,b_1\) use 7.2 only with \(a_1\le Y^{1/4},\ b_1\le Y^{c_-},\ a_1 b_1\le Y^{.626}\). Relabel to put the smaller prime last as required; equal dyadic scales are allowed. In particular the two-prime display cannot count a unit cofactor. After subtracting products of four or more factors and the central triples, this gives the contribution on **noncentral triples** for any fixed cuts and ramps on the two displayed primes.

Here is the extraction of triples without invoking a long marked pair. We need either the unmarked triple count, or the count weighted by the number of its prime divisors in a band T. Use
\[
 T=(z,Y^{c_-}],\qquad (z,X^{.161}],\qquad (X^{.161},X^{.170}],\qquad (X^{.170},X^{.206}].
\]
In all four cases the upper endpoint in log base Y is at most \(c_-\); for the last three it is below .21. We describe the weights on the ordered displayed pair \(a_1,b_1\). Put \(A=\log_Y a_1,\ D=\log_Y b_1\). Require \(A\le1/4\), and use the ramp
\[
 w(A,D)=\max\!\left(0,\min\!\left(1,\frac{1+\varepsilon-A-2D}{2\varepsilon}\right)\right).
\]
Nonzero values imply \(D<(1+\varepsilon-A)/2<3/7-4\varepsilon\) and \(A+D\le .625+\varepsilon/2<.626\), in the scope of 7.2. On a noncentral triple exactly one of the following occurs.

1. Its largest prime exceeds \(Y^{c_+}\). The two smaller exponents sum to \(<c_-+o(1)\), so the smaller one is \(<1/4\). For any orientation of these two with \(A\le1/4\), we have \(A+2D\le2c_--(1/7+50\varepsilon)+o(1)<1-\varepsilon\). These pairs have \(A+D<.5\); take weight 1 if \(D>1/4\), \(1/2\) otherwise, times w. This counts the triple once. The remaining prime cannot be in T, so a T count uses exactly the two visible indicators.
2. Its largest prime is below \(Y^{c_-}\). If all three exponents exceed \(1/4\), use 7.4 instead; the ordered-pair weight above is absent. Otherwise there is exactly one with \(A\le1/4\), since \(1/2+c_-<1\). Either other exponent D gives \(A+D>.5\). Take weight w. For the two choices \(D,D'\) one has \(A+D+D'=1+O(1/L)\), so their weights sum to \(1+O_\varepsilon(1/L)\), by reflection and Lipschitz continuity of the ramp. The visible bound on D is automatic wherever the weight is positive. For T ending at \(Y^{c_-}\) multiply by 3; for any other T multiply by \(1_{a_1\in T}\), since the other two factors are above \(Y^{1/4}\).

Thus the multiplier rules are computable on the **displayed axes only**, with a case split at \(A+D=.5\). The only noncheap cost is the uniform \(O_\varepsilon(1/L)\) error. For each d the number of rough inputs in the progression is \(\ll Y/(\phi(d)L)\). For example, sieve the parameter in \(n=a+dj\) to \(R=Y^{.01}\), omitting primes dividing d. The Selberg denominator \(\sum_{r\le R,(r,d)=1}\mu^2(r)/\phi(r)\) is \(\gg(\phi(d)/d)\log R\): the unrestricted sum is \(\gg\log R\) by the density of squarefrees, and restoring the factors of d costs at most \(d/\phi(d)\). The crude floor error \(O(R^4)\) is absorbed. Use the same bound on the mean term, with modulus 1 before division by \(\phi(d)\). Since \(\sum_{N/L^B<d\le N}1/\phi(d)\ll_B1+\ell\) by dyadic subdivision, the total error is \(O_{\delta,B}(Y(1+\ell)/L^2)\).

Finally subtract the marked triples and higher products from each one-prime display. No single prime equals that marked prime on the dyad, and in a semiprime only the smaller can be marked. Thus all four corresponding least-factor bands are available. Complete the full semiprime count above z using the first of these bands plus the central least factors via 7.1. Subtract that full count, triples and higher products from the rough total for P. For \(F_{(.161,.170]}\) use the third of the one-prime bands; \(F_{(.46,\infty)}\) is central; get \(F_{(.206,.46]}\) by subtraction. This proves the dyadic estimate. Obtain the variable endpoint by differencing the two descending dyadic partitions below V and X, down to \(X/L^6\); the remaining intervals cost \(O(X(1+\ell)/L^6+N)\) even over all integers by counting progression lengths and totient means. Geometric summation proves (2).

## 3. Both principal legs, not just the prime leg

Let \(c_m(t)\) denote the Ramanujan sum. For each q in (1), set
\[
 D_c(a;q,\beta)=\sum_{u\bmod q}^{*} S_c(u/q+\beta)e(-au/q)
              =L\sum_{X<n\le2X}c(n)e(n\beta)c_q(n-a).
\]
For \(a=0,\pm2\), \(c_{2m}(n-a)=-c_m(n-a)\) throughout our odd support. The actual constant projection is \(D_c(0;q,\beta)/\phi(q)\); it includes all nonunit corrections. It is \(O(X/\phi(m))\) in magnitude. In fact \(|c_m(n)|\le(m,n)\); the list has \(O(X/L)\) elements, and each of the at most three eligible primes \(r>X^{.161}\) dividing m occurs in \(O(X/(rL))\) inputs by the prime upper bound on the complementary factor. Two factors of n cannot divide m at once.

We need, for \(a=\pm2,\ |\beta|\le L^\eta/X\),
\[
 \sum_{m\ {\rm in}\ (1)}\frac{|D_c(a;m,\beta)|}{\phi(m)}
                              =o(X L^{-\eta}).                   \tag{3}
\]
The crude bound by sizes of all Ramanujan divisor terms is **not** enough. Expand \(c_m(n-a)=\sum_{d\mid m}\mu(m/d)d\,1_{d\mid n-a}\). Insert the reduced-class mean of §2 and temporarily replace its coprimality condition by 1. The resulting full main term uses
\[
 \sum_{d\mid m}\mu(m/d)d/\phi(d)=\mu^2(m)/\phi(m),
\]
by multiplication. Its contribution to (3) is \(O(X\sum_{m>N/L^\eta}\phi(m)^{-2})\). The coprimality change at d costs at most \(O(X^{1-.161} d/\phi(d))\) in the L-weighted expansion, by the same prime-divisor argument as at zero. Summing in (3) costs only further fixed powers of L.

For the discrepancy terms, before multiplication by L and partial summation, their total at **one common endpoint V** is bounded by
\[
 \sum_{d\le N}\frac d{\phi(d)}
 \left(\sum_{\substack{j\le N/d\\dj\ {\rm in}\ (1)}}\frac1{\phi(j)}\right)
 |E_c(d;V)| .                                                    \tag{4}
\]
The d sum uses only odd d. In (4) take B sufficiently large for ordinary Bombieri–Vinogradov below \(N/L^B\), with absolute d-sum \(O(XL^{-10})\). For prime inputs this is the usual theorem and partial summation; for two-prime inputs this is the ordinary product form as in [R1, §2](../../round01/repository/two-shell.md), with the actual least-factor interval and the product and ordering cuts. Concretely use boxes of ratio \(1+L^{-J}\) for the two prime axes, any fixed sufficiently large J, and then choose B after the number of boxes. The endpoint or tie strips have \(\ll XL^{-J}+X^{1-.161}\) integer pairs, and Cauchy with the second moment of \(\tau(n-a)+L\) pays them. The prime coefficients of both disjoint boxes supply Siegel–Walfisz, and their lengths have power margins on the **dyadic** scale; the argument does not need short-interval PNT. The two factors outside the discrepancy in (4) cost at most \(O(L^2)\).

For \(d>N/L^B\), \(j\le L^B\) forces every eligible marker of dj into d, so (2) applies. The two factors in (4) cost \(O_B((1+\ell)^2)\) by the elementary totient bounds \(d/\phi(d)\ll\log\log(3d)\) for large d and \(\sum_{j\le t}1/\phi(j)\ll1+\log t\). Thus this part is \(O_{\delta,B}(X(1+\ell)^3/L^2)\). Partial summation costs \(1+O(X|\beta|)\) using the common-endpoint estimate **inside** its integral; restore L. This proves (3) since \(2\eta<1\).

Terms where at least one numerator leg is constant can now be subtracted. Multiply the first constant projection by the other full shifted numerator sum (use \(a=-h\) for the conjugated transform), then the second by the first full shifted sum, subtracting their overlap once. The overlap has scalar \(c_q(-h)\) of bounded size. The first two cost \(o(X)\) after (3) and the width bound \(2L^\eta/X\); the overlap costs \(O(XL^\eta\sum_{m>N/L^\eta}\phi(m)^{-2})=o(X)\). This is for each direction, with absolute values **after** summing complete numerators, not an absolute integrand estimate.

## 4. What is actually left

Conductor one gone, [R82b §§2–3](../../round82/lead/signed-arcs.md) remove every other pair with a low leg on these new arcs. Its (7) and the nonprincipal small-conductor argument use only \(q\le N\), the complete numerator, \(|\beta|\le L^{12}/X\) and the two exact lists. Keep conductors \(>X^{.31}\) on G, \(>X^{.24}\) on U. R83 then removes \(q/[d,d']\ge L\ell\) and \(q/\operatorname{cond}(\chi\bar\xi)\ge\exp(2\ell^2/\log\ell)\), where \([d,d']\) denotes the lcm of the two conductors. Its rescaled disjointness proof is unchanged: each new half-width is at most \(2/(qN)\), hence below \(4/(qN)\). The relative-order cut of R84b §3 uses only these integrated energies and the local matrices and therefore applies too. Keep both quotient parities on a directed \(P,F_I\) test; odd quotient disappears only in the orientation average, or separately on symmetric \(P,P\). The old prime-only rows are processed by R84b itself. Taking a diagonal sequence of markers as specified in §1 yields the stated geometric measure for these same cuts. For instance choose \(\delta_j=.001e^{-j}\), then choose increasing lower endpoints of the j-th epoch large enough that the new normalized errors on the finitely many lists for that fixed j are below \(1/j\), and the area bounds hold up to \(1/j\).

Write \(C_{\rm gap}\) for the untouched full-transform integral over the new complement and \(Q_{\rm high}\) for the remaining complete-numerator integral over the old and new rows excluding the major arcs, both with \(\Re e(-h\alpha)S_P\overline{S_{f'}}\) interpreted as the real part of the entire product and with normalization \(1/(\mathfrak S_2X)\). Then the [R85b](../../round85/lead/upper.md) residual equals \(C_{\rm gap}+Q_{\rm high}+o(1)\) **on the same X**. We have not proved any gain on its threshold .71457. A genuine signed analysis, not summing two unrelated liminf bounds, is still required.

**Description of the gap.** If no marker or low-denominator truncation were imposed, the union of the upper families is the pullback by \(\alpha\mapsto 4\alpha\) of the reduced fractions of denominator \(d\le K=N/4\) with half-width \(1/(dK)-1/(2K^2)\). For even d all four preimages have denominator \(4d\); for odd d they split as \(4d,4d,2d,d\). Between consecutive Farey denominators \(d,d'\le K\), the exact remaining length in the image circle is
\[
 \frac{(1-d/K)(1-d'/K)}{dd'}, \qquad d+d'>K.
\]
The actual complement also includes individually specified omitted rows, with old \(\mathfrak M,\mathfrak A\) and the old prime row exceptions removed as appropriate. The ideal gap is not interchangeable with that complement in an integral estimate without paying these differences.
