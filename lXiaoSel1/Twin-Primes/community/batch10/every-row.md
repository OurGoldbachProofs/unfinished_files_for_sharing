# A positive lower bound on each genuine short-modulus row

## 1. Statement

Use the notation and ordered rows of [the main note §1](both-least.md). Then for **every** pair of distinct primes
\[
              X^{1/12}<p,q,\qquad pq\le X^{.27},
\]
and all sufficiently large integer X,
\[
                         .104\, M_{pq}<N_{pq}<2.195\, M_{pq}.            \tag{1}
\]
There is no exceptional set and no averaging over the phase of the progression. The proof is a vector-sieve computation with a shared small-prime comparison. It is an auxiliary lower bound, **not** (Q), not an asymptotic, and not a claim of priority.

In detail let \(u=\log_X p,\ v=\log_X q\), \(T=X/(pq)+O(1)\) the exact progression length, and V the corresponding complete-period survival fraction in [the translation test](translation-test.md). Set
\[
 s=2.7,\quad F=2e^\gamma/s,\quad f=F\log(s-1).
\]
We prove uniformly
\[
                   2fF-F^2-o(1)\le N_{pq}/(TV)\le F^2+o(1).           \tag{2}
\]
Here \(u,v\in(1/12,.27-1/12)\); in (2) of the translation test, both Buchstab factors lie in \([.5,.568]\). Thus the lower limiting ratio to M is at least
\(4(2\log(17/10)-1)/(s^2\cdot.568^2)>.10418\);
the upper is at most \(16/s^2<2.195\). The lower decimal follows by taking five terms of \(2\sum_{j\ge0}(7/27)^{2j+1}/(2j+1)\) for the logarithm.

## 2. A shared short comparison

First restrict n to be odd, leaving \(T/2+O(1)\) consecutive indices in a progression of step \(2pq\). For \(2<\ell<\min(p,q)\) the two forbidden residues are distinct. Above this range only one applies, except that at p or q neither applies. This proves that the required survival fraction after restricting parity is \(2V\).

For three tests \(I_i\in\{0,1\}\) with \(L_i\le I_i\le U_i\), use
\[
 \prod U_i-\sum_i(U_i-L_i)\prod_{j\ne i}U_j\le\prod I_i\le\prod U_i.     \tag{3}
\]
This follows by telescoping from U to I and using \(0\le I_i\le U_i\); no sign is assumed on the lower polynomials. The same inequality works for more than three tests.

Choose an integer K first, then \(0<\eta<.0002/(4K+6)\). Test 0 is survival at all odd primes \(\ell\le X^\eta\). Divide them into bands \(X^{\eta/2^{j+1}}<\ell\le X^{\eta/2^j}\), \(j\ge0\), ignoring empty bands. Let \(B_j\) be the number of primes in band j hitting **either** forbidden residue. On the band use Bonferroni upper order \(r_j=2K+2j\), namely \(\sum_{m=0}^{r_j}(-1)^m\binom{B_j}{m}\), and lower order \(r_j+1\). Take \(U_0,L_0\) by (3) over the bands.

Under complete-period averaging the band tests are independent. Each band has \(\sum 2/\ell\le C\) for an absolute C by Mertens, hence survival at least \(c>0\), including the bottom band, since \(2/\ell\le2/3\). The gap of the upper and lower expectations is at most \(C^{r_j+1}/(r_j+1)!\). Therefore if \(V_0\) is survival in test 0,
\[
             \mathbb E U_0/V_0=1+O(\epsilon_K),\quad
             \mathbb E L_0/V_0=1+O(\epsilon_K),\qquad
             \epsilon_K=\sum_{j\ge0}c^{-1}C^{r_j+1}/(r_j+1)!\to0.
\]
For example, the product of upper ratios is at most \(\exp(\epsilon_K)\); (3) loses at most \(\exp(\epsilon_K)\epsilon_K\) in the lower ratio. Each expanded divisor has exponent at most \(\eta\sum_j(r_j+1)2^{-j}=(4K+6)\eta<.0002\). In the subtracted terms the band exceeding its upper order is unique. Each divisor is squarefree and involves at most \(2^{\omega_{\rm pr}(d)}=X^{o(1)}\) classes, with \(\omega_{\rm pr}\) the number of distinct prime divisors.

## 3. The two longer tests

Tests 1 and 2 are the remaining odd primes below p for n, and below q for \(n+2\), respectively, excluding p and q themselves. On each separately take the Rosser upper and lower polynomials with levels \(p^s,q^s\). For an ordered descending list of distinct primes \(\ell_1,\ldots,\ell_k\), keep its signed coefficient \((-1)^k\) exactly when all prefix tests
\[
                 \ell_1\cdots\ell_{j-1}\ell_j^3<D
\]
hold for odd j (upper) or even j (lower), D the corresponding level. Empty lists contribute 1. All supported divisors are below D: an untested last index is covered by the preceding cubic test, or the single factor is below the level. Pointwise, grouping discarded terms by their first failing prefix sums the rest to the indicator of no hits at smaller primes; the sign of every such prefix gives precisely the claimed upper or lower direction.

Let \(V_i\) be each individual survival fraction. For the single test, CRT gives independent hit probabilities \(1/\ell\). Uniformly for \(i=1,2\) the mean upper polynomial divided by \(V_i\) is at most \(F+o(1)\), and the lower ratio is at least \(f-o(1)\). Here is the verification for the interval starting at a fixed power. With exponents normalized by the log of the cutoff p or q, first failures at length k have limiting relative integral
\[
               \int \frac1{t_k}\prod_{j=1}^k\frac{dt_j}{t_j}
\]
over the corresponding failed-prefix region \(1\ge t_1>\cdots>t_k>\eta/u\) (or \(\eta/v\)). Indeed the remaining no-hit factor divided by \(V_i\) gives \(1/t_k\) by Mertens, and the prefix itself contributes the reciprocal-prime sums. At fixed \(\eta\) there are only boundedly many possible prefix lengths; omission of a single prime p or q is negligible. Uniformity follows by taking subsequences of \(u,v\) converging in the indicated compact range; all boundary hyperplanes are null.

Removing the lower cutoff only increases these nonnegative integrals. For even failures their unrestricted sum is \(h(s)=1-f(s)\) by [R13 §5](../../round13/sieve/rosser-sign.md), where \(h(r)\) is defined for \(r\ge2\) and \(\int_2^\infty h(r)\,dr=2e^\gamma-3\). For odd failures the first term is \(\int_{s/3}^1 dt/t^2=3/s-1\). After a first success at t, the remaining tests are the even family rescaled by t with parameter \((s-t)/t\). Thus the later total is
\[
                \int_0^{s/3} h((s-t)/t)\frac{dt}{t^2}
                    =\frac{2e^\gamma-3}{s},
\]
giving \(F-1\) in all.

The two long tests are **not** independent. But in any expanded pair of polynomials the only discrepancy from independent expectations occurs if both select the same prime \(\ell>X^\eta\). Their required residues then conflict, and the independent contribution in absolute value, summed over all such pairs, is at most
\[
   \prod_{X^\eta<r<\max(p,q),\ r\ {\rm prime}}(1+1/r)^2
                \sum_{\ell>X^\eta}\ell^{-2}=o_\eta(1)
\]
as \(X\to\infty\) at fixed \(\eta\). The same bound works for the two exact survival indicators by full inclusion-exclusion. As \(V_1,V_2\gg_\eta1\), this is also a relative \(o(1)\) on the scale \(V_1V_2\). Test 0 is disjoint from both. In particular \(2V=(1+o(1))V_0V_1V_2\).

## 4. Passing from complete periods to true intervals

Insert all three tests into (3). For nonnegative upper ratios and lower ratios no larger than their corresponding uppers, the lower expression is increasing in any lower ratio and nonincreasing in any upper one, by differentiating or expanding. We can therefore replace test 0 by \(1+O(\epsilon_K)\) above and \(1-O(\epsilon_K)\) below, and the others by \(F+o(1)\) above and \(f-o(1)\) below in the independent comparison. This gives the two multipliers \(F^2\) and \(2fF-F^2\) up to \(O(\epsilon_K)+o_{K,\eta}(1)\).

In each polynomial the integer-interval error costs at most
\[
             X^{.0002+o(1)}(pq)^s
                       =o\big(X/(pq L^2)\big)
\]
by one unit per compatible residue and the divisor supports above, since \(.0002+(1+s)\cdot.27=.9992\). This step applies to the fixed origin, not an average. First send X to infinity for fixed K and \(\eta\), then K to infinity. This proves (2).

In particular if \(p\le X^{.15}\) and \(q\le X^{.12}\) in the stated range, every such pair works. Separately, [R37](../../round37/lead/chen-rows.md) at \(\beta=.25,s=.18\) gives for all but \(O_A(D/L^A)\) primes p in each corresponding dyad \((D,2D]\) many n with least divisor p, quotient of at most two prime factors and **prime** \(n+2\): \(.18(1-.15)>.15\). The n in that result cannot be the n in (1), since here \(n+2\) is necessarily composite. Neither statement bounds the centered square on the much larger .70 range.
