# R8 / Wider signed arcs for actual adaptive row selectors

**Paper result for independent review.** No marked preprint, GRH or independence of the actual prime labels is used. This gives an explicit uncharged frequency set for the exact secant residual, as well as an extension of the signed-arc result. It does **not** bound the complement at the target scale.

## 1. Independent audit and a joint statement

I checked [R7 signed arcs §3](../../round07/correlation/signed-arcs.md) and the [hybrid-width argument](../../round07/correlation/hybrid-width.md). No blocking defect found. For R7 §3, the four-prime layer at exponent \(1/4\) has \(\ell^2\) norm \(O(\sqrt X/L^2)\) against \(O(\sqrt{X/L})\), costing \(O(L^{-1/2})\) in normalized units. Repetition errors cost \(O(X^{-1/8} L^{3/2})\). On each prime dyad \(P\gg X^{1/4}\), use the usual Siegel--Walfisz error \(O(P\exp(-c\sqrt{\log P}))\), not any stronger typographical variant, for moduli up to \((\log P)^{8001}\), subtracting endpoint estimates. The continuous coefficients of the j=1,2,3 layers are \(1,\log((t-a)/a),c_3(a/t)\) divided by \(tL\) at \(t=\log_X x\), by the ordered product change of variables. Extension of the common integral costs \(O(X/(L^2Z))\) **after** summing the reduced numerators. The shift is \(+2\).

For R7 hybrid-width, the interval-convolution proof of the hybrid large sieve includes \(Y>M\): the extra \(Y\) term is absorbed by \(R^2YL\). The smoothed log-product cutoff has exact integer values at the selected half-integer thresholds; its Mellin kernel is \(O(T^{-1/2})\) on \(|t|\le100T\), \(O(1/|t|)\) outside, and \(O((X+T^2)/t^2)\) above \(X^3\). Dyadic summation uses the nonincreasing function \(Y^{-1}\sqrt{(1+cY)(1+dY)}\). The character-period cost and conductor-one geometric estimate on short coefficients both satisfy that note's claimed range. The following improves that range by treating some of its short coefficients as bilinear instead.

Set \(I=(X,2X], I'=I+2,\ L=\log X,\ H=SX/L^2,\ S=2\prod_{p>2}(1-(p-1)^{-2})\). Let \(a\in[7/40,1/3)\) be fixed. Denote by \(E_j(a)\) the integers of I with \(j\) prime factors counted with multiplicity, all \(>X^a\). Take
\[
 F(m)=c_1 1_{E_1(a)}(m)+
       \xi_{2,q}1_{E_2(a)}(m)+\xi_{3,q,r}1_{E_3(a)}(m),             \tag{1}
\]
where q and r are the first and second ordered prime factors when used, and coefficients are uniformly bounded. A selector on a pair q,r is allowed. The prime-input coefficient \(c_1\) is constant. The coefficients may depend on X and on all the true labels. For G take either the prime indicator on \(I'\), or \(G(n)=1_{I'}(n)1_{P^-(n)>X^\beta}(1-\lambda(n))/2\), \(1/4\le\beta<1/3\); in the latter case G consists of primes and triples. Put \(g_0=1\) or \(g_0=1+c_3(\beta)\) respectively. All sums use the same X in cutoffs.

Use the [R7 transform convention](../../round07/correlation/signed-arcs.md) and
\[
 Z=L^{1000},\quad R_0=L^{8000},\quad
 \rho=(a+1/3)/3,\qquad Q=X^\rho L^{-200}.
\]
Form \(\mathfrak M_a\) from all reduced numerators mod r of denominators \(r\le Q\) (here r denotes a modulus, not a prime factor) with radii \(w_r/X\), where
\[
 w_r=Z\quad(r\le R_0),\qquad
 w_r=L^{-100}\min\!\left(\frac{X^a}{r},
                       \frac{X^{(a+1/3)/2}}{r^{3/2}}\right)\quad(r>R_0).
\]
Then uniformly for (1),
\[
 \boxed{\displaystyle
 \frac1H\int_{\mathfrak M_a}\widehat F(\alpha)
          \overline{\widehat G(\alpha)}\,e(2\alpha)\,d\alpha
   =g_0\,\frac L X\sum_{m\in I} F(m)+o(1).}                           \tag{2}
\]
Here \(\rho<a\), since \(a>1/6\). All supported integers are therefore units modulo the denominators, and the arcs are disjoint by \(Q^{-2}\gg X^{-4/9}\) versus radius \(O(X^{-2/3})\). Widths for \(r>R_0\) exceed 1 for large X: the second term yields at least \(L^{200}\) after the prefactor at \(r=Q\), and the first has positive power slack. At \(a=1/4\) we reach \(X^{7/36}L^{-200}\), and both terms dominate the earlier \(X^{1/4}r^{-3/2}L^{-100}\). This is a wider replacement, not a second main term.

## 2. Low denominators without SW on the adaptive factors

For \(r\le R_0\), expand the additive character on units as in R7, but use SW only on the **last** prime s. With earlier factors fixed, the \(s\)-interval is clipped by \(s\ge q\) or \(s\ge r'\) (r' is the second prime). If nonempty its top is comparable to \(X/d\gg X^a\), with \(d=q\) or \(qr'\). Use \((\log(X/d))^{8001}\) to cover \(R_0\); additive variation costs \(O(1+Z)\). On each progression the standard SW endpoint estimates and partial summation give arbitrary log savings. Summing errors over earlier prime factors costs \(O(1)\) harmonically, allowing arbitrary bounded selectors. The principal rational coefficient is \(\mu(r)/\varphi(r)\) as all earlier factors are units. The transform on \(c/r+\nu\), \(|\nu|\le Z/X\), is therefore
\[
 \frac{\mu(r)}{\varphi(r)}\int_I f(x)e(\nu x)\,dx+O_A(XL^{-A}),
\]
with
\[
 f(x)=\frac{c_1}{\log x}
 +\sum_{q>X^a}\frac{\xi_{2,q}1_{x\ge q^2}}{q\log(x/q)}
 +\sum_{X^a<q\le r'}\frac{\xi_{3,q,r'}1_{x\ge q(r')^2}}
                           {qr'\log(x/(qr'))}.
\]
The sums are over primes, with zero summands omitted before division. Ordering is exact including ties. Each summand has at most one activating jump and then is monotone up to its constant coefficient. The sup norm and total variation of the zero-extended f are \(O(1/L)\) by prime harmonic summation. At \(r=1,\nu=0\), \(\int_I f=\sum F+O_A(XL^{-A})\). No smoothness or equidistribution in q is assumed.

Apply R7 §3 to G. Its density on \(I'\) is \(g_0/L+O(1/L^2)\) uniformly, also of total variation \(O(1/L)\) after zero extension. For a triple, integrating over the smallest log exponent u gives \(c_3(\beta/t)/(tL)\), \(t=\log_X n\), by the substitution \(z=t/u-2\). The transforms both decay as \(O(X/[L(1+X|\nu|)])\). Summing over c gives the absolutely summable factor \(\mu^2(r)c_r(2)/\varphi(r)^2\) whose sum is S. Thus the tails of the continuous integral cost \(O(H/Z)\), and truncating the singular series costs \(o(H)\). The SW errors tolerate all fixed log losses from the arc count and width. Fourier inversion gives \(S\int_I f(x)(g_0/L+O(1/L^2))\,dx\) before normalization, proving (2) for small r. Evaluating f by its integral, rather than freezing its individual jumps, is important.

## 3. Asymmetric hybrid bounds at larger denominators

Use \(R<r\le\min(2R,Q)\), \(R\ge R_0\), and \(T=\max(1,X|\nu|)\) on the active arcs. In particular
\[
 R^2T\le X^{(a+1/3)/2}R^{1/2} L^{-100}\le X^{4/9}.
\]
Write \(A_f,B_f\) for sums over primitive characters of conductor f of the absolute twisted transforms at common \(\nu\) as in R7. We show
\[
 \sum_{f\le2R} A_f\ll XL^{15} T^{-1/2}
         (1+R^2T/X^a)^{1/2},\qquad
 \sum_{f\le2R} B_f\ll XL^{15} T^{-1/2}
         (1+R^2T/X^{1/3})^{1/2}.                                     \tag{3}
\]
On two dyadic axes \(M,N,\ MN\asymp X,\ \min(M,N)\gg X^\eta\), the R7 hybrid proof gives \(O(XL^4 T^{-1/2}(1+R^2T/X^\eta)^{1/2})\) for one rectangular pair and a common product interval when the squared norms are \(O(ML^2),O(NL^2)\). Indeed one axis is \(\gg\sqrt X\), larger than \(R^2T\), so the same kernel summation applies.

**Real primes.** In the Vaughan identity of [R7 §2](../../round07/correlation/hybrid-width.md), use \(U=X^{1/3}\). In the second term group \(k=de\), \(d,e\le U\), with their signed convolution coefficient \(O(L)\). Whenever \(U<k\le U^2\), the other axis has scale \(\gg X/U^2=X^{1/3}\); treat this **bilinearly**, not by summing k trivially. The last term has both axes \(>U\) and bounded-by-L coefficients. For these use \(\eta=1/3\). In the first and remaining second terms \(k\le U\). Nonprincipal characters now cost
\[
 O(X^{1/3} R^3 T L^2)\ll XL^2 T^{-1/2},
\]
since \((R^2T)^{3/2}\le X^{2/3}\). For conductor 1 the linear geometric sum costs \(O(X/(kT))\) before log weights, as \(|k\nu|\ll X^{1/3+a-1}\ll1\) (use the length bound for \(T=1\)). True powers cost \(O(R^2\sqrt X L^2)\ll XL^2 T^{-1/2}\), since \(R^2\sqrt T\le X^{4/9}\). All estimates apply on a common partial product interval, so partial summation against \(1/\log n\) recovers prime indicators.

**Ordered product labels.** For F's two-factor term take axes q and s with \(q\le s\); both \(\gg X^a\). For either triple term, group q and \(r'\) with \(q\le r'\) into one axis, leaving s on the other. Then \(qr'\gg X^{2a}\gg X^{1/3}\), or \(X^{2\beta}\) for G, and \(s\gg X^{1/3}\) by \(q\le r'\le s\). Before separating order one can restrict to dyads with at least one admissible triple. Each ordered product \(qr'\) determines the two primes and its selector. The remaining cross-axis condition \(r'\le s\), or \(q\le s\) in the two-factor case, is separated by a Fourier series of coefficient norm \(O(L)\): take the interval of nonpositive differences on a circle of circumference \(10X\) rounded up to an integer, with negative endpoints extending to \(-3X\) rounded down. All integer differences here lie in the nonwrapping range for large X after discarding impossible dyads. The discrete interval coefficients are \(O(\min(1,1/\min(j,N-j)))\) for \(1\le j<N\), by geometric summation on the circle of size N. The resulting separate phases do not affect the axis norm bounds. The product interval is retained by the hybrid kernel, not discarded. There are \(O(L^3)\) boxes, so (3) follows with room in the stated log powers.

## 4. Rational numerator cancellation and consequence

Use [R7 (4)](../../round07/correlation/signed-arcs.md) with the **same positive shift** in the numerator sum. Its only needed hypotheses here are the unit supports and a common frequency \(\nu\); the active r can be a subset of the dyad. Integrating over each dyadic T slice of length \(O(T/X)\), the unnormalized contribution is bounded by
\[
 \begin{aligned}
 &\ll XL^{32} R^{-1/2}
     \sqrt{(1+R^2T/X^a)(1+R^2T/X^{1/3})}\\
 &\ll XL^{32}\left(R^{-1/2}+
        \sqrt{RT/X^a}+R^{3/2}T/X^{(a+1/3)/2}\right)
 \ll XL^{32}(R^{-1/2}+L^{-50}).
 \end{aligned}
\]
Summing \(O(L^2)\) pairs of dyads gives \(o(H)\). This completes (2).

For the actual R5 rows take \(a=7/40,\ c_1=0,\ \xi_{2,q}=\xi_{3,q,r'}=\xi_q\), G the prime indicator. Then \(\rho=61/360<7/40\). Since \((L/X)\sum F=\sum_q w_q\xi_q\), Fourier orthogonality on the whole circle yields the exact asymptotic identification
\[
 \boxed{D(\xi)=\frac1H\int_{\mathfrak M_{7/40}^{\,c}}
           \widehat F(\alpha)\overline{\widehat G(\alpha)}
                       e(2\alpha)\,d\alpha+o(1).}                     \tag{4}
\]
Here \(D(\xi)\) is the [R6 signed scalar](../../round06/literature/third-integer-covariance.md). The use of log-prime labels rather than counts costs \(o(1)\) after normalization by the two-form bound summed over the prime slopes and ordered semiprime slopes, exactly as in R6, and proper powers are negligible. Formula (4) is uniform for the **true secant selector**, even though it is calculated from all the output hits. No projection or independence of those hits was assumed. One still needs an upper bound .547 or 1.225 on this complementary normalized integral, for the plain or the secant selector respectively. The trivial Parseval bound is only \(O(L)\); reducing the uncovered measure alone is not a signed estimate.
