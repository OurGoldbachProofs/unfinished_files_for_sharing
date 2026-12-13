# R58 · The transition from parity to a growing residue modulus

**Paper result.** Use [R57 interlaced](../../round57/correlation/interlaced.md) and [R57 Poisson](../../round57/correlation/poisson.md) with their printed Hughes input. We do not need any proposed alteration of the dispersion theorem.

## 1. Four regimes

Keep the notation of those papers. In particular \(p\) is uniform among primes in a prescribed reduced progression of modulus \(m\le L^\tau\) in \((X,X+H]\), \(XL^{-\beta}\le H\le X,\ L=\log X\); h is a fixed nonzero integer. An arbitrary set \(S\) of hidden primes in \((U,Z]\), \(\log U=L^\alpha,\ \log Z=L^\theta,\ 0<\alpha<\theta<1/2\), consists of at most a fixed number of intervals per logarithmic doubling band. Suppose
\[
 \sigma=\sum_{l\in S}1/l\ \longrightarrow\infty.
\]
The visible records \(B,T\) of \(p-h\) give **all** prime factors outside S, split at U and counted with multiplicities. The count \(J=\Omega(C(p-h))\) concerns all factors inside S. Write \(M=\mathcal L(B_*,T(N))\) for the independent R57 comparison of the two visible records.

For an integer \(d\ge2\), independent of the progression notation m, set
\[
 D_d=d_{\rm TV}\big(\mathcal L(B,T,J\bmod d),\
                 M\otimes{\rm Unif}(\mathbb Z/d\mathbb Z)\big),
 \qquad a_d=1-\cos(2\pi/d).
\]
Multiplying a character by a phase depending only on the records, or equivalently translating the last coordinate by \(\Omega(BT)\), gives the identical result for the total count \(\Omega(p-h)\bmod d\).

1. For every fixed d,
   \[
          D_d=\exp\{-(\min(1,a_d)+o(1))\sigma\}.                      \tag{1}
   \]
   For \(d\ge5\) fixed this is \(\asymp_d e^{-a_d\sigma}\). For \(d=2,3,4\) the exponent is one; the **absence** of all hidden factors already forces this lower scale.
2. If \(d\to\infty,\ d=o(\sqrt\sigma)\), then
   \[
                      D_d\sim \frac2\pi e^{-a_d\sigma}.              \tag{2}
   \]
   Here the **exact** cosine in the exponent matters.
3. If \(d/\sqrt\sigma\to c\in(0,\infty)\), then
   \[
   D_d\longrightarrow
       \frac12\int_0^1
       \left|\sum_{j\in\mathbb Z\setminus\{0\}}
                   e^{-2\pi^2j^2/c^2} e^{2\pi i j u}\right|\,du.     \tag{3}
   \]
   This is the distance to uniform measure of a wrapped normal of variance \(1/c^2\).
4. If \(d/\sqrt\sigma\to\infty\), then \(D_d\to1\).

For the complete hidden interval \(\sigma=(\theta-\alpha)\log L+o(1)\). These statements measure a joint distance, not a relative asymptotic for a specified rare exterior event. They have no implication that a shift of a prime is itself prime.

## 2. A uniform complex estimate

Use \(\|\cdot\|_1\) for the sum of absolute masses (not half that sum). For \(|z|=1\) put \(a=1-\Re z\) locally, and define the complex measure
\[
                 M_z=\mathbb E[z^J\delta_{(B,T)}].
\]
For any fixed \(0<\delta<1\),
\[
 \begin{split}
 \|M_z-e^{(z-1)\sigma}M\|_1
   &\ll_\delta |z-1|e^{-a\sigma}
                      +(1+\sigma)^{4K+2}e^{-\sigma}
                                     &&(a\le1-\delta),\\
 \|M_z\|_1
   &\ll (1+\sigma)^{4K+2}e^{-\min(a,1)\sigma}
                                     &&(0\le a\le2).                 \tag{4}
 \end{split}
\]
K is the fixed number of slots in R57. The leading factor \(|z-1|\) is useful for separating the first harmonic in (2); a bare Poisson TV error \(O(1/\sqrt\sigma)\) need not be small enough.

Here are details. Test against any complex function of the records of modulus at most one. Use (3)–(5) of interlaced, keeping \(\sqrt X\le t\le3X\) and the highest occupied hidden band i with logarithms in \([W_i,2W_i]\). Denote its harmonic mass by \(\sigma_i\), and the preceding total by \(s_i\). The transfer costs \(O(e^{-\sigma}(1+\sigma)^{4K})\). Removing \(\log b\) from the moving kernel, here and in the ordinary integer comparison, costs at most
\[
       O\left(\sum_i e^{s_i-\sigma}\frac{\log U}{W_i}\right)
                          =O((1+\sigma)e^{-\sigma}).
\]
Indeed \(e^{s_i}\ll\min(e^\sigma,W_i/\log U)\); the first \(O(1+\sigma)\) bands through \(W_i\le e^\sigma\log U\) cost \(O(e^{-\sigma})\) each and the rest have a geometric tail. Thus the resulting positive measure, before multiplication by the phase, differs on visible records from M by at most \(O((1+\sigma)^{4K}e^{-\sigma})\) in norm. The error \(O(1/w)\) for the small-prime measure in interlaced is absorbed.

As in R57 Poisson §2 normalize \(1/v\) at the preceding bands to a probability, retaining an outside factor \(\asymp e^{s_i}\). Each lower prime l has independent exponent k of distribution \((1-1/l)l^{-k}\). In increasing order replace the **phase** \(z^k\) by its mean
\[
         u_l=(1-1/l)/(1-z/l),
\]
leaving the geometric size variable k in the kernel. At step l the preceding scalar product has modulus \(\ll e^{-a s(l)}\), where \(s(l)=\sum_{q\in S,\ q<l}1/q\). This follows by summing \(\log u_q=(z-1)/q+O(1/q^2)\). For an independent copy \(k'\), the swap error at that step is half the expectation of
\[
       (z^k-z^{k'})(g_i(y-k\log l)-g_i(y-k'\log l)),
\]
times the remaining factors, where y includes \(-\log t\), as in Poisson §2. Use
\(|z^k-z^{k'}|\le|z-1||k-k'|\), \(\mathbb E|k-k'|^2\ll1/l\), and the second estimate of interlaced (5) on the t sum. The total is bounded by a constant times
\[
 |z-1|\sum_{l\in S}\frac1l
     \sum_{i>\mathrm{band}(l)}
     e^{s_i-\sigma-a s(l)}\frac{\log l}{W_i}.                         \tag{5}
\]
For each l put \(d_l=\sigma-s(l)\). By Mertens,
\[
 e^{s_i-s(l)}\ll\min(e^{d_l},W_i/\log l).
\]
Consequently the inner sum in (5) is at most
\[
 C e^{-\sigma+(1-a)s(l)}
     \sum_{i>\mathrm{band}(l)}\min(1,e^{d_l}\log l/W_i)
       \ll e^{-\sigma+(1-a)s(l)}(1+d_l).
\]
If \(a\le1-\delta\), group the primes in unit slices of \(d_l\): each has reciprocal mass \(O(1)\), and the exponential is at most \(e^{-a\sigma-\delta d_l}\). Otherwise use the bound \(e^{-\min(a,1)\sigma}\) and sum trivially, losing at most \((1+\sigma)^2\).

After all swaps, the lower scalar is \(e^{(z-1)s_i}+O(1/U)\). At the top band the remaining phase is \(z^{1+\Omega(r)}\), with the marking denominator \(1+\Omega(r)\). Replace that phase by \(e^{(z-1)(\sigma-s_i)}\), making the total scalar independent of i. Since the exponential is the mean of z to an independent Poisson power, the absolute cost of the top replacement, by the first bound of interlaced (5), is
\[
 \ll |z-1|\sum_i e^{s_i-\sigma-a s_i}
                  (\sigma_i+1/W_i)(1+\sigma-s_i).
\]
Here \(\sum_r1/r\ll1\) and the marking denominator cancels growth in r. The same two estimates apply, by unit slices of \(\sigma-s_i\) with weights \(\sigma_i\) (each \(\sigma_i=O(1)\)), and \(\sum_i1/W_i\ll1/\log U\). The negligible \(O(1/U)\) errors use the bounded total positive mass. This proves (4).

## 3. Fourier inversion in the first two regimes

Put \(z_j=\exp(2\pi i j/d)\). The difference of the measures in \(D_d\), at residue r, is
\[
      \frac1d\left(M_1-M+\sum_{j=1}^{d-1}z_j^{-r}M_{z_j}\right).     \tag{6}
\]
The symbol \(M_1\) denotes the measure at z equal to 1. For fixed d the upper assertions follow by (4); if \(d\ge5\) use its first bound at the frequencies with \(a=a_d<1\) and the strict exponential margin for any others. For the lower bound use the marginal characteristic function, which by [R57 count-obstruction (2)](../../round57/lead/count-obstruction.md) with \(v=0\) is \(e^{(z_1-1)\sigma}+O(L^{-2})\) uniformly in the frequency. Thus \(2D_d\ge e^{-a_d\sigma}-O(L^{-2})\). Also the event \(BT\in\mathcal J,\ J\equiv0\bmod d\) has probability \((1+o(1))e^{-\sigma}\) in the true sample. Under the comparison the probability it has \(BT\in\mathcal J\) need not match, but **add the condition** that \(BT+h\) is prime. This leaves the true probability unchanged and the comparison probability is \(O(\ell/(L\log U))\) by R57 sharp §3. This proves (1).

Now let \(d\to\infty,\ d=o(\sqrt\sigma)\), and write \(b=\sigma/d^2\to\infty\). The zeroth frequency error is negligible relative to \(e^{-a_d\sigma}\), and (4) at \(j=\pm1\) has norm error \(o(e^{-a_d\sigma})\). For \(2\le j\le d/2\), \(1-\Re z_j\ge8j^2/d^2\). Use the first bound of (4) through \(1-\Re z_j\le1/2\), then the second, and the conjugate terms on the other side. The total for the former frequencies, relative to the first harmonic, is at most
\[
       O\left(\sum_{j\ge2}e^{-(8j^2-2\pi^2)b}\right)+o(1)=o(1),
\]
using \(a_d\le2\pi^2/d^2\). The remaining frequencies cost \(O(d(1+\sigma)^{4K+2}e^{-\sigma/2})\), also negligible. By (6) the TV therefore equals
\[
 e^{-a_d\sigma}\left(\frac1d\sum_{r=0}^{d-1}
     |\cos(\sigma\sin(2\pi/d)-2\pi r/d)|+o(1)\right).
\]
The displayed average tends to \(2/\pi\) uniformly in the phase.

## 4. Critical and larger moduli

R57 Poisson and contraction by reduction modulo d show that \(D_d\) differs by \(o(1)\) from the distance of \({\rm Pois}(\sigma)\bmod d\) to uniform. For \(d/\sqrt\sigma\to c\in(0,\infty)\) use (6) on the scalar Poisson law, indexing the nonzero frequencies by \(-d/2<j\le d/2\). For fixed j its coefficient at r is
\[
   e^{-2\pi^2j^2/c^2}\exp(2\pi i j(\sigma-r)/d)+o(1),
\]
uniformly in r by Taylor expansion. The moduli are bounded by \(e^{-8j^2\sigma/d^2}\), allowing the absolutely converging series after a uniform truncation. The average over r converges to the integral by translation-invariant Riemann sums, proving (3). Finally, for \(d/\sqrt\sigma\to\infty\), take a window of radius \(\sqrt\sigma(d/\sqrt\sigma)^{1/2}\) about \(\sigma\). Chebyshev puts probability \(1-o(1)\) there, but reduction of this window occupies an \(o(1)\) fraction of the residues. This proves the last assertion.
