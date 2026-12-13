# A moving small-factor projector on reflected primes

For \(1/3\le T<1/2\) and \(n\ge2\), let \(M_T(n)=\sum_{q^e\parallel n,\,q\le n^T} e\). In a sum over primes \(p\le N-2\), put \(n=N-p\), set \(A_T=\sum 1_{M_T\le1}\), and set \(S_T=\sum\lambda(n)(1_{M_T=0}-1_{M_T=1})\). Write \(D_b\) for the number of distinct prime summands with a prime complement or a complement \(rq\) satisfying \(r\le q^b\), where \(r,q\) are primes, \(r\le q\).

Three factors greater than \(n^T\) have product strictly greater than \(n\). Two factors no greater than \(n^T\) cannot make a semiprime of size \(n\). Thus \(M_T=0\) allows only a prime or a semiprime with both factors large; \(M_T=1\) allows only a semiprime with one small factor or a triple with one small factor. The marked semiprime satisfies \(r\le n^T\) exactly when \(r\le q^{T/(1-T)}\). It follows pointwise that
\[
2D_{T/(1-T)}(N)=A_T(N)-S_T(N).
\]
This includes primes powers with their ordinary multiplicities; e.g. a square of a prime is in the unmarked balanced-pair class. Every prime or semiprime is in \(A_T\), so Proposition 2.2 of Guo et al. gives \(A_T>2.05987786939020877659H_N\) throughout its common range. A uniform one-sided \(S_{1/3}\le2.05 H_N\) hence suffices for \(D_{1/2}>.004938934695 H_N\), or \(G(1.5)\), for every sufficiently large even integer. This is a **conditional interface**. The proved gross bound does not give the signed bound. If \(C_T\) counts the one-small triples then \(A_T=D_{1,2}+C_T\); this identity can retain their contribution on both sides. A uniform shifted-prime upper-sieve estimate for a nonnegative count alone cannot price the opposite signs.

The integer check compares this identity to independent two-prime power tests at \(T=1/3,7/19,3/8\) for every integer \(2\le n\le10^6\) and on complete reflected rows for every even \(4\le N\le4096\) and five larger even totals. At \(T=1/3, N=10^6\), \((A,S,D)=(43070,-15752,29411)\). No asymptotic estimate for \(S\) follows from a finite check.

[Primary gross bound, Proposition 2.2](https://arxiv.org/html/2612.04463v1#S2.SS1) · Reproducible check · Integer data
