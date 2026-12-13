# A shorter crossing argument: conductors up to 2/9

**Independent strengthening** of [short-conductor](short-conductor.md). Not needed for [the first pair of arc ranges](arc-tests.md). This result concerns actual prime sums, not the artificial labels. No claim of novelty, no first-moment bound at all conductors, and no conclusion on gap two.

## 1. Statement

Write \(L=\log M,\ M\ge3,\ Z=M^{2/9}\). Then
\[
 \sum_{d\le Z}\ \sum_{\chi\bmod d}^{*}
 \ \sup_{J\subset(M,2M]}
 \left|\sum_{p\in J,\ p\ {\rm prime}}\chi(p)\log p\right|
 \ll M L^C .                                                            \tag{1}
\]
Here J runs over intervals and the absolute constant C need not be small. In fact the same assertion holds replacing the prime sum by
\[
 \sum_{\substack{r,b\ge1\\rb\in J}}a_r\chi(rb)\Lambda(b)
\]
for any one fixed list \(|a_r|\le1\), supported on \(1\le r\le M^{4/9}\). We do not maximize over the list inside the character sum. One can replace \(\Lambda(b)\) by \(1_{\mathbb P}(b)\log b\) or by \(1_{\mathbb P}(b)\). In particular r may be a marked prime with any fixed interval restriction. Ordered products of two primes above a common cutoff are covered by splitting at \(M^{4/9}\), with both factors above this split handled by two large sieves. When one is below the split the larger prime has no extra restriction from the common cutoff.

## 2. A dyadic box

Apply the identity in [short-conductor §3](short-conductor.md) with 10 instead of 6 and truncation \((2M)^{1/10}\). There are only \(O(L^{21})\) dyadic boxes. All axes are independent except for the sharp cut on the product. Replace either endpoint of J by the half-integer rounding and use the same Perron formula and [hybrid mean square (2)](short-conductor.md) there, splitting the integration into \(|t|\le1\) and \(T\le |t|\le2T,\ T=M^h,\ h\ge0\). One can put the maximum over J **inside** in (1): after opening the integral for each character separately, use the absolute bound \(O(1)\) on the endpoint factor \(x^{1/L+it}\), for any choice of endpoint x in the range. Thus no moving endpoints occur on an individual axis. The pointwise \(O(M^{-3})\) error per product tuple is uniform also under this maximum. The cost from the central range is an additional fixed power of L. In the estimates below fixed powers of L are suppressed.

As before denote dyadic lengths by \(M^\alpha\) up to constant factors with nonnegative exponents summing exactly to one, after normalizing them to the product of their lower endpoints. In particular any marked r-axis has exponent at most \(4/9+O(1/L)\) and each Möbius axis at most \(1/10+O(1/L)\). With \(m=4/9-h\), if there is a split of the axes into two groups of total exponents A and \(1-A\) with \(m\le A\le1-m\), Cauchy in \(d,\chi,t\) and the hybrid mean square cost
\[
                 M^{1/2}\sqrt{(M^{4/9}+M^{A-h})(M^{4/9}+M^{1-A-h})}
                 \ll M .
\]
This permits an empty group and includes \(m\le0\). Grouped coefficients have bounded divisor-moment cost since there are at most 21 axes.

If **no** split exists, \(m>0\). Put the r-axis first, then all remaining axes in any order. The first axis alone cannot exceed \(1-m\), since this is at least \(5/9\). At the first prefix of exponent at least m, the total must strictly exceed \(1-m\). The axis just appended, of exponent u, must satisfy
\[
              u>1-2m=1/9+2h.
\]
It is neither the marked axis nor a Möbius axis. It is a free integer interval with coefficient 1 or log, and at any primitive nonprincipal character, partial summation and Pólya–Vinogradov bound its sum with the same Mellin twist by \(O(M^{1/9+h})\) up to log factors. Remove this one axis by that pointwise bound. The prefix before it and suffix after it both have exponent \(<m\). By the hybrid mean square and Cauchy these two groups together cost at most
\(M^{4/9+(1-u)/2}\).
The whole box therefore costs at most
\[
             M^{1/9+h+4/9+(1-u)/2}\le M.
\]
The principal character was free to handle separately by absolute values. This proves the assertion for the convolution with \(\Lambda\).

## 3. Corrections and scope

At \(r\asymp R,\ b\asymp S,\ RS\asymp M,\ R\ll M^{4/9}\), the prime-power correction in b has only \(O(\sqrt S L)\) possible b. By the two ordinary multiplicative large sieves after Perron, the cost including the maximum over product endpoints is at most
\[
 \ll L^C\sqrt{(R+Z^2)R(S+Z^2)\sqrt S}
 \ll L^C\sqrt{M^{4/9}M S^{1/2}}\ll M L^C.
\]
Here \(S\gg M^{5/9}\). To remove the logarithm on b use
\(1/\log b=\sum_{j\ge0}(\log r)^j/(\log(rb))^{j+1}\);
normalize each marked coefficient by \(((4/9)L)^j\) and use Abel on the product, obtaining summable factors. Taking the sole marked coefficient \(a_1=1\) gives (1).

This supplies a usable small-conductor estimate with an unspecified log power; it does not license a prescribed small logarithmic loss at the endpoint \(Z=M^{2/9}\). In particular the separate, extreme logarithmic **second** parameter choice of Fourier R2 is not included in the model test merely by substituting this lemma.
