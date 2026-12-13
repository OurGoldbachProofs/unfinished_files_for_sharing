# R9 | Determinant two: all remaining integer progressions can have power length

**Status and scope.** A paper reduction for the positive, fixed shift 2. It changes the decomposition in [the first integer transfer](lichtman-integer-window.md) rather than adding to its main term. The algebraic starting point is [Lichtman v1, p. 5, (5)](https://hexagonmath.org/pdf/2612.01398v1). Neither finite-field proposition is an assumption. The analytic input at the new step is [Bettin–Chandee, Theorem 1, (1.2)](https://arxiv.org/pdf/1502.00769#page=2), in fact its bilinear specialization. This note proves that a certain part is negligible, **not** the needed estimate on the part that remains.

## 1. Statement and exact split

Let \(X\) tend to infinity through integers, \(L=\log X\), \(I=(X,2X]\),
\(D=\sqrt X\exp(-L^{1/10})\), \(S=2\prod_{p>2}(1-(p-1)^{-2})\).
Fix a nonnegative smooth function V compactly supported in (1,2), with integral one. Define \(B_V=\sum_{m\in I}V(m/X)1_{\mathbb P}(m)1_{\mathbb P}(m+2)\).
With \(n=m+2\), put
\[
 {\cal R}_*=\sum_{\substack{m\in I\\m\ {\rm odd}}} V(m/X)
    \sum_{\substack{d\mid m,\ e\mid n\\d,e>D,\ de>X^{51/50}}}
        \mu(d)\mu(e)\log(d/D)\log(e/D).
\]
Then
\[
                         L^2 B_V=SX+{\cal R}_*+o(X).                   \tag{1}
\]
In (1), \({\cal R}_*\) can be restricted to complete **geometric** intervals of length at least \(X^{1/100}\) in the parametrization of §5, with further error \(o(X)\). Length refers to the underlying integer parameter, before Möbius weights, not to a positive proportion of successful primes or squarefrees.

For \(m>1\) define
\[
 A(m)=\sum_{d\mid m,\ d\le D}\mu(d)\log(D/d),\qquad
 R(m)=-\sum_{d\mid m,\ d>D}\mu(d)\log(d/D).
\]
Exactly \(A+R=\Lambda\), by divisor cancellation. Pointwise
\[
 \Lambda(m)\Lambda(n)=A(m)\Lambda(n)+\Lambda(m)A(n)-A(m)A(n)+R(m)R(n). \tag{2}
\]
Sum (2) over odd m weighted by \(V(m/X)\). The left is \(L^2 B_V+o(X)\) by the two-linear-form upper sieve and the elementary count of higher powers, as in the first transfer. Only odd d,e are used on the right. In a simultaneous divisor condition \((d,e)\mid 2\), so **the only possible gcd here is one**. Both d and e carrying a nonzero Möbius factor are squarefree.

## 2. Three accessible terms give one main term, not three

Each of the first two sums on the right of (2) is \(SX+o(X)\). Use [ordinary Bombieri–Vinogradov](https://arxiv.org/html/2505.00653v2#S1), partial summation and the odd reduced classes \(+2\bmod d\) or \(-2\bmod e\) (meaning reduced classes for the odd moduli, not parity conditions on the residues). The omitted even prime powers contribute \(O(X^{o(1)})\) times log factors. The length D is below every fixed logarithmic cutoff from \(\sqrt X\) for sufficiently large X. In both cases the scalar is
\[
 \sum_{\substack{d\le D\\d\ \mathrm{odd}}}\frac{\mu(d)}{\varphi(d)}
                \log(D/d)=S+o(1),
\]
by the PNT convolution in [§1](lichtman-integer-window.md).

For the double-short part use CRT with the parity condition. Its total is
\[
 \frac X2\sum_{\substack{d,e\le D\ {\rm odd}\\(d,e)=1}}
     \frac{\mu(d)\mu(e)}{de}\log(D/d)\log(D/e)+O_V(D^2L^2)=SX+o(X).      \tag{3}
\]
Indeed the congruences select one class modulo \(2de\), and a sum on that class differs from its integral by \(O_V(1)\). To evaluate the sum in (3) before \(X/2\), its unweighted bivariate Dirichlet series factors as
\[
 \prod_{p>2}(1-p^{-1-s}-p^{-1-t})
       =\frac{C(s,t)}{\zeta(1+s)\zeta(1+t)}.
\]
Here \(C\) has absolutely summable coefficients \(c_{ij}\) even after multiplication by \((ij)^{1/8}\): away from 2 its local factor is \(1-ab/[(1-a)(1-b)]\), \(a=p^{-1-s}, b=p^{-1-t}\). At 2 the factor is \(1/[(1-a)(1-b)]\). Thus \(C(0,0)=4\prod_{p>2}(1-(p-1)^{-2})=2S\). For \(Y\ge1\), \(J(Y)=\sum_{k\le Y}\mu(k)\log(Y/k)/k\) is bounded and tends to one by the classical PNT with its usual logarithmic saving, and set \(J(Y)=0\) for smaller Y. The sum in (3) is \(\sum c_{ij}J(D/i)J(D/j)=2S+o(1)\) by dominated convergence. Thus the net from the first three terms of (2) is \(S+S-S=S\), in units of X.

## 3. Double-long terms with \(de\le X^{51/50}\): the zero frequency

Let \(P=X^{51/50}\). In this part \(D<d,e\le P/D\) and \(D^2<de\le P\). Write \(m=dB_0\). Since d and e are odd and coprime, the parity restriction and \(dB_0\equiv-2\bmod e\) give
\[
 B_0\equiv e-2\bar d\pmod{2e},\quad d\bar d\equiv1\bmod e .
\]
This does not require inverting d modulo a moving even multiple. With \(\mathrm e(x)=\exp(2\pi i x)\), \(\widehat V(t)=\int V(v)\mathrm e(-tv)\,dv\), Poisson summation over that class gives exactly
\[
 \sum_{B_0\equiv e-2\bar d\ (2e)} V(d B_0/X)
 = \frac{X}{2de}\sum_{h\in\mathbb Z}
           (-1)^h\mathrm e(-h\bar d/e)\widehat V(h X/(2de)).            \tag{4}
\]
The zero term summed against the divisor weights is \(o(X)\). To see this uniformly, for \(D\le Y\le P/D,\ k\le 2P/D\) one has
\[
 \sum_{\substack{n\le Y\\(n,k)=1}}\mu(n)\ll_A YL^{-A}
\]
for each fixed A. Convolve \(\mu\) with the indicator of integers u supported on primes dividing k. For \(u\le\sqrt Y\) use the PNT bound at \(Y/u\), with as many extra logarithms as needed to absorb \(\prod_{p\mid k}(1-1/p)^{-1}\ll L\). The larger u cost at most \(Y^{3/4}\prod_{p\mid k}(1-p^{-1/2})^{-1}=Y^{3/4}X^{o(1)}\), since \(\omega(k)\ll L/\log L\). For each d take \(k=2d\) and partially sum over \(D<e\le P/d\) with weight \(\log(e/D)/e\). The outer harmonic d sum and logarithms cost only powers of L. This proves the zero-frequency assertion, without discarding the coprimality condition.

## 4. Nonzero frequencies: a power saving, including the summation in h

Divide d,e into \(O(L^2)\) pairs of dyadic boxes with top ends M,N, cutting out d,e at most D by their individual coefficients. For a box intersecting this range,
\[
   D^2<MN\le4P,\qquad \max(M,N)\le2P/D=X^{.52+o(1)}.
\]
Put \(Y_0=X/(2MN)\). We record explicitly two decouplings needed before using any bilinear estimate.

* **Product cutoff.** For integers de, use the half-integer \(P_*=\lfloor P\rfloor+1/2\). Truncated Perron represents \(1_{de\le P}\) by the integral of \((P_*/(de))^s/s\) on \(\Re s=1/L\), \(|\Im s|\le X^4\) with factor \(1/(2\pi i)\). The error is \(O(P/X^4)\) uniformly here, since \(|\log(P_*/(de))|\gg1/P\) and the real power is bounded. This elementary truncation follows by integrating the oscillatory tails by parts. The absolute cost of the integral is \(O(L)\), and its d,e factors are separate. The truncation error summed even trivially over the box is negligible using the h bound below.
* **Smooth amplitude.** For \(Y=X/(2de)\), the function \(Y\widehat V(hY)\), and its first derivatives in \(\log d,\log e\) and mixed derivative, are \(O_{V,A}(Y_0(1+|h|Y_0)^{-A})\). This follows by the chain rule and Schwartz decay on \(Y_0\le Y\le4Y_0\). Two-dimensional partial summation therefore costs this same factor times a uniform bound for the sums over subrectangles. Crucially
\[
   \sum_{h\ne0}Y_0(1+|h|Y_0)^{-A}=O_A(1).
\]
For \(|h|>X^{.04}\), since \(Y_0\ge X^{-.02}/8\), this sum over the tail is \(O(X^{-10})\) for A large; there the raw count of pairs and logarithmic weights suffice.

On any subrectangle and for fixed \(0<|h|\le X^{.04}\), apply [Bettin–Chandee, Theorem 1 (1.2)](https://arxiv.org/pdf/1502.00769#page=2) with the third variable equal to 1, parameter \(\vartheta=-h\), and the first two variables d,e. After removing a factor \(O(L^2)\) the two coefficient sequences have absolute values at most one; they include oddness, Möbius, independent cutoffs, logarithms, and the separated Perron twists. The coprimality restriction is already in the theorem. The factor \((1+|h|/(MN))^{1/2}\) is bounded. The resulting bound including the two Euclidean norms, up to \(X^{o(1)}\) and an arbitrarily small fixed epsilon in the exponents, is
\[
        (MN)^{17/20}(M+N)^{1/4}+(MN)^{7/8}(M+N)^{1/8}.
\]
The two powers of X are bounded by
\[
      .85(1.02)+.25(.52)=.997,\qquad
      .875(1.02)+.125(.52)=.9575 .
\]
Choose epsilon sufficiently small. The h sum, Perron cost, logarithmic weights and dyadic summation still give \(o(X)\), for example \(O_V(X^{.999})\) for these nonzero frequencies at sufficiently large X. This proves that the whole double-long part with \(de\le P\) has negligible **signed** contribution, not a bound for its absolute mass.

## 5. The unpaid interval family and its exact quantifiers

For \(de>P\) write \(m=B_0d,\ n=Qe\). Then \(B_0,Q\) are odd and coprime, and
\(B_0Q=m(m+2)/(de)<5X^{49/50}\).
For each such row let \(0\le u<Q,\ B_0u\equiv-2\bmod Q,\ v=(B_0u+2)/Q\), using \(u=0,v=2\) for \(Q=1\). Thus \(Qv-B_0u=2\). Parameterize
\[
        d=u+Qj,\quad e=v+B_0j,\quad Qe-B_0d=2.
\]
Take all integers j for which \(d,e>D,\ X<B_0d\le 2X,\ de>P\). These conditions form an interval by positivity and monotonicity. Restrict to one parity of j to make d odd; e will also be odd. The row length is the count **after parity** but before the weights V and \(\mu\). Rows of length below \(X^{1/100}\) cost at most
\[
 O_V\!\left(X^{49/50}L\cdot X^{1/100}L^2\right)=o(X)
\]
by the elementary hyperbola count of index pairs. There is no short-interval distribution hypothesis in this step.

Consequently the only term in (1) not evaluated asymptotically is the aggregate, over the remaining rows, of
\[
  \sum_j V(B_0d/X)\log(d/D)\log(e/D)\,\mu(u+Qj)\mu(v+B_0j).             \tag{5}
\]
For any fixed \(\epsilon>0\), a lower bound \(-(S-\epsilon)X\) for that **aggregate** on an unbounded sequence of scales suffices. It does not follow from the removal of the shorter rows. The row \(B_0=Q=1\) already contains the shifted Möbius product; no claim of uniform cancellation on each row has been made. Unlike individual row estimates, (5) permits averaging over both determinant slopes. This is not a finite-field Frobenius argument and does not require a BV estimate for arbitrary moduli above the square root. A change from unequal same-sign logs to unsigned absolute values would lose the correlation which (1) still needs.
