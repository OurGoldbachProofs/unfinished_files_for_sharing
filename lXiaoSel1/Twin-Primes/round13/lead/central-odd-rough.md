# R13b · Shrinking the transition and excluding small factors on both endpoints

This is a paper corollary of [the central odd weight](central-odd.md), with the same Hua (1989, GL-T0022, pp.1–2) and Pan (1982, GL-A0036, pp.555–560) starting points. No shifted-prime assertion is attributed to either. The additional input is BFI's **absolute** dyadic estimate as stated in [Maynard I, Thm A p.4](https://arxiv.org/pdf/2006.06572#page=4), in addition to [BFI I p.250](https://doi.org/10.1007/BF02399204) and [Bettin–Chandee Thm 1](https://arxiv.org/pdf/1502.00769#page=2). See [the exact parameter ledger](../../round09/literature/integer-short-cap.md); the cited dyadic estimate uses an implied constant depending on fixed a, not on the dyadic excess exponent. We do not assume a different maximal endpoint for each modulus.

## 1. Claim

Use the notation of [R13a §1](central-odd.md). Fix
\[
 0<\gamma<1/3,\qquad \eta\ge0,\qquad 3\gamma+\eta<1,\qquad
 z=\exp(L^\gamma),\quad c_X=cL^{-\eta},\quad W_X(x)=W(L^\eta x).
\]
Independent choices on the two axes are allowed. The same relation holds:
\[
 B_V =
 \sum_{\substack{m\in I,\ m\in\mathcal O_{c_X},\ P^-(m)>z\\
            n=m+2\in\mathcal O_{c'_X},\ P^-(n)>z'}}
 V(m/X) A_{W_X}(m)A_{W'_X}(n)+o(H).                         \tag{1}
\]
Thus, for example, both least factors can be required to exceed \(\exp(L^{1/4})\) while both greatest factors are below \(\sqrt j\exp(c L^{-1/5})\). The even-order vanishing and negative three-prime sign remain pointwise exact. The example \(663,665\) of the base note illustrates the local signs only, not survival of a growing presieve. A strict greatest-factor ceiling \(\sqrt j\), a fixed-power lower cutoff, and a positive lower bound for the signed sum are not asserted.

## 2. Unique splitting of the modulus

Set \(C(j)=1_{P^-(j)>z}A_{W_X}(j)\). On such rough j the condition of being squarefree may be dropped with exceptional support
\(O(\sum_{z<p\le\sqrt{3X}}3X/p^2)=O(X/z)\).
Only rough d occur in the divisor expansion there. Replace the rough indicator by
\[
 \sum_{\substack{r\mid j,\ P^+(r)\le z\\\omega(r)\le K}}\mu(r),
 \qquad K=\lceil 10^4\log L\rceil
\]
(including 1), **retaining** \(P^-(d)>z\) in the divisor sum. It is exact unless j has at least \(K+1\) distinct small prime factors. Their union bound costs
\[
 3X\frac{(\sum_{p\le z}1/p)^{K+1}}{(K+1)!}\ll XL^{-2000}
\]
by Mertens. Both weights are bounded by \(\tau(j)\), since every \(k=dr\) uniquely determines r and d. For products at the two endpoints Cauchy and \(\sum_{j\le3X}\tau(j)^4\ll XL^{15}\) make both exceptional sets negligible at \(o(H)\). These estimates also cover mixed terms with a prime on the other side.

Only odd m are needed and hence only odd moduli. The truncated weight is \(\sum_{k\mid j}a_k(j)\), where
\[
  a_k(j)=\mu(r)\mu(d)W_X(\log(d/\sqrt j)),\quad
  k=rd,\quad P^+(r)\le z<P^-(d),\quad\omega(r)\le K .
\]
Take zero otherwise, with the natural conventions for 1. All nonzero moduli are squarefree, \(k\ll\sqrt X\exp(KL^\gamma)\), and \(|a_k|\le1\). The j-dependent part has every fixed-order logarithmic derivative of order b bounded by \(O_b(L^{b\eta})\).

## 3. Main-term cancellation

For \(g(k)=1/k\) or \(1/\varphi(k)\), uniformly in \(j\asymp X,\ t_0\le X^3\),
\[
 \sum_{k\ \mathrm{odd},\ (k,t_0)=1}a_k(j)g(k)\ll_A L^{-A}
                                                                  \tag{2}
\]
for each fixed A. Indeed, fix r and factor the d-series as in [R13a (3)](central-odd.md), excluding primes \(p\le z\) and primes dividing \(t_0\). After factoring out \(1/\zeta(1+s)\), the correction coefficients b(t) satisfy
\[
 \sum_t |b(t)|t^{1/\log z}\ll L^{O(1)}.
\]
For the small excluded primes this follows from the geometric factors with ratio \(p^{-1+1/\log z}\) and \(\sum_{p\le z}1/p=O(\log L)\). The remaining excluded primes cost \(\exp(O(L/z))\) since there are \(O(L)\) and the ratio decreases in p. All unexcluded factors are absolutely summable with a \(1/4\) moment. Thus \(t>X^{1/8}\) costs \(L^{O(1)}\exp(-L^{1-\gamma}/8)\), also allowing the trivial remaining harmonic sum. For smaller t apply the Möbius PNT with arbitrary logarithmic savings at the moving cutoff \(\sqrt j/t\gg X^{1/3}\); total variation of the monotone cutoff is at most one, regardless of its transition width. Finally \(\sum_r|\mu(r)|g(r)\le\prod_{p\le z}(1+g(p))\ll L^{O(1)}\). This gives (2).

## 4. The two one-prime terms and the double term

At a common \(x\in[X,2X+2]\) apply BFI I up to \(2\sqrt X\). Above this take dyadic \(Q_j=2^{j+1}\sqrt X\), \(0\le j\le J=O(1+K L^\gamma)\), so the excess exponent \(\delta_j=\log(Q_j/\sqrt x)/\log x\) is positive and \(O((1+j)/L)\). At each of the fixed residues \(a=\pm2\), Theorem A gives per dyad
\[
 \sum_{q\sim Q_j,\ (q,a)=1}
 \left|\pi(x;q,a)-\operatorname{li}(x)/\varphi(q)\right|
 \ll_a X L^{-3}((1+j)^2+(\log L)^{O(1)}).
\]
We replaced \(\pi(x)\) by \(\operatorname{li}(x)\) with arbitrary log savings using the PNT. Summing, integrating by parts at **common** endpoints, using the pointwise derivative bound from §2 before integration, costs
\[
 O(XL^{-3+\eta+3\gamma+o(1)})=o(H).
\]
The main integrals vanish at the same precision by (2). This handles \(C(m)P(n)\) and \(P(m)C'(n)\) separately.

For \(C(m)C'(n)\) apply [R13a §4](central-odd.md) unchanged apart from the following bounds. The Poisson zero mode uses (2) with the opposite modulus fixed and \(\sum |a_k|/k\ll L\). On the nonzero modes, any fixed number of derivatives costs a fixed power of L upon Fourier separation in \(m/X\). The dyadic scales \(M,N\le X^{1/2+o(1)}\) still obey \(MN\le X^{1+o(1)}\). Thus the h-sum using smooth decay, including the discarded \(MN<X^{.99}\) and \(|h|>X^{.02}\) ranges, has the same power savings by Bettin–Chandee (main exponent .975 before epsilon). The congruence is still odd and \((k,l)=1\); the sign in Poisson is \((-1)^he(-h\bar k/l)\). No dependence upon the opposite modulus enters a Fourier coefficient. Therefore this term too is \(o(H)\).

Expanding \((P-C)(m)(P-C')(n)\) proves (1), since C is one on the primes in question. This same proof allows an independent unpresieved endpoint from R13a, retaining that endpoint's square-removal procedure and the present shrinking-transition derivative bound if \(\eta<1\).

## 5. What has been eliminated

Keep the two cutoffs \(W_X,W'_X\) fixed while varying z independently between permitted scales. Differences of (1) are genuine **signed** estimates \(o(H)\) for strips of least factors on one endpoint; rectangular differences give the same for both strips. They are not estimates on the corresponding unsigned sums or lower bounds on the positive summands. The change in the exact support is useful, but it does not remove the sign obstruction at fixed prime-factor scale.
