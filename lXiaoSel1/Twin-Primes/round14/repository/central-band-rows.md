# R14d · Central signed deletion by occupied bands, preserving the entire least-prime row

**Scope.** A paper deduction using the second display of [Hughes v1, Theorem 12](https://arxiv.org/html/2612.15815v1#S1) and [its standard bands in §2](https://arxiv.org/html/2612.15815v1#S2), not a replay of its Lean development or an independent proof of that preprint. It is the prime-side version of the 03 all-band idea. We do **not** feed a central weight of the opposite variable to the Möbius-type input of 03. Other inputs are [our two-label estimate](central-joint-parts.md) and its [Rankin extension](central-joint-rankin.md); the latter uses [R13's Poisson–Bettin–Chandee argument](../../round13/lead/central-odd.md). All deletions below are of real sums at gap two; none is a count of twin primes.

## 1. Claim

Take the smooth weights, odd \(m\in(X,2X]\), \(n=m+2\), \(L=\log X\), \(U=\log L\), \(H=\mathfrak S X/L^2\), \(P=1_{\mathbb P}\), as in [central-odd-rough](../../round13/lead/central-odd-rough.md). Write
\[
 A(j)=\mu^2(j)\sum_{d\mid j}\mu(d)W(L^\eta\log(d/\sqrt j)),\qquad
 R=P-A
\]
and use \(A',R'\) for the independently chosen other profile. Fix \(D\ge4,\ C_*=10^8(1+D)\) and \(Z_*=\exp(L\log U/(C_* U))\). With \(c\ge2,\ 0<\vartheta<1/2,\ 0<\kappa<\min(\vartheta,(1-2\vartheta)/3)\) fixed, take
\[
 w_i=(8c)^{i-1} L^\kappa,\qquad
 \mathcal P_i=\{p\ {\rm prime}:e^{w_i}<p\le e^{cw_i}\},
 \qquad cw_i\le L^\vartheta.
\]
All these primes are below \(Z_*\) eventually. Let \(b_i(j)=\#\{p\in\mathcal P_i:p\mid j\}\), \(\mathcal B(j)=\{i:b_i(j)>0\}\), and \(s(j)=s_{Z_*}(j)\) the complete small part. There is a fixed \(K\ge1\) such that on
\(\mathcal H(j)=\{|\mathcal B(j)|\ge K+1\}\)
the following row cancellation holds. For such j let \(J(j)\) consist of the **second through the (K+1)-st** occupied bands in order of increasing index, and put
\[
 \sigma(j)=\left((b_i(j))_i,\ s(j)\Big/
        \prod_{i\in J(j)}\ \prod_{p\in\mathcal P_i}p^{v_p(j)}\right).
\]
This label knows the exact least prime, since even the first occupied band was left intact. It also knows all prime factors through \(Z_*\) outside the selected bands, and the counts inside them. It does not know the identities of the K groups of erased primes.

For either orientation (shown here on m) we obtain
\[
 \boxed{\displaystyle
 \sum_{\sigma,v}\left|
  \sum_{\substack{m\ {\rm odd},\ \mathcal H(m)\\
                  \sigma(m)=\sigma,\ s(n)=v}}
       V(m/X)R(m)R'(n)\right|\ll_{D}X L^{-D}.}                   \tag{H}
\]
The sum of absolute values is over the labels, **not the individual integers**. A fixed finite collection of additional thresholds \(y\le Z_*\) on the first axis may be built into the construction: discard from the band list every band straddling one of these thresholds (at most a fixed number); use the remaining bands everywhere. Then the label knows \(\omega(s_y(m))\) for each such y. The least-prime row itself does not require this modification.

## 2. Reduction to the real prime side

The labels depend only on the complete small parts. By [the Rankin extension of (AA)](central-joint-rankin.md) the entire double central product costs \(O_D(XL^{-D})\) in (H). On \(\mathcal H(m)\) we have \(P(m)=0\), and \(P(n)\ne0\) requires \(s(n)=1\). Thus only
\[
 \sum_{m\ {\rm odd}} V(m/X)\,A(m)\,1_{\mathcal H(m)}
      \alpha(\sigma(m))\,P(m+2)                                  \tag{1}
\]
needs treatment, for arbitrary complex \(|\alpha|\le1\). In the reverse orientation use the opposite shift and replace \(V(m/X)\) on the first axis by \(V((m-2)/X)\). These have uniformly bounded fixed derivatives in the scaled argument. No second arbitrary weight on the prime side is imposed.

Write \(j=n+\nu,\ \nu=\pm2\), where n now denotes the prime argument. Sum on \(X<n\le2X\) exactly, by compact support. Replace \(P(n)\) by \(\Lambda(n)/\log n\); higher prime powers cost \(O(X^{1/2+o(1)})\) by the divisor bound. Take \(w=L^B\) with B large enough for Theorem 12, and put
\(\Lambda_w(n)=\prod_{p\le w}(1-1/p)^{-1}1_{P^-(n)>w}\).
First we remove \(\Lambda-\Lambda_w\), then evaluate the model separately.

## 3. Heavy reconstruction at the original X

On all the relevant divisors, \(x=\log(d/\sqrt j)\in[-L,L]\) eventually. Multiply \(W(L^\eta x)\) by a smooth cutoff of \(x/L\) equal to 1 there and 0 outside \([-2,2]\). The resulting Fourier transform has \(L^1\)-norm \(O_\eta(1+\log L)\): the function and its first two derivatives have \(L^1\)-norms \(O(L),O(1),O(1+L^\eta)\), respectively, so split frequencies at \(1/L,1+L^\eta\). The smooth compact weight \(V\) times \(1/\log(j-\nu)\) as a function of \(\log(j/X)\) has Fourier norm \(O(1/L)\) by two derivatives. In particular there is **no shift of the x parameter in Theorem 12**, or of any band, during smoothing. It suffices uniformly in real \(s,t\) to use the multiplicative coefficient
\[
 F(j)=1_{j\ {\rm odd}}\mu^2(j)j^{it-is/2}\sum_{d\mid j}\mu(d)d^{is},
 \qquad |F(j)|\le\tau(j).
\]

For a fixed K-set J take \(a\) to be the product of one prime from each of its bands and \(j=ah\). Reconstruct candidate counts \(\widehat b_i=b_i(h)+1_{i\in J}\). Set the multiplier zero unless the occupied indices in \(\widehat b\) have second through (K+1)-st members exactly J. Otherwise evaluate \(\alpha\) on these counts and on \(s(h)\) with all J-band factors deleted, and put
\[
 \xi(p)=p^{it-is/2}(1-p^{is})/2,\qquad
 \Gamma_J(h)=2^K F(h)\alpha(\widehat\sigma)
                 \prod_{i\in J}(1+b_i(h))^{-1}.
\]
Outside integers divisible by the square of a band prime, \(\xi(a)\Gamma_J(h)\), summed over all admissible J and \(ah=j\), equals exactly \(F(j)1_{\mathcal H(j)}\alpha(\sigma(j))\). Indeed the reconstructed counts and label are exact; \((a,h)=1\); the product of reciprocals cancels all choices of the selected primes. This is why the data in \(\alpha\) do not create a nonseparable weight in a. The omitted square exceptions cost less than any inverse log by \(\#\{\text{exceptions}\}\ll X\exp(-L^\kappa)\), Cauchy and fixed divisor moments. For this last bound the absolute total of all reconstructed coefficients at j is at most \(2^K\tau(j)^2\), since a determines J and \(a\mid j\).

Take \(M=D+30\) and invoke Theorem 12 with \(A_0=M+D+20\), obtaining K and B in that order of dependence. Clip \(\Gamma_J\) at \(2^K L^M\) in modulus; the tail implies \(\tau(j)>L^M\), and even using \(\Lambda+\Lambda_w\ll_B L\) it costs
\(O_K(L^{1-M}\sum_{j\le3X}\tau(j)^3)\ll_K XL^{8-M}\).
The theorem's absolute sum over h allows the clipped multiplier without qualification, since \(|\xi(p)|\le1\). There are \(O((1+U)^K)\) sets J. Restoring all norms and the Fourier integrals gives \(O_D(XL^{-D-2})\) against \(\Lambda-\Lambda_w\).

## 4. Model at the same labels

Apply the one-axis vector expansion of [(AA) §2](central-joint-parts.md) with [the Rankin cutoff](central-joint-rankin.md). The replacement error is negligible even against the model, which is \(O_B(U)\). Expand \(1_{P^-(n)>w}\) on odd n by inclusion-exclusion over odd squarefree r composed of primes \(\le w\) with \(\omega(r)\le 10^4(1+D)U\). The omitted exceptional n cost \(O_D(XL^{-1000(1+D)})\) by the same factorial-moment bound, even before using \(\sum_{p\le w}1/p=O_B(1+\log U)\). Cauchy as in (AA) handles the product errors (or first replace this factor against the original A using \(O(\tau(n))\), then use the Rankin error against \(O(\tau(n))\)). The retained r satisfy \(r\le \exp(O_{B,D}(U^2))=X^{o(1)}\).

For given r and modulus k of j the odd CRT has one class modulo \(2kr\) if \((k,r)=1\), none otherwise. The discrepancy from the continuous integral per class is bounded by the supremum plus total variation of the integrand, \(X^{o(1)}\), since the profile is monotone and for each label u the coefficient uses at most \(\tau(u)\) terms. The number of choices \(r,u,k\) is \(\ll X^{1/2+.006+o(1)}\) by that expansion, so this discrepancy is negligible. In the integral use the total-variation zero-mode bound (Z) with \(t_0=r\), summing r with \(1/r\) at cost \(O_B(U)\) and the model normalization \(O_B(U)\). The tail exponent in the Rankin proof is \(-C_*/16+O(1)\), allowing these factors; use \(D+10\) in the ordinary Möbius PNT there. This proves (1) and hence (H).

## 5. Meaning

For the same profiles as R13 one can simultaneously remove (i) the intersection \(s(m)>1,s(n)>1\), by (AA), and (ii) either \(\mathcal H(m)\) or \(\mathcal H(n)\), by (H). The overlaps are already subsets of (i) selected by the small labels. A claim about **all** isolated m with a small factor is not implied: the remaining small label can have many factors bunched into fewer than K+1 occupied bands or outside the band system. Constants K and the lower threshold for X are ineffective here. No lower bound for the surviving signed sum follows from the deletion.
