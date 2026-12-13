# R8 / The signed true P spectrum already has opposite macroscopic lobes

**Sharpness test for [the multiscale window](multiscale-even-moments.md).** The positive and negative lobes below use the actual P sequence and actual primes, not a parity surrogate, and arise from a different diagonal than that detecting twins. Even a single deterministic symmetric pair of intervals with total deletion at most \(U/L\) per dyad can change the normalized answer by a nonvanishing amount. This is a limitation of **arbitrary** deletion for the unmodified product. It is not a lower bound for the whole discrepancy or an objection to testing a prescribed exceptional set.

## 1. A local formula, uniform in the coordinates

Use all notation of [the even moment note](multiscale-even-moments.md) with the displayed constant \(c_\gamma=(1-2^{-\gamma})/40\), so slopes are in \([39/40,41/40]\). Take
\[
 g(m)=1_{P^-(m)>X^{.265}}(\lambda(m)-.14),\quad
 \Theta(n)=\theta(n+2)-W_w(n+2),\quad m,n\in I=(X,2X].
\]
Select an admissible **nonnegative** even \(\psi\), supported in \((-1/5,1/5)\) and with value one at zero. Let \(0\le\rho\le1\) be smooth, supported in \((-1,1)\), even, decreasing in the weak sense on the positive half, with nonzero integral. For \(b\in[.4,1.6]\) and \(0<\eta\le.05\), write
\[
 A(s)=\rho((s-b)/\eta)+\rho((s+b)/\eta),\qquad
 K(t)=\int_\mathbb R A(s)\widehat\psi(s)e^{ist}\,ds ,
\]
and define the integral *before* the normalization \(L/(2\pi S)\) by
\[
 J_\phi(A)=\operatorname{Re}\int_\mathbb R A(\tau/X)\widehat\psi(\tau/X)
 F_g(\tau)\overline{F_\Theta(\tau)}\,d\tau.
\]
Set \(d_{m,n}=X(\phi(m/X)-\phi(n/X))\). Then
\[
 \boxed{
 J_\phi(A)=\frac1X\!\!\sum_{\substack{m\in I\\m-2\in I}}
          g(m)\Theta(m-2)K(d_{m,m-2})+O(1/L)
  =-\frac{1.14}X\!\!\sum_{\substack{p\in I,\ p\ {\rm prime}\\p-2\in I}}
          \log p\,K(d_{p,p-2})
        +O\big(1/L+\eta\log w/L\big).}                            \tag{1}
\]
Constants may depend on \(\rho,\psi\) but are independent of \(\eta\), b and the coordinates. Thus the leading profile is explicit at resolution \(\eta\) whenever \(\eta L\to\infty\), with additive error \(o(\eta)\). This does not give a relative estimate near a zero of the profile.

**Proof.** Expand the transforms, put \(s=\tau/X\), and group by \(h=m-n\). The kernel is real and even, and
\(\left|K(d_{m,n})\right|\ll_B\eta(1+\eta|h|)^{-B}\) by scaling and integrating by parts. For \(h\ne2\), the two arguments of the arithmetic weights are m and \(m+2-h\), separated by a nonzero integer. The local Selberg estimate of [§2 in the even moment note](multiscale-even-moments.md) gives
\[
 \frac1X\sum_{\substack{m\in I\\m-h\in I}}
 |g(m)|\big(\theta(m+2-h)+W_w(m+2-h)\big)
       \ll \frac{R(2-h)}L,\qquad
 R(d)=\prod_{p>2,\,p\mid d}\frac{p-1}{p-2}.
\]
For the first term sieve both arguments to \(X^{.01}\) and multiply by \(O(L)\). For the second term sieve both only up to w and the first argument alone from w to \(X^{.01}\); the same positive divisor weights with local root counts 1 or 2 give a product \(O(R(2-h)/(L\log w))\) by Mertens, and multiplication by \(O(\log w)\) suffices. The sieve-level truncation and remainder bounds are unchanged since the local counts only decreased. The mean estimate \(\sum_{d\le Y,d\ge1}R(d)\ll Y\) on both sides of the origin gives
\[
 \sum_{h\ne2}\eta(1+\eta|h|)^{-3}R(2-h)\ll1 .
\]
This proves the first equality. For \(h=2\), the true prime argument is m itself, so \(g(p)=-1.14\); the model contributes \(O(\eta\log w/L)\) just by the size of the input support. This proves (1). In particular the proof keeps the model in the exceptional diagonal until its cost has been explicitly paid.

## 2. Opposite signs and genuinely short deterministic deletion intervals

On the indicated support, \(\widehat\psi(s)\) is positive and bounded below by a constant, since \(\cos(su)\) is uniformly positive for \(|u|\le1/5\), \(|s|\le1.65\). All \(d_{m,m-2}\) belong to \([1.95,2.05]\). Therefore \(K(d_{m,m-2})\gg\eta\) for \(b=.45\), and \(-K(d_{m,m-2})\gg\eta\) for \(b=1.5\), just by the two corresponding cosine ranges. By the ordinary prime number theorem on I, for any \(\eta L\to\infty\) the two integrals are bounded above by \(-c\eta\) and below by \(c\eta\), respectively, for a fixed \(c>0\) and all large X. This is uniform in the coordinates, so it also holds in expectation. It also holds at \(\eta=C/L\) for any sufficiently large fixed C.

In particular fix \(\eta=.04\) and either sign. Write A as a layer integral of its superlevel indicators over levels \((0,1)\). Each superlevel set of A is a symmetric pair of intervals, inside the corresponding fixed support. There exists a deterministic level, allowed to depend on X, for which the integral **in expectation** with its indicator has the matching signed magnitude at least a fixed \(c_0>0\). This is by linearity, not by an asserted pointwise sign of the spectrum.

Scale these intervals to \(\tau\). The pair has total length at most \(.16X\) and lies in \(.41X\le|\tau|\le1.54X\). Split its positive interval into \(N=\lceil 2/\epsilon_X\rceil\) equal subintervals, each paired with its reflection, for arbitrary \(0<\epsilon_X\le1\). At least one symmetric pair B has the matching signed expected integral of magnitude \(\ge c_0/N\). Its total length is at most \(.08\epsilon_X X\), so in every dyad \(I_U\) it is at most \(\epsilon_X U\), since \(U\ge .205 X\) for every intersecting dyad. Both lobes lie in the allowed high window for large X. It follows that
\[
 \left|\frac L{2\pi S}\operatorname{Re}\mathbf E
   \int_{B}\widehat\psi(\tau/X) F_g(\tau)\overline{F_\Theta(\tau)}\,d\tau
 \right|\gg \epsilon_X L                                                     \tag{2}
\]
with either sign available. This disproves a general \(o(1)\) deletion theorem at \(\epsilon_X=1/L\) for this raw P spectrum. The existential set need not depend on the drawn coordinates. The argument does not imply any such obstruction for the E input, which vanishes on primes.

## 3. Why this does not settle the target, and how to center correctly

Subtract the exact term
\[
 B_\phi(\tau)=X^{-2}\sum_{m,m-2\in I}
    g(m)\Theta(m-2)e^{i\tau d_{m,m-2}/X}
\]
from \(F_g\overline{F_\Theta}\). The full integral of this term against \(\widehat\psi(\tau/X)\) is exactly zero by Fourier inversion and \(\psi(d_{m,m-2})=0\). Its low portion and tail also cost \(o(1)\) after normalization because \(\|B_\phi\|_\infty\ll X^{-1}\), \(LT/X=o(1)\) and the kernel has rapid decay. Thus it can be removed before seeking new tests on the high spectrum, but not silently dropped after arbitrary frequency deletion. By (1) the centered spectrum against any of these fixed smooth bands now costs \(O(1/L)\) before normalization, \(O(1)\) afterwards. The latter constant has not been made sufficiently small or of the required sign. It includes the still uncontrolled \(m=n\) term, which is exactly the arithmetic discrepancy at shift 2. A signed breakthrough on that centered statistic, not an estimate on the prime self-intersection, is needed.
