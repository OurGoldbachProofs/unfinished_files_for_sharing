# R97-L39 · The whole true largest-prime rim of the sharp kernel

**Result.** The individual fixed-order prices of [L37](prime-peak.md)–[L38](opposite.md) are of order \(\log\log X\) in H units. On including **all** orders, all repetitions and arbitrary small factors, the whole rim instead has signed limit **−2**. We prove this without exchanging an order limit and a sum. Inputs: the same Hughes v1 Theorems 12/36 estimate and maximal Möbius BV as in [L37 §§2–3](prime-peak.md), PNT in its classical form (including the ordinary Möbius mean estimate), and the two-root upper sieve. For the final restatement of the twin problem only, use [L33](sharp-record.md).

## 1. Precise claim

Let \(h=\pm2\) be fixed, \(P\) the prime indicator, \(L=\log X,\ \ell=\log L,\ H=\mathfrak S_2 X/L^2,\ \mathfrak S_2=2\prod_{p>2}(1-1/(p-1)^2)\). Use the true average
\([F]=H^{-1}\sum_{X<n\le 2X} P(n+h)F(n)\), and
\[
  A(n)=\sum_{a\mid n,\ a<\sqrt n}\mu(a),\quad
  M(v)=\sum_{e<\exp v,\ e\ {\rm odd}}\frac{\mu(e)}{\phi(e)}.
\]
Fix \(0<\beta<1/2\), put \(T=L^\beta\), and for each prime \(d\in\mathcal D=(\sqrt X e^{-T},\sqrt{2X}]\) let
\(J_d=(X,2X]\cap(d^2,d^2e^{2T}]\). Then for some \(c=c(\beta)>0\)
\[
 \boxed{\frac1H\sum_{d\in\mathcal D,\ d\ {\rm prime}}
       \sup_{I\subset J_d}\left|
       \sum_{\substack{n\in I\\ P^+(n)=d}}P(n+h) A(n)
        +\int_I\frac{M(\log(\sqrt t/d))}{d\log(t+h)}\,dt
       \right|\ll L^{-c}.}                                         \tag{1}
\]
The supremum is over one interval in the **original n** per d. This is not a bound on \([|A|]\). In particular uniformly for \(0\le a\le b\le T\),
\[
 [A\,1_{\{a<\log(\sqrt n/P^+(n))\le b\}}]
       =-\frac2{\mathfrak S_2}\int_a^b M(v)\,dv+O(L^{-c}).
                                                               \tag{2}
\]
The price is \(-2\log3/\mathfrak S_2\) up to \(o(1)\) for the band \(\sqrt n/P^+(n)\in(1,3]\) but \(+\log(15/13)/(5\mathfrak S_2)\) for \((13,15]\). On the whole band (2) gives
\[
  \boxed{[A\,1_{\{\sqrt n e^{-T}\le P^+(n)<\sqrt n\}}]=-2+O(L^{-c}).}
                                                               \tag{3}
\]

## 2. A labelled integral with two possible rich factors

First replace \(P^+(n)=d\) by \(d\mid n\). We will estimate the error in §4. Discard \(d^2\mid n\), costing \(X^{1/2+o(1)}\) in raw units since \(d\asymp X^{1/2+o(1)}\) and \(\tau(n)=X^{o(1)}\). Put \(m=n/d\), \(y=\sqrt n/d\). Then \(m>1\), \(y\notin\mathbb Z\), and
\[
  A(n)=-\sum_{er=m,\ e<y}\left(\mu(e)+\mu(r)\right).                 \tag{4}
\]
Indeed the divisors containing d give \(-\mu(e)\); subtract the divisors \(\ge\sqrt n\) of m from their zero total to get \(-\mu(r)\). This formula is valid even for nonsquarefree m. Restore the dropped d-square cases in the **expanded** formula at the same negligible price. We sum over odd e,r, as \(P(n+h)\) already forces this, and \(1\le e\le e^T\).

We can replace \(P(der+h)\) here by \(\Lambda_z(der+h)/\log(der+h)\), \(z=L^{B_0}\) chosen large, with error \(O(HL^{-c})\), including any unit phases and intervals per d. Here \(\Lambda_z(v)=1_{P^-(v)>z}\prod_{p\le z}(1-1/p)^{-1}\). This uses the second display of [Hughes v1 Theorem 12, with starts as in Theorem 36](https://arxiv.org/html/2612.15815v1#S10), not a distribution theorem for d individually. Details:

* Fix \(\beta<\theta<1/2,\ 0<\kappa<\min(\beta,(\theta-\beta)/4,(1-2\theta)/3)\). Use the four octave families of [L37 §2](prime-peak.md) from \(L^\kappa\) to \(L^\theta\), **without discarding any complete octave in this range**. Call an integer rich when one family has at least the requisite \(K_0\) occupied octaves. Use the first rich factor in the order e,r. Omit n with a repeated prime above \(\exp L^\kappa\) at negligible cost even with divisor weights (Cauchy, logarithmic moments of \(\tau\), and the count of multiples of those squares). We can assume \(\tau(n)\le L^{C_0}\) choosing \(C_0\) large: the raw absolute weight is bounded by \(O(\tau(n)^2)\) before this restriction, so higher fixed divisor moments pay any required log power. Choose \(C_0\) before \(K_0\).
* Write that rich factor as \(a b\) where a takes one prime from each of its first \(K_0\) occupied octaves of the first qualifying family. Let w be the other factor, \(g=dbw\). For each a index set one sums in the external coefficient over the factorizations \(g=dbw\). Reconstruct occupancies of the chosen leg from b, and divide by the product of \(1+\omega_i(b)\) over the chosen bands. The rich-leg Möbius value is \((-1)^{K_0}\mu(b)\); on the other leg it is \(\mu(w)\). The cutoff on \(\tau(n)\) is read as \(2^{K_0}\tau(g)\le L^{C_0}\). Thus the g coefficient before Fourier integration costs at most \(O(L^{2C_0})\); \(\tau_3(g)\le\tau(g)^2\). If a selected prime is also in g, the expanded sum on these accidental overlaps is negligible: for fixed n there are at most \(O_{K_0}(L^{K_0})\) choices of a before the bound on the g coefficient. Use the same square exclusion as above.
* The new coupled cutoff \(e<\sqrt n/d\) reads \(\log r-\log e-\log d>0\). Smooth it over width \(L^{-D}\) and use a compact upper cutoff on the log variable at \(O(L)\), identically 1 where needed. Its Fourier \(L^1\) cost is \(O_D(1+\ell)\) by integrating the bounds \(O(\min(L,|\xi|^{-1},L^D|\xi|^{-2}))\). The interval in \(\log n\) and \(L/\log(n+h)\) are treated as in L37. All factors on a are thus a single character \(a^{i\xi'}\); the endpoint phases dependent on d stay with g. No separate sharp \(e\le e^T\) is imposed in this expansion: it follows from the cut and the endpoint on n. The smoothing cost at either edge is bounded by summing \(O(XL^{-D}/(de)+1)\) over \(d\in\mathcal D,\ e\le 2e^T\); D is fixed sufficiently large. The smoothed coupled inequality itself still forces \(e\le 2e^T\) for n in the enlarged interval. Apply Hughes with shift \(\nu=-h\), using the arbitrary fixed saving before \(K_0\) is fixed, and pay the \(O_{K_0}((1+\ell)^{K_0})\) choices afterwards. Prime powers and the fixed shift of the dyad endpoints cost \(X^{1/2+o(1)}\) before normalization.
* On the **doubly sparse** remainder write \(r=qR\) with q its largest prime. As in L37 first omit \(\Omega(n)>C\ell\) on odd n by Rankin and Cauchy with fixed divisor moments. Then \(\log q\gg L/\ell\) since \(r>X^{.49}\). The harmonic mass of primes allowed on e is \(\le\kappa\ell+O_{K_0}(1)\) because \(e\le e^T\) and \(\beta<\theta\); on R it is \(\le(1-\theta+\kappa)\ell+O_{K_0}(1)\). The number of patterns is \(L^{o(1)}\). The terminal two-root sieve on q and \(deRq+h\) and the corresponding prime-only bound for the model, followed by Euler summation on e and R as in L37, yield the absolute normalized cost
\[
  \ll L^{\beta-1} L^\kappa L^{1-\theta+\kappa+o(1)}
       =L^{\beta-\theta+2\kappa+o(1)}.
\]
It matters here that e can itself supply the rich leg. Paying its entire harmonic size would not justify all \(\beta<1/2\).

## 3. Model and full rim charge

For fixed d,e, (4) uses an interval of r cut by \(der\in I,\ der>d^2e^2\). Put \(W=X/(de)>X^{.49}\). On this interval, the sum over odd r of \(\mu(r)\Lambda_z(der+h)\) costs \(O_A(WL^{-A})\). Indeed the odd-prime exclusions in L37 §3 give moduli \(q\le\exp O_{B_0}(\ell^3)\); \((q,de)>1\) makes a tested intersection empty. Otherwise take one unit class modulo \(2q\) to include the odd condition, and apply maximal Möbius BV. The Bonferroni absolute tail and rounding are as there. For \(\Lambda_z\) alone the factor 2 cancels odd density; all odd tests have normalized mean 1 except at \(p\mid e,\ p\le z\), which supply \(p/(p-1)\). The product therefore equals
\(e/\phi(e)+O_A(L^{-A})\) for \(B_0\) sufficiently large since \(\log e\le T\). All errors allow any fixed log saving before summation. Partial summation for \(1/\log(der+h)\) and restoring \(\mu(e)\) give exactly the main term in (1) for the labelled sum.

For use both here and below, recall the ordinary PNT estimate \(\sum_{a\le x}\mu(a)\ll_A x/(1+\log x)^A\) for each fixed A. Partial summation gives the corresponding tail estimate for \(\sum\mu(a)/a\) with total zero. In particular
\[
 \sum_{e\ {\rm odd}}\frac{\mu(e)e^{-s\log e}}{\phi(e)}
  =\frac{G(s)}{\zeta(1+s)},\qquad
 G(s)=\frac1{1-2^{-1-s}}\prod_{p>2}\frac{1-p^{-s}/(p-1)}{1-p^{-1-s}} .
\]
The Euler series for G converges absolutely at \(s=-1/4\) by expanding each factor; \(G(0)=\mathfrak S_2\). Convolution, splitting its index at \(\exp(v/2)\), therefore gives
\[
       M(v)\ll_A(1+v)^{-A},\qquad
       \int_0^\infty M(v)\,dv=\mathfrak S_2.                        \tag{5}
\]
For the integral take the Laplace transform, \(G(s)/(s\zeta(1+s))\), and let \(s\downarrow0\). The total variation of M through T is \(O(1+T)\) by the absolute harmonic sum. Weighted PNT in d thus applies to the model in (1) with arbitrary log saving, as in L37 §4. Replacing \(1/\log(\sqrt t/e^v)\) by \(2/L\) and \(1/\log(t+h)\) by \(1/L\) now costs \(O(1/L)\) in normalized units by the integrable first moment in (5). This gives (2)–(3) once the d label is made unique.

## 4. The second large divisor: pay signed energy, not the number of divisors

Suppose another prime \(p>d\) divides n. Write \(n=dpE\); \(E\le 2e^{2T}\), so neither d nor p divides E, \(E<\sqrt n<dp\), and p is unique. Write \(D_E(v)=\sum_{a\mid E,\log a<v}\mu(a)\). For \(E=1\) the contribution A is zero. For \(E>1\) the divisors of E alone sum to zero, and
\[
            A(n)=-D_E(u)-D_E(\log E-u),\qquad u=\log(\sqrt n/d).
                                                               \tag{6}
\]
This uses no squarefree hypothesis on E. We will use
\[
 \sum_{1<E\le 2e^{2T}}\frac{\mathcal S(E)}{E}
            \int_{\mathbb R}|D_E(v)|^2dv \ll T^2,\qquad
 \mathcal S(E)=\prod_{p>2,p\mid E}\frac{p-1}{p-2}.                   \tag{7}
\]

To prove (7) tilt by \(E^{-\sigma}\), \(\sigma=1/T\), which costs a bounded factor on this range, then extend to all E. Since \(D_E\) is compactly supported for \(E>1\), Plancherel bounds the result by a constant times
\[
 \int_{\mathbb R}\frac{\Pi(\xi)-1}{\xi^2}d\xi,\qquad
 \Pi(\xi)=\prod_p\left(1+
   \frac{\mathcal S(p)|1-p^{i\xi}|^2}{p^{1+\sigma}-1}\right).
\]
This follows directly by Fourier transforming the signed jumps and using Tonelli on the squares. For \(|\xi|\le\sigma\), Chebyshev summation of \((\log p)^2/p^{1+\sigma}\) gives \(\log\Pi\ll T^2\xi^2\), hence \(\Pi-1\ll T^2\xi^2\). For the rest
\[
 \Pi(\xi)\ll \zeta(1+\sigma)^2 / |\zeta(1+\sigma+i\xi)|^2
\]
by absolute summability of the second-order Euler differences. Near zero but \(|\xi|>\sigma\) this is \(O(T^2\xi^2)\) by the simple pole. Away from zero, one may use
\(|1/\zeta(1+\sigma+i\xi)|\ll(2+|\xi|)^{1/3}\):
truncate its Möbius series at \(\exp((2+|\xi|)^{1/3})\), use the absolute harmonic sum first, then partial summation with the ordinary Möbius mean estimate of §3. The resulting majorant at infinity is integrable after division by \(\xi^2\). This proves (7).

To count true labels, put \(u_d=\log(\sqrt X/d)\); \(u\) lies within 1 of \(u_d\). For each of the two arguments of (6) replace u by \(u_d\) and add the variation bound, the number of divisors of E with log within 1 of the corresponding argument. At fixed E,d the last prime p and \(dEp+h\) cost \(O(X\mathcal S(E)/(dE L^2))\) by the two-root upper sieve because \(X/(dE)=X^{1/2+o(1)}\). For d, weighted PNT as in §3 bounds the sum with harmonic weight by \(O(1/L)\) times the integral of the resulting majorant in \(u_d\) on the relevant range, plus \(O_A(\tau(E)L^{-A})\) by variation. The variation correction inside this integral costs \(O(\tau(E))\). The other terms use \(\int_0^{\log E}|D_E(v)|dv\). Since
\[
 \sum_{E\le 2e^{2T}}\frac{\mathcal S(E)}E\ll T,\qquad
 \sum_{E\le 2e^{2T}}\frac{\mathcal S(E)\tau(E)}E\ll T^2
\]
by Euler products, Cauchy with (7) gives the total normalized loss
\[
                         O(T^2/L)=O(L^{2\beta-1}).                 \tag{8}
\]
This proves (1). Charging \(\tau(E)\) over the entire u-range instead of only over a bounded neighborhood of its jumps would lose another factor T.

## 5. Same sharp target, not a proof

The exact equality endpoint \(P^+(n)=\sqrt n\) requires a prime square and is negligible. If \(P^+(n)>\sqrt n\), then \(A(n)=1_{\mathbb P}(n)\) by the zero divisor sum of any nontrivial remaining cofactor. Using [L33](sharp-record.md) at its common center, \([A]=O(L^{-c'})\), hence for some \(c''>0\)
\[
  \boxed{[P(n)]+[A\,1_{P^+(n)<\sqrt n\,e^{-L^\beta}}]=2+O(L^{-c''}).}  \tag{9}
\]
The endpoint at the bottom of (3) was retained in that rim. Compare the **different**, log-weighted [LD10](../../round88/long-divisors/no-presieve.md) formula; (9) uses the actual sharp A throughout. The full 2 in (9) is not a twin lower bound, and the prices in L37 and L38 have already been included in (3). What would suffice is an upper bound below 2 along a sequence for the second term of (9), still a true signed composite problem.

Finite checks in the sibling script rim97.py exercise (4), (6), the divisor-jump energy, and the transfer's two choices of occupied leg. No model calculation is counted as a proof of (9).
