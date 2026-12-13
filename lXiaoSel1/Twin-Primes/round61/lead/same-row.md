# R61 · Counting completions of the very same exterior

**Paper derivation.** We use the second estimate in [Hughes v1, Theorems 12 and 36](https://arxiv.org/html/2612.15815v1#S10) as printed, via [R57 interlaced](../../round57/correlation/interlaced.md), [R58 exact-count](../../round58/correlation/exact-count.md) and [R59 conditional](../../round59/lead/conditional.md). The proof uses the stages of those arguments **before** dropping small translations, not a division of their final total variation errors by a very small probability. All exterior identities below are exact. The comparison does not require a tensor extension of Hughes. There is no priority claim.

## 1. A typical row, many tests

Use the R59 parameters:
\[
 L=\log X,\quad \ell=\log L,\quad 0<\alpha<\theta<1/2,\quad
 U=\exp(L^\alpha),\quad Z=\exp(L^\theta),\quad V=\log Z,\quad
 s=(\theta-\alpha)\ell .
\]
Choose a prime \(p\in(X,X+H]\) uniformly in a reduced class \(a\bmod m\), with \(XL^{-\beta}\le H\le X,\ m\le L^\tau\). Fix an integer \(h\ne0\). Factor \(p-h=BCT\) into its entire parts on primes \(\le U,(U,Z],>Z\), respectively. Use the law \(\pi_b(m,a)=\Pr(B_*=b)\) of [R56 §1](../../round56/lead/exterior.md). As before one may first condition on **any** small-record event \(B\in\mathcal E\) of model probability at least \(L^{-A}\), for fixed A. Draw the row \((b,t)=(B,T)\) from this real sample. In particular rows are sampled with their natural multiplicities, not uniformly from a list of possible rows.

Fix \(C_0>0\), \(N,\eta,\omega\ge0\). Take a real compact interval \(K_x\subset(0,\infty)\), and put \(x_t=\log(X/t)/V\). For any interval \(I\subset(X,X+H]\), any reduced refinement \(a'\bmod m'\), and any integer k, consider the logarithmically weighted count
\[
 P_{b,t}(I,m',a',k)=
   \sum_{\substack{p'\in I\text{ prime},\ p'\equiv a'\ (m')\\
                    p'=btc+h,\ \Omega(c)=k\\
                    l\mid c\ \Rightarrow\ U< l\le Z\ (l\ {\rm prime})}}\log p'.
\]
Thus only the middle product c can change. In the following formula \(p_s(k)=e^{-s}s^k/k!\), and \(F_{s,k}\) is the k-fold convolution of the probability density \(1/(sy)\) on \(e^{-s}<y\le1\), zero elsewhere.

There is a fixed \(C_1>0\) such that, except on a set of row probability \(o(1)\), **whenever \(x_t\in K_x\)** the following holds simultaneously:
\[
 \boxed{\quad
 P_{b,t}=
 \frac{\pi_b(m',a')}{\varphi(m')}\frac{e^\gamma}{t}\,p_s(k)
   \int_I F_{s,k}\!\left(\frac{\log((v-h)/(bt))}{V}\right)\,dv
       \left(1+O(L^{-N})\right) .\quad}                              \tag{1}
\]
Here \(\gamma\) is Euler's constant, and the simultaneous ranges are
\[
 |I|\ge H/L^\eta,\quad m'=mr,\quad 1\le r\le L^\omega,\quad
 a'\equiv a\ (m),\quad (a',m')=1,\qquad
 C_1\ell/\log\ell\le k\le C_0s .
\]
If \(\pi_b(m',a')=0\) the count is identically zero for these rows. Otherwise the main term tends to infinity. In the **unweighted count**, put \(dv/\log v\) in place of \(dv\) with the same precision. A fixed finite number of further inverse-log powers in the preliminary weighted estimates is understood. The compact interval restriction loses arbitrarily little row probability by exhaustion, as \(x_T\) converges in law to the positive random variable of density \(f_1\) from R59. The theorem is not a fixed prescribed-row lower bound.

For \(\delta s\le k\le C_0s\), with \(\delta>0\) fixed, the simpler unweighted version for the same tests is
\[
 \frac{|I|}{\varphi(m')L}\,\pi_b(m',a')\,
      \frac{e^\gamma}{t}\,p_s(k)\, f_{k/s}(x_t)\,(1+O_{K_x,\delta,C_0}(s^{-1})).
                                                                         \tag{2}
\]
Here \(f_z\) is the density of the sum of a Poisson process of intensity \(z\,dy/y\) on \((0,1]\). In particular one may prescribe even and odd counts on **one and the same** outside record. We give a bounded-count version in §4 and a separate estimate on rows with t a prime and \(b=1\) in the companion note.

## 2. Retaining position in the absolute sum

For a single \(I,m',a'\) write \(P=P_{b,t}\) and \(\pi'_b=\pi_b(m',a')\). Define
\[
  w_t=\frac{D_Z^*}{Vt}1_{\sqrt X\le t\le3X,\ P^-(t)>Z},\qquad
  D_Z^*=\prod_{l\le Z}(1-1/l)^{-1},
\quad y_{bt}(v)=\frac{\log((v-h)/(bt))}{V}.
\]
Weights at \(t\) outside the support of \(w_t\) are interpreted as zero. For every fixed \(P_0\), the following holds for \(2\le k\le C_0s\), with K and \(C_K\) fixed **after** the desired precision, for \(|I|\ge H/L^{\eta'}\) with any fixed \(\eta'\):
\[
 \sum_{b,t}\left|
 \frac{\varphi(m')P}{|I|p_s(k)}-
  \frac{\pi'_b w_t}{|I|}\int_I F_{s,k}(y_{bt}(v))\,dv\right|
 \ll L^{-P_0}+(1+s)^{4K}(C_K/s)^k .                                  \tag{3}
\]
K is the number of tags in the Hughes comparison. Here are the details to distinguish the arbitrary-precision term from the omission term.

* Run R57 interlaced §2 for \(I-h\), using the test \(1_{\Omega(C)=k}\) times an arbitrary bounded function of b and t, and the characters for \(m'\). Keep the logarithms of the primes; replace prime powers of exponent at least two by an \(O(\sqrt X L^2)\) error before normalization. No \(1/L\) conversion is needed. Use \(p_s(k)\gg L^{-A_1}\) for some fixed \(A_1=A_1(C_0,\theta,\alpha)\). Precision may cover \(A_1,\tau+\omega,\beta+\eta'\) and \(P_0\) at the outset. The finite-slot comparison is made only with the extraction weight present.
* For both the prime and the positive model input use the all-small-primes estimate in R59 §2. It applies on I at the same thresholds, with arbitrary fixed log powers of saving by the stated BV and CRT bounds, increasing the model exponent afterwards. To majorize the omitted prime weight, bound \(\log p'\le 2L\) on I and use the unweighted estimate: the factor L cancels the one in the prime count. The probability at count k of a repeated hidden prime is negligible to arbitrary inverse-log precision before division by \(p_s(k)\). Otherwise omission implies confinement to at most \(4(K-1)+2\) bands. Under the Poisson law conditional on k, each mark has probability at most \((\log2)/s\) in a given band, so the bound of R59 (6) holds without needing \(k\to\infty\). This proves the second term of (3).
* Use R57 interlaced (3) for the positive model, marking the highest occupied band on the event \(k\ge1\). No empty-product loss occurs. Use the expression **before** removing \(\log b\) and \(\log((v-h)/X)\). The same prime BV, smooth tails and CRT precision as in R59 §3 is available for any bounded test on b and t. Explicitly the normalized band contribution has the weights \(\pi'_b w_t\) times the average on I of
\[
 b_i\,\mathbb E\left[
 \frac{1_{\{1+J^{(i)}=k\}}}{1+R_i}\,
    g_i(y_{bt}(v)-D^{(i)})\right]/p_s(k).
\]
In R58 notation \(g_i(y)=1_{a_i<y\le b_i}/y\), \(b_i/a_i\le2\), and the count, current-band count and sum on \((e^{-s},b_i]\) are \(J^{(i)},R_i,D^{(i)}\). The coupling of the geometric primes to these points in R58 §3 uses (5) there uniformly in translated intervals. Hence it holds before averaging over v and b to arbitrary log accuracy. For k at least two these densities after summation are precisely the continuous version of \(F_{s,k}\): each term is continuous as the remaining \(k-1\) marks have an absolutely continuous sum. Restoring the discarded b tail in the sampled formula costs arbitrarily little by R58 (4)–(5) and Rankin; alternatively bound \(\|F_{s,k}\|_\infty\le e^s/s\) and \(\sum_t w_t=O(L)\). This proves (3).

The same proof works on any bounded number of adjacent dyadic scales comparable to X with fixed \(U,Z\). The log ratio defining the bands uses the actual thresholds and all upper bounds have fixed power margins, since one chooses the Hughes band exponent strictly larger than \(\theta\). By partial summation of the prime number theorem, \(D_Z^*/V=e^\gamma(1+O_M(L^{-M}))\) for all fixed M.

## 3. Lower bounds, transfer of exceptional sets and endpoints

On a slightly enlarged compact subinterval of \((0,\infty)\) one has, with an integer \(d_0>\max K_x+3\),
\[
 F_{s,k}(x)\gg s^{-d_0}\quad (d_0+2\le k\le C_0s),\qquad
 F_{s,k}=f_{k/s}+O_{\delta,C_0,K_x}(s^{-1})\quad(k\ge\delta s).       \tag{4}
\]
For the second assertion, multiply the density of a sum by its argument, marking each of the k terms in turn:
\[
 x F_{s,k}(x)=(k/s)\Pr(x-1\le D_{s,k-1}<x-e^{-s}),
\]
where \(D_{s,j}\) denotes the sum with j marks. The identity is pointwise by continuity. The infinite-process counterpart is \(xf_\rho(x)=\rho\int_{x-1}^x f_\rho(u)\,du\), with densities zero on the negative half-line. R59 §4 gives \(\|F_{s,k-1}-f_{k/s}\|_1\ll_\delta 1/s\) by the parameter derivative bound; the small upper-end discrepancy costs \(O(e^{-s})\) since the density is bounded on a compact positive interval. Indeed the largest-point representation
\[
 f_\rho(x)=\rho x^{\rho-1}\mathbb E[(1+D_\rho)^{-\rho}1_{D_\rho>x-1}]
\]
uses the independent largest point with density \(\rho z^{\rho-1}\) on \((0,1)\), and \(D_\rho\) of law \(f_\rho\). This shows strict positivity on every compact, since the number of points above \(1/2\) is unbounded. Continuity jointly on compact parameter and x ranges follows also from the integral formula and R59's \(L^1\) continuity. For the first assertion of (4) at small \(k/s\), reserve \(d_0\) specific marks and require their individual values in a fixed subinterval of \((0,1)\) whose \(d_0\)-fold sum contains the enlarged compact in its interior. Their unrestricted subdensity there exceeds a positive constant times \(s^{-d_0}\) by convolution on a slightly larger compact. The remaining sum has mean at most \(k/s\); Markov ensures it is sufficiently small with probability at least \(1/2\) for all sufficiently small \(k/s\).

We may restrict b to \(\log b\le C_2\ell\log U\) with arbitrarily small inverse-log loss by Rankin after fixing A. Then \(y_{bt}(v)=x_t+O(\ell e^{-s})\). For (2), the change in \(f_\rho\) under this displacement is \(o(1/s)\) uniformly: use the integral equation above and \(f_\rho(x)\ll 1+x^{\min(\delta,1)-1}\) on bounded positive intervals. On \(K_x\) we have \(\sqrt X\le t\le3X\) automatically for sufficiently large X.

Local legality for a b with \(\pi_b(m,a)>0\) means \((b,m')=(a'-h,m')\); then
\[
                    \pi'_b\ge\pi_b(m,a)\gg\frac1{b\log U}.
\]
Indeed at a prime not dividing m the unrestricted zero-exponent probability at a prime not dividing h is \(1-1/(l-1)\); a positive exponent j has probability \(l^{-j}\). Specifying a compatible class either fixes the exponent or leaves a geometric tail at and above the new class exponent, increasing its probability. The same comparison of the geometric tails works when lifting an existing positive power of l. At primes of h the exponent must be zero. These facts and Mertens give the displayed inequality, with the exceptional factor at 2 handled separately. If legality fails, \(ct\) is a unit modulo \(m'\) for large X and the row has no solutions. In legal rows the main term of (1) is at least \(\exp((\min K_x)V/2)\) eventually after the b restriction, by (4) and the fixed log-power costs.

For fixed \(P_0\) choose \(C_1\) large enough that the second term of (3) is \(O(L^{-P_0})\) for the range of (1), using \(\log s=\log\ell+O(1)\). In the comparison measure \(\pi_b(m,a)w_t/\pi(\mathcal E)\), restricted to \(\mathcal E\) and the compact, rows failing relative precision \(L^{-N'}\) for any **one** test have mass
\[
                       \ll s^{d_0}L^{A+N'-P_0}.
\]
Take \(N'=N+3\). Partition \((X,X+H]\) into equal cells of length comparable to \(HL^{-\eta-N-6}\) and use (3) on the cells with a sufficiently increased fixed \(\eta'\). The union costs \(O(s L^{2\omega+\eta+N+6})\). Choose \(P_0\) large enough before K. Bracket arbitrary I by whole cells. The two endpoint errors are harmless even after using the crude bounds \(s^{-d_0}\ll F_{s,k}\ll1\) on the enlarged compact; the upper bound follows from the marking identity. For unweighted counts apply the same argument on each cell, replacing \(1/\log p'\) by its endpoint value there, then using the integral with \(dv/\log v\).

Only **after** this union do we pass to real row probabilities. In absolute norm, conditional on \(\mathcal E\), the real exterior is within \(o(1)\) of \(\pi_{\mathcal E}(b)w_t f_1(x_t)\), by R59 §3 summed on the central counts, followed by R58 (4)–(5) and the \(L^1\) estimate for the point sum. The latter comparison uses bounded variation of \(f_1\), as follows from the largest-point representation. On the compact, \(f_1\) is bounded. This proves (1)–(2).

## 4. Prescribing even a bounded number of factors

For a single parent class and the original interval one can go substantially lower. With K chosen as in (3) for \(P_0>A+10\), for all
\[
                   4K+d_0+6\le k\le C_0s
\]
simultaneously, one obtains the unweighted version of (1) with relative error \(O(1/s)\) outside row probability \(o(1)\) on the same compact. Indeed in (3) restrict the sum to b in \(\mathcal E\). The omission term now gains a factor \(\pi(\mathcal E)\), since under the comparison product law of R59 §2 the mark counts are independent of b. The arbitrary-precision error may still be charged in full. The Markov argument now costs \(O(s^{d_0+1})\) times
\(L^{A-P_0}+(1+s)^{4K}(C_K/s)^k\) per count, which sums to \(o(1)\); \(1/\log p'=L^{-1}(1+O(L^{-1}))\) suffices.

For fixed k in this range and a compact strictly inside \((r-1,r)\), r a positive integer, the density multiplier in (1) simplifies uniformly to
\[
 p_s(k)F_{s,k}(y_{bt}(v))=
 \frac{e^{-s}s^{k-r}}{r!\,(k-r)!}\,
 G_r(x_t)(1+O_k(1/s)),\qquad
 G_r(x)=\big(1_{0<y\le1}/y\big)^{*r}(x).                              \tag{5}
\]
The convolution need only be evaluated on \(r-1<x<r\), where every summand is bounded away from zero locally. To see (5), fix a small cutoff c, less than the distance to \(r-1\) divided by \(4k\). At least r marks must exceed c. More than r such marks cost \(O_k(s^{-r-1})\) in density, by bounding one large-mark density and integrating the others. Exactly r large marks give \(\binom{k}{r}s^{-r}\) times \(G_r\) translated by the sum of the remaining marks and integrated against their subprobability law. Its mass is \(1+O_k(1/s)\), its first moment \(O_k(1/s)\), and the translated arguments remain in a compact where the restriction \(y>c\) is automatic and \(G_r\) is positive and Lipschitz. For \(r\ge2\) Lipschitz continuity follows by convolving a translated bounded-variation kernel cut off at c with a bounded convolution; for \(r=1\) it is immediate. This proves (5).

K is a large, not numerically specified constant. A row with k bounded is still not a row with k zero or one. In particular this argument gives no prime pair at gap two.
