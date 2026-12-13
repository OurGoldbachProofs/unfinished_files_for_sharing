# Rough-slot Siegel–Walfisz estimate and the principal variance

**PASS at paper level.** For either specified rough slot, the full principal term satisfies
\[
0\le P\ll_A \frac{VU^2}{Y(\log x)^A}\qquad(A>0).
\]
The constant is uniform in the allowed moving shift. Here \(x=UV\), \(U,V\ge x^\delta\), \(\ell=qd\asymp Y=QD\), \(\ell\le8Y\), \(Y\le Ux^{-\delta}\), \(r,s\sim R\), and \(YR\le x^{1-\delta}\). The shift and the supported coprimality filters are those of the frozen definition of \(P\).

## The two rough coefficients

Take any subinterval \(I\subset[U,2U]\), \(x^{2\zeta}\le U\le x^{1/3+\zeta/2}\), and \(x^{1/(\log\log x)^3}\le z\le x^{2/(\log\log x)^3}\). The fixed, modulus-independent coefficient is \(e(n)1_I(n)1_{P^-(n)>z}g(n)n^{it}\), with \(e=1\) or \(\mu\), \(|g|\le1\), and \(\operatorname{Var}(g)+|t|\le C(\log x)^J\) for fixed \(C,J,\zeta>0\).

For \(h=2\lfloor(\log\log x)^2\rfloor\), the absolute Brun error is bounded by the count of \((h+1)\)-prime divisors. Their products are below \(U^{1/4}\), so the interval endpoint costs at most another \(U/d\) per divisor. The factorial bound saves every fixed log power. For \(e=\mu\), convolution over all powers of the primes of \(\ell\) is exact because \(\sum_{i=0}^a\mu(p^i)=0\) for \(a\ge1\). At \(V_\ell=U/\ell\) the discarded \(w>V_\ell^{1/4}\) cost \(O(V_\ell^{7/8}\tau(\ell)^2)\) by Rankin with Euler factors \((1-p^{-1/2})^{-1}\). Summation costs \(O(U^{29/32}\log^3(2U))\).

The retained scale \(U/(\ell w)>U^{9/16}\) permits partial summation on every subinterval. Rescaling preserves the bound on variation. For \(e=\mu\), the uniform circle estimate and the progression indicator's Fourier coefficient norm \(1\) apply to each reduced class. The normalized coprime mean averages these classes. The total reciprocal weight is at most \(\prod_{p\le z}(1-1/p)^{-1}\ll\log x\). For \(e=1\), direct progression counts have endpoint error \(O(1)\) before partial summation. Noninvertible rescalings give zero in both tests. Inserting \((n,k)=1\) costs at most \(2(U/z+1)\omega(k)\). Thus the required SW discrepancy is \(O_B(U\tau(k)(\log x)^{-B})\) for every \(q,k\ge1\) and every reduced class, with \(C_0=1\) independent of \(B\). The Möbius constant may be ineffective. [Green and Tao, Theorem 1.1](https://arxiv.org/pdf/0807.1736v4)

## From SW to the full principal term

Filtering by \(r\) costs \(\tau(r)^{C_0}\) by using \(\operatorname{lcm}(k,r)\). Reduced-class Parseval removes conductor \(1\). At \(\ell=fk\) the induced character retains \(1_{(n,k)=1}\), including when \((f,k)>1\). For \(f>(\log x)^b\), apply the primitive large sieve at fixed \(k,r\) on blocks starting at \(F=(\log x)^b\). Summing \(U(U/F+F)/\phi(k)\) gives \(O(U^2(\log x)^{2-b}+UY)\). Small conductors cost \(\phi(f)^3/\phi(fk)\le\phi(f)^2/\phi(k)\) before summation. For unweighted saving \(K\), take \(b=K+3\), then \(2B\ge3b+M+K+1\), where \(\sum_{k\le T}\tau(k)^{2C_0}/\phi(k)\ll\log^M(2T)\). The power gap \(Y/U\le x^{-\delta}\) absorbs \(UY\). [Kedlaya, Theorem 18.2](https://kskedlaya.org/ant/chapter-18.html)

For \(\mathcal V_{r,\ell}=\sum_b^*|D_{r,\ell}(b)|^2\), elementary interval counts give \(\mathcal V_{r,\ell}\ll U^2/\ell\). Cauchy and fixed divisor moments restore any fixed \(\tau(\ell)^w\) at arbitrary log saving by choosing \(K\) sufficiently large. Averaging the products of \(1_{(v,\ell r)=1}/\phi(\ell r)\) over a common period gives exactly \(c_\ell(r,s)\), hence a nonnegative Gram form on the full \(r,s\) support. Moreover \(\phi(\ell)c_\ell(r,s)\le1/(\ell\phi(r)\phi(s))\). Cauchy with \(|\eta_d(r)|\le\tau(dr)^{b_0}\) costs \(\tau(d)^{2b_0}\log^{O(1)}x/(R\ell)\) times \(\sum_{r\sim R}\mathcal V_{r,\ell}\). Summing \(qd=\ell\) gives \(w=2b_0+1\). The last \(r\)-average absorbs \(\tau(r)^{2C_0}\) and all fixed log losses. Nonnegative \(\psi\) and \(h_0\) preserve the sign.

**Scope.** This establishes the two rough SW inputs and the principal variance bound from standard circle, sieve and divisor estimates. The other dispersion terms and the positive Goldbach lower bound remain open in this review. The independent Lean result concerns prime extraction only. All ten frozen SHA-256 entries matched. Batch evidence manifest
