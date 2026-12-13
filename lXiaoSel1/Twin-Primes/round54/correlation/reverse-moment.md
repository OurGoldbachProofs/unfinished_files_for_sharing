# R54 · A high moment for the uncovered rows; one exceptional set for all tests

This is a deduction from the **stated** second estimate of [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10), using the elementary weight argument of [R53 reverse §§2–4](../../round53/lead/reverse.md). It needs no increasing-slot transfer, near-half prime upper price or modified tensor estimate. It is not a claim to have checked the upstream theorem independently. Write \(L=\log Y,\ \ell=\log L\).

Fix a nonzero integer h, \(B>0,\ b,\tau,A\ge0,\ 0<\rho\le1\) and
\(0<\sigma<\min(\rho,1/2)\). Outside \(O(Y L^{-A})\) integers \(Y<q\le2Y\), the following holds simultaneously for **all**
\[
    e^{L^\rho}\le D\le Y^B,\quad I\subset(D,2D],\quad
    |I|\ge D L^{-b},\quad 1\le m\le L^\tau,\quad r\bmod m
\]
with \((q,h)=(qr+h,m)=1\):
\[
 \#\{d\in I\cap\mathbb Z:d\equiv r\bmod m,\ dq+h\in\mathbb P\}
   =\left(1+O(L^{-\sigma})\right)
       \frac{q}{\varphi(qm)}\int_I\frac{dt}{\log(qt+h)}.             \tag{1}
\]
The implied constants can depend on all fixed parameters. Any fixed finite list of shifts follows by a union bound; this does not require a common d for the different shifts. The same exceptional *count* applies to prime q. Empty parameter ranges cause no difficulty.

The point beyond a one-sided argument is that the missing d are a deterministic thin set. A fixed high moment of their number of prime hits for varying q allows a union bound over the entire mesh, with no requirement that \(\rho>1/2\).

## 1. Four starts and an almost-complete weight

Fix
\[
 \sigma<\theta<\min(\rho,1/2),\qquad
 0<\kappa<\min(\theta,(1-2\theta)/3),\qquad J=\lceil b+\sigma+5\rceil .
\]
It suffices to work on dyadic slabs \(D_0<d\le2D_0\) meeting the possible d range. Thus \(\log D_0\ge L^\rho-\log 2,\ D_0\le2Y^B\); there are \(O_B(L)\) slabs. In each slab partition into \(\lceil L^J\rceil\) equal cells and work with its grid intervals (including any union of consecutive cells). Write \(T=|I_0|/m\) on a nonempty grid interval \(I_0\). In particular \(T\gg D_0 L^{-J-\tau}\). We may take half-open intervals in this proof; other inclusions change counts by \(O(1)\).

Put \(P=100(1+A+b+\tau+J)\). Take the fixed constants \(K,B_1,C_\flat\) in Hughes Theorem 36 with \(c=2,\vartheta=\theta\), precision \(4P\), and shift \(\nu=-h\). Choose \(B_2>B_1+P+\tau+20\), then \(F>C_\flat+B_2+20\). The common model cutoff is \(w=L^{B_2}\). Let the microbands be
\[
   ( \exp(w_i),\exp(2w_i)],\quad
   w_i=2^i F\ell,\quad i=0,\ldots,N-1,\qquad
   N=\max\{n:2^n F\ell\le L^\theta/4\}.
\]
They are consecutive; each of the four colors \(i\bmod4\) forms an allowed sequence with ratio 16 between starts. At each of \(x=YD_0/2,YD_0,2YD_0,4YD_0\), the four starts meet Hughes's lower and upper restrictions, all used bands end below \(\exp((\log x)^\theta)\), and the common w is admissible. The height limit is taken with K fixed, however large. The full occupied range for the sieve ends at \(z=\exp(2^N F\ell)\) with \(\log z\asymp L^\theta\).

Order the colors, take the first color with at least K occupied bands, and in it use the first K occupied bands. If none qualifies, put \(W(d)=0\). Otherwise sum over choices of one prime from each of the K selected bands dividing d. For each resulting factorization \(d=a u\), give the summand weight \(\prod_{i\ {\rm selected}}(1+k_i(u))^{-1}\), where \(k_i\) counts distinct prime factors in band i. These are the same local weights as in reverse §2. Then \(0\le W(d)\le1\), with equality to 1 whenever the selection exists and no band prime appears twice in d. For any putative selection of K indices all preceding-color failures and all earlier skipped-band tests in the chosen color depend only on u: a contains no prime of any of the tested bands. Thus summing over possible index selections imposes no joint coefficient on the a and u variables.

Exactly as in reverse (3), with this W and for fixed \(I_0,m,r\),
\[
  \sum_{Y<q\le2Y}\left|
       \sum_{d\in I_0,\ d\equiv r\bmod m} W(d)(\Lambda-\Lambda_w)(dq+h)
                    \right|\ll YD_0 L^{-P/2}.                      \tag{2}
\]
For detail, an arbitrary q phase is included when aggregating \(n=uq\); the coefficient is bounded by \(\tau(n)\), including all prior-band filters. Each selection has \(\sum_a1/a\ll_K1\). Cutting that coefficient above \(L^{P+10}\) costs \(O_K(xL^{-P-6})\) by \(\sum_{n\le T'}\tau(n)^2\ll T'\log^3(2T')\), with \(\Lambda,\Lambda_w\ll_B L\). The dyadic output restriction is kept, and the restriction on au is enforced with Perron at half-integers as in reverse §2. The cost of the two cutoffs is \(O_B(L)\), and \(a\) is coprime to m. Split into at most m classes of a via characters; each resulting coefficient of a is multiplicative on its chosen bands and 1-bounded. Hughes costs \(O(xL^{-4P+P+10})\) per such normalized use. Besides the four output heights and \(O(L^{1+\tau})\) loss, the choices of indices cost \(O_K((1+\ell)^K)=L^{o(1)}\). This gives (2).

## 2. Deterministic size and model

Let \(\mathcal E\) consist of d in the grid interval and progression with \(W(d)<1\). Uniformly in the test,
\[
              |\mathcal E|\le T L^{-\theta+o(1)}.                  \tag{3}
\]
Indeed the number with a repeated band prime is \(O(T L^{-F}+z)\) by the square-divisibility count. Otherwise at most \(4(K-1)\) bands are occupied. For each choice of up to that many indices, require all other bands empty. There is one forbidden class at each of their primes since \(m<e^{w_0}\). The product of survival fractions is
\[
   \ll_K \prod_{e^{w_0}<p\le z}(1-1/p)
                  \ll_K\frac{F\ell}{L^\theta},
\]
as removing a band increases the product by a bounded factor. There are \(L^{o(1)}\) such choices. The interval counts are uniform: truncate ordinary inclusion-exclusion at adjacent orders around \(100\ell\). The sum of the relevant forbidden fractions is at most \(2\ell\) for large Y, so the factorial tail is \(O(L^{-100})\); all squarefree terms cost at most \(z^{100\ell+3}=D_0^{o(1)}\) in floor errors. This proves (3).

Let \(G(v)=v/\varphi(v)\). At admissible q a direct Bonferroni count on \(d=r+mj\), now only at primes through w, gives
\[
      \sum_{d\in I_0,\ d\equiv r(m)} W(d)\Lambda_w(dq+h)
          =T G(qm)\big(1+O(L^{-\theta+o(1)})\big).                  \tag{4}
\]
In fact without W the only primes with no forbidden class are precisely those dividing \(qm\), and the omitted tail is \(O_B(L/w)\). The same simple truncation as above suffices. To put W back use (3), \(G(qm)\ge1\), and \(\Lambda_w\ll\log w\ll\ell\). This last step is why no independent weighting assumption is needed.

## 3. The fixed high moment

For each q let \(R(q)=\sum_{d\in\mathcal E}1_{\mathbb P}(dq+h)\). Choose a fixed positive integer k with
\[
                 k(\theta-\sigma)>A+2J+2\tau+5 .                    \tag{5}
\]
For distinct \(d_1,\ldots,d_k\in\mathcal E\), we claim
\[
   \#\{Y<q\le2Y:\ d_iq+h\in\mathbb P\ (1\le i\le k)\}
                     \ll_{k,h,B} Y L^{-k+o(1)} .                  \tag{6}
\]
This upper bound does not require q to be a prime or to be admissible. Here is an elementary sieve verification. At \(p>2k\), outside the prime divisors of the nonzero integer
\[
          \Delta=h\prod_i d_i \prod_{i<j}(d_i-d_j)
\]
there are k distinct prohibited classes. Ignore all other primes. Use the block Bonferroni upper polynomials in [reverse §3](../../round53/lead/reverse.md), now with bound k on the number of prohibited residues. Namely for primes up to \(y=Y^{1/s}\), in the logarithmic dyadic block with index i starting at zero use the even order \(2(R_0+i)\). Each block's sum of prohibited probabilities is bounded in terms of k by Mertens, and its survival product is \(\gg_k1\) since \(p>2k\). Thus a fixed \(R_0=R_0(k)\) gives product expectation at most twice the survival product: the sum of the individual relative factorial remainders tends to zero with \(R_0\). The expanded product has distinct squarefree moduli \(f\le y^{4R_0+6}\) and at most \(k^{\omega(f)}\le f\) classes per f. Choose \(s>12(R_0+3)\). All floor errors total \(O(Y^{2/3})\), and the prime outputs in (6) exceed y. Since \(1-k/p\le(1-1/p)^k\), the survival product is
\[
   \ll_k (\log y)^{-k}G(|\Delta|)^k
        \ll_{k,h,B} L^{-k}(1+\ell)^k.
\]
Indeed \(|\Delta|\le Y^{O_{k,h,B}(1)}\) and \(G(v)\ll1+\log\log(3v)\) by splitting at \(\log(3v)\) and using Mertens. This proves the claim without averaging singular series over the d's. The dimension k is fixed before the height limit.

Write \((v)_k=v(v-1)\cdots(v-k+1)\). The falling factorial avoids every repetition:
\[
   \sum_{Y<q\le2Y}(R(q))_k
          \ll Y L^{-k+o(1)} |\mathcal E|^k.
\]
Since \(T L^{-1-\sigma}\to\infty\), whenever \(R(q)\ge T L^{-1-\sigma}\) the left summand is at least \((T L^{-1-\sigma}/2)^k\) for large Y. By (3) the exceptional count is at most \(Y L^{-k(\theta-\sigma)+o(1)}\). The total number of slab, grid interval and residue tests is \(O_B(L^{1+2J+2\tau})\). Thus by (5), outside \(O(Y L^{-A-1})\) integers q,
\[
                R(q)\le T L^{-1-\sigma}                            \tag{7}
\]
for all grid tests at once. The same k handles every such test. In particular one need not make an unknown asymptotic density loss small *before* a polynomial-size union.

## 4. Reassembling the common exceptional set

For each grid test, use (2) at threshold \(T L^{-2}\). The exceptional count is \(O(Y L^{-P/2+J+\tau+2})\), enough even after the entire union above. Proper prime powers among \(dq+h\le5YD_0+|h|\) cost in total \(O((YD_0)^{1/2+o(1)})\) in log weights by the elementary divisor bound, since each shifted power has at most that divisor count of representations. Their exceptions at the same threshold also fit the union, uniformly for the slabs considered.

Hence by (4) the W-weighted log-prime count is \(T G(qm)(1+O(L^{-\sigma}))\) simultaneously. On this slab \(\log(dq+h)=\log(YD_0)+O_h(1)\), so replacing it by the constant and then using the integral in (1) costs only relative \(O_h(1/L)\). The missing unweighted count is nonnegative and bounded by (7), which is \(O_{B,h}(L^{-\sigma})\) times the main term. This proves (1) on all grid tests at once.

Finally any I in (1) meets at most two dyadic slabs in positive length. In each, bracket its intersection from inside and outside by grid intervals, allowing an empty inner interval. Counts are nonnegative, the smooth main terms add with the identical factor \(q/\varphi(qm)\), and the length discrepancy in total is \(O(D L^{-J})\). This costs relative \(O_B(L^{b-J})\) in the integral on I; any boundary-point discrepancy of the count is negligible. This proves (1) with its stated quantifiers. In particular the restriction to prime q also leaves a negligible exceptional fraction by taking A sufficiently large. No upper bound for an individual specified q, no statement for a bounded quotient d, and no joint primality claim for two shifts have been used.
