# R11 | Separate paper-only appendix: deleting two full strips, paying their intersection once

**Not an OpenAI Lean tool.** Conditional here on the uniform estimates of [S. D. Hughes, v1, Theorems 2 and 3](https://arxiv.org/html/2612.15815v1#S1), whose proofs and any underlying formal system have not been replayed here. Other inputs: classical Bombieri-Vinogradov for the Möbius function, for example via [Granville-Shao, Theorem 1.1(b)](https://arxiv.org/pdf/1706.05710#page=2) with the Möbius Siegel-Walfisz theorem and ordinary prime BV; PNT with logarithmic savings. This is a separate test of the recentered weights from [the 007 transfer](../../round10/lead/007-fixed-fibers.md).

## 1. Target

Write \(m\in(X,2X]\) odd, \(n=m+2,\ L=\log X,\ D=\sqrt X\exp(-L^{1/10})\) and
\[
 A'(m)=\sum_{d\mid m,\ d\le D}\mu(d)\log(m/d),\quad R'=\Lambda-A',\quad
 T=\exp(L^{1/64}),\quad C(m)=\sum_{B\mid m,\ B\le T}\mu(m/B)\log B.
\]
The fixed V is smooth, compactly supported in (1,2). In the recentered two-long sum, the **entire union** \(B\le T\) or \(Q\le T\) contributes \(o(X)\) in signed sum. It is not asserted that the absolute row sums over the union are negligible.

Indeed these strips never meet the discarded corner \(de\le X^{1.02}\), since one divisor is at least \(X/T\) and the other exceeds D. Ignoring the negligible short geometric rows is optional. The exact union contribution before deleting any short rows is the weighted sum of
\[
 C(m)R'(n)+R'(m)C(n)-C(m)C(n). \tag{1}
\]
We prove cancellation of these three terms individually. That last term is essential. The common weight \(V(m/X)\) and odd parity are understood.

## 2. All small cofactors at once

Let \(F_U(m)=\sum_{B\mid m,\ B\le U}\mu(m/B)\) for integers \(1\le U\le T\). For a positive integer argument \(r\asymp X\), let
\[
 f_s(r)=\sum_{\substack{B\mid r\\P^+(B)\le T}}\mu(r/B)B^{-s},
 \qquad \Re s=1/\log T.
\]
This multiplicative function has prime-power values \(p^{-js}-p^{-(j-1)s}\) for \(p\le T,\ j\ge1\), and \(\mu(p^j)\) for \(p>T\). Thus \(|f_s(r)|\le2^{\omega_T(r)}\), where \(\omega_T\) counts distinct prime divisors up to T. The convention at 1 is the empty product. Define the odd-supported variant by setting every value at a positive power of 2 to 0. For clarity, put odd support on each function below.

Truncated Perron at \(U+1/2\), height \(T^4\), represents the odd-supported \(F_U(r)\) as the integral of \(f_s(r)(U+1/2)^s/(2\pi i s)\), with error \(O(\tau(r)T^{-3})\). Indeed the distance of \(\log((U+1/2)/B)\) from zero is at least a constant times \(1/T\); all B on the desired side are automatically T-smooth. The absolute integration cost is \(O(\log T)\). Writing \(\log B=\log T-\int_B^T du/u\) then represents the odd-supported C by a superposition of the functions \(f_s\) with total absolute coefficient mass \(O((\log T)^2)\), error \(O(\tau(r)(\log T)T^{-3})\). Endpoint flooring in \(F_{\lfloor u\rfloor}\) is harmless. These errors cost \(o(X)\) in (1) by \(\sum_{r\le3X}\tau(r)^2\ll XL^3\) and Cauchy; in particular \(|C|\le\tau\log T\) also controls the represented function plus error.

To fit the unit-disc hypotheses multiply \(f_s\) by \(z^{\omega_T}\) with \(|z|=1/2\). These are 1-bounded multiplicative functions, equal to \(-1\) on all primes \(p>T\). Choose
\[
 J=\lfloor \tfrac12\log L\rfloor,\qquad \kappa=\tfrac12\log 2.
\]
By extracting the coefficients of degrees \(0,\ldots,J\) on this circle, \(f_s1_{\omega_T\le J}\) is a superposition of the bounded inputs with total variation \(\le 2^{J+1}\ll L^\kappa\). Use independent circles for the two factors. This is a statement about linear combinations of functions, not an invitation to apply a multiplicative estimate to the truncated mask itself.

We record the error from the omitted degrees. For any fixed \(z_0\ge1\),
\[
 \sum_{r\le3X}z_0^{\omega_T(r)}\ll_{z_0} X(\log T)^{z_0-1}
\]
by expanding the nonnegative divisor product and Mertens. Thus on a pair \(m,n\), the mass of \(|f_s(m) f_{s'}(n)|\) lost by either mask is
\[
 \ll X\,2^{-J}(\log T)^{15},
\]
by bounding with \(2^{-J}4^{\omega_T(m)}4^{\omega_T(n)}\) up to a constant and using Cauchy. No independence of m and n is used.

For the shifted-prime comparison with \(w=L^{B_0+1}\), the model \(\Lambda_w(n)=\prod_{p\le w}(1-1/p)^{-1}1_{(n,\prod_{p\le w}p)=1}\) is \(O(\log L)\). Hence the model-side tail costs \(O(X2^{-J}(\log T)^3\log L)\). On the actual prime side,
\[
 \sum_{m\asymp X,\ m\pm2\ {\rm prime}}\log(m\pm2)\,4^{\omega_T(m)}
 \ll X(\log T)^3.
\]
To check this, expand in squarefree \(d\mid m\) supported on primes up to T with coefficients \(3^{\omega(d)}\). Only odd d occur when \(m\pm2\) is a large prime. For \(d\le\sqrt X\) the prime count in the reduced class \(\pm2\bmod d\) is \(O(X/(\varphi(d)L))\) by Brun-Titchmarsh. Sum the Euler product. The larger d cost
\[
 \ll XL e^{-L/(2\log T)}\prod_{p\le T}(1+3p^{-1+1/\log T}),
\]
by counting multiples and Rankin's inequality; the product is at most a fixed power of \(\log T\). The prime tail is therefore \(O(X2^{-J}(\log T)^3)\). All these estimates allow bounded V and arbitrary subintervals on this scale.

## 3. Two precise uses of Hughes

Take \(\eta=1/32\). For every bounded input on the circles, the two affine forms \(m,m+2\) of Hughes Theorem 2 have determinant 2, and both functions are \(-1\) at all primes above \(\exp((\log x)^{1-\eta})\) for all prefix endpoints \(x\asymp X\). Hughes Theorem 3 takes \((\mathfrak a,\nu)=(1,-2)\) or \((1,+2)\). Its \(B_0\) is absolute and may be enlarged, so our fixed w works at every such endpoint for large X. Partial summation permits V. Contributions of nonprime powers in \(\Lambda\) are \(O(X^{1/2+o(1)})\) against C by the pointwise divisor bound.

The intersection, including all the integral costs above, is bounded by
\[
 \left|\sum V C(m)C(n)\right|
 \ll X(\log T)^4\{ L^{-1+1/32+2\kappa}+L^{-\kappa}(\log T)^{15}\}+o(X)
 =o(X).
\]
Indeed \(-1+1/32+2\kappa+4/64<0\) and \(-\kappa+19/64<0\). Likewise
\[
 \left|\sum V C(m)(\Lambda(n)-\Lambda_w(n))\right|
 \ll X(\log T)^2\{ L^{-1/2+1/32+\kappa}+L^{-\kappa}(\log T)^3\log L\}
 +o(X)=o(X).
\]
The swapped orientation is identical. Neither result needs a uniform theorem on a growing affine slope: the shift is fixed and it is the **test function** that varies.

## 4. The small-prime model and both short cross terms

For any odd B up to T, write \(m=Bd\). Then \(d\asymp Y=X/B\), and
\[
 2D\ll_A \sqrt{Y}(\log Y)^{-A}
\]
for every fixed A, by \(1/64<1/10\). Uniformly in this range, for any fixed \(A>0\),
\[
 \sum_{q\le 2D}\max_{(a,q)=1}
 \left|\sum_{\substack{d\in I_Y\\d\equiv a\ (q)}}\mu(d)\right|\ll_A Y L^{-A}, \tag{2}
\]
where either endpoint of \(I_Y\) is comparable to Y. Here the large-scale threshold is independent of B. Apply Möbius BV to each prefix; the principal term is also negligible by the coprime PNT convolution of R9, summing \(1/\varphi(q)\ll\) in total \(O(L)\). Because (2) is uniform for a common interval, it also permits partial summation with the **same** smooth profile for all moduli. When \(\log((Bd+2)/e)\) occurs, first split off \(-\log e\). No supremum over different endpoints per modulus is needed.

For \(A'(Bd+2)\), the odd e with \(e\le D\) and \(e\mid Bd+2\) require \((B,e)=1\); the odd d are in one reduced class modulo \(2e\). Apply (2) and absorb logarithms. The same proof works for \(Bd-2\). For the model instead, Bonferroni-truncate the small-prime exclusion at \(\lfloor\log L\rfloor\) factors. Each retained modulus \(e\le w^{\log L+1}\) is below D; 2 is automatic by parity and the remaining congruences are just as before. Coefficients are bounded before normalizing by \(O(\log L)\). The next-level error after absolute values costs at most
\[
 O\left((\log L)\left[Y\frac{(\sum_{p\le w}1/p)^k}{k!}+w^k\right]\right)
 \ll_A YL^{-A},\qquad k=\lfloor\log L\rfloor+1,
\]
since \(\sum_{p\le w}1/p=O(\log\log L)\) and \(w^k=X^{o(1)}\). This step does not require cancellation of Möbius at the truncation boundary.

Finally sum over B with weight \(\log B\): \(\sum_{B\le T}\log B/B=O((\log T)^2)\). Thus both model sums and both short cross terms are \(o(X)\). Together with section 3 this proves the strip assertion (1), under the cited inputs.

**Unresolved.** The family now still contains rows with both cofactors greater than \(e^{L^{1/64}}\) and \(BQ<5X^{.98}\); no assertion about their combined sign follows. The estimated strip is much wider than a fixed rectangle, yet it remains subpower. This is an independent representation and is not to be added to a rough-sieve deficit, a spectral threshold or a different cutoff decomposition.
