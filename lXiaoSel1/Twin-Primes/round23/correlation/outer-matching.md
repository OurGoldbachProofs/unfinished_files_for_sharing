# Adjacent true primes with an arbitrary window and a fixed-power outer shell

**Paper result, conditional on accepting the distribution input [Hughes v1, Theorem 36 and second estimate of Theorem 12](https://arxiv.org/html/2612.15815v1#S10).** No dilation or extra independent multiplier is introduced. No Lean replay. The fixed-power singleton obstruction remains.

## 1. A sparse sample on the original integers

Let \(L=\log X,\ S=2\prod_{p>2}(1-1/(p-1)^2),\ H=SX/L^2\), and fix \(\nu=2\) or \(-2\). Fix \(0<\alpha<\theta<1/2,\ D\ge1\). Allow
\[
 L^\alpha\le Z=\log z<Y=\log y\le L^\theta,\qquad M=Y/Z.
\]
Take the actual sample of \(X<m\le2X\) with \(m+\nu\) prime and every prime factor of m in
\[
                   (z,y]\ \cup\ (X^{.265},\infty).
\]
Write \(m=hb\), with b the complete first-window part; no primes are required in this window. Keep \(h\) exactly fixed and divide each row into at most \(L^D\) intervals of m and then into residue classes modulo an integer \(\le L^D\) per interval. Each partition may depend on h and the observations.

Let \(T_j\) count the sample with \(\Omega(h)=j\) and \(U_j\) the sum, over the corresponding cells, of the absolute signed counts with \(\lambda(m)=(-1)^{\Omega(m)}\). This is the exact minimum number of unmatched vertices after pairing opposite signs inside each cell. For \(1\le j\le3\) we obtain, for a fixed C depending only on the fixed parameters,
\[
 U_j\ll H(1+\log M)^C,\qquad
 T_j=c_j HM+O\big(H(1+\log M)^C\big),                                 \tag{1}
\]
where \(a=.265\) and
\[
 c_1=1,\qquad c_2=\log((1-a)/a)=1.02014067\ldots,\qquad
 c_3=\int_1^{1/a-2}\frac{\log u}{1+u}\,du=.09750952\ldots .
\]
In particular, for **any** \(M\to\infty\), even arbitrarily slowly within the range, each sign on each of the three populations occurs \((c_j/2+o(1))HM\) times. The signed ratio tends to zero, and the two members of a matched pair have the same multiset of prime factors exceeding \(X^{.265}\). All \(j=0\) rows together contribute \(O_A(XL^{-A})\) for any fixed A by the smooth tail below; \(j\ge4\) is impossible. The whole sample therefore has size \((2.11765019\ldots+o(1))HM\) when \(M\to\infty\).

This conclusion concerns the parity of **m**, not of h. Every original \(P^-(m)>X^{.265}\) hit is present as \(b=1\) and remains unmatched because \(h=m>X\). Their total is \(O(H)\) by §2, and on the full union at least a positive multiple of H by [R16](../../round16/repository/fourth-mark.md). The error in (1) does not bound their signed ratio away from one. For bounded M there is no claim of a positive matched proportion.

## 2. The distribution transfer at this thinner scale

Apply [R23 window matching §2](../lead/window-matching.md) with \(z_0=z\), odd m, and in addition the restriction \(P^-(h)>X^a,\ \Omega(h)=j\), carried by its free cofactor. Use the same four starts, \(c=2,\ \theta<\vartheta<1/2,\ 0<\kappa<\min(\alpha,\vartheta,(1-2\vartheta)/3)\), theorem precision \(100+10D\), and let K be its fixed band count. Take the model \(w\asymp L^{|B|+2D+100}\) nonintegral (B is the theorem parameter) and \(\Lambda_w\) as there. For any multipliers constant on cells and bounded by one, and with or without \(\lambda(m)\), the total error in replacing \(\Lambda(m+\nu)\) by \(\Lambda_w(m+\nu)\) is
\[
                  O\big((X/L)(1+\log M)^{4K}\big).                    \tag{2}
\]
Indeed the retained bands number \(O(1+\log M)\). On heavy inputs the same proof gives arbitrary sufficient log saving: choose the first K occupied retained bands of the first heavy color, the remaining cofactor carries the exact h, all restrictions on h, the inverse multiplicity, and the interval and residue coefficients after separation. The endpoints and powers cost negligibly.

For light inputs, apart from two end fragments there are at most \(4(K-1)\) allowed bands, of bounded reciprocal mass per band. For each of \(O((1+\log M)^{4K})\) exception lists, m avoids the zero class for every prime up to \(X^{1/100}\) outside those bands and fragments. For true prime outputs it also avoids \(-\nu\) for every prime up to the same cutoff, for the model through w only. The elementary upper sieve gives respectively \(O(X/L^2)\) and \(O(X/(L\log w))\), before log or model normalization; the possible prime powers on the true side are negligible. The bound holds also for \(b=1\) by the empty list with no end fragments.

For clarity, retaining only primes with a nonempty forbidden set (omit e.g. allowed band primes above w in the model), for the remaining forbidden-class counts \(1\le r_p\le2,\ r_p<p\), the Selberg square of level \(R=X^{1/5}\) has main bound \(X/G(R)\), with
\(G(R)=\sum_{d\le R,\ d\mid\prod_{p\le X^{1/100},\ r_p>0}p}\prod_{p\mid d} r_p/(p-r_p)\).
The full product dominates \(L^2\) or \(L\log w\), respectively, by Mertens (at 2 the two classes coincide). The normalized full product gives \(\mathbb E\log d=\sum r_p\log p/p\le(.02+o(1))L\); thus at least half its mass remains. Standard Selberg minimizing coefficients have absolute value at most \(\prod_{p\mid d}(1-r_p/p)^{-1}\ll L^{O(1)}\); the endpoint errors are at most \(R^2 X^{o(1)}\) by counting \(2^{\omega([d,e])}\) classes per pair. This proves (2) without paying \(\log L\) on light lists.

Throughout, terms with \(b>B_*=\exp(Y(\log L)^2)=X^{o(1)}\) are negligible even with a log weight: the reciprocal tail is at most
\[
 B_*^{-1/Y}\prod_{z<p\le y}(1-p^{-1+1/Y})^{-1}\ll M e^{-(\log L)^2}.
\]
Here \(\sum_{p\le y}(p^{1/Y}-1)/p=O(1)\) by partial summation. Sum trivially over \(h\le2X/b\). The extra cutoff is one interval per row.

## 3. Remove the small sieve by the largest window prime

For \(1<b\le B_*\), write \(b=b'p\) with p its largest prime including ties. Fix \(h,b'\), an interval and its modulus \(d\le L^D\). On \(m\equiv r\bmod d\) all nonzero terms require \((r(r+\nu),d)=1\), since z exceeds w and d, and \(h\) is \(X^a\)-rough. The p-range is a single interval inside \((P,2P]\), \(P=X/(hb')\), intersected with \(p\ge P^+(b')\), the window and the other cuts. A nonempty range has \(P\ge z/2\). The sign of m is \(-\lambda(hb')\) independently of p.

As in [R18 §3](../../round18/lead/congruent-extensions.md), prime BV at the common endpoints for p replaces \(\Lambda_w(hb'p+\nu)\) on eligible classes by the constant
\[
 S_{d,w}=\prod_{\ell\le w}(1-1/\ell)^{-1}
             \prod_{2<\ell\le w,\ \ell\nmid d}(1-1/(\ell-1)),
\]
leaving actual primes p in the sum. More explicitly, on the fixed reduced p-class modulo d, each odd prime \(\ell\le w,\ell\nmid d\) forbids one reduced p-class. Truncate inclusion-exclusion at adjacent parities near \(1000\log L\). The symmetric tail is smaller than every fixed inverse power of L since the total density is \(O(1+\log\log w)\). The product moduli are distinct and at most \(d w^{1000\log L+2}\le P^{1/3}\); BV gives \(O_A(P L^{-A})\) for arbitrary fixed A since \(\log P\gg L^\alpha\). This also covers comparison to the observed number of primes in the class by the modulus d term. Summing over cells and \(h,b'\) costs at most \(L^{2D}\sum P\ll X L^{2D+2}\) before choosing A. Thus with any signs we may use \(S_{d,w}\) times the eligibility indicator. In particular \(S_{1,w}=S+O(1/w)\).

## 4. A radial signed law with bounded total variation after smoothing the primes

We prove an independent model estimate, uniform even for very slowly growing M. For any \(d\le L^D\), interval J of \(\log b\) and subset of unit classes modulo d, the signed harmonic measure
\[
 \sum_{\substack{b>1\\p\mid b\Rightarrow z<p\le y}}
       \frac{\lambda(b)}{b}\,\delta_{(\log b,\, b\bmod d)}
\]
agrees on that rectangle, to \(O_A(L^{-A})\) for every fixed A, with the product of unit-group Haar probability and a **single signed density** \(g(v)\,dv\). We have
\[
       \int_0^\infty |g(v)|\,dv\le 1+O(1/M),\qquad
       \int_Y^\infty |g(v)|\,dv\ll1/M.                                \tag{3}
\]
This is interval discrepancy, **not** total variation proximity of the atomic measures to a continuous law.

To see this, put \(\mu=\sum_{z<p\le y}p^{-1}\delta_{(\log p,p\bmod d)}\). Up to \(O(M/z)\) in total variation including the \(b=1\) mass, the atomic measure is the convolution exponential \(\exp_*(-\mu)\), since distinct primes have exactly the required coefficients, and all terms with repeated primes in either expansion have total absolute mass \(O(M\sum_{p>z}p^{-2})\). Convolution adds log coordinates and multiplies residues. By Siegel–Walfisz and partial summation, \(\mu\) can be replaced on every interval and subset by
\(\mu_0=1_{(Z,Y]}\,dv/v\) times Haar probability, with error \(\epsilon\ll_A L^{-A}\) for every fixed A. Indeed \(d\le(\log z)^{D/\alpha}\) and all classes together cost at most \(L^D\). The discrepancy for k-fold convolution is at most \(k\epsilon(\log M+O(1))^{k-1}\) by telescoping and translation of rectangles. The exponential series pays only \(O(M\epsilon)\), still an arbitrary saving. All nonconstant powers have Haar residue law. Removing the common identity atom leaves the continuous radial part
\[
  g(v)\,dv=\exp_*(-1_{(Z,Y]}\,dv/v)-\delta_0 .
\]

Here is a self-contained variation estimate. On every compact interval the convolution series for kernels on \([1,\infty)\) are finite. Write \(\rho=1\) on \([0,1]\), \(\rho'(v)=-\rho(v-1)/v\) thereafter, and \(\omega=0\) on \([0,1)\), \(v\omega(v)=1+\int_0^{v-1}\omega(t)\,dt\) for \(v\ge1\). The exponentials of \(\mp1_{[1,\infty)}dv/v\) are \(\delta_0+\rho'(v)dv\) and \(\delta_0+\omega(v)dv\), respectively: multiplying a convolution term by v distributes it over the factors and gives exactly these recursions. The identity \(v\rho(v)=\int_{v-1}^{v}\rho(t)\,dt\) for \(v\ge1\) implies positivity (first zero is impossible), monotonicity and \(\rho(v)\le1/\lfloor v\rfloor!\). Thus \(-\rho'\) is a probability density with finite first moment. Extending \(\omega\) by zero on the negative half-line gives bounded total variation: on \((1,2)\) the derivative has modulus at most 1; on \((n,n+1)\) for \(n\ge2\), \(v\omega'=\omega(v-1)-\omega(v)\) bounds its supremum by \(1/n\) times the larger of that supremum and the previous one, so these suprema decrease factorially. Include the jump at 1.

Set \(f_Z(v)=-\rho'(v/Z)/Z\), \(\omega_Y(v)=\omega(v/Y)/Y\). Factoring the exponential at the two endpoints gives
\[
             g=-f_Z+\omega_Y-f_Z*\omega_Y .
\]
The last difference has \(L^1\) norm at most
\(\mathrm{Var}(\omega)Y^{-1}\int t f_Z(t)dt=O(Z/Y)\), by the translation bound for bounded variation. The tail of \(f_Z\) past Y also costs \(O(Z/Y)\) by its first moment. This proves (3).

## 5. Summation and conclusion

Fix h and convert harmonic to counting measure by the multiplier \(e^v\). Partial summation preserves interval discrepancy up to \(O_A((X/h)L^{-A})\) per cell in the actual range. The losses from all cells, \(S_{d,w}\ll\log w\), and \(\sum 1/h\ll L\) are harmless. At a fixed interval sum absolute values over eligible r; the radial density pays exactly
\[
     S_{d,w}\frac{\#\{r\bmod d:(r(r+\nu),d)=1\}}{\varphi(d)}
       = S_{1,w}.
\]
Disjoint intervals therefore pay \(|g|\) only once, even for varying d. For \(v\le\log B_*\) the eligible h lie in \((Xe^{-v},2Xe^{-v}]\) and number \(O(Xe^{-v}/L)\) by the elementary upper sieve since \(P^-(h)>X^a\). The integral against \(e^v |g(v)|\) is \(O(X/L)\) by (3). Adding the model singleton and (2) proves the signed assertion with the von Mangoldt weight. In particular the model needs no power of \(\log L\) here.

For the unsigned assertion take \(d=1\). For each \(1\le b\le B_*\), the ordinary count of h in \((X/b,2X/b]\), \(P^-(h)>X^a,\ \Omega(h)=j\), equals
\[
           \frac{X}{bL}\left(c_j+O((1+\log b)/L)\right).
\]
Indeed count ordered \(j\)-tuples of primes and divide by \(j!\); repeats cost \(O((X/b)/X^a)\) before bounded multiplicities. With \(a'=aL/\log(X/b)\), sum the last prime by PNT and the first \(j-1\) by Mertens on their logarithmic scales. The resulting density is \(1/j!\) times the simplex integral of \(1/(u_1\cdots u_j)\) on \(\sum u_i=1,\ u_i>a'\), using \(du_1\cdots du_{j-1}\). The integrand has bounded derivatives there. The strip where the last prime lower endpoint is clipped has thickness \(O(1/L)\) and reciprocal product weight \(O(1/L)\) by Mertens (fix all but one coordinate); off it the reciprocal-prime distribution functions have uniform \(O(1/L)\) errors, sufficient by one-coordinate partial summation. Replacing \(a'\) by a and \(\log(X/b)\) by L costs \(O((1+\log b)/L)\). This gives the constants of [R6 §3](../../round06/lead/rough-parity-gate.md).

Now \(\sum_b 1/b=M(1+O_A(L^{-A}))\) on the full window by the PNT Mertens product, and \(M(1+\log B_*)/L=o(1)\) since \(2\theta<1\). Including or excluding \(b=1\) costs \(O(X/L)\). Therefore the unsigned model sum is \(S c_j (X/L)M+O(X/L)\). The true weighted sum follows from (2).

Finally higher powers contribute \(O(\sqrt X L^2)\), and replacing \(\log(m+\nu)\) on primes by L before division costs \(O(X/L)\) even using the entire prime dyad. This finishes (1). No assertion of uniformity as \(\theta\) approaches \(1/2\) is used.
