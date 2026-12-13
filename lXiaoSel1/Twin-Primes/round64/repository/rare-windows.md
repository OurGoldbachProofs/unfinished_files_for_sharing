# R64 · Relative error in a moving gap, at any fixed inverse-log rarity

**Inputs.** This uses [R63](../../round63/repository/localized-erasure.md) and only the real-variable saddle calculation in [R60 §§1–3](../../round60/repository/narrow-saddle.md), not that note's modified arithmetic input. It improves the moving example in [R61](../../round61/repository/auxiliary-gap.md) while withholding just two extra low prime identities. Their indices and dyads are visible. Neither case of an intact exterior nor a specified pair of erasures is asserted.

## 1. Result

Use either simultaneous protocol of R63 with \(0<\alpha<1\),
\(U=\exp(L^\alpha),\ Z=U^{1+\varepsilon}\). Fix **any** constant \(c_*>0\) and suppose
\[
 \varepsilon\to0,\qquad \varepsilon\ge c_*\log\ell/\ell ,
       \qquad L=\log X,\quad \ell=\log L .
\]
Choose the R63 precision \(D>100(1+c_*^{-1}+\alpha^{-1}+\tau+\beta)\) in advance. As in R62 §5, also erase the entire target C, the factor of \(p-h\) on \((U,Z]\), including on failure, and predict its count \(J=\Omega(C)\), its residue modulo any fixed integer \(\ge2\), or the sign \(\lambda(p-h)\). Write \(R_{X}\) for the optimal error probability. For the prescribed-pivot protocol include the uniformly chosen other index in the observation and condition on both activations. With
\[
 z=\log(1/\varepsilon),\qquad
 w_*^{-1}=2z+\log2-1+2\log(1+w_*)-\log w_*,
\]
we have, uniformly over the original sample parameters,
\[
 R_X\sim R:=\frac{(\varepsilon w_*)^{3/2}}{\sqrt{\pi e}}\,
                  \exp\!\left(-\frac{1/w_*-w_*}{\varepsilon}\right).    \tag{1}
\]
Even the mean over partners of the absolute relative error tends to zero for each pivot. In particular if \(\varepsilon=c_*\log\ell/\ell\) then \(R=L^{-2/c_*+o(1)}\); throughout the range \(R\ge L^{-2/c_*+o(1)}\). The point is that the transfer is required only where the two probabilities being compared are of similar size. An absolute \(O(M^{-1/2})\) bound on the whole law would not suffice.

## 2. Accuracy facts

Use \(x_d=\log_U d\) for a target product d, and \(\xi_c=\log_U(X/c)\) for a complementary product c. Write
\[
 \rho=1+\varepsilon,\quad f(u)=1_{(1,\rho]}(u)/u,\quad a_k=f^{*k}/k!
 \quad(k\ge1),\qquad N=\lceil2/\varepsilon\rceil .
\]
We list the facts used below with more precision than needed. The letter D denotes the chosen saving exponent, not a dyad in this note.

**(a)** Harmonic counts \(\sum 1/d\) at \(\Omega(d)=k<N\), restricted to \(x_d\) in an arbitrary interval, are \(\int a_k+O(L^{-3D})\) over that interval. Order the primes and divide by \(k!\); repeated factors contribute at most \(O_{\rho}(1/U)\) in total by their reciprocal-square sum. Replace each prime harmonic measure by \(f(u)\,du\) successively by the prime number theorem with any fixed log saving. With the others frozen the test is still an interval, and the exponential series after division by the factorial is bounded.

**(b)** In the prime sample, for interval tests of \(x_C\) at any positive \(k<N\), the probability is
\[
                (1+O(1/L))\,\rho^{-1}\int a_k+O(L^{-2D}).          \tag{2}
\]
The same holds under each pair activation, with the pair fixed beforehand. To check this use the list interpolation in R63 §2 for the target primes and the two optional low bands together. Their combined harmonic mass is bounded, and all products through \(C_D\ell\) terms are \(X^{o(1)}\). Thus maximal Bombieri–Vinogradov applies to the distinct product moduli after paying \(2^{C_D\ell}\); repeated factors have negligible cost. The target indicators are independent of the two bands in the proxy. Their probabilities \(1/(l-1)\) can be replaced by independent Poisson variables of means \(1/l\) at total variation cost \(O(1/U)\). Mertens, (a) or direct ordered sampling now gives (2), with the stated multiplicative error only for changing logarithmic prime sampling to uniform. The same calculation for \(k\ge N\) bounds its probability by
\[
              O((e\varepsilon/N)^N)+O(L^{-2D})=o(R).
\]
One may take a larger fixed D in the initial constants if needed.

**(c)** In the integer model, keeping the *whole* complement c, the unnormalized mass at each c and count \(1\le k<N\) is, in total absolute error \(O(L^{-2D})\),
\[
  W_X(c)\, H^{-1}\!\int_{X-h}^{X+H-h}
                     a_k\big(\log_U(v/c)\big)\,dv.                    \tag{3}
\]
Use the weight of [R59 §2](../../round59/repository/narrow-risk.md) but no Hughes step. Namely on c with no target prime, \((c,m)=g=(a-h,m)\), put \(m'=m/g\) and
\[
 W_X(c)=\frac{gG(m')}{c\log U}
       \prod_{\substack{l\le w\\ l\nmid m}}
            \frac{1-\nu_l(c)/(l-1)}{1-1/l},\qquad
 \nu_l(c)=\#\{u\in(\mathbb Z/l)^\times:\ cu+h=0\bmod l\},
\]
zero elsewhere. The local factors already enforce the other compatibility conditions. As in [R61 §3](../../round61/repository/auxiliary-gap.md), order the k factors and divide by \(k!\); repeats are negligible even after the trivial weight \(O(L^{1+\tau+\beta})\). Apply maximal prime BV at the last prime exactly as in R59 §2 to the model \(\Lambda_w\): the modulus through the two Bonferroni orders is at most \(\exp(O_D(\ell^2))\), while the prime scale has log at least \(\log U-O(1)\). With \(d'\) the product of the preceding factors, all coprime to the pre-sieve, the error before normalization is \(\ll_B XL^{-B}/(cd')\) per tuple for any fixed B. Sum first over c with \(\sum1/c\ll L\) and use \(\sum 1/d'\le(\log\rho+o(1))^{k-1}\) over the ordered tuples. The main term is the last-prime integral as in R59; replacing the earlier harmonic measures is valid to arbitrary precision because the final integrand is a translate of f of bounded variation. This proves (3) without removing the small translation.

On any interval I in \([0,3N]\) we have
\[
 \sum_{\xi_c\in I} W_X(c)=|I|/\rho+O(L^{-2D}).                        \tag{4}
\]
If restricted to a prescribed pair activation the main term is multiplied by its independent uniform-integer activation probability, bounded below uniformly. For details set \(c=gu,\ (u,m')=1\). At primes \(l\nmid m\) the displayed local factor has mean one by averaging over \(c\bmod l\). For \(l\nmid 2mh\) it is
\[
          \frac{l(l-2)}{(l-1)^2}
             \left(1+\frac{1_{l\mid c}}{l-2}\right).
\]
Handle primes dividing \(2h\) directly. Expand the other products through \(C_D\ell\) terms: the absolute coefficient tail is \(O(L^{-4D})\) since \(\sum_{2<l\le w}1/(l-2)=O(\log\ell)\). The restriction on target primes and any activation conditions can be interpolated at the same order by R63 §2, with the same accuracy, since their prime sets are disjoint from this expansion. All CRT products have size \(X^{o(1)}\); both endpoints for c on the log interval are \(X^{1-o(1)}\). Harmonic summation gives (4): the factor \(G(m')\) cancels the coprimality density after extracting g, and the no-target density is \(1/\rho+O(L^{-4D})\). In the conditional version the activation probability cancels on normalization, by the same CRT calculation for the model. No assertion of arithmetic accuracy for a single c is used.

## 3. A rule attaining the upper bound

For \(0\le k\le N-2\) put \(w_k=k\varepsilon-1\). Define successive thresholds \(\xi=k+1+t_k\), using \(t_k=w_k/2\) except on the central indices
\[
             |w_k/w_*-1|\le\varepsilon^{2/5}.
\]
On these indices write \(w'=w_k\); take \(t_k\) to be the unique crossing in \((0,w')\) of
\[
       A_k(w'-t)^{k-1}\quad\text{and}\quad B_k t^k,\qquad
       A_k=\frac{e^{-1}}{k!(k-1)!},\quad B_k=\frac1{(k+1)!k!}.         \tag{5}
\]
These are the R60 (4) monomials; the ratio \(t_k/w'\to1/2\) uniformly there. The thresholds are increasing (each is in \([k+1/2,k+3/2)\)); predict the count by the number of thresholds passed, and then the requested label. Use as input
\(\xi=\log_U(X/V_{\rm obs})\) with \(V_{\rm obs}\) the product of the revealed factors. It obeys
\[
                |\xi-x_C|\le \Delta=O(L^{\sigma-\alpha})
\]
deterministically, since the extra missing product is at most \(\exp(2L^\sigma)\). This covers failure as well, where the extra missing product is one.

The probability of crossing an incorrect adjacent boundary is bounded by (2) applied to the corresponding two half-line tests, expanding each by \(\Delta\). The count-zero decision is exact. For noncentral \(k\ge1\) the two integrals are at most
\[
          \frac{(w_k/2+\Delta)_+^k}{(k!)^2}
       +  \frac{(w_k/2+\Delta)_+^{k+1}}{((k+1)!)^2}
\]
by the deficit and excess simplex volumes. At \(w_k\ge\varepsilon\) the shift changes the upper bounds by only \(1+o(1)\) since \(N\Delta/\varepsilon=o(1)\). The unshifted bounds sum to \(o(R)\) outside the central window by [R60 §3](../../round60/repository/narrow-saddle.md), using \((k!)^{1/k}\ge k/e\). At \(w_k<\varepsilon\) a nonzero term requires \(k=1/\varepsilon+O(1)\), and the price is \(\le\exp(-(3z-O(1))/\varepsilon)=o(R)\).

For a central k the two densities in the overlap agree with (5) to relative \(o(1)\), uniformly, by R60 §2. With \(V_k\) the common value at the crossing, the two integrated errors have total
\[
 \big(1+o(1)\big) I_k,\qquad
 I_k=V_k\!\left(\frac{t_k}{k+1}+\frac{w_k-t_k}{k}\right).
\]
The enlargement by \(\Delta\) costs a factor \(1+o(1)\) since \(k\Delta/w_k=o(1)\). R60 §3 gives \(\rho^{-1}\sum_{\rm central} I_k\sim R\). Together with the large-count tail and \(N L^{-2D}=o(R)\), this proves the upper bound for every activation pair and for the original protocol.

## 4. A restricted comparison near the crossings

Set \(T=\min(\log\log M,\varepsilon^{-1/3})\) and form disjoint windows
\[
  E_k=\left\{x:\ |x-k-1-t_k|\le T w_k/k\right\}\quad(k\text{ central}).
\]
Restrict the experiment to the event
\[
                x_C\in E_k,\qquad J\in\{k,k+1\}
                \quad\text{for some central } k.                   \tag{6}
\]
This defines a set \(\mathcal D\) as in R63. It is only an analytical restriction of masses, not something that must be observable. By (a) and (5),
\[
       \mathcal B \ll T e^{O(T)}\sum_{\rm central} V_k w_k/k
                              +O(NL^{-3D})\ll T e^{O(T)}R.            \tag{7}
\]
Indeed in this interval each monomial is at most \(V_k e^{O(T)}\), since \(t_k,w_k-t_k\gg w_k\). This choice of T always tends to infinity, has \(T=o(k)\) and \(Te^{O(T)}=o(\sqrt M)\). Thus by R63 (2) the absolute norm cost of transferring the **restricted** joint masses of observation and label is \(o(R)\), in the mean over partners in the pivot protocol. Before the final erasure the R63 record contains C itself, so the restriction and the label are measurable at that stage. The value of the best error on a subprobability law (no normalization) changes by at most the absolute norm of its change, and increases if further masses are added.

In the restricted integer model reveal even the whole complement c. The actual extra erasure, including its randomization and whether or not it fails, can be simulated from c. For each k retain \(\xi_c\) in \(E_k\) with T reduced by one, and retain the two counts \(k,k+1\) only. These masses belong to (6), because \(|\xi_c-x_C|=O(L^{-\alpha})=o(w_k/k)\). In (3) the same displacement from \(\xi_c\) affects (5) by a relative \(o(1)\), uniformly in the reduced windows. The two labels differ even for the sign target, since c is now known. Therefore a lower bound on the error in this more informative restricted experiment is
\[
 (1-o(1))\sum_{k\ {\rm central}}\ \sum_{\xi_c\in E_k^-}
   W_X(c)\,\min\{A_k(w_k-u)^{k-1},B_k u^k\}
       -O(NL^{-2D}),\qquad u=\xi_c-k-1 ,
\]
where \(E_k^-\) denotes the reduced window. For prescribed activations restrict the sum and divide by their model probability, bounded below. Apply (4), since the minimum on this interval rises and then falls, has total variation including endpoints at most \(2V_k\), and \(V_k\le1\). Each reduced integral recovers \(I_k(1-o(1))\): the two missing monomial tails are bounded relatively by \(\exp(-c(T-1))\) for an absolute positive c. Thus the lower bound is \((1-o(1))R\), proving (1). This lower bound and the uniform upper bound imply the mean absolute relative claim.

The calculation takes the model only on a set with essentially the **same rarity** as the errors. In particular, no inverse-log absolute error for the full two-erasure experiment is used or claimed.
