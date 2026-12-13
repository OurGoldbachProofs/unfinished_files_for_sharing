# A semiprime description of the outstanding exceptional set

For dyadic \(X\), put \(L=\log X\), \(Y=X/L^6\), and let \(Y_N\) count distinct \(p\) with \(N=p+rq\), all three variables prime, \(rq\ge Y\), and \(X^{1/5}\le r\le X^{1/4}/L^2\). For all sufficiently large \(X\) these are ordered products with \(r^4\le X/L^8<rq\), so \(r<q^{1/3}\) and \(p\) is counted once. Thus a positive value gives \(G(4/3)\) for this \(N\) using a genuine semiprime complement.

In [Matomäki, Lemma 3](https://users.utu.fi/ksmato/wp-content/uploads/sites/1432/2025/04/Goldbach_k2pl2p1.pdf#page=4), set \(k=Q_\ell=1\) and take \(d_{1,\ell}\) to be the prime indicator of this fixed interval. For \(N\in[X/2,X]\), removing \(rq<Y\) costs at most \(2Y\), by the two possible prime-factor orientations. The singular factor is \(2C_N(r-1)/(r-2)\) for \(r\nmid N\) and zero otherwise. Only boundedly many primes \(r\ge X^{1/5}\) divide \(N\), and their removal changes the reciprocal-prime main term by \(O(X^{-1/5})\). [The normalization and uniform integral estimate](astra-almost-all-173.md) give
\[
 \frac{Y_N}{H_N}
 =2\int_{1/5}^{1/4}\frac{du}{u(1-u)}
    + O\!\left(\frac{\log L}{L}\right)
 =2\log(4/3)+O\!\left(\frac{\log L}{L}\right)
\]
outside \(O_A(X/L^A)\) even integers, for any fixed \(A>0\). Here one applies the original square bound with power \(A+6\) and row tolerance \(X/L^3\); displacement of the upper prime exponent by \(2\log L/L\) is absorbed in the displayed error.

Consequently the set of even \(N\in[X/2,X]\) with \(Y_N\le .57H_N\) has \(O_A(X/L^A)\) elements. It is defined solely by genuine semiprime representations. Outside it, the stronger \(G(4/3)\) already holds. To obtain eventual \(G(1.5999)\) from [the one-sided estimate](one-sided-sector-169.md), its level-.864 discrepancy upper \(o(H_N)\) need only be proved uniformly **inside** this explicit exceptional set, taking dyadic \(X\) through powers of two. The lemma bounds the cardinality of the set and leaves that uniform exceptional estimate open. This reduction makes no improvement to the all-even unconditional endpoint.

## A prescribed small multiplier on almost every even total

The same lemma gives a more specific representation if the exceptional set may change. Put \(r(N)=\min\{p\ge3:p\text{ prime},\ p\nmid N\}\). Uniformly for \(X/2\le N\le X\), one has \(r(N)\le 2\log X\) for large \(X\), since the product of the odd primes up to \(2\log X\) exceeds \(X\) by the PNT.

Apply Lemma 3 to a **single** multiplier \(r\) at a time, for all primes \(3\le r\le2L\), with absolute row tolerance \(X/L^5\). The square estimate with exponent \(A+12\) and a union over at most \(2L\) choices exclude \(O_A(X/L^A)\) even totals in all. Its implied constant depends only on the log exponent and the fixed support exponent \(3/4\), so the growing family is legitimate. For each remaining total and each \(r\nmid N\) in the family, the singular main term, in units of \(H_N\), is
\[
 \frac{2}{r}\frac{r-1}{r-2}\left(1+O\left(\frac{\log L}{L}\right)\right).
\]
Indeed remove \(m\) or \(N-m<X/L^6\) from the defining integral, bounding both discarded ends by \(O(X/L^6)\). In the interior both logarithms, including \(\log(m/r)\), equal \(L+O(\log L)\) uniformly for \(r\le2L\). The count of actual representations with \(rq<X/L^6\) is at most \(X/L^6\). These absolute errors and the row tolerance are \(o(H_N/r)\). Consequently **for every admissible \(r\le2L\) simultaneously** there are \(>1.8H_N/r\) prime summands with \(rq\ge X/L^6\). Taking \(r=r(N)\) gives a canonical semiprime-only exception criterion. Such \(q\) satisfies \(q\ge X/(2L^7)\). With \(b_X=\log(2L)/(L-8\log L)\) one has \(r(N)\le q^{b_X}\) and \(b_X\to0\). This tends to \(G(1)\) on the complement through representations with a genuine semiprime, even when the multiplier is prescribed by \(N\). It yields no all-even bound on the exceptional set.

For the uniform proof, Fouvry and Radziwiłł's [Corollaries 1.4 and 1.5](https://arxiv.org/pdf/1811.08672#page=5) do not supply the sector estimate in this note. The first treats unrestricted \(\Omega(m)=2\) at \(17/33-\epsilon\), with \(|a|\le x/12\); the sector consists of two polynomial-size factors and needs residue \(a=N\). The second's larger modulus range estimates a divisor-sum sieve weight. Neither corollary estimates the signed discrepancy on the specified prime products at level .864 for these exceptional \(N\).
