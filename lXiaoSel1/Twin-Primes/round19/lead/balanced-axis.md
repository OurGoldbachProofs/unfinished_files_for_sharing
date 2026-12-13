# R19 · A two-prime input against a single long Rosser modulus

**Paper deduction, not a parity estimate.** We work on actual integers. Our input is an unweighted balanced product of two primes, not an arbitrary sequence on that support. We use [Pascadi v2, Props. 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S4), the classical Weil bound for complete Kloosterman sums, and the sieve normalizations in [R5](../../round05/repository/prime-support-transfer.md) and [M5](../../community/batch03/M5-switching.md). The new point is the treatment of both long primes in the input, without using either as a single SW axis of size near the square root.

## 1. Statement

Let \(L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\), and let
\[
 F_\beta(m)=1_{\{m=pq,\ p,q\ \text{prime},\ X^\beta<p\le q\}},
 \qquad .4\le\beta<1/2 .
\]
Throughout \(m\asymp X\) in \((X,2X]\), also allowing either endpoint translated by at most 2 and a fixed smooth weight of scaled integral one. In the unweighted case put \(C_{2,>\beta}=\sum_{X<m\le2X}F_\beta(m)1_{\mathbb P}(m+2)\). Then
\[
 \limsup C_{2,>\beta}/H\le \frac{10}{3} \log\frac{1-\beta}{\beta}.       \tag{1}
\]
The shifted prime may instead be at \(m-2\). In particular the coefficient 4 used in [the shared factor switch](../../round18/repository/shared-factor-switch.md) is replaceable by \(10/3\) for the **total balanced cap**, not for the upper bound at each fixed factor r in its §3.

Here is the distribution lemma. In either of the two settings below let \(\omega_d\) be a recombined coefficient of an odd modulus supported on \(d\le X^{.6}\), of bounded size independent of X. In each setting the large part is the upper Rosser support (odd-index cube tests) with factors above a fixed power cutoff. Use the specific order, interval and prefix tests of the cited weights; a general arbitrary weight on this union is not allowed.

* R5 §§2–4, with \(0<\delta<10^{-5}\), large level \(X^{.6-50\delta}\), small label \(d_0\le X^{\delta/10}\). The sieve primes here are at most \(X^{.2}\).
* M5 §§2–3, specifically its upper polynomial at level \(X^{.598}\) or \(X^{.498}\), with \(\alpha=.000002\) and its two small-sieve brackets including the nonnegative error polynomial. The label \(d_0\le X^{.0005}\) has prime factors at most \(X^\alpha\). The upper large support has first prime below \(X^{.2}\). The small-bracket coefficients are bounded: each prime lies in its unique strip, and at most one strip can have a first excess in a difference term.

For every fixed A and \(a=\pm2\),
\[
 \sum_d\omega_d\sum_m F_\beta(m)
   \left(1_{m\equiv a\bmod d}-\frac{1_{(m,d)=1}}{\varphi(d)}\right)
       \ll_A XL^{-A}.                                               \tag{2}
\]
All parameter choices are fixed before taking X to infinity. In the second case the small-sieve *approximation to a survival indicator* still has the fixed error in M5; (2) concerns the finite brackets themselves.

## 2. Two simultaneous decompositions; controlling all cutoffs

In the ordered sum over p and q replace each prime indicator by
\[
 \frac{\Lambda(b)}{\log b}1_{P^-(b)\ge z_0},\qquad
 z_0=X^{1/(\log L)^3}.
\]
The extra proper powers cost \(O(X^{1-\beta/2+o(1)})\): the reciprocal sum on powers \(b\in[X^\beta,3X^{1-\beta}]\) is \(O(X^{-\beta/2+o(1)})\) by a dyadic split, and on every product m the absolute total of the discrepancy kernel with its original coefficients is \(O(\tau(m-a)+L)\). For each b separately insert
\[
 \Lambda(b)=\sum_{j=1}^3(-1)^{j-1}{3\choose j}
  (\mu_{(3X)^{1/3}}^{*j}*\mathbf1^{*(j-1)}*\log)(b),
 \qquad \mu_R=\mu 1_{[1,R]},
\]
which follows as in R5 from \((\delta_1-\mu_R*\mathbf1)^{*3}=0\) up to \(3X\). Impose roughness on each variable. In particular no long variable above \(X^{1/3+\delta}\) can be a Möbius variable.

Split all at most twelve variables into dyads and then multiplicative intervals of ratio \(1+L^{-J}\), retaining only rectangles wholly satisfying both individual and joint product cuts, including \(p\le q\). On these rectangles freeze the two inverse logarithms and any smooth scaled weight. All modulus coefficients are **still recombined** at the error step. The product-endpoint strips contain \(O(XL^{-J}+1)\) integers. For the lower p boundary there are \(O(XL^{-J}+X^{1-\beta})\) possible pairs of integers p,q by summing the p strip length plus one. At the tie \(p\asymp q\asymp\sqrt X\), fixing p gives a q interval of length \(O(\sqrt X L^{-J}+1)\). This covers the full boundary, independently of how p and q were decomposed. The absolute contribution per product is bounded by a constant times
\[
 L^2\tau_{12}(m)(\tau(m-a)+L).
\]
Its second moment is \(O(XL^{C_1})\) for an absolute constant \(C_1\) by Cauchy and fixed divisor moments. Thus the total loss is \(O_A(XL^{-A})\) by choosing J sufficiently large, including the \(O(L^{-J})\) variation when freezing. The retained list and all dyadic partitions cost only a fixed power of L. In particular we do not send the separate p and q product cuts to the distribution theorem as nonseparable coefficients.

## 3. A medium axis

Use \(\delta\) as above for R5; set \(\delta=10^{-6}\) in the M5 case. If any variable has dyadic scale N with \( X^{2\delta}\le N\le X^{1/3+\delta}\), take it as the rough SW axis in Pascadi 4.4. Its coefficient is a clipped rough \(1,\log\) or \(\mu\); [R5 §2.3](../../round05/repository/prime-support-transfer.md) proves the SW condition including an auxiliary coprimality integer, uniformly for clipped intervals. The complement is a convolution on at most eleven variables, with coefficient bounded by \(O(L^2\tau_{11})\). Outside an exceptional set negligible after summing with the original modulus coefficients, this is \(O(L^{C_2})\): an exceptional complement requires \(\tau_{12}(m)\gg L^{C_2-2}\), so apply the preceding second-moment bound and Markov with sufficiently large \(C_2\). Normalize the remaining coefficients, subdivide the complement dyadically, and use arbitrary fixed log savings.

For R5 exactly §2.1 there applies, including absorption of the small label in the first group. For M5 the allocation for \(u=\log_X N\le .332\) in [M5 §3](../../community/batch03/M5-switching.md) applies since \(u\ge .000002\): use \(x'=X^{.997},N'=NX^{-.0000005},\delta'=.0000004\) only in Prop. 5.2 and append the small label to group two. The last two exponents in (4.15) are at most .997501 and 1.996501. Above .332, use its two bins with capacities \(NX^{-.0008}, X^{\sigma_i+.0008}/N\) and append the small label to group one. The last two exponents are at most \(u+.598+.0008<.934\) and \(5(.598)-3u+.004\le1.998\); the first exponent is at most \(u-.0003\). Thus the same \(\varepsilon=10^{-9}\) works. The assignments are frozen on dyadic witnesses and the cross-group order and threshold tests are separated by the finite Fourier construction in [R2 §4](../../round02/repository/pascadi-upper.md); the list of modulus primes has bounded length. These estimates would not follow by putting \(N\approx\sqrt X\) in (4.15).

## 4. No medium axis

Each of the two original factors exceeds \(X^{.4}\) and is at most \(3X^{.6}\). Each has at most six variables. Therefore each has exactly one long variable: six small variables have product \(\ll X^{12\delta}\), and two long ones would exceed \(X^{2/3}\). Both long variables are free, with optional logarithms, since the truncated Möbius factors are shorter. All the other variables have total product \(c\ll X^{20\delta}\). Fix them. For \((c,d)>1\) both contributions vanish since a is a unit; otherwise we compare \(uv\equiv a\bar c\bmod d\) with \(1_{(uv,d)=1}/\varphi(d)\) on two independent long intervals.

For any two integer intervals and any unit \(b\bmod d\), the rectangular unweighted discrepancy for \(uv\equiv b\bmod d\) is \(O(d^{1/2+o(1)})\), uniformly in their lengths. Remove complete periods in either coordinate, which have discrepancy zero even with the other coordinate fixed. Expand each remaining indicator on \(\mathbb Z/d\) in additive characters. Frequencies with a zero coordinate cancel exactly. The others have coefficients \(\ll1/|h|\) and \(\ll1/|k|\) using least absolute representatives. The complete transform is a Kloosterman sum minus \(c_d(h)c_d(k)/\varphi(d)\), where \(c_d\) is the Ramanujan sum. The Weil bound for the first is \(\tau(d)d^{1/2}(h,k,d)^{1/2}\); sum over the common divisors j of h,k,d using \(\sum_{j\mid h}1/|h|\ll(\log(2d))/j\) on nonzero representatives. For the second use \(|c_d(h)|\le(h,d)\) and sum separately. This proves the claim, including \(d=1\) trivially. Partial summation in each variable allows both logarithms at cost \(O(L^2)\).

Here roughness does not permit a direct application of that bound. On each long axis use the two adjacent Bonferroni polynomials on primes \(p<z_0\) through even order \(J'=2\lceil C_3\log L\rceil\) and the next odd order. Write U for the upper polynomial and E for upper minus lower, both nonnegative. If I is the true roughness indicator, \(0\le U_1U_2-I_1I_2\le E_1U_2+U_1E_2\). All divisors in these expansions are at most \(z_0^{J'+1}=X^{o(1)}\). After fixing one such divisor on each axis, nonunits vanish on both sides and units are absorbed by rescaling and changing b. Thus the total rectangular discrepancy for all bracket terms, including the positive error terms with **absolute** original coefficient bounds, is
\[
 \ll X^{20\delta+o(1)}\sum_{d\le X^{.6}}d^{1/2+o(1)}
       =O(X^{.9+20\delta+o(1)}).
\]
There is no cost proportional to a long axis in this bound. For the principal comparison of the positive errors, E on an interval in a dyad of scale U has mass at most
\[
 O\!\left(U\frac{(\sum_{p<z_0}1/p)^{J'+1}}{(J'+1)!}+X^{o(1)}\right);
\]
this uses the full dyad as an upper bound. The sum of the upper polynomial on the other full dyad of scale V is at most \(O(V)\) by the same bound and \(U_i\le I_i+E_i\). Dropping coprimality in this **nonnegative** error, \(C_3\) sufficiently large gives any log saving by Mertens and Stirling, since \(U,V\gg X^{1/3}\). Sum \(UV\ll X/c\) with the remaining short harmonic sums and \(\sum_{d\le X^{.6}}1/\varphi(d)\ll L\); each costs at most a fixed log power. This pays the positive errors on the progression side too by the just-proved transfer. Choose \(C_3\) after all fixed rectangle costs. This finishes (2).

## 5. Consequences

For (1) use the upper product in R5 §3 through \(X^{.2}\). The recombined actual input primes exceed all sieve primes; the principal coprimality factor is 1. The mass of the input in \(X/L\) units is \(\int_\beta^{1/2}du/[u(1-u)]=\log((1-\beta)/\beta)\) by the ordinary prime number theorem, with the reversed order counted only once and the excess band above \(\sqrt X\) negligible. For fixed \(\delta\), let the auxiliary small cutoff exponent tend to zero after X as in R5, then \(\delta\downarrow0\). Since the upper sieve function satisfies \(sF(s)=2e^\gamma\) at \(s=3\), the limiting multiplier is \(10/3\).

For M5, take both residue signs, recombine first, and apply the identical principal-term evaluation with its fixed tiny bracket error. This proves M5 (6) for every \(C_j,\ 1\le j\le10\) **also at level .598** by differences of \(F_\beta\). Thus every \(D_i\) in its mixed terms may now be replaced by \(D_0\), changing the threshold as well as the statistic. With \([\,\cdot,\cdot\,]\), \(b_X\) and \(g_0\) as there, set
\[
 Z_0=[C+D_0,C+D_0],\qquad Z_0^\circ=Z_0-[U,U]-[D_0,D_0]\ge0.
\]
Each retained summand has both inputs genuinely composite. M5 §4 then gives
\[
 \limsup |b_X-Z_0+g_0(g_0-2)|<10^{-25},
 \qquad g_0(g_0-2)\le(2/.598)(2/.598-2)<4.496595 .
\]
Indeed the mixed transition now has mass \(2(g_*-g_0)(h_X-1)\) in place of the staircase sum. No monotonicity in the sieve level was used. A lower estimate \(Z_0^\circ\ge4.497-o(1)\) would suffice; none is proved here. The numerical change compared with M5 is **not** an improvement by .281 in a lower bound for b: these are different composite tests.
