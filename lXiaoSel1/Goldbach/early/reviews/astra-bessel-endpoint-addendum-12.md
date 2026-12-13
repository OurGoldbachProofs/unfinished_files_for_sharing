# Exceptional Bessel endpoint

**PASS, paper proof.** The exceptional-transform hypothesis in the spectral return is discharged. For complex \(\phi(y)=F(y/Y)\), with smooth \(F\) supported on fixed \([a_0,b_0]\subset(0,\infty)\), let \(A_2=\max_{0\le j\le2}\|(t\partial_t)^jF\|_\infty\). Uniformly for \(Y>0\) and \(0\le r\le7/64\),
\[
 |\widehat{\mathcal B}_\phi(ir)|+|\check{\mathcal B}_\phi(ir)|
 \ll_{a_0,b_0} A_2\,\frac{(1+|\log Y|)(1+Y^{-2r})}{1+Y}.
\]
Pascadi's (3.18) gives kernels \(\pi\sin(\pi r)J_{2r}+\pi\cos(\pi r)Y_{2r}\) and \((4/\pi)\cos(\pi r)K_{2r}\). Their limits are \(\pi Y_0\) and \(4K_0/\pi\). Both transforms are even in the spectral parameter. Original definitions

For \(y\le1\), the order derivative of the \(J\)-series is \(O((1+|\log y|)y^{-2r})\) on \([-2r,2r]\). Integrating across this interval cancels the sine denominator. Splitting the \(K\)-integral at \(\log(2/y)\) gives the same bound. For \(y\ge1\), uniformly bounded initial data at 1 and the integrable \(O(y^{-2})\) potential for \(\sqrt y\,g(y)\) give \(g=O(y^{-1/2})\) for \(g=J_{2r},Y_{2r}\). Under \(dy/y\), \(D=y\partial_y\) is formally skew-adjoint and \(D^2\) formally self-adjoint. Two integrations by parts against \(y^{-2}\phi\) give \(O(A_2Y^{-5/2})\) at large scale. The \(K\)-integral decays exponentially there. [Bessel equation, series and connection formula](https://dlmf.nist.gov/10.2) · [Integral for \(K_\nu\)](https://dlmf.nist.gov/10.32.E9)

The countertest uses \(Y\to0,\ r=(\log(1/Y))^{-2}\). A positive bump gives a \(K\)-transform of order at least \(\log(1/Y)\). Its conclusion concerns uniformity over test orders. In the physical application the \(A_2\)'s sum absolutely, and \(Y,Y^{-1}\le x^{O(1)}\) absorbs even the squared logarithm into \(x^\epsilon\). The other spectral estimates, coefficient and range hypotheses retain their separately documented status. [Reviewed proof](../workers/check-uniform-exceptional-bessel-11/parent-answer.md) · [Source contracts](../tasks/spectral-primary-contracts-11.md) · [Spectral return](astra-spectral-milestone-11.md)

Reviewed M78 output SHA-256 \(\mathtt{6b8ec28bdef0a6a1c8dab532f1dee9947f41670329b489d9cc44f03ef6f6b88b}\).
