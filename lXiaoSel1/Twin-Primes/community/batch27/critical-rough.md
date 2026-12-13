# CR · A genuine density threshold for a gap-free surrogate

## 1. Question (OPEN)

Let \(I=(X,2X]\) with X any sufficiently large integer, \(L=\log X\), \(Y=\{n\in I:P^-(n)>X^{1/3}\}\), and \(P=\mathbb P\cap I\). Is there a family of sets \(A_X\subset Y\), \(|A_X|=|P|\), containing **no** two integers at distance two, such that, with \(f=(1_{A_X}-1_P)\log n\) on I and zero elsewhere, for each \(C>0\) some fixed B satisfies
\[
 \sup_{\alpha\in\mathbb T}\left|\sum f(n)e(n\alpha)\right|
 +\sum_{d\le\sqrt X/L^B}\max_{(b,d)=1}
       \left|\sum_{n\equiv b\bmod d} f(n)\right|
          \ll_C X L^{-C}?                                                  \tag{1}
\]
The same sets must work for every precision. The problem is not to prove that every such set contains pairs of primes. The question asks which information could, even in principle, force a pair at distance two on the indicated rough support. Solving it affirmatively would preclude one class of arguments; a negative answer would not identify every logarithmic weight with the primes.

At cutoff .265 the answer is yes by [the preceding construction](strict-log.md), even without R24 for the zero-pair model: if too few edges are available, take no flags and use the stated marginals in the nonflagged states. At \(1/3\) the ordinary rough mass in units of \(X/L\) is \(1+\log 2+o(1)\). The required average density on Y thus exceeds .59. Giving both ends of every possible edge such a marginal is incompatible with the requested hard exclusion, since those two marginal probabilities must sum to at most 1. Potential edges actually exist in abundance according to [R24](../../round24/lead/rough-pairs.md) but **no double-rough lower estimate** is needed for what follows.

## 2. A partial positive result

Fix \(0<\nu<1/4\). A single sequence of gap-free sets meets the entire Fourier condition and the progression condition up to \(X^{1/2-\nu}\) on moduli with **no** prime factor in
\[
          {\cal P}=(X^\delta,X^{2\delta}]\cap\mathbb P,
\]
for a sufficiently small fixed \(\delta=1/K\) depending on \(\nu\). In fact any subinterval can be used in the progression test. The excluded moduli are essential to this construction, as §5 shows.

For \(n\in Y\), its only possible partner is
\[
         h(n)=n-2\ \text{if }n\equiv1\pmod6,\qquad
         h(n)=n+2\ \text{if }n\equiv-1\pmod6.
\]
Let k count the distinct primes in \({\cal P}\) dividing \(h(n)\). We have \(0\le k\le K\). Put \(j=\lceil2\sqrt K\rceil,\ \sigma=4j/K\), taking K so large that \(\sigma<\min(\nu/2,1/100)\). Use Chebyshev polynomials of the first kind:
\[
       g(k)=1-
       \frac{T_j(1+2(1-k)/(K-1))^2}{T_j(1+2/(K-1))^2}.
\]
Thus \(g(0)=0,\ .99\le g(k)\le1\) for \(1\le k\le K\), since the denominator tends to \(\cosh(4)^2\). Under independent Bernoulli indicators of probabilities \(1/(p-1)\) for \(p\in{\cal P}\), let \(\overline g\) denote the expectation of the **polynomial**, including outcomes above K. This is a finite number. We need only
\[
                         .40<\overline g<.60.                              \tag{2}
\]
To justify truncation in that polynomial expectation: putting \(k\sim{\rm Binom}(\{1/(p-1)\})\), the probability of exactly r successes is at most \(1/r!\) for large X by the elementary symmetric bound and Mertens. For \(r>K\), \(|g(r)|\le 1+(10r/K)^{2j}\) by the elementary real bound on \(T_j\). The sum of these tails against \(1/r!\) tends to zero with K, uniformly for large X, by comparing successive terms. Since \(\Pr(k>0)\to1/2\) by Mertens, (2) follows.

Use the smooth m of [the model §2](fourier-model.md) with \(a=1/3\), including the tiny third term when \(s>1\). Decide membership with marginal
\[
       \pi(n)=\tfrac12+t(s)g(k),\qquad
       s=\log n/L,\quad t(s)=(1/m(s)-1/2)/\overline g .
\]
For all large X the marginals are between .5 and .75. On true potential edges k is zero at both ends, so select **exactly one** end by a fair coin. On isolated vertices use independent Bernoulli trials. Use independent edge and singleton trials. Every resulting support is gap-free.

For every integer k the binomial expansion \(g(k)=\sum_{j'=1}^{2j}c_{j'}\binom{k}{j'}\) has coefficients depending only on K. Consequently
\[
 g(k)=\sum_{d\mid h(n)}\gamma_d,\qquad
 \overline g=\sum_d\gamma_d/\varphi(d),                                    \tag{3}
\]
where \(\gamma_d=c_{\omega(d)}\) on nonempty squarefree products of at most \(2j\) primes in \({\cal P}\), zero otherwise. In particular \(X^\delta<d\le X^\sigma\) on this support. The second identity would not be exact if we had conditioned the independent count to be \(\le K\).

## 3. Progressions and calibration

Use [the model §§2–3](fourier-model.md) at \(a=1/3\) for the marginal \(1_Y\log n/m(s)\); the density proof and the proof of its BV bound apply without change since they do not require \(m>2\), the number of factors remains at most three, and all axes remain above \(X^{.265}\). For clarity write
\[
 w(n)=1_Y(n)\pi(n)\log n
     =1_Y(n)\log n/m(s)+
        1_Y(n)\log n\,t(s)\,[g(k)-\overline g].
\]
In each sign class modulo 6 and unit progression \(b\bmod q,\ q\le X^{1/2-\nu},\ (q,\prod_{p\in{\cal P}}p)=1\), every term with d in (3) imposes **one** unit class modulo \([6,q]d\) if the base class and sign are consistent, and none otherwise. Compared to the consistent base class the main term has factor \(1/\varphi(d)\), so the two parts cancel exactly. The amplitude \(m(s)t(s)\) in front of the base sequence has bounded variation. All moduli are below \(6X^{1/2-\nu+\sigma}\); on collecting them, d is the unique part with factors in \({\cal P}\), and the preimages of \([6,q]\) have bounded multiplicity. Thus the sum of the errors, also for varying endpoints by partial summation, has arbitrary log saving by the same BV estimate. This proves the restricted progression test in expectation, comparing with the actual primes by ordinary BV.

The q=1 estimate and Abel show that the expected cardinality differs from \(|P|\) by \(O_A(XL^{-A})\) for every A. Distribute the correction uniformly among all isolated sites, of which there are \(\gg X/L\) by the upper sieve. The tilt is \(O_A(L^{-A})\) for every A; hence it has negligible cost in all tests. Independent-block rounding has count error \(O(\sqrt X L)\) and sup Fourier error \(O(\sqrt X L^2)\) simultaneously with probability tending to one, as in the original proof. Enforce exact cardinality by changing only isolated sites (both statuses are abundant with high probability). The per-class costs of rounding, even on arbitrary intervals, are \(O(\sqrt X L^3)\) by the same Fourier argument as before; these sum acceptably up to \(X^{1/2-\nu}\).

## 4. Uniformity over all real frequencies

For a desired log saving, use \(R=L^J\) with J sufficiently large. Frequencies within \(R/X\) of a reduced \(b/q,\ q\le R\), are paid by §3 and partial summation: all such q avoid the excluded band, and nonunit classes are empty. Else Dirichlet approximation gives coprime b,q with \(R<q\le\lceil X/R\rceil,\ |\xi-b/q|\le q^{-2}\). The unmarked component of w is handled as in [the model §3](fourier-model.md), so we need only the individual sign classes with a mark d. Fix one sign. The congruence is \(n\equiv c_d\bmod 6d\), with a fixed unit \(c_d\) determined by \(c_d\equiv\pm2\bmod d\) and the sign class. Smooth amplitudes cost \(O_K(L)\) by Abel and we may retain any product cut. Write \(D\le X^\sigma\) for a dyadic size of d (allow the harmless factor 2), so \(D\gg X^\delta\).

Use ordered two- and three-prime products, with repetitions discarded at a total cost \(O(X^{2/3+o(1)})\) since each n has \(O_K(1)\) marked divisors of its partner. One axis is a prime and the other is the product of the remaining primes, so both lengths are \(\gg X^{1/3}\). For true primes apply the Vaughan identity in [R2 §3](../../route-fourier/round2.md), with threshold \(X^{1/3}\), using \(\Lambda\) and paying \(O(X^{1/2+o(1)})\) for prime powers. This gives the same bilinear lengths or a Type I sum with a free axis at least that long and coefficient 1 or log. To see the split for the term \(\mu_{\le z}*\Lambda_{\le z}*1\), group the first two variables at length at most \(z^2\); if it exceeds z the last axis still has length at least z. All arithmetic coefficients on individual axes are bounded by a fixed divisor function times a log power.

For Type II write the marked sum in a dyadic box as
\[
 B=\sum_{m\asymp M}a_m
       \sum_{d\asymp D}\gamma_d\sum_{\substack{n\asymp N\\mn\equiv c_d\bmod6d}}
                      b_n e(\xi mn),
 \qquad MN\asymp X ,
\]
with the joint product cut implicit. Cauchy in m costs \(O(ML^{O(1)})\) in the square. On expanding, for d and \(d'\) put \(g_0=(d,d')\). Compatibility implies \(n-n'=6g_0 h\): both n and \(n'\) are units in the respective congruences and the same shift rule is used on common factors. The m sum is on one progression of step \(6dd'/g_0\) in an interval. Group \(g_0\asymp G\), let \(U=C_0 MG/D^2,\ V=C_0D^2N/G\), with \(C_0\) a sufficiently large absolute constant. The geometric sum costs
\(\ll\min(U,\|36dd'h\xi\|^{-1})\).
For each difference, \(\sum_n |b_nb_{n-6g_0h}|\ll NL^{O(1)}\) by Cauchy, extending by zero. For \(h=0\), summing the U price over d and \(d'\) costs \(O(M)\) per G since at most \(O(D^2/G)\) ordered pairs share such a gcd. For \(h\ne0\), the positive number \(k=36dd'|h|\le V\) has multiplicity at most \(2\tau_3(k)\). Therefore
\[
 |B|^2\ll_K X L^{O(1)}
 \left(M+\sum_{k\le V}\tau_3(k)\min(U,\|k\xi\|^{-1})\right)
\]
per gcd range. The sum is at most
\[
 \ll L^{O(1)}
 \sqrt{V U(1+V/q)(U+q\log(2q))}
 \ll X L^{O(1)}\sqrt{1/V+1/U+1/q+q/X}.
\]
Here use the divisor second moment, the bound by U on one copy of the minimum, and spacing in blocks of length \(\lfloor q/2\rfloor\). Both U and V exceed a fixed positive power of X, so this pays any log power after increasing J.

For Type I use \(M\ll X^{1/3}\) and a free n axis \(N\gg X^{2/3}\). Summing n on a progression modulo \(6d\) gives, with at most one extra log, the same minimum at frequency \(6md\xi\), with \(U=C_0 N/D,\ V=C_0MD\). The merged coefficient at \(k=6md\) is bounded by a fixed divisor function times a log power. Now \(V\gg X^\delta\) even if \(m=1\). The same last inequality pays the unsquared Type I sum. The \(O(L^{O(1)})\) boxes and gcd ranges are harmless. This proves full-circle uniformity.

## 5. Why deleting the excluded primes from the question changes it

For every \(p\in{\cal P}\), use modulus \(6p\), \(b\equiv1\bmod6,\ b\equiv2\bmod p\). This is a unit class. On all its rough sites the partner test gives \(k\ge1\), so \(g\ge .99\). By (2) and \(1/m(1)=1/(1+\log 2)>.59\), the expected log weight is at least \(1.07\) times the base rough log weight \(1_Y\log n/m(s)\) for all sufficiently large X. Indeed \(m(s)(1/2+.99(1/m(s)-1/2)/.60)\to 1+.65(1-(1+\log2)/2)>1.09\). The tilt is negligible and the rounding costs \(O(\sqrt X L^3)\) per p. Apply BV for the base weights and for the primes, then sum over p. This gives a total positive discrepancy at least
\[
             (.07+o(1))X\sum_{p\in{\cal P}}\frac1{\varphi(6p)}
              \sim .035 X\log 2.
\]
These moduli are well below every \(\sqrt X/L^B\). Thus the current compensator **fails (1)**. Its failure is stronger than a loss on the upper edge of the modulus range. It is exposed already by a prescribed class for each single compensating prime.

Two possible next steps are to enforce all single-marker conditional means by allowing a signed correction on repeated marker configurations, or to place the information needed for compensation in groups of markers that the allowed moduli cannot fix simultaneously. Any solution using the first idea must check positivity as well as signed cancellation. A negative answer to CR would need an argument covering all supports, not just this polynomial compensator.
