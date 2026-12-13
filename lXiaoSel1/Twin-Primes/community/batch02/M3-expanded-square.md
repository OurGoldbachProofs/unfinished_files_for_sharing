# M3 · A selective extension past the usual Selberg cutoff for nonleast labels

**Paper candidate for independent review.** We change the positive test of [R9](../../round09/sieve/r9-compensated-marker.md). Every label still has to be a genuine nonleast divisor. This reduction lowers the common mass in that construction, not the unknown additive discrepancy. The new divisor support deliberately crosses the ceiling of [the restricted optimality result](../../round09/sieve/r9-marker-optimality.md). The arithmetic input is [J. Maynard, Primes in arithmetic progressions to large moduli I, Thm 1.1, p.3 (1.3)–(1.5)](https://arxiv.org/pdf/2006.06572#page=3), at the fixed residue **+2**.

## 1. What is changed

Retain \(I=(X,2X]\cap\mathbb Z,\ L=\log X,\ j=\log L,\ y=L^8,\ z=X^{1/6}e^{-\sqrt L}\), the functionals \(M,N\), units \(M_0=X/L,\ H=\mathfrak S_2 X/L^2\) and the **unchanged** small-input term \(U_z(m)(\omega_z(m)-1)_+\) of R9, also defined in [M2](M2-pair-kernel.md). Write \(V(y)=\prod_{p\le y}(1-1/p)\), \(B=N(1_{\mathbb P})\). Take \(T\ge64\) fixed for now, \(b=1/2-1/T\), \(c_T=\log((T+2)/(T-2))\).

For primes \(z<q\le X^b\) put \(u=\log_X q,\ s=(1/2-u)/2,\ Z_0=X^s e^{-\sqrt L}\). Write \({\cal D}_W\) for the positive squarefree integers ≤W without a prime factor ≤y, including 1 for W≥1. Choose a family \({\cal K}_q\) as follows.

* Below \(u=1/6\) retain the original \({\cal D}_{q e^{-\sqrt L}}\).
* On \(1/6\le u\le3/10\), start with \({\cal D}_{Z_0}\). Adjoin every \(k\in{\cal D}_{Z_0 X^\tau}\) with \(k>Z_0\) and **at least one** prime factor p in \((X^{.04},X^{.072}]\), where \(\tau=.0095\).
* On \(3/10<u\le b\), take \({\cal D}_{X^\kappa e^{-\sqrt L}}\) with \(\eta=10^{-5}\),
\[
 k_1=\min\{(1-2u)/2,(4-7u)/24,(10-19u)/40\},\quad
 k_2=\min\{(1-2u)/3,(4-7u)/19,(10-19u)/39\},\qquad
 \kappa=\max(s,\max(k_1,k_2)-\eta).
\]
Each family is closed under divisors. In the selective extension, if \(d\mid k\) and \(d>Z_0\), then \(k/d\le X^\tau<X^{.04}\); every required marker p survives. Every prime in every family is strictly below q. In the selective shell this follows because \(p\le X^{.072}<q\) and \(k/p\le X^{1/6+\tau-.04}<q\), **not** because \(k<q\), which need not hold.

For such a family write
\[
 G_q=\sum_{k\in{\cal K}_q}\frac1{\varphi(k)},\qquad
 \lambda_{q,d}=\frac{\mu(d)d}{\varphi(d)G_q}\sum_{h:dh\in{\cal K}_q}\frac1{\varphi(h)},\qquad
 U_q(h)=1_{P^-(h)>y}\left(\sum_{d\mid h}\lambda_{q,d}\right)^2.
\]
The coefficients vanish off the family, \(\lambda_{q,1}=1,\ |\lambda_{q,d}|\le1\): for every h contributing to a fixed d, all its products by divisors of d are present and disjoint as h varies. Define
\[
 Q^*(m)=U_z(m)(\omega_z(m)-1)_+
   +\sum_{\substack{z<q\le X^b,\ q\ {\rm prime}\\ q\mid m,\ q>P^-(m)}}U_q(m/q),
 \quad A_X=\sum_{\substack{z<q\le X^b\\q\ {\rm prime}}}\frac{LV(y)}{qG_q}.
\]
The support is still confined to \(\Omega(m)\ge3\). Then, with \(A_b=\{m\in I:\Omega(m)=2,\ P^-(m)>X^b\}\) and \(Y_T=N(1_{A_b})/H\),
\[
 \boxed{\frac{M(Q^*)}{M_0}=1+c_T+A_X+o(1),\qquad
        \frac{N(Q^*)}{H}=\frac B H +Y_T+A_X+o(1).}                  \tag{1}
\]
Here \(0\le Y_T\le4c_T+o(1)\) by the ordinary product upper sieve of [R1 §2](../../round01/repository/two-shell.md) as used in R9. At T=100 we obtain
\[
 \limsup A_X<14.014,\quad
 \frac{N(Q^*)/H}{M(Q^*)/M_0}\ge .942
 \ \Longrightarrow\ B/H>.0068\quad\hbox{for all sufficiently large such X}.    \tag{2}
\]
The ratio is **open**. It is a different test from the original MB: neither its numerical threshold nor the removed mass is a credit on the unchanged MB.

## 2. Distribution through a convenient factor of the actual modulus

First remove the nonleast condition in the q sum. For independent Bernoulli variables indexed by the primes in \({\cal K}_q\), of means \(1/p\), the square root before roughness has the orthogonal expansion of M2 §2 with k restricted to \({\cal K}_q\). Downward closure suffices: expand each k by all its divisors. Its squared mean in the sense \(\mathbb E f^2\) is \(1/G_q\), by distinct-basis orthogonality. We justify this main term on both actual measures.

Use the nonnegative Bonferroni sandwich of M2 §3 for the small primes in h. Each modulus is
\[
 n=e q [d,d'],\qquad e\le\exp(O_C(j^2)),\ d,d'\in{\cal K}_q.
\]
Since q is the largest prime and e the exact small part, the modulus specifies both, and the coefficient has absolute value ≤\(3^{\omega(n)}\). Integer counting is immediate since all moduli below are \(\le X^{.53}\) for X large: a rounding loss \(O(X^{.53} L^{O(1)})\) suffices. In the prime count e is odd and the tested residue is 2. If both d and d′ lie in the original family the old BV proof applies. For every remaining n we exhibit a factorization \(n=ab'\) for which
\[
 a(b')^2\le X^{1-\epsilon_0},\quad
 a^{12}(b')^7\le X^{4-\epsilon_0},\quad
 a^{20}(b')^{19}\le X^{10-\epsilon_0}                              \tag{3}
\]
with fixed \(\epsilon_0>0\). The temporary b′ in (3) is not the cutoff b.

1. **Selective shell.** We have \(n\le X^{.5+2\tau}=X^{.519}\) since the two exponential margins absorb e. A retained large d or d′ supplies a prime factor p of n in the specified band. Take \(a=p,\ b'=n/p\). The three exponents in (3) are bounded above respectively by \(2(.519)-.04=.998,\ 7(.519)+5(.072)=3.993,\ 19(.519)+.072=9.933\). Coincidence of p in d and d′ causes no loss.
2. **Whole extra factor.** When \(\kappa>s\) comes from \(k_1-\eta\), take \(a=e[d,d'],\ b'=q\). Their exponents are at most \(2\kappa,u\), making the three expressions \(2\kappa+2u,\ 24\kappa+7u,\ 40\kappa+19u\). Each is strictly inside (3) by a fixed margin.
3. **One divisor.** For \(k_2-\eta>s\) active, take \(a=d,\ b'=n/d\). Their exponents are at most \(\kappa,\kappa+u\): the unused part of d′ is \(d'/(d,d')\), and its exponential margin absorbs e. Hence the three expressions are bounded by \(3\kappa+2u,\ 19\kappa+7u,\ 39\kappa+19u\). The argument needs neither a factorization of the coefficients nor coprimality of d and d′. At ties either valid split is enough.

In all cases (3) implies \(n\le X^{11/21}\): add the first and third exponent inequalities. Cover the chosen factor pairs by \(O(L^2)\) dyadic boxes. The constant change in upper endpoints is absorbed by taking the \(\epsilon\) in Maynard's theorem smaller than \(\epsilon_0/500\). For x equal to X+2 or 2X+2 the absolute sum of prime-count discrepancies over **distinct represented n** is \(\ll_A X L^{-A}\) for every fixed A, because the theorem sums absolute values over all pairs in each box. Multiple representations can only enlarge this last sum. Pay the coefficients by the same Cauchy argument as [M2 §3](M2-pair-kernel.md), using 9 in place of 36.

On the main terms \(1/\varphi([d,d'])\) differs from \(1/[d,d']\) at an aggregate cost \(O(L^3/y)\) per harmonic q weight, by telescoping \(\prod_{p>y}(1+3/(p-1))\) versus \(\prod_{p>y}(1+3/p)\) over the finite range \(p\le X\). Also replacing \(1/(q-1)\) by \(1/q\) is harmless since \(q>z\). The q harmonic mass is bounded. The truncated small-prime product tails and the singular-series conversion are as in M2 §3 and [R9 §4](../../round09/sieve/r9-compensated-marker.md); the prefactor is \(LV(y)\) up to relative \(O(1/L+1/y)\). Thus the **full** large-label term has main term \(A_X\) in both normalizations. For the nonleast restriction each deleted least label contributes exactly one because its cofactor has no prime below q. Applying the exact identity (4) in R9 and its unaltered small-label compensation proves (1).

## 3. A lower bound for the new normalizer

On the selective shell, the first two Bonferroni terms for the adjoined mark give, uniformly,
\[
 \frac{G_q}{V(y)L}\ge s+\tau(\ell-\ell^2/2)+o(1)>s+.00394+o(1),
 \qquad \ell=\log(.072/.04)=\log(9/5).
\]
Indeed, the unrestricted original part contributes \(s+o(1)\) by M2 §2. For a single eligible p the sum of reciprocal totients for \(Z_0<k\le Z_0X^\tau,\ p\mid k\) equals
\[
 \frac1{p-1}\left(V(y)\tau L+O(j^2+G_{Z_0X^\tau}/(p-1))\right),
\]
since \(p\le X^{.072}<Z_0\). Here \(G_W\) denotes the full family harmonic sum of M2, not a restricted q-normalizer. For two distinct labels p,r the same calculation without coprimality gives **at most** \((V(y)\tau L+O(j^2))/((p-1)(r-1))\). If \(pr>Z_0\), the log length may shorten, never lengthen. Sum using Mertens. All this counts a divisor with several eligible primes just once in the actual family.

On the full-family piece \(G_q/(V(y)L)=\kappa+o(1)\) uniformly at fixed T. Put \(k_*(u)=\max(s,k_1,k_2)\). By Mertens and bounded piecewise variation, the range below 1/6 is negligible and
\[
 \limsup A_X\le
 \int_{1/6}^{.3}\frac{du}{u(s+.00394)}
 +\int_{.3}^{1/2-1/T}\frac{du}{u k_*(u)}
 +\frac{4\eta}{.3}(T-5).                                         \tag{4}
\]
For the last term use \(0\le1/\kappa-1/k_*\le\eta/s^2\), and integrate. The second integral uses successively
\[
 (4-7u)/19,\ (10-19u)/39,\ (1-2u)/3,\ (4-7u)/24,\ (10-19u)/40,\ (1-2u)/2
\]
with interior breakpoints \(17/44,\ 3/7,\ 4/9,\ 5/11,\ 10/21\). The branch check and rational log enclosures appear in m3_check.py. At T=100 the right side is <14.014 versus the previous \(4\log98>18.33\). Therefore (2) follows from the strict lower margin
\[
 .942(1+c_{100})-.058(14.014)-4c_{100}>.0068.
\]

## 4. Moving cutoffs: a quantifier restriction

One may choose **some**, not every, \(T_X\to\infty\) so slowly that (1) holds with \(Y_{T_X}=o(1)\) and \(A_X=2\log T_X+O(1)\). For each integer \(n\ge100\) first run the proof with T=n and \(\eta=10^{-5}/n^2\). The constant in (3) may shrink with n. Pick successive increasing X thresholds so both errors in (1), the excess over (4), and the upper-bound error on \(Y_n\) are ≤\(1/n\), also ensuring \(\log\log X\ge n\). For the matching lower bound, on \(10/21<u\le b\) one has \(\kappa\le(1-2u)/2\), so \(A_X\ge\int_{10/21}^b 2\,du/(u(1-2u))+o_n(1)=2\log n+O(1)+o_n(1)\). Include this error at the same thresholds. Taking \(T_X=n\) between successive thresholds proves the claim. It does **not** apply Maynard with a moving epsilon. Both sides still diverge; the unknown additive comparison remains \(N(Q^*)/H-M(Q^*)/M_0\ge-1+\epsilon\). This change of class alone supplies no such comparison.
