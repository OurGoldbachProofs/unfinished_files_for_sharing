# Transferring a fixed Goldbach count to a thinner semiprime sector

**Batch 151, author proof.** For even \(N\) let \(D_b(N)\) count primes \(p<N\) for which \(N-p\) is prime or \(N-p=rq\) with primes \(r\le q,\ r\le q^b\). Use Guo–Li–Luo–Shen–Yan's normalization
\[
 C_2=\prod_{\ell>2}\left(1-\frac1{(\ell-1)^2}\right),\qquad
 C_N=C_2\prod_{\ell\mid N,\ \ell>2}\frac{\ell-1}{\ell-2},
 \qquad H_N=C_NN/(\log N)^2 .
\]
Their Theorem 3.12 asserts \(D_{b_0}(N)>M H_N\) for all even \(N\ge E_7(14000)\), where \(b_0=349999/500000\) and \(M=3439258/10^{12}\). We take that published preprint result as input, including its own dependencies. We prove an independent classical estimate for the amount lost when \(b\) is lowered. All ensuing improvements in \(b\) are for sufficiently large even \(N\), with an unspecified threshold. [Guo et al., Definition 1.1 and Theorem 3.12](https://arxiv.org/html/2612.04463v1#S3.SS4)

**Collar lemma.** For every fixed \(1/3<b<b_0<1\),
\[
 \limsup_{\substack{N\to\infty\\2\mid N}}
 \frac{D_{b_0}(N)-D_b(N)}{H_N}\ \le\ 8\log(b_0/b).
 \tag{1}
\]
The restriction \(b>1/3\) simplifies the coprime principal term and includes all numerical applications below. The conclusion is pointwise along all sufficiently large even integers in the usual limsup sense. Its errors need not be uniform when \(b\) changes with \(N\).

### Proof of the collar lemma

Write \(L=\log N\), \(t=b/(1+b)\), \(t_0=b_0/(1+b_0)\). A prime remainder contributes equally to both counts. Every remainder \(n\) in the difference has unique ordered distinct prime factors \(r<q\), with \(n^t<r\le n^{t_0}\). Enlarging to a closed interval covers any boundary equality. Squares are absent because \(t_0<1/2\). Remove \(n<N/L^4\) at cost \(O(N/L^4)=o(H_N)\) by counting all integers. Fix \(\eta>0\) sufficiently small that \(t-\eta>1/4\) and \(1-t_0-\eta>t_0\). For large \(N\) all remaining collar products belong to the set
\[
 \mathcal A=\{n=rq<N:\ N^{t-\eta}\le r\le N^{t_0},\
                  N^{1-t_0-\eta}\le q\le N,\quad r,q\text{ prime}\}.
 \tag{2}
\]
Indeed \((N/L^4)^t>N^{t-\eta}\) and \(q=n^{1-\log_n r}\ge (N/L^4)^{1-t_0}>N^{1-t_0-\eta}\). The factor intervals are disjoint, so each \(n\) occurs once. Enclosing the sector this way avoids an estimate for distribution on a sloping boundary.

Put \(X=|\mathcal A|\). Dropping the lower bound on \(q\), the uniform prime number theorem at \(N/r\ge N^{1-t_0}\) and partial summation over the smaller prime give
\[
 X\le \sum_{N^{t-\eta}\le r\le N^{t_0}}\pi(N/r)
 \le \frac NL\left(\int_{t-\eta}^{t_0}\frac{du}{u(1-u)}+o(1)\right).
 \tag{3}
\]
Indeed the summand is at most \((1+o(1))N/[r L(1-\log_Nr)]\) uniformly, and the prime reciprocal sum against this smooth function tends to the stated integral. Radial endpoints at \(n=N\) can be taken open. Each complementary prime \(p=N-n<z\) contributes at most once and will cost \(O(z)\).

For distribution use Yang Liu, Peter Park and Zhuo Qun Song, Theorem 3.2, with the full set of ordinary primes, two distinct factors in the two fixed power intervals of (2), product cutoff \(n<N^u\) with \(u=1\), and \(\theta=1/2-\varepsilon\), \(0<\varepsilon<1/4\). The full prime set meets the paper's density, Siegel–Walfisz and positive level-of-distribution hypotheses by the ordinary prime theorems. For every fixed \(A>0\), the result gives
\[
 \sum_{d\le N^\theta}\max_{(a,d)=1}
 \left|\#\{n\in\mathcal A:n\equiv a\bmod d\}
       -\frac{\#\{n\in\mathcal A:(n,d)=1\}}{\phi(d)}\right|
 \ll_{\varepsilon,A,\eta,b,b_0} N L^{-A}.
 \tag{4}
\]
The authors specify the interval-restricted product family and the maximum over reduced residues in their theorem statement. Motohashi is the original convolution principle. Formula (4) concerns the entire semiprime. It permits a sieve modulus of size \(N^\theta\) without attaching the smaller prime factor \(r\) to that modulus. [Liu–Park–Song, Theorem 3.2](https://doi.org/10.1007/s40993-017-0089-3) · [Motohashi, Proc. Japan Acad. 52 (1976), 273–275](https://doi.org/10.3792/pja/1195518296)

Choose \(D=N^\theta,\ z=D^{1/2}\). Sieve \(N-n\) over primes \(\ell<z,\ \ell\nmid N\). Omitting primes dividing \(N\) preserves an upper bound, and includes the parity correction at 2 automatically since \(N\) is even. Every squarefree sieve modulus \(d\) is coprime to \(N\), so \(a=N\bmod d\) is one of the residues allowed by (4). Both prime factors of every \(n\in\mathcal A\) exceed \(N^{1/4}>z\). Thus \((n,d)=1\) identically for the sieve moduli, including composite \(d\), and the principal term in (4) is exactly \(X/\phi(d)\). No imprimitive-residue formula is needed. Every prime \(p\ge z\) survives, including any \(p\mid N\).

The dimension-one upper linear sieve at \(s=\log D/\log z=2\) bounds the count by
\[
 (F(2)+o(1))X V_N(z)+O_A(NL^{-A}),\qquad
 F(2)=e^\gamma,\qquad V_N(z)=\prod_{\ell<z,\ \ell\nmid N}
              \left(1-\frac1{\ell-1}\right).
\]
The dimension bound is uniform in even \(N\): omitting further primes decreases the reciprocal partial products, and the full product over odd primes obeys the dimension-one upper Mertens bound. The classical upper weights have modulus at most 1, so (4) pays the entire remainder. The upper-bound form of the linear sieve with this one-sided dimension condition is Friedlander–Iwaniec, *Opera de Cribro*, Theorem 11.12. [Matomäki, §2, Lemma 2, including the one-sided dimension hypothesis and the linear upper function](https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/Goldbach_k2pl2p1.pdf#page=3)

For \(\ell>2\) the identity
\[
  1-\frac1{\ell-1}=(1-1/\ell)\bigl(1-(\ell-1)^{-2}\bigr)
\]
and Mertens' theorem give
\[
 V_N(z)=(1+o(1))\,2 C_N e^{-\gamma}/\log z
\]
uniformly in even \(N\). The tail of the convergent twin-prime product is \(1+O(1/z)\), and the omitted \(N\)-dependent correction at \(\ell\mid N,\ell\ge z\) has logarithm \(O(\log N/(z\log z))\). The factor 2 restores the missing ordinary Mertens factor at 2. Consequently \(F(2)V_N(z)=(4/\theta+o(1))C_N/L\). Since \(C_N\ge C_2>0\), \(O(z+N/L^4+N/L^A)=o(H_N)\) for \(A>2\). Combining with (3) yields a limsup at most
\[
 \frac4\theta\int_{t-\eta}^{t_0}\frac{du}{u(1-u)} .
\]
First take the limsup with \(\eta,\varepsilon\) fixed, then let \(\eta,\varepsilon\downarrow0\). The integral tends to \(\log(b_0/b)\) and \(4/\theta\to8\), proving (1). In units of the full binary singular series \(2C_N\) the coefficient would be 4.

### Two numerical consequences

If the original fixed-sector count is at least \(M' H_N\) eventually, (1) gives
\[
 \liminf_{2\mid N,\ N\to\infty}D_b(N)/H_N
 \ge M'-8\log(b_0/b).
 \tag{5}
\]
It therefore gives \(G(1+b)\) whenever \(b_0 e^{-M'/8}<b<b_0\). There is an infimum, with no strict positivity at equality ensured by (5).

1. **Theorem statement alone.** For \(M'=3439258/10^{12}\), the lower endpoint in \(1+b\) is about \(1.69999769906584950139\). The smallest twelve-decimal choice above that endpoint is **1.699997699066**. At eight decimal places the choice is **1.69999770**.
2. **Printed cost breakdown on the identical sector.** Before its final bad-sector subtraction, the proof gives the exact rational
\[
 A=\frac{37266458018213287132414810713903145151123}
 {15750000000000000000000000000000000000000}
\]
after already paying \(1/25000\). Immediately before Theorem 3.12 the paper bounds those finite errors by
\[
 B=\frac{21}{10^6}+\frac{3}{10^7}\frac{739.3281823}{18}
   =\frac{19993281823}{600000000000000}.
\]
Here \(739.3281823\) is a conservative printed upper bound. The original bad-sector coefficient is \(K=6.633776680679\). Keeping every original wall and the paper's original analytic estimates gives the lower coefficient
\[
 M_* = A+1/25000-B-K\log(1/b_0)
      =0.00001011712235671179049\ldots .
\]
Only the unused portion of the same finite fee has been reclaimed. This arithmetic strengthening on the **original** sector retains its stated half-line. Combining it with the asymptotic collar gives an unspecified eventual threshold at each new \(b\). The endpoint in \(1+b\) is about \(1.69999711475488282675\). The smallest twelve-decimal choice is **1.699997114755**, or **1.69999712** at eight places. [Guo et al., unchanged sector and finite costs, pp. 33–34](https://arxiv.org/html/2612.04463v1#S3.SS4)

The strict decisions can be reproduced with rational arithmetic alone. For \(x>1\), set \(z=(x-1)/(x+1)\) and \(S=2\sum_{j=0}^{31}z^{2j+1}/(2j+1)\). Use \(S\le\log x\le S+2z^{65}/[65(1-z^2)]\) both at \(x=1/b_0\) and at \(x=b_0/b\). The following outward intervals enclose the lower-bound coefficient \(M'-8\log(b_0/b)\).

| Basis | \(b\) | Enclosure |
|---|---:|---:|
| Theorem statement | .699997699065 | \((-9.71,-9.70)\,10^{-12}\) |
| Theorem statement | .699997699066 | \((1.71,1.73)\,10^{-12}\) |
| Original fee breakdown | .699997114754 | \((-1.010,-1.008)\,10^{-11}\) |
| Original fee breakdown | .699997114755 | \((1.33,1.35)\,10^{-12}\) |

**Prior rational.** At \(b=228899/327000\), \(8\log(b_0/b)=0.00001209266055\ldots\), exceeding \(M_*\) by \(0.00000197553819\ldots\). Thus (5) cannot certify \(G(555899/327000)\). The prior author note used a different argument, moving the *entire* excluded sector and claiming the \(6.633776680679\) price and the same finite error there. An upper estimate of an excluded sector does not imply the same price on its set difference with another sector by subtraction. The previous rational remains a separate author-level transfer on the preprint's analytic inputs, pending independent review of the moved-wall estimates. This collar proof does not attest its explicit threshold. [Previous author derivation](../weekly-m4-sources/sector-derivation.md) · Prior status
