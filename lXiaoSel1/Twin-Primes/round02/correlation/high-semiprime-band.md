# R2. Rough semiprimes with smaller factor above X^(1/3): a two-factor application

Paper transfer for independent audit. Use the prime count, not the Mangoldt sum, and \(H=\mathfrak S_2 X/\log^2 X\), \(L=\log X\) throughout. No assertion of priority or an improvement to the overall twin-prime problem. This is independent of the three-factor low-q implementation by the repository seat.

## Claim

Let \(B_2(s,t)\) count primes \(q\le r\) with \(X^s<q\le X^t\), \(X<qr\le2X\), **and** \(qr+2\) prime. Include the upper sliver \(\sqrt X<q\le\sqrt{2X}\) when \(t=1/2\). For \(1/3\le s<t\le1/2\) define
\[
 \Theta(u)=\min(1-u,(2+3u)/5).
\]
Then
\[
 \limsup_{X\to\infty} B_2(s,t)/H
 \le \int_s^t\frac{2\,du}{\Theta(u)u(1-u)}. \tag{1}
\]
This includes a fixed positive-width region, not merely a shrinking endpoint. A square is labelled once by \(q=r\); ignoring all squares for the bound would cost only \(O(\sqrt X)=o(H)\).

## Proof

First fix \(t<1/2\). Work on a shorter exponent block \([s',t']\subseteq[s,t]\). Take \(1/2<\theta<\min_{[s',t']}\Theta\), \(D=X^\theta,\ z=D^{1/2}\). Project to disjoint rectangular boxes on the q and r axes of relative width \(L^{-4}\), covering the product interval from outside. The two scales N (q) and M (r) satisfy \(MN\asymp X\). Every product has a unique ordered prime label outside the diagonal, since \(q<X^{1/2-\delta}\) for fixed \(\delta>0\), \(r\gg X^{1/2+\delta}\). The total mass in the outer boxes is
\[
 \left(\int_{s'}^{t'}\frac{du}{u(1-u)}+o(1)\right)\frac XL
\]
by PNT on r, then prime harmonic measure on q. The product boundary discrepancy alone costs \(O(XL^{-4}+1)\) integers per endpoint in the union. Prime pairs on the outer boxes are an upper bound for the original count; no estimate on primes in each short box separately is needed.

In a box, sieve \(qr+2\) by odd primes below z. For \(d\mid P(z)\) odd, the desired reduced residue for \(qr\) is **−2** and both factors exceed z since \(\theta/2\le5/16<1/3\). Thus \((qr,d)=1\) is exact, not an independence assumption, and the principal mass for a box of size Z is exactly \(Z/\varphi(d)\). At 2 there is no exclusion. The corresponding sieve product is \((\mathfrak S_2+o(1))e^{-\gamma}/\log z\). With \(s_{\rm sieve}=2,F(2)=e^\gamma\), the upper linear sieve with well-factorable remainder gives
\[
 \#\{(q,r)\text{ in box}:qr+2\text{ prime}\}
 \le (2/\theta+O(\eta)+o(1))\,\mathfrak S_2 Z/L+\text{signed remainder}.
\]
Use [Lichtman, arXiv:2109.02851, Theorem 2.10, (2.3)–(2.5)](https://arxiv.org/pdf/2109.02851#page=8) with fixed small \(\eta\), which gives a fixed number depending on \(\eta\) of well-factorable sequences of level D for this remainder. The density condition follows by Mertens as in [the sieve seat's BV/BFI check](../sieve/r2-bfi.md). We do **not** assume the elementary Rosser coefficients themselves are universally factorable.

For a well-factorable summand use the split
\[
 Q_1=NX^{-2\epsilon},\qquad Q_2=D/Q_1,\qquad Q_3=1.
\]
The third factor is the unit mass at 1, not a primality condition. Dyadic subranges of the first two factors are allowed; constants in dyadic endpoint conventions are absorbed by the slack below. For \(u=\log N/L\) the exponents of \(N^2Q_2Q_3^2,N^2Q_2^5Q_3^2\) are respectively
\[
 u+\theta+2\epsilon,\quad 5\theta-3u+10\epsilon .
\]
By the strict choice of \(\theta\) and sufficiently small fixed \(\epsilon>0\), these are \(<1-15\epsilon,\ <2-40\epsilon\) uniformly (a box may change u by \(O(1/L)\)). Hence [Pascadi v2, Definition 4.3 and Proposition 4.4, (4.15)](https://arxiv.org/html/2505.00653v2#S4) applies to each rectangular box and each dyadic factor split, with fixed residue −2. The q sequence is a 1-bounded prime interval in \(q\sim N\), hence is supported on \(P^-(q)\ge X^{1/(\log\log X)^3}\). It satisfies that definition of SW: small moduli by the prime SW theorem at both endpoints, large moduli by trivial progression length and the reciprocal totient bound, and suppressing primes dividing an auxiliary integer d costs at most \(\tau(d)\). The r sequence is 1-bounded. The result is \(O_A(X/L^A)\) for every fixed A; the O(polylog) summation over boxes and dyadic splits is absorbed by choosing A sufficiently large.

For clarity, if an individual sieve summand needs restriction to \(d\mid P(z)\), suppress primes \(\ge z\) and 2 by completely multiplicative masks. To impose squarefreeness expand \(\mu^2(d)=\sum_{h^2\mid d}\mu(h)\). For \(h>L^K\) the crude progression discrepancy \(O(XL/d)\), valid for \(d\le D<X\) by unique product labels, gives \(O(XL^2/L^K)\) per box. For \(h\le L^K\) squarefree, \(1_{h^2\mid d}=\prod_{p\mid h}(1-1_{v_p(d)=0}-1_{v_p(d)=1})\). Each exact valuation is a Fourier average of completely multiplicative phases modulo an integer larger than \(\log_2 D+1\). The absolute coefficient mass per h is at most \(3^{\omega(h)}\le h^2\). Thus all twists retain the factorization and cost \(O(L^{3K})\). Choose K after the number of boxes is fixed and then A after K. This proves the needed \(o(H)\) total remainder.

First let \(X\to\infty\), then \(\eta\downarrow0\), then take the supremum of permissible levels on each fixed exponent block. Refining a finite partition gives (1) by continuity. For \(t=1/2\), cover \(q>X^{1/2-\delta}\) by the ordinary BV upper sieve of [the R1 rectangle argument](../../round01/repository/two-shell.md), with the ordered restriction \(q\le r\) as in [the moving-boundary version](vaughan-reduction.md). Its mass is \((\log((1/2+\delta)/(1/2-\delta))+o(1))X/L\): outside \(q\le\sqrt X\) the mass is \(O(X/L^2)\) by counting two primes of size \(\asymp\sqrt X\). The upper coefficient 4 thus gives \(4\log((1/2+\delta)/(1/2-\delta))H+o(H)\). Take \(X\to\infty\) before \(\delta\downarrow0\).

## Integrated budget

The pieces meet at \(u=3/8\). Antiderivatives are respectively \(F_1=5\log u-2\log(1-u)-3\log(2+3u)\), \(F_2=2(\log u-\log(1-u)+(1-u)^{-1})\). Thus
\[
 K=F_1(3/8)-F_1(1/3)+F_2(1/2)-F_2(3/8)
 =2.4171774845\ldots,\qquad 4\log 2-K=0.3554112377\ldots
\]
(the exact expression controls the direction). This is a saving on **that independent upper bound**, not on every possible upper bound. With \(a=.156\), if the repository seat's \(10/3\) low-q upper bound is accepted, the [lead's simplex computation](../lead/two-shell-independent.json) gives an aggregate \(H_2+H_3\) upper coefficient at most
\[
 (10/3)(2.485161488-\log2)+K<8.39056
\]
instead of \(4(2.485161488)<9.94065\). The \(O(1/L)\) strip in exponent where three factors all exceed \(X^{1/3}\) has \(o(X/L)\) mass and \(o(H)\) hits by the ordinary product BV upper bound applied to its enclosing fixed strips and then shrinking them. These bounds remain much larger than the approximately 3.048 needed by that route. A tighter overall rough-total upper sieve can supersede this numerical aggregate; nothing here proves a one-sided prime-correlation saving of the required scale.
