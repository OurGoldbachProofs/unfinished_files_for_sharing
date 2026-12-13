# R57 · The number of hidden factors cannot be independent to better than square-root precision

**Classical lower bound.** Not an application of a shifted-prime dispersion conjecture. Use [sharp.md](sharp.md) §1 with **any** deterministic hidden prime set \(\mathcal M\subset(U,Z]\), not necessarily made of intervals, and put
\[
       \sigma=\sum_{l\in\mathcal M}1/l\longrightarrow\infty,\qquad
       J=\Omega(C(p-h)).
\]
In the comparison let the exterior records \((B',T')\) have any joint distribution, independent of \(J'\sim{\rm Poisson}(\sigma)\). Then
\[
 \liminf_{X\to\infty}\sqrt\sigma\,
 d_{\rm TV}\big((B(p-h),T(p-h),J),(B',T',J')\big)
                             \ \ge\ e^{-3/2}.                       \tag{1}
\]
In particular the error cannot in general have the much smaller size possible for just the **parity** of J. This is dependence due to the information on the *size* of the hidden part; it is not an obstruction to the marginal Poisson approximation.

Choose \(A\ge\log U\) by the equation
\[
             \sum_{l\in\mathcal M}\frac{1-l^{-1/A}}{l}=1.
\]
The continuous left side decreases strictly to zero; at \(\log U\) it is at least \((1-e^{-1})\sigma\). Set \(\omega=1/\sqrt\sigma\) and
\[
  \psi(b,t)=\min\{1,(bt/X)^{1/A}\},\qquad
  f(b,t,j)=(2\psi(b,t)-1)\sin(\omega j-\sigma\sin\omega).
\]
This test takes values in \([-1,1]\). Its comparison mean is exactly zero by the characteristic function of the Poisson distribution. On the actual sample \(\psi(B,T)=C^{-1/A}+O_h(1/A)\) pointwise since \(BTC=p-h\); the minimum does not increase the error. Here \(1/A=o(1/\sqrt\sigma)\) by \(\sigma\ll\ell\).

For \(v=0,1\), Taylor expansion and Bombieri–Vinogradov give uniformly
\[
 \mathbb E\, C^{-v/A}e^{i\omega J}
       =\prod_{l\in\mathcal M}
            \left(1+\frac{e^{i\omega}l^{-v/A}-1}{l-1}\right)
                              +O(L^{-2})
       =\exp\{-v+(\sigma-v)(e^{i\omega}-1)\}+O(L^{-2}).             \tag{2}
\]
Here \(C=C(p-h)\). To verify the first equality apply [sharp.md](sharp.md) §2 with an interpolation variable \(u\in[0,1]\) to the product of \(1+u(e^{i\omega}l^{-v/A}-1)\) over distinct hidden divisors. Each factor has modulus at most one on this segment, so the order-r Taylor remainder to \(u=1\) is bounded by \(2^r\binom{k}{r}\) when there are k distinct hidden divisors. The coefficients on the squarefree moduli are bounded by \(2^r\) up through order r. The same factorial estimate and repeated-prime bound apply. For the second equality take logarithms of the product near 1 factor by factor, with total quadratic and denominator error \(O(1/U)\), then use the defining equation for A.

The imaginary part of (2) after multiplication by \(\exp(-i\sigma\sin\omega)\) is \(O(L^{-2})\) for \(v=0\); for \(v=1\) it is
\[
   -e^{-1+(\sigma-1)(\cos\omega-1)}\sin(\sin\omega)+O(L^{-2})
                    =-\frac{e^{-3/2}+o(1)}{\sqrt\sigma}.
\]
Thus the real-sample mean of f is \(-(2e^{-3/2}+o(1))/\sqrt\sigma\). Divide the absolute difference by two to obtain (1).

**Without specifying the comparison count distribution.** If the count is required merely to be independent of the exterior pair, the same argument gives a lower constant \(e^{-3/2}/2\) in (1). In fact the comparison mean of f has modulus at most the absolute comparison mean of the sine alone. The latter is at most twice the joint TV plus \(O(L^{-2})\), by the \(v=0\) calculation.
