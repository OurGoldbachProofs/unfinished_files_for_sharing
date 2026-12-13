# R82a · A common-divisor first moment for genuine prime and two-prime sums

Paper lemma for [the signed calculation](signed-arcs.md). This is a variant of the HB10 crossing in [batch 27](../../community/batch27/two-ninths.md), not an invocation of that result beyond its hypotheses. The change is the simultaneous use of a prescribed divisor of the primitive conductor and a movable crossing cut. No novelty or formal verification claim.

## 1. Statement

Put \(M\ge3,\ L_M=\log M,\ 1\le Z\le 4\sqrt M,\ 1\le g\le2Z\). Use a dyad \(Z\le d<2Z\), allowing an arbitrary subrange; stars on character sums denote primitive only. For any of the following fixed lists c,
\[
 \sum_{g\mid d,\ d\asymp Z}\sum_{\chi(d)}^*
 \sup_{J\subset(M,2M]}\Big|\sum_{n\in J}c(n)\chi(n)\Big|
 \ll M L_M^{C}\,\mathcal W(M;Z,g),\qquad
 \mathcal W=1+\frac{Z^2}{g\sqrt M}+
            \frac{Z^{3/2}}{g^{2/3}M^{1/3}}.                         \tag{1}
\]
Here J runs over intervals. Lists: a prime indicator; its log-weighted version; a convolution of an arbitrary fixed \(|a_r|\le1,\ r\le M^{4/9}\), with any of \(\Lambda,1_{\mathbb P}\log,1_{\mathbb P}\); or
\[
 c(n)=\sum_{\substack{rs=n\\r<s\ {\rm primes}\\r\in I}}1
\]
for an arbitrary fixed interval I. We do not take suprema over I or the list in (1). The implied constants are absolute; C can be large. At \(g=1,\ Z\le M^{2/9}\) this recovers the uninflated scale. For actual \(Z\) above this range the loss in (1) matters.

## 2. A sparse hybrid large sieve

Write \(V=Z^2/g\). For T at least one and a list supported on \([N,2N]\),
\[
 \frac1T\sum_{g\mid d,\ d\asymp Z}\sum_{\chi(d)}^*
 \int_{-2T}^{2T}\Big|\sum c_n\chi(n)n^{-it}\Big|^2dt
 \ll(V+N/T)\sum|c_n|^2 .                                            \tag{2}
\]
Indeed two different reduced fractions with denominators in this list have circular distance at least \(g/(4Z^2)\), by differencing over the product. For each d the primitive Gauss identity followed by orthogonality of all characters gives
\[
 \sum_{\chi(d)}^*|\sum b_n\chi(n)|^2
 \le\frac{\phi(d)}d\sum_{a(d)}^*|\sum b_n e(an/d)|^2,
 \qquad e(t)=\exp(2\pi it).
\]
Consequently the ordinary additive large sieve on any interval of length H costs \(O(V+H)\). For (2), convolve the measure at the points \(\log n\) of masses \(c_n\chi(n)\) with \(1_{[0,1/(4T)]}\). The Fourier transform of the latter in radian frequency is \(\gg1/T\) in modulus on the integration range. Plancherel, the ordinary bound on intervals of \(O(1+N/T)\) consecutive integers and the persistence length \(1/(4T)\) prove (2). Here \(V\gg1\). Grouped coefficients supported within a fixed multiple of N use a bounded number of dyads.

## 3. The movable split

Apply the identity
\[
 \Lambda=\sum_{j=1}^{10}(-1)^{j-1}{10\choose j}
   \mu_{\le(2M)^{1/10}}^{*j}*1^{*(j-1)}*\log
\]
to the second variable of \(a*\Lambda\) on arguments up to \(2M\). It follows by expanding the tenth convolution power of the difference between the convolution identity and \(\mu_{\le(2M)^{1/10}}*1\), which vanishes there, and using \(1*\Lambda=\log\). Partition into dyadic boxes on at most 21 axes, as in [short-conductor §2](../../community/batch27/short-conductor.md). Use half-integer endpoints for the product, Perron at \(1/L_M\) and height \(M^4\). The uniform pointwise truncation cost \(O(M^{-3})\) per tuple (before coefficient factors) follows from log-distance \(\gg 1/M\) at the jump. The total number of characters is \(O(Z^2)\) and tuples cost \(O(M L_M^C)\) including weights on all relevant boxes. Taking the absolute integral after selecting endpoints separately for each character removes their dependence because the endpoint factor has bounded modulus. The central range and \(O(L_M)\) dyadic heights cost only log factors. Write \(T=M^h,\ h\ge0\), using \(h=0\) for the central range, and \(dt/T\). Retain the real part of the twist on each axis. Squared norms of products with total length R cost \(O(R L_M^C)\) by fixed divisor moments.

Write \(z=\log_M Z,\ t=\log_M g,\ w=2z-t,\)
\[
 m=\min(w,2/3-z+t/3).
\]
In linear inequalities one may clamp \(z\) to \([0,1/2]\) and t to \([0,z]\), and normalize axis exponents by the product of the dyadic lower endpoints to make their sum 1. All changes are \(O(1/L_M)\), hence bounded factors in estimates. In particular \(0\le m\le4/9\): if \(2/3-z+t/3>4/9\), then \(w<4/9-t/3\).

If there is a split of the axes into groups of exponents A and \(1-A\) with \(m-h\le A\le1-m+h\), use Cauchy and (2). After suppressing log powers the cost is at most
\[
 M^{1/2}\sqrt{(M^w+M^{A-h})(M^w+M^{1-A-h})}
 \ll M\left(1+M^{w-1/2}+M^{(w-m)/2}\right).
\]
This is (1), since \((w-m)/2=\max(0,3z/2-2t/3-1/3)\). An empty group is allowed.

Otherwise \(m>h\). Put the marked axis first and the others in any order. The first prefix reaching \(m-h\) jumps strictly past \(1-m+h\). Its last exponent u exceeds \(1-2m+2h\ge1/9+2h\). It is not the marker, since the marker alone is \(\le4/9+O(1/L_M)<1-m+h\); it is not a Möbius axis either. This leaves a free integer axis of weight one or log. For each nonprincipal primitive character Pólya–Vinogradov and partial summation give \(O(M^{z/2+h}L_M^C)\), including the height cost. On the groups before and after that axis both exponents are \(<m-h\le w-h\), so (2) and Cauchy cost \(M^{w+(1-u)/2}\) up to logs. The excess exponent over 1 of the combined bound is at most
\[
                 w+m+z/2-1\le3z/2-2t/3-1/3.
\]
The principal character at conductor 1 is handled by the trivial estimate. This proves (1) for \(a*\Lambda\).

## 4. Genuine primes and ordering

For \(r\asymp R\le M^{4/9},\ b\asymp S,\ RS\asymp M\), the prime powers of exponent at least two in b have cardinality \(O(\sqrt S L_M)\). With Perron and the two ordinary sparse large sieves above, their total costs
\[
 L_M^C\sqrt{(R+V)R(S+V)\sqrt S}\ll M L_M^C(1+V/\sqrt M).
\]
In fact after squaring and dividing by \(M^2\), the four terms have sum
\(O(S^{-1/2}(1+V/R)(1+V/S))=O(1+V^2/M)\) since \(S\gg M^{5/9}\). To remove \(\log b\), use \(1/\log b=\sum_{j\ge0}(\log r)^j/(\log(rb))^{j+1}\), normalizing the marked coefficients by \(((4/9)L_M)^j\) and using Abel on the product, with summable factors. For primes take just \(a_1=1\).

For \(rs\in(M,2M]\) with \(r\le M^{4/9}\) the restriction \(s>r\) is automatic. In the other part both exponents lie between \(4/9\) and \(5/9\) up to endpoint factors, so §3's first split always applies. Separate \(s>r\) before that split by expanding the indicator of positive differences on a cyclic interval of length \(\lceil 8M\rceil\); the normalized Fourier coefficients have total modulus \(O(L_M)\). It is independent of J. This proves the stated form, with no separation of a moving cutoff depending on the character.
