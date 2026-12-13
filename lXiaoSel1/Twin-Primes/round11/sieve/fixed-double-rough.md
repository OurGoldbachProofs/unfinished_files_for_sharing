# R11: a fixed-power rough determinant reduction, with both slopes large

**Paper result for independent audit.** This changes the decomposition. It is not an estimate for the sharp, unrestricted Möbius sum of R9. We insert roughness into the original von Mangoldt product first, then reevaluate the short terms. There is no appeal to a uniform version of a fixed-form correlation estimate. The [R10 audit](../../round10/sieve/lean007-certificate-tools.md) supplies a particularly convenient finite sieve for bounding the absolute mass of the final family. The lower signed bound needed for twins remains open.

## 1. Result

Use the [R9 setup](../../round09/lead/power-fibers.md), \(X\) a large integer, \(L=\log X\), \(I=(X,2X]\), \(n=m+2\), nonnegative smooth V compactly supported in \((1,2)\) of integral one,
\(S=2\prod_{p>2}(1-(p-1)^{-2})\), and \(B_V=\sum_{m\in I}V(m/X)1_{\mathbb P}(m)1_{\mathbb P}(n)\).
Fix
\[
 \delta=1/500000,\quad z=X^\delta,\quad D=X^{.499},\quad
 R=X^{.0005},\qquad P=X^{1.02}.
\]
Write \(P^-(1)=\infty\). Define the actual signed sum
\[
 \mathcal G_\delta=
 \sum_{\substack{m=Bd\in I,\ m+2=Qe\\d,e>D,\ de>P\\
                   B,Q>1,\ P^-(BQde)>z}}
 V(m/X)\log B\log Q\,\mu(d)\mu(e),                                \tag{1}
\]
all variables positive integers, each factorization counted once. One may discard rows with fewer than \(X^{.01}\) integer parameters **before** the rough restriction, as below. Then
\[
 \boxed{\displaystyle
 \limsup_{X\to\infty}
 \left|\frac{L^2 B_V-\mathcal G_\delta}{X}-S\right|<10^{-29}.}       \tag{2}
\]
The sum of the absolute values of all summands in (1) is \(O_V(\delta^{-4}X)\), with a constant uniform in the limiting upper bound for \(0<\delta\le1/500000\). All of B,Q,d,e are rough, **both** B and Q exceed \(X^\delta\), and
\[
 B,Q\le 3X^{.501},\quad BQ<5X^{.98},\quad (B,Q)=1.
\]
Appendix §7 gives a superpolynomial-in-\(\delta\) variant for smaller fixed \(\delta\). Neither (2) nor the absolute estimate gives the required lower bound for (1).

## 2. Elementary presieve with a very small relative error

Use only odd primes \(p\le z\) and one of the local densities \(g_1(p)=1/(p-1),\ g_2(p)=2/p\). Put
\[
 V_i(z)=\prod_{2<p\le z}(1-g_i(p)),\quad
 V_1(z)\sim S e^{-\gamma}/(\delta L),\qquad
 V_2(z)/2\sim S e^{-2\gamma}/(\delta L)^2.                          \tag{3}
\]
Here \(\gamma\) is Euler's constant; (3) follows from Mertens and dividing by the first or second power of \(1-1/p\), respectively.

Take prime bands \(z^{2^{-j-1}}<p\le z^{2^{-j}}\), \(j\ge0\); ignore empty bands. In each, let \(U_j,D_j\) be the even and odd Bonferroni truncations of the indicator of no bad primes at orders \(2(K+j)\) and \(2(K+j)+1\), \(K=50\). Thus \(U_j\ge I_j\ge D_j\), \(I_j\ge0\), and \(U_j-D_j\ge0\) is the count of subsets of the latter size of bad primes in that band. For the joint indicator I use
\[
 U=\prod_j U_j,\qquad E=\sum_j (U_j-D_j)\prod_{i\ne j}U_i,\qquad
 0\le U-I\le E.                                                     \tag{4}
\]
The inequality follows by telescoping upper products against the indicators, **not** multiplying signed lower polynomials. In the variables \(1_{r\mid t}\) each of U and E has coefficients of absolute value at most one: each E monomial identifies its unique excess band. Their squarefree moduli satisfy
\[
 r\le z^{\sum_{j\ge0}2^{-j}(2(K+j)+1)}=z^{4K+6}\le R.
\]
Here t will be one odd integer for \(g_1\), or the product of the two odd neighbors for \(g_2\).

For either independent density model let brackets mean replacing \(1_{r\mid t}\) by \(\prod_{p\mid r}g_i(p)\). We claim
\[
 0\le [U]-V_i(z)\le[E]\le\Delta V_i(z),
 \qquad \Delta=4\cdot3^{24}\frac{8^{101}}{101!}.                     \tag{5}
\]
Indeed \(\sum_{p\le x}\log p/p\le2\log x\), since \(\lfloor x/p\rfloor\ge x/(2p)\) and \(\sum\lfloor x/p\rfloor\log p\le\log(\lfloor x\rfloor!)\). Thus on any band \((t,t^2]\) the sum of reciprocal primes is at most 4. The sum of g is at most 8 there and \(g\le2/3\), whence the no-hit probability is at least \(e^{-24}\). The relative j-th gap is at most \(3^{24}8^{2K+2j+1}/(2K+2j+1)!\). Successive upper estimates have ratio \(64/((2K+2j+2)(2K+2j+3))<1/2\), so their sum is at most \(\Delta/2\). The normalized product of all upper factors is at most \(\exp(\Delta/2)<2\). This proves (5).

## 3. Rough harmonic Möbius measure

Put \(u=\log d/\log z\), and \(s=.499/\delta=249500\). For fixed \(\delta\), on bounded u-intervals the signed measure
\[
 \sum_{P^-(d)>z}\frac{\mu(d)}{d}\,\delta_{\log_z d}
 \quad\longrightarrow\quad d\rho(u),                              \tag{6}
\]
where \(\delta_x\) denotes a unit mass. The cumulative function \(\rho\) is zero below 0, jumps to 1 at 0, is 1 through \(u=1\), and satisfies \(u\rho'(u)=-\rho(u-1)\) for \(u>1\). In particular \(d\rho\) includes the atom at zero. The total variation away from zero on \((s,\infty)\) equals \(\rho(s)\).

For a proof, take the measure \(\nu=1_{t\ge1}\,dt/t\). Mertens gives weak convergence of the one-prime harmonic masses on all bounded intervals to \(\nu\). On bounded ranges only finitely many numbers of factors occur, and \(\sum_{p>z}p^{-2}=o(1)\) removes repeated labels. Thus the limit is \(\sum_{k\ge0}(-1)^k\nu^{*k}/k!\), with the order-zero atom. This applies to products of two such measures with the triangular and rectangular cutoffs below, by doing the finite simplex expansions separately; their boundary planes have zero limiting mass, apart from the included coordinate atoms, which are handled separately. The extra condition \((d,e)=1\) changes the harmonic sums by \(o_\delta(1)\) by the same repeated-prime bound. Replacing \(\varphi(d)\) by d in a denominator costs \(o_\delta(1)\) since there are boundedly many prime factors greater than z. The uniform absolute mass for rough \(d\le 2X\) is at most \(2/\delta\) for large X by the Euler product over \(z<p\le2X\).

Multiplication of the convolution series by u gives \(u\,d\rho=-1_{t\ge1}dt*d\rho\), proving the differential relation. It implies \(u\rho(u)=\int_{u-1}^u\rho(v)\,dv\) for \(u\ge1\), so there is no first zero; \(\rho\) decreases and \(\rho(u)\le1/\lfloor u\rfloor!\). Also \(\int_0^\infty\rho(u)\,du=e^\gamma\): for \(t>0\) the Laplace transform of \(d\rho\) is \(\exp(-\int_t^\infty e^{-v}dv/v)\); integration by parts gives \(\int_t^\infty e^{-v}dv/v=-\log t-\gamma+o(1)\) as \(t\downarrow0\), using the classical gamma derivative at 1. Dividing the transform by t and taking the limit gives the assertion.

Consequently, writing
\[
 G=\frac{e^{-\gamma}}{\delta}\int_{[0,s]}(1-\delta u)\,d\rho(u)
 =e^{-\gamma}\left[(1/\delta-s)\rho(s)+\int_0^s\rho(v)\,dv\right], \tag{7}
\]
we have \(|G-1|\le(1/\delta+2)/\lfloor s\rfloor!\). This use of a **signed** harmonic measure is essential: treating the rough Möbius sum by an unrestricted coprime PNT would not establish (7).

## 4. Both short-containing prime terms and the short CRT term

Use [the recentered split](../../round10/lead/007-fixed-fibers.md)
\[
 A(t)=\sum_{\substack{d\mid t\\ d\le D}}\mu(d)\log(t/d),\quad
 R'(t)=\sum_{\substack{d\mid t\\d>D}}\mu(d)\log(t/d),
 \qquad \Lambda=A+R'.
\]
The identity \(\Lambda\Lambda=A\Lambda+\Lambda A-AA+R'R'\) is used **throughout on the very same set** \(P^-(mn)>z\), \(m\in I\), with weight \(V(m/X)\). Its left side is \(L^2 B_V+o(X)\) by the usual two-form upper sieve for the change of weights and the elementary higher-prime-power count. There are no lost twin pairs for large X. In all divisor sums we may restrict d on m and e on n to be z-rough. We still must impose roughness on the original integers, not just these labels.

In each right-side sum, replace the remaining indicator by U of (4). The resulting error in absolute value is bounded by the same sum with arithmetic signs replaced by absolute values, and with E replacing U. In these terms the logs are nonnegative; for the double-long range handled in §5 this follows from \(d,e\le P/D\). This avoids applying a one-sided sieve under signed coefficients.

* **Mixed term \(A(m)\Lambda(n)\).** Discard higher prime powers for n before applying U or E, at cost \(O(X^{1/2+o(1)})\) by the divisor bound. An odd prime n in the range is already rough. In U or E on m, a modulus r gives the single reduced residue \(n=2\bmod dr\). Since \(dr\le DR=X^{.4995}\), the [ordinary Bombieri–Vinogradov theorem as in R1](../../round01/repository/two-shell.md) with the maximal endpoint form and partial summation controls the errors by \(o(X)\). Indeed the modulus identifies d as its rough part and r as its smooth part, and the profile \(V(m/X)\log(m/d)\) has sup norm plus variation \(O_V(L)\); prime logs cost at most another log on conversion. The main term for U, divided by X, is
\[
 [U]_1 \sum_{\substack{d\le D\\P^-(d)>z}}
       \frac{\mu(d)}{\varphi(d)}
       \int V(t)\log(Xt/d)\,dt.
\]
For \(\Lambda(m)A(n)\) use instead \(m=-2\bmod er\) and \(\log((Xt+2)/e)\). The same proof applies. In both cases replacing \([U]_1\) by \(V_1(z)\) gives \(SG+o_\delta(1)\) by (3),(6),(7); the bounded corrections \(\log(t)\) or \(\log(t+2/X)\) are \(o_\delta(1)\) here.

* **Double short.** For coprime d,e there are \(2^{\omega(r)}\) classes modulo \(2der\) from \(d\mid m,e\mid n,r\mid mn\) and odd m. There are none if \((d,e)>1\) since d,e are odd. Thus one obtains the main term for U divided by X
\[
 \frac{[U]_2}2\sum_{\substack{d,e\le D\\(d,e)=1\\P^-(de)>z}}
 \frac{\mu(d)\mu(e)}{de}\int V(t)\log(Xt/d)\log((Xt+2)/e)\,dt.
\]
The total error before division is \(O_V(D^2R L^3)=o(X)\), using \(\sum_{r\le R}2^{\omega(r)}\ll R\log R\). Replacing \([U]_2\) by \(V_2(z)\) gives \(SG^2+o_\delta(1)\). The unconstrained product of the two harmonic sums in this step is justified by the coprimality error in §3. The computations for E in all three terms are identical with unsigned Möbius coefficients and its own scalar.

## 5. Double-long, \(de\le P\)

Restrict \(d,e>D,\ P^-(de)>z,\ de\le P\). In particular \(d,e\le X^{.521}\). Use U or E on \(mn\) and write \(r=r_1r_2\) with \(r_1\mid m,r_2\mid n\). For squarefree odd r this is disjoint; each allocation contributes a common scalar coefficient of modulus at most one depending on r. For this **fixed** allocation, put \(d'=dr_1,\ e'=er_2\). The admissible pairs have \((d',e')=1\). The parity-restricted sum over m uses one class modulo \(2d'e'\); [R9, (4)](../../round09/lead/power-fibers.md) applies with \(d',e'\) in place of its d,e. The zero term is exactly the double-short main expression above with the new d,e ranges, because summing the allocations of r contributes \(2^{\omega(r)}/r\). Hence with \(V_2(z)\) in place of \([U]_2\) it becomes, in units X,
\[
 S J_\delta+o_\delta(1),\quad
 J_\delta=\frac{e^{-2\gamma}}{\delta^2}
 \iint_{\substack{u,v>s\\u+v\le1.02/\delta}}
  (1-\delta u)(1-\delta v)\,d\rho(u)\,d\rho(v).
\]
As \(0\le1-\delta u,1-\delta v\le1\) there, \(|J_\delta|\le\delta^{-2}\rho(s)^2\). This is a small **fixed nonzero budget**, not an assertion that a fixed-power rough cutoff allows arbitrary asymptotic prime-number-theorem savings.

For clarity we check the nonzero frequencies **including the extra sieve labels**. On dyadic rectangles for \(d',e'\) of upper sizes \(M,N\), one has
\[
 MN\ll X^{1.0205},\qquad M+N\ll X^{.5215},\qquad MN>D^2.
\]
The sequences here embed the multiples of each fixed \(r_i\) in the full dyads, and their coefficients are zero outside the indicated supports. The roughness, fixed-multiple condition, Möbius (or its absolute value), and individual cutoffs are separable. Separate the two logarithms into four terms as in R10, retaining fixed smooth profiles in \(m/X\). For the product condition \(d'e'\le Pr\), use the half-integer \(\lfloor Pr\rfloor+1/2\) and Perron on real part \(1/L\) to height \(X^4\); pointwise error \(O(Pr/X^4)\) and integrated absolute cost \(O(L)\) as in R9 §4. This error is negligible even against the raw rectangle counts, the allocation count and the h sum below.

For \(Y_0=X/(2MN)\), the Fourier amplitude and its two logarithmic derivatives and mixed derivative are \(O_{V,A}(Y_0(1+|h|Y_0)^{-A})\) on each box. The sum over nonzero h is \(O(1)\); the portion \(|h|>X^{.04}\) saves arbitrary powers by increasing A since \(Y_0\gg X^{-.0205}\). On each subrectangle and \(0<|h|\le X^{.04}\), use [Bettin–Chandee Theorem 1 (1.2)](https://arxiv.org/pdf/1502.00769#page=2) with the third variable fixed at 1, parameter \(-h\). The coefficient norms are \(O(\sqrt M L)\) and \(O(\sqrt N L)\), and the factor involving \(|h|/(MN)\) is bounded. After partial summation the two powers before summing allocations are \((MN)^{.85}(M+N)^{.25}\) and \((MN)^{.875}(M+N)^{.125}\) up to arbitrarily small exponent losses. Now sum over **all** \(O(R\log R)\) ordered pairs \(r_1,r_2\), with no claim of factorability of the sieve coefficients across the two sides. The exponents are bounded by
\[
 .85(1.0205)+.25(.5215)+.0005=.9983,\qquad
 .875(1.0205)+.125(.5215)+.0005=.958625.
\]
Thus these nonzero terms are \(o(X)\) for U and for the unsigned-label error with E.

## 6. Numerical budget and the remaining signed family

For each of the four terms in §§4–5, the error from U and from replacing \([U]_i\) by \(V_i\) is at most twice \(\Delta\) times the unsigned main expression with \(V_i\), up to \(o_\delta(1)\) in units of X. For large X, \(V_1(z)\le2/(\delta L)\), \(V_2(z)/2\le2/(\delta L)^2\), each log is at most \(1.1L\), and each rough harmonic sum is at most \(2/\delta\) including the version with \(\varphi\) (its limiting upper bound is \(1/\delta\)). Thus the two mixed errors together are at most \(17.6\Delta\delta^{-2}\), and the two double errors together at most \(38.72\Delta\delta^{-4}\), apart from terms vanishing with X. The loose common total \(100\Delta\delta^{-4}\) suffices.

The paid coefficient of X is therefore \(S(2G-G^2+J_\delta)\) within that budget. Since \(2G-G^2=1-(G-1)^2\), the total error from S has limiting upper bound
\[
 100\Delta\delta^{-4}
 +2\big((1/\delta+2)^2+\delta^{-2}\big)/(100!)^2
 < 10^{-29},
\]
where only \(S\le2,\ s\ge100\) were needed for the last term. [The exact rational replay](rough_budget.py) checks this and the powers above.

In the remaining \(de>P\) part, \(m=Bd,\ n=Qe\) have \(BQ<5X^{.98}\). The full edges \(B=1\) or \(Q=1\) vanish **exactly** by their logarithms. Every other B,Q exceeds z by roughness of m,n. As in R9, with \(Qv-Bu=2,\ 0\le u<Q\), parameterize \(d=u+Qj,\ e=v+Bj\); restrict to one parity of j for oddness. The inequalities form a geometric interval. Rows of cardinality below \(X^{.01}\) before the rough restriction cost \(O_V(X^{.99}L^3)=o(X)\) absolutely. This proves (2).

**What (2) would require.** On an unbounded sequence, \(\mathcal G_\delta/X\ge -S+10^{-28}\) would suffice for infinitely many twins. No such signed lower bound is proved. The construction removes both small slopes at a small prescribed cost by **changing and recomputing** the other terms; it does not claim the same rows in R9 or R10 were individually negligible.

## 7. Absolute row budget and an auxiliary signed test from 007

**Finite Selberg.** The [R10 source audit, §4](../../round10/sieve/lean007-certificate-tools.md) gives the precise chain and hypotheses for [OAI.Problem337.SelbergOptimal.siftedSum_le_log_error](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/EgyptianFractions/OptimizedSelbergError.lean#L62-L69). On any of our parity-restricted rows of length N use its image sieve on \(F(k)=d(2k+\rho)e(2k+\rho)\) where \(\rho\) denotes the chosen parity here, with sieving product the odd primorial through z. Since \(P^-(BQ)>z\), every odd sieve prime excludes **exactly two** roots. The determinant after parity is 4. CRT and rounding give the required remainder \(\le 2^{\omega([a,b])}\le2^{\omega(a)+\omega(b)}\) for every pair of divisors of the primorial.

Take the Selberg radius \(Z=\lfloor X^{.001}\rfloor\). The normalizer is the sum of the squarefree divisor weights \(\prod_{p\mid d}2/(p-2)\) for odd d supported on primes \(\le z\), \(d\le Z\). The total mass without the cutoff is \(1/V_2(z)\); relative to this product law the expected log divisor is \(\sum_{2<p\le z}(2/p)\log p\le4\log z\) by §2. Markov therefore puts more than .99 of the mass below Z for large X. The cited theorem bounds the number of rough survivors by
\[
                 N V_2(z)/.99 + Z^2(1+\log Z)^4 .
\]
The summed second term even with both logs is \(O_V(X^{.982}L^7)=o(X)\). For the first term \(N\le X/(2BQ)+1\), the two rough harmonic sums over B,Q are \(\le2/\delta\) each and \(\log B\log Q\le L^2\). This gives the asserted \(O_V(\delta^{-4}X)\) bound on the absolute mass of (1). The same conclusion could be obtained by (4) alone. The finite Selberg inequality has a particularly simple explicit remainder and **does not** require the power-saving exponential-sum theorem.

**A signed control family on the same fixed-power rough rows.** Use the [R10 §3a](../../round10/sieve/lean007-certificate-tools.md) Jacobi construction with \(a=10\) and the depth-22 formula budget there, independently in each retained row. Replace \(\mu(d)\mu(e)\) in (1) by \(J(k)c(x(k))\) in the notation of that note, keeping **all** rough conditions. Denote the resulting sum by \(\mathcal G_\delta^{\rm test}\). This time z is a fixed power rather than the subpower cutoff used in R10. One still has
\[
                 \limsup |\mathcal G_\delta^{\rm test}|/X < 10^{-29}.       \tag{8}
\]
Indeed, impose the upper polynomial U in (4) on de. The R10 progression argument bounds the resulting partial row sums by
\(O(N L^{-17}\prod_{2<p\le z}(1+2/p)+X^{.004}R L)\):
moduli sharing a chosen Jacobi prime contribute zero, and the other moduli permit full CRT periods. Summed with \(O_V(L^2)\) partial-summation cost per row this is \(o(X)\), since the number of rows is \(O(X^{.98}L)\) and \(\sum N\ll XL^2\).

The absolute error is bounded by E on the true unweighted rows. For every prefix of length \(N'\) its mass is \(N'[E]_2+O(RL)\) by CRT, with \([E]_2\le\Delta V_2(z)\). For the smooth weight V the integral of V on the row in \(m/X\) is at most 1 by nonnegativity, so the weighted E mass is at most \(X\Delta V_2(z)/(2BQ)+O_V(RL)\) by partial summation. Multiplying by \(\log B\log Q\le L^2\) and summing gives at most \(8\Delta\delta^{-4}X+o_\delta(X)\). This proves (8). The underlying source-proved dyadic comparison is [OAI.TwoPointCorrelations.AC0Circuit.dyadic_comparison](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint/Circuits/CircuitDyadicComparison.lean#L44-L62), not a claim that the target Möbius signs arise from those circuits. In particular (8) replaces a **different** factor than merely the indicator \(P^-(de)>z\); it is not a bound on (1).

**Smaller fixed cutoffs.** With \(0<\delta\le1/500000\) fixed, set \(K=\lfloor .0001/\delta\rfloor\) in §2 and replace 101 by \(2K+1\) in (5). Then \((4K+6)\delta<.0005\), and the proof is identical. In the §6 Dickman error keep \(\lfloor s\rfloor!\) rather than substituting \(100!\). Thus the limiting errors in (2) and (8) are \(O_A(\delta^A)\) for every fixed A as \(\delta\downarrow0\) **after** the limsup in X. These error bounds do not set an effective onset in X. The control family and the absolute estimate do not establish the missing sign or the correlation of the genuine Möbius product.
