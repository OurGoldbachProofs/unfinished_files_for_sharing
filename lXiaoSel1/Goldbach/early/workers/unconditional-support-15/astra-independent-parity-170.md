# B170 independent review of the proposed Liouville cancellation

**PASS for the B169 refutation and both mean formulas.** I inspected photo 3 of the user's four-image group. Its displayed summation has \(p<N\) prime, \(2\le N-p\) and \(\Omega(N-p)\le2\), with summand \(\lambda(N-p)\). Its context is all sufficiently large even integers. There is no lower cutoff on the least prime factor. Thus this is precisely \(S_0(N)\) in B169. The estimate \(S_0(N)=o(N/\log^2 N)\) is false on the actual integers; even a uniform \(O(N/\log^2 N)\) bound fails. This disposes of the proposed intermediate lemma for \(G(1)\). The truth of \(G(1)\) is unaffected.

## A short independent contradiction

There is a direct dyadic proof which does not require the evaluation of \(S_T\) or the singular series. The negative terms in the sum of \(S_0(N)\) over even \(X/2<N\le X\) are ordered prime pairs, at most \(\pi(X)^2=O(X^2/\log^2 X)\). For a positive subfamily, take odd primes \(X/3<p\le X/2\), odd primes \(r\le X^{1/10}\), and primes \(X/(4r)<q\le X/(3r)\). Then \(q>r\), \(N=p+rq\) is even in the required interval, and \(rq\) contributes \(+1\). Distinct triples give distinct counted pairs \((N,p)\) by unique factorization and the strict size ordering. The prime number theorem gives \(\gg X/(r\log X)\) choices of \(q\), uniformly in \(r\), and \(\gg X/\log X\) choices of \(p\). Summing \(1/r\) over the permitted odd primes gives \(\log\log X+O(1)\). Consequently the dyadic signed sum is \(\gg X^2\log\log X/\log^2 X\). A uniform \(O(N/\log^2 N)\) would give only \(O(X^2/\log^2 X)\). The extra logarithm is the contribution of the unrestricted small prime factor.

## Verification of the leading constants

Let \(1/3\le T<1/2\) be fixed, \(L=\log Y\), and \(c_T=\log((1-T)/T)\). For \(n\) odd, the total semiprime count up to \(Y\) is \(Y\log L/L+O(Y/L)\). One can first restrict the smaller prime to \(r\le Y^{1/8}\). In the inner prime count at \(Y/r\), replacing \(1/\log(Y/r)\) by \(1/L\) costs \(O(Y/L)\) after summation, by \(\sum_{p\le u}(\log p)/p=O(\log u)\). The remaining smaller primes range over a fixed interval in exponent and have bounded reciprocal mass. Omitting the factor 2 changes only the error. Prime complements, prime squares and semiprimes with both factors \(>n^T\) are all \(O_T(Y/L)\). Squares have multiplicity two in \(\Omega\) and keep positive sign for \(f_0\).

To check the triple coefficient, take \(\delta=(1-2T)/4\). Among \(rqs\le Y\) with \(r\le (rqs)^T<q\le s\), remove products below \(Y/L^2\) and first restrict \(r\le Y^\delta\). Both comparison cutoffs for \(q\), namely \(Y^T\) and \((Y/L^2)^T\), exceed \(Y^\delta\) eventually. The small factor is unique, so restoring low products to either comparison count costs \(O(Y/L^2)\) in total. For the part \(r>Y^\delta\), the possible smaller factors \(r,q\) each have bounded reciprocal-prime mass on polynomial ranges. The prime count at \(Y/(rq)\ge Y^{1/3}\) then gives \(O_T(Y/L)\).

For \(Z=Y/r\), the ordered balanced-pair count with \(q>Z^a\) is
\[
 \frac{Z}{\log Z}\int_a^{1/2}\frac{dt}{t(1-t)}
       +O\!\left(\frac{Z}{\log^2 Z}\right).
\]
This follows by partial summation of the PNT; counting \(s\ge q\) instead of all \(s\le Z/q\) costs at most \(O(\pi(\sqrt Z)^2)\). The two values \(a=T/(1-v)\), \(T(1-2\log L/L)/(1-v)\), \(v=\log r/L\), remain in a compact subinterval of \((0,1/2)\) for each fixed \(T\). Their replacement by the former costs \(O_T(Y(\log L)^2/L^2)\) in total. The main reciprocal-prime sum has multiplier
\[
 F(v)=\frac{1}{1-v}\log\frac{1-v-T}{T}=c_T+O_T(v).
\]
Hence the odd triple count is \(c_TY\log L/L+O_T(Y/L)\). This treatment includes large equal factors; repeated small factors are excluded by the multiplicity definition. At \(T=1/3\), cubes on the boundary have three small factors. These constants are for fixed \(T\), with no uniformity at \(T\uparrow1/2\).

Relative to \(f_0\), the modified \(f_T\) flips each skew semiprime from \(+1\) to \(-1\) and adds each triple with exactly one small prime at \(+1\). There are no further terms because three prime factors strictly greater than \(n^T\) cannot divide \(n\). Thus the two odd-integer mean coefficients are \(a_0=1\) and \(a_T=1-2+c_T=c_T-1<0\).

Summing the odd cumulative counts at \(Y=X-p\) over odd primes \(p\) gives the even reflected sum. The single prime 2 costs \(O(X)\). For \(X-p\ge X/(\log X)^3\), the slow logarithmic quotient can be replaced by \(\log\log X/\log X\) with error \(O((\log\log X)^2/\log^2X)\) per unit \(X-p\). The remaining short interval is negligible. The PNT gives \(\sum_{p\le X}(X-p)=X^2/(2\log X)+O(X^2/\log^2X)\). The complete signed sums are therefore
\[
 \frac{a_i}{2}\frac{X^2\log\log X}{\log^2X}
       +O_T(X^2/\log^2X),
\]
and the dyadic signed sums have leading coefficient \(3a_i/8\). These steps require no shifted-prime hypothesis. [Ordinary prime-counting estimates](https://arxiv.org/abs/1002.0442)

## Normalization and logical scope

In the half-singular-series normalization \(H_N=C_NN/\log^2 N\), the mean of \(C_N\) over even integers is one. For odd squarefree \(d\), expand the correction with coefficient \(\prod_{\ell\mid d}1/(\ell-2)\); the limiting divisibility frequency among even integers is \(1/d\). The resulting absolutely convergent product is \(C_2\prod_{\ell>2}(1+1/(\ell(\ell-2)))=1\). Partial summation over the even integers gives dyadic denominator \(\sum H_N\log\log N\sim (3/16)X^2\log\log X/\log^2X\). This explains the ratio **\(2a_i\)**. The comparison with \(N\log\log N/\log^2N\) has the same coefficient.

By positivity of the denominator weights, every sufficiently large dyadic interval contains an even integer with \(S_0(N)/(H_N\log\log N)\ge2-o(1)\), and an even integer, possibly different, with \(S_T(N)/(H_N\log\log N)\le 2(c_T-1)+o_T(1)\). Neither conclusion asserts a pointwise asymptotic or a positive exceptional density. The second rules out a uniform **two-sided** \(S_T=o(H_N)\), while a pointwise upper bound in the useful direction remains open. The obstruction uses the unsifted support in the photograph. A signed row with a least-prime cutoff, different weights or an explicit centering term has a different mean and requires its own analysis.

Candidate SHA-256 `fed8c311efdda1b4f5fa17d88d6c036e7008ab40567b4c0cfa6a2ec13e329f2e`. Photo 3 SHA-256 `b9941ef29d4e3cfc0c82def0a45d5cbb77270cffcf5cdc151a929f0c946731b4`. This is an unconditional paper proof of a route obstruction. No new Goldbach representation theorem, Lean artifact, or public submission was produced.
