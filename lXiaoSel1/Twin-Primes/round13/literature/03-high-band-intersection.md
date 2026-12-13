# R13 | The 03 signed estimate pays an arbitrary separable intersection

**Paper transfer, conditional on the quoted manuscript estimate; not Lean.** Pin [OurGoldbachProofs/anon-manuscript ffde79a, 03 §3 (T)](https://github.com/OurGoldbachProofs/anon-manuscript/blob/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/03-polylog-short-interval-elliott/paper/main.tex#L310-L346), [parameters, lines 86–129](https://github.com/OurGoldbachProofs/anon-manuscript/blob/ffde79a89b96c8f37aa0bcf49f5bcbf573722112/03-polylog-short-interval-elliott/paper/main.tex#L86-L129). The multiplicity step is adapted from [Hughes v1, §2 Lemma 14](https://arxiv.org/html/2612.15815v1#S2). The statement below, with variable divisor coefficients, is a deduction, not the published statement. The role in the two-long decomposition is explained in [the companion](03-extended-strip.md).

## Claim

Let \(L=\log X,\ 0<a<1/6,\ 1\le T\le \exp(C L^a)\) for a fixed C, and let the complex coefficients satisfy \(|\alpha_B|,|\beta_Q|\le1\). Set
\[
 C_\alpha(m)=\sum_{\substack{B\mid m\\ B\le T}}\alpha_B\log B\,\mu(m/B)
\]
on odd positive integers and zero otherwise; use the analogous \(C_\beta\). For any \(\eta>0\), uniformly for every interval \(I\subset (X,2X]\),
\[
 \left|\sum_{m\in I}C_\alpha(m)C_\beta(m+2)\right|
 \ll_{\eta,a,C} X L^{-1+6a+\eta}. \tag{I}
\]
The two coefficients may be selected separately, including signs or different cutoffs. **Not** a bound after inserting a joint coefficient \(\gamma_{B,Q}\), an extra arbitrary weight on m, or a fixed-power roughness mask. Fixed smooth profiles follow by partial summation.

## High bands, with no new uniformity assumption

Take the manuscript parameters \(\vartheta=1/2-\epsilon/8,\ \delta=1/2,\ 0<\kappa<\min(a,\delta,\epsilon/16,(1-2\vartheta)/3)\), and c large fixed satisfying its line 124 constraint. From the full list \(w_i=(8c)^{i-1}L^\kappa,\ cw_i\le L^\vartheta,\ \mathcal P_i=(e^{w_i},e^{cw_i}]\cap\mathbb P\) **retain only** \(w_i>(1+C)L^a\). These are selections out of the allowed bands, not a change to their start. All retained primes exceed T. Choose \(\epsilon\) small then c large so that
\[
 \gamma=(\vartheta-a)\frac{\log c}{\log(8c)}>1/2-a-\eta/4 .
\]
The retained bands have total prime harmonic mass \(\gamma\log L+O(1)\) by Mertens and the geometric spacing. Removing any bounded number changes this by \(O(1)\). They are below \(Z=\exp(L^{1-\kappa})\).

For (T) choose \(A=60,\ B_{\rm shift}=1\), and use its fixed K; there are eventually more than K retained bands. Let H denote occupation of at least K distinct retained bands, E its complement. With \(n=m+2\) split
\[
 1=H(n)+E(n)H(m)+E(n)E(m).
\]
For \(H(n)\), take \(G(m)=C_\alpha(m)\) before normalization. Indeed \(m=s(m)r(m)\), with s the full Z-smooth part, gives \(C_\alpha(m)=C_\alpha(s(m))\mu(r(m))\), as every eligible B divides s. The odd support is also determined by s. For \(E(n)H(m)\) switch the variables, using shift \(-2\), \(G(n)=C_\beta(n)E(n)\), still of this form. The shifted intervals lie in the domain of (T).

For each K-set J of retained bands choose \(\xi_p=-1\) on its primes. Write \(\omega_i(t)\) for the number of distinct prime divisors in band i. Let \(J^-\) consist of retained indices \(i<\max J\) outside J. For the first orientation set
\[
 \Gamma_J(t)=
 C_\beta(t)\,1_{\omega_i(t)=0\ (i\in J^-)}
 \prod_{i\in J}(1+\omega_i(t))^{-1}.
\]
If no retained prime square divides n, writing \(u\mid n\) as one prime from each selected band gives \(C_\beta(n)=\mu(u)C_\beta(n/u)\), since \((u,n/u)=1\) and all \(Q\le T\) are coprime to u. Thus
\[
 C_\beta(n)H(n)=\sum_J\sum_{ut=n,\ u\in A_J}\xi(u)\Gamma_J(t).
\]
Only the first K occupied bands contribute. Their choices have multiplicity \(\prod_{i\in J}\omega_i(n)\), exactly canceled by the denominator. For example, with two selected bands holding two primes and one prime respectively, the two admissible u each recover half of \(C_\beta(n)\). Using a single arbitrary representative without the denominator would not respect the required factorization. The reversed orientation uses \(\alpha\) in place of \(\beta\).

## Clipping and the exceptional set

Clip \(G_0\) and \(\Gamma_J\) radially at \(L^{20}\), and divide each by \(L^{20}\) for (T). Off the exceptional set, the terms at each n have common phase, hence after summing the reconstruction error is at most \(|C_\beta(n)|1_{|C_\beta(n)|>L^{20}}\). The same applies to G (when \(\mu(r)=0\) there is nothing to estimate). As \(|C_\beta(n)|\le L\tau(n)\) for large X, a lost tail on m is bounded by
\[
 L^{2-19}\sum_{m\asymp X}\tau(m)^2\tau(m+2)\ll X L^{-8}
\]
using Cauchy and \(\sum_{r\le 3X}\tau(r)^j\ll_j XL^{2^j-1}\); likewise for n. A retained square on either side costs \(O(X e^{-(1+C)L^a})\) exceptional integers. Even summing all clipped reconstructions, the number of possible u is at most \(\tau(n)\), each with \(|C_\beta(t)|\le L\tau(n)\); Cauchy with the same fixed divisor moments makes this contribution smaller than \(X L^{-A'}\) for every fixed \(A'\). Each normalized application of (T) costs \(X L^{-60}\); restoring both factors and summing \(O((1+\log L)^K)\) selections still saves more than \(L^8\). This proves negligibility of the two heavy terms.

## The double miss

Drop both Möbius signs absolutely and sum over odd \(B,Q\le T\). The congruences \(m\equiv0\pmod B,\ m+2\equiv0\pmod Q\) require \((B,Q)=1\), hence give one class modulo \(2BQ\) with parity included. Omit at most \(2K-2\) occupied bands, over at most \(O((1+\log L)^{2K})\) choices. On the remaining primes p, all coprime to \(2BQ\), avoid the two distinct residues 0 and \(-2\) modulo p. For each choice, even Bonferroni through the least even \(k\ge100\log L\) bounds this count by
\[
 \frac{|I|}{2BQ}\left(\prod_p(1-2/p)+
              \frac{(2\sum_p1/p)^{k+1}}{(k+1)!}\right)
       +O\left(\sum_{d\le \exp(kL^\vartheta)}2^{\omega(d)}\right).
\]
The factorial error is \(O(L^{-20})\); the additive CRT remainder is \(X^{o(1)}\) even after all choices and all B,Q. The product is \(O(L^{-2\gamma})\). Summing with the two logarithms costs \(O((1+\log T)^4)\) in the main term. Hence the total is \(O(X L^{4a-2\gamma+o(1)})\), as required. At \(a=1/10\) the exponent is \(-2/5+\eta\), purely for the signed intersection. It must still be subtracted once from the sum of two strips.
