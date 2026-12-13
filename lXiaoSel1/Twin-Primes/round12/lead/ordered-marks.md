# R12 | An ordered, non-rectangular selector at true determinant-two rows

**Status.** Paper deduction using (3) of the [R11 moving-marks argument](../../round11/red/marked-fibers.md). It is neither a Lean declaration nor a new independent validation of its upstream analytic inputs. We keep the original odd +2 shift and genuine Möbius signs. No claim on the sign of the complete remainder.

## 1. What is uniform

Write \(L=\log X\). Keep the constants \(c,\delta=c/10^5\), \(U=L^{1/A}\), \(T=\exp(L^\delta)\) of R11, and fix \(0<\epsilon<.45\). Write \(\mathcal P=(X^\epsilon,X^{.45}]\cap\mathbb P\), \(P^+(m)\) for the largest prime factor of m. Fix any complex \(|\beta_q|\le1\) for \(q\in\mathcal P\); these may depend on X. Then
\[
 \sup_{X\le Y\le2X}
 \sum_{p\in\mathcal P}\sup_{\text{interval }I}
 \left|\sum_{\substack{X<m\le Y,\ m\ \mathrm{odd}\\P^+(m)=p\\
              q=P^+(m+2)\in I\cap\mathcal P}}
 \beta_q\,\mu(m/p)\,\mu((m+2)/q)\right|
 \ll_\epsilon X L^{-c+5\delta}.                                      \tag{1}
\]
A single common Y suffices. Each p may select a *different* interval after inspection of the data. For example, in increasing q order one can retain every q between the first prime above \(X^\epsilon\) and p, with an arbitrary p-dependent sign on that prefix. This is not a separable weight. Either or both largest-factor restrictions can be omitted: in that case sum over the eligible divisors p or q rather than writing them as functions.

Here \(m=pd,\ m+2=qe,\ qe-pd=2\). The true divisors satisfy \(d,e>X^{.55}, de>X^{1.10}\), so all selected terms lie in the long-long remainder of [R10](../../round10/lead/007-fixed-fibers.md). For the original smooth mass V use partial summation with the signs and intervals **fixed** first; the bound is uniform in these choices. Multiplication by \(\log p\log q\) costs at most \(L^2\) by absorbing the normalized logs into the marks. Thus the proved bound **does not** give \(o(X)\) for those weighted rows. Nor does it permit an arbitrary matrix of signs indexed by (p,q). The estimate is for the unpresieved version of the R10 rows; this proof gives no saving relative to the fixed-power rough support in the other R11 decomposition. There the absolute count Oε,δ(X/L²) already beats (1), but this is still only Oε,δ(X) with both logs.

## 2. Source input and finite marked products

Pin [openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/OAI/NumberTheory/TwoPoint). The [actual proof-body edge list](../../round10/red/lean007-spectral-paths.tsv) and [source audit](../../round10/red/lean007-spectral.md) specify uses, line ranges and hypotheses. In particular OAI.TwoPointCorrelations.ModFiveThetaInput.eventually_actual_affine_compression_uniform (Bounds/ActualAffineCompression.lean:27–54) constrains the retained matrix; OAI.TwoPointCorrelations.MRTShortExponentialInput (PublishedInputs.lean:56–61, supplied via ShortIntervals/MRTInputsTheorem.lean:12–13) enters the short-sum estimate. Neither the fixed-affine final statement alone nor an arbitrary change of its coefficients supplies (3). We use the paper argument in R11 §§2–5 with \(l_0=2,b=1\): for one-bounded multiplicative f,g agreeing with Liouville on all powers of primes in \((T,e^U]\), and
\(\sum_{p\le4Xe^{3U}}|f(p)+1|/p\le .025\log\log X+O_\epsilon(1)\),
the odd prefix difference has bound \(O_\epsilon(X L^{-c+4\delta})\). Uniformity in f,g is essential here.

Put \(K=\lceil 2/\epsilon\rceil\). For \(1\le k\le K\) and marks \(|a_i(r)|\le1\) supported on primes \(X^\epsilon<r\le3X\), define
\[
 A_a(m)=\sum_{\substack{r_1,\dots,r_k\ \mathrm{distinct}\\ r_1\cdots r_k\mid m}}
     \mu(m/(r_1\cdots r_k))\prod_i a_i(r_i).
\]
Take the analogous \(A_b\) of order \(j\le K\). Then
\[
 \sum_{\substack{X<m\le Y\\ m\ {\rm odd}}}
 A_a(m) A_b(m+2) \ll_\epsilon X L^{-c+4\delta}.                  \tag{2}
\]
To prove it, reduce each mark to a linear combination of four marks in [0,1]. For independent real \(0\le t_i\le1/K\) define the multiplicative f by
\[
 f(r^a)=
 \begin{cases}
 (-1)^a&T<r\le e^U,\\
 \mu(r^a)+\sum_i t_i a_i(r)\mu(r^{a-1})&r>X^\epsilon,\\
 \mu(r^a)&\text{otherwise}.
 \end{cases}
\]
The cases are disjoint for X large. For \(a=1,2,\ge3\) the second line lies respectively in \([-1,0],[-1,0],\{0\}\). The reciprocal sum of the marked primes is \(O_\epsilon(1)\), by Mertens. Use independent variables for g. Each integer \(m\le3X\) has at most K qualifying prime divisors, so ordinary polynomial interpolation on a fixed product grid in \([0,1/K]\) extracts the coefficient of the product of all k+j variables at cost \(O_\epsilon(1)\). Because each local factor is linear, a prime cannot be marked twice on one side. The extracted coefficients differ from (2) only at integers divisible by \(r^2\) for some \(r>T\) on either side, at cost \(O_\epsilon(X/T)\) by \(\sum_{r>T}3X/r^2\). The fixed interpolation constants are not uniform as \(\epsilon\) decreases.

## 3. Choosing the largest prime and the other endpoint

For each p fix an interval \(I_p\) and a phase \(|\alpha_p|\le1\). Dualizing at the end with the maximizing phases and intervals gives (1), since there are only finitely many subsets of eligible q's cut out by intervals. The indicator that a marked divisor p is largest is
\[
 \sum_{\ell=0}^{K-1}\frac{(-1)^\ell}{\ell!}
 \sum_{\substack{r_2,\ldots,r_{\ell+1}\mid m\ \mathrm{distinct\ primes}\\ r_i>p}}1
\]
by inclusion-exclusion. On excluding \(r^2\mid m(m+2)\) for primes \(r>X^\epsilon\) at cost \(O_\epsilon(X^{1-\epsilon})\), each term satisfies
\(\mu(m/p)=(-1)^\ell\mu(m/(p r_2\cdots r_{\ell+1}))\).
Thus both endpoints reduce to (2), with comparisons \(r_i>p,\ s_i>q\), and \(q\in I_p\). All tag multiplicities are bounded by a constant depending only on \(\epsilon\).

Put \(x_r=\log r/L,\ \rho=L^{-c+5\delta}\). Replace each strict comparison \(x>u\) by a smooth cutoff of \(x-u\) with transition in \([-\rho,\rho]\). The interval restriction is a difference of two such steps with thresholds \(u(p)\) in \([0,2]\), chosen between successive eligible q's, or beyond the support. One can convolve \(1_{(0,4)}\) with a fixed smooth unit-integral nonnegative mollifier of radius \(\rho\); all arguments have modulus at most 2. The Fourier transform has \(L^1\) norm \(O(1+\log(1/\rho))\), by splitting at frequencies 1 and \(1/\rho\) and applying integration by parts. Every Fourier factor, including \(\exp(2\pi it(x_q-u(p)))\), is a product of marks in one prime at a time. Multiple marks on one prime multiply to a single bounded mark. Fubini and (2) cost
\[
 \ll_\epsilon X L^{-c+4\delta}(1+\log L)^{2K+2}
 \ll_\epsilon X\rho .
\]

The transition errors are paid in the integer supports, not by assuming uniform cancellation in thin bands. Distinct same-endpoint tags p,r force \(pr\mid m\) or \(pr\mid m+2\), with at most \(3X/(pr)\) possibilities. For every threshold u,
\[
 \sum_{\substack{X^\epsilon<r\le3X\\ |x_r-u|\le\rho\\r\ {\rm prime}}}\frac1r
       \ll_\epsilon \rho+L^{-1}\ll_\epsilon\rho
\]
by the elementary prime upper bound on dyadic blocks. The outer p harmonic sum is bounded. On different endpoints, p=q is impossible since both tags are odd. Otherwise CRT gives at most \(X/(pq)+1\ll X/(pq)\) possibilities since \(pq\le X^{.9}\), and the same harmonic bound applies for each chosen \(u(p)\). Unlisted auxiliary tags cost only \(O_\epsilon(1)\) per integer. Summing the transition errors therefore gives \(O_\epsilon(X\rho)\). This proves (1).

## 4. Why this matters and where it stops

The ordering is useful because prime tags can otherwise count a single integer in many rows. Here one gets a canonical pair of tags and an outer absolute value in the first coordinate. The price is that the permitted second-coordinate sets have bounded interval complexity. A union of J disjoint intervals per p is allowed at cost J; arbitrary subsets or entrywise phases on both coordinates are not obtained. In particular this is not an \(\ell^1\) estimate over individual pairs. For the fixed-power bands the natural unweighted saving is real but the target logarithmically weighted scale remains out of reach.
