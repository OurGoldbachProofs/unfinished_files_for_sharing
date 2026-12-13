# A short-conductor estimate with a sharp product interval

**Purpose.** Supply a first moment in the Fourier model test, including the nonunit correction for moduli containing one rough factor. This auxiliary lemma is independent of prime pairs, R24 and PFQ. Here and below primitive includes the trivial character at conductor 1. No novelty claim.

## 1. Claim

Let \(M\ge3,\ L_M=\log M\), and take the same interval \(J\subset(M,2M]\) for all characters. The following two coefficient lists are allowed:

* \(a(n)=1_{\mathbb P}(n)\log n\);
* ordered products \(n=rs\) of two primes, each \(>M^{.35}\), with separate interval restrictions inside the small-prime variable r if \(r<M^{.41}\). In the balanced case \(r,s\ge M^{.41}\), the two prime intervals can be arbitrary. In the unbalanced case designate the smaller prime as r, and put **no other restriction on s**. One may take any combination of the three pieces with bounded coefficients; on the unbalanced piece one may apply any weight of modulus at most one to r.

Then, uniformly in the permitted interval endpoints and weights, for \(Z\le M^{.2045}\),
\[
 \sum_{d\le Z}\sum_{\chi\bmod d}^{*}
   \left|\sum_{n\in J}a(n)\chi(n)\right|\ll M L_M^{C}.                     \tag{1}
\]
C denotes some absolute constant; bounded variation in n costs its usual sup plus total variation. There is no maximum over J *inside* the character sum in this statement. For the second list a lower bound on s **common to both primes** up to \(M^{.41}\) is automatic on the unbalanced piece. The coefficient of each ordered representation is 1 unless weighted as specified.

## 2. Devices at a sharp boundary

For \(N\le 2M\), a list c on a subinterval of \([N,2N]\), and \(T\ge1\), we have
\[
 \frac1T\sum_{d\le Z}\sum_\chi^*\int_{-2T}^{2T}
 \left|\sum_n c_n\chi(n)n^{-it}\right|^2dt
 \ll (Z^2+N/T)\sum|c_n|^2 .                                               \tag{2}
\]
For the proof convolve \(\sum c_n\chi(n)\delta_{\log n}\) with the indicator of \([0,1/(4T)]\). On the frequency range the modulus of the latter transform (radian convention) is at least a constant times \(1/T\). Use Plancherel. For every starting point the ordinary multiplicative large sieve on the resulting interval of \(O(1+N/T)\) consecutive integers gives the right factor; each term persists for length \(1/(4T)\). This proves (2), also for a product axis by dyadic subdivision with a fixed logarithmic loss.

All boxes below have fixed length lists of independent axes with one **product** cut. Expand each endpoint by Perron at its half-integer rounding, real part \(1/L_M\), height \(M^4\). The same uniform \(O(M^{-3})\) pointwise truncation argument as in [the model §3](fourier-model.md) applies. The central piece costs \(O(1+L_M)\) times the bound from integrating absolute values on \([-2,2]\); elsewhere use dyadic \(|t|\asymp T=M^h\), charging the average with \(dt/T\) and absorbing \(O(L_M)\) pieces. Take \(h=0\) for the central piece. The weights \(n^{-1/L_M}\) can be retained on their own axes. The exponents of individual dyadic axis lengths are measured to base M. They sum to \(1+O(1/L_M)\) on a nonempty box. For the elementary selection argument normalize by the logarithm of the product of the dyadic lower endpoints instead, so they sum exactly to 1; each length then agrees up to an absolute multiplicative constant with M to that exponent.

For a split into exponent sums \(b,1-b\), provided
\[
                  .41-h\le b\le .59+h,                                   \tag{3}
\]
Cauchy in \(d,\chi,t\) and (2) prove (1) on the box. In fact the product of the two non-norm factors
\((M^{.409}+M^{b-h})(M^{.409}+M^{1-b-h})\)
is \(O(M)\); the two squared norms multiply to \(O(ML_M^C)\) by fixed divisor moments. An empty axis is allowed. In contrast, for a free integer axis of length \(M^\alpha\) with coefficients 1 or log, a primitive nonprincipal character gives the pointwise bound
\[
             \ll L_M^C M^{.1025+h}                                       \tag{4}
\]
by Pólya–Vinogradov and partial summation. **The loss T in this estimate is included**. We use (3) and (4) at the same T.

## 3. Axis expansion and payment

By the standard convolution identity, for arguments \(b\le 2M\)
\[
 \Lambda(b)=\sum_{j=1}^6(-1)^{j-1}\binom6j
 (\mu_{\le(2M)^{1/6}}^{*j}*1^{*(j-1)}*\log)(b).
\]
Indeed \((\delta_1-\mu_{\le(2M)^{1/6}}*1)^{*6}\) vanishes there. Here 1 inside the convolution denotes the constant sequence. With (1) for the first list expand n itself, the prime-power error costing \(O(Z^2 M^{1/2}L_M^2)\). For the product list, apply (3) directly if both factors are at least \(M^{.41}\) (the .001 slack absorbs bounded factors). Else keep r unchanged and expand s. In replacing the prime indicator by \(\Lambda(s)/\log s\), separate the denominator using
\[
 \frac1{\log s}=\sum_{j\ge0}\frac{(\log r)^j}{(\log n)^{j+1}} .
\]
Use Abel in n *before* opening the boxes, and normalize the r weights by \((.41L_M)^j\); the resulting costs are summable. Since \(r\le M^{.41}\), every admissible s is \(>M^{.59}\). For prime-power errors in s, keep those terms on a second axis of length S, with \(O(S^{1/2} L_M)\) entries. With \(r\asymp R\), \(RS\asymp M\), Cauchy and the two ordinary multiplicative large sieves after Perron cost at most
\[
 L_M^C\sqrt{(R+Z^2)R(S+Z^2) S^{1/2}}\ll M L_M^C ;
\]
indeed \(M^{.35}\ll R\ll M^{.41}\). No prime-power density estimate per character is presumed.

We are left with \(O(L_M^{13})\) boxes with each restricted Möbius axis of exponent at most \(1/6+o(1)\). The principal character contributes trivially. If (3) fails for every sublist, then \(0\le h<.41\). Put \(m=.41-h,\ b_0=1-2m=.18+2h\). If a single exponent exceeds \(1-m\), it is a free integer axis (r cannot be so large); (4) saves more than \(.59+h-.1025-h=.4875\) in the exponent, more than enough for all \(O(Z^2)\) characters. Otherwise every axis is \(<m\).

Let S now be the sum of axes \(\le b_0\). Necessarily \(S<m\): starting at zero, adding these in turn cannot jump over \([m,1-m]\). The same argument shows that any sublist of the remaining axes already of sum \(<m\) has sum \(<m\) even **after appending all of S**.

There are \(3\le k\le5\) remaining axes of exponents \(>b_0\): one or two cannot reach total 1 even with S, and six exceed 1. Each is free, except possibly the one marked r axis of exponent \(\rho\in[.35-o(1),.41+o(1)]\). For that one, if present among the k axes, replace its trivial treatment by Cauchy over characters and the ordinary multiplicative large sieve; the sum is
\(\ll L_M^C M^{.205+(.41+\rho)/2}\).
Relative to a budget of \(M^{.41}\) characters and trivial r length, this saves \(\rho/2\). Thus a lower bound for the total exponent saved on the k axes, measured against that budget, is
\[
            1-S-k(.1025+h)-\Delta,\qquad
 \Delta=0 \text{ if r is absent among them, else }
 \Delta\le .1025+o(1).                                                \tag{5}
\]
Indeed, substituting the r saving in place of \(\rho-.1025-h\) loses at most \(\rho/2-.1025-h\). If there is no r use (4) on every one of the k axes. No free axis is assumed to be a prime axis.

* For \(k=3\), the largest exponent plus S is \(<m\), so \(S<(3m-1)/2=.115-1.5h\). This forces \(h<.077\). The saving in (5) without the possible loss is \(>.5775-1.5h\). When r is present we have \(h<.06+o(1)\) and can either use the more precise loss \(\le .1025-h+o(1)\) or note that if r is this large then \(S<m-.35+o(1)\). The former gives at least \(.475-.5h-o(1)>.44\).
* For \(k=4\), the largest two have sum \(>1-m\), since otherwise this pair even with S has sum \(<m\), whereas its sum with S is at least \((1+S)/2\). Therefore \(S<m-2b_0=.05-5h\). The saving is at least \(.54+h-.1025-o(1)>.43\).
* For \(k=5\), no marked r can occur since \(.35+4\cdot.18>1\). Also \(h<.01\). Every two axes with S sum to \(<1-3b_0\le.46<1-m\), and hence have sum \(<m\). Averaging gives \(.4+.6S<m\), so \(S<1/60\). We save \(>1-1/60-5(.1025+.01)>.42\).

All cases pay the .41 budget. This proves (1), including sharp endpoints.
