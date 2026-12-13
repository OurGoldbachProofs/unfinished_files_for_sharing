# Narrow-band transfer from \(1.4\) to \(1.399\)

**PASS, independent paper review.** Assume **(L)**: for every sufficiently large even \(N\), \(D_{1,1.4}(N)>(31/500)H_N\). Then every sufficiently large even \(N\) satisfies
\[
 D_{1,1.399}(N)\ \ge\ \frac{15804473}{5699943000}\,H_N>0 .
\]
Here \(D_{1,a}\) counts primes \(p\) for which \(N-p=rq\), with \(q\) prime, \(r=1\) or prime, and \(r\le q^{a-1}\). Write \(H_N=C_NN/\log^2 N\), with \(C_N=C_2\prod_{s\mid N,\ s>2}(s-1)/(s-2)\) over primes and \(C_2=\prod_{s>2}(1-(s-1)^{-2})>0\). Li–Liu's count and normalization

**Uniform row bound.** For odd prime \(r\nmid N\), set \(H=\lfloor N/r\rfloor\), \(R=\lfloor\sqrt H/\log^{10}H\rfloor\), and suppose \(r\le R\). The two forms \(t,N-rt\) forbid one class at \(2\) and at odd \(s\mid Nr\), and two elsewhere. For \(s=r\), the second form has no root. CRT gives \(|e_d|\le\nu(d)=\prod_{s\mid d}\nu(s)\) for squarefree sieve divisors. The finite Selberg remainder is at most \(\sum_{d\le R^2}\tau_6(d)\ll R^2\log^5(2R)\ll H/\log^{15} H\). The cutoff can exclude prime outputs \(\le R\) from either form, costing at most \(2\pi(R)\) in total by injectivity of each form. At \(t=H\) the second form is still positive. [Tao, Lemma 29, Theorem 30 and proof of Theorem 32](https://terrytao.wordpress.com/2015/01/21/254a-notes-4-some-sieve-theory/)

In the fixed model only \(2\) has one forbidden class. Its singular series is \(2C_2\), hence \(J_0(R)\sim\log^2R/(4C_2)\). At one exceptional odd prime \(s\), write the finite denominator as \(A+h(s)B\) using squarefree summands excluding \(s\), cut off at \(R\) and \(R/s\), respectively. Positivity gives \(A\ge B\) after any previous changes. Replacing \(2/(s-2)\) by \(1/(s-1)\) costs at most the reciprocal factor \((s-1)/(s-2)\), since the difference after scaling the old denominator by \((s-2)/(s-1)\) is \((A-B)/(s-1)\). Iteration is exact. Factors of \(N\) above \(R\) enlarge the upper bound. As \(\log R\sim\tfrac12\log H\), for each fixed \(\epsilon>0\) the row count is at most
\[
 (16+\epsilon)C_N\frac{r-1}{r-2}\frac H{\log^2H}
       +O(H/\log^3 H).
\]
Only the fixed model supplies an asymptotic. Its threshold is independent of the number and sizes of the moving exceptional primes. [Local row proof](../workers/derive-weh-uniform-selberg-15/parent-answer.md)

**Band and slack.** The removed band is \(q^{.399}<r\le q^{.4}<q\). It excludes \(r=1\), squares and \(q=2\). Distinct prime factors have a unique permissible ordering. For \(\delta=10^{-5}\), the part \(rq\le N^{1-\delta}\) costs at most \(N^{1-\delta}+1\) possible \(p\)'s globally. For \(r\mid N\), including \(2\), one must have \(p=r\), giving at most \(\omega(N)\). Otherwise \(N^\alpha<r<N^\beta\), where \(\alpha=(1-\delta)399/1399,\ \beta=2/7\). Uniformly \(H\ge N^{5/7}/2\) and \(R\gg N^{5/14}/\log^{10}N>N^\beta\) eventually.

Prime Mertens gives \(\sum 1/r=\log(\beta/\alpha)+o(1)\) on this fixed band. The extra sum \(\sum1/[r(r-2)]\) is \(O(N^{-\alpha})\), and all row remainders together are \(O(N/\log^3 N)\). Dividing by \(H_N\) yields a loss at most \((16+\epsilon)b+o_\epsilon(1)\), where \(b=\log(\beta/\alpha)/(1-\beta)^2\). The floor error is uniform since \(N/r\ge N^{5/7}\). Independently using exact fractions and \(\log u\le u-1\) gives
\[
 16b\le8044688/142498575,\qquad
 s=31/500-8044688/142498575=15804473/2849971500.
\]
First choose \(\epsilon b<s/4\). Then choose the even-\(N\) threshold so all remaining errors use less than \(s/4\) and (L) applies. Rational receipt

**Provenance.** Li–Liu v2 Theorem 1.3 states (L) under its \(\mathrm{WEH}(0.999)\). That attribution carries the recorded \(r_2\) support and \(H_9\) range discrepancies. The independent implication proved here begins at (L). A derivation of (L) from a corrected WEH or GRH, unconditional \(G(1.399)\), and Lean verification remain open in this review. All eight frozen SHA-256 hashes matched. [Li–Liu, Theorem 1.3](https://arxiv.org/pdf/2606.05224v2#page=5) · Source audit · Review manifest
