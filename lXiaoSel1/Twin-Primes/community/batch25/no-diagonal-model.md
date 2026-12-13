# Why a bound for different columns is not the missing lower bound

**An obstruction using artificial sets.** No claim about primality of elements of the sets. Use [occupied-rows](occupied-rows.md) notation, with \(I=(X,2X]\), integer X, \(z=\log\log X,\ w=\exp(z^2)\). There are two infinite binary sets \(A_0,A_1\), zero on all sufficiently small integers. They satisfy the following simultaneously, with \(f_i=1_{A_i}\).

* Every large selected n has \(P^-(n)>\exp((\log\log n)^2)\). With weights \(\log n\) both pass the one-site progression test and all fixed uniformity tests (1)–(2) of [batch23](../batch23/matching-model.md), including polynomial-length intervals and their log-power savings. This support cutoff is deliberately **smaller** than the stronger one in that note.
* \(A_0\) has no pairs at distance 2. For \(A_1\), the number of such pairs in I is \((\mathfrak S+o(1))X/L^2\).
* Both satisfy the different-column estimate of ND:
\[
 \sup_{4<q\le 2X}|N_{f_i}(q)-N_g(q)|=o(X/L^2).
\]
In this formula the supremum is over **all integer q in the displayed range** and there is only the one interval I. At the same time, \(\sup_{4<q\le 2X}|T_{f_1}(q)-T_g(q)|=o(X/L^2)\), whereas \(T_{f_0}=N_{f_0}\) identically. On the prime-indexed saturation family we consequently have, for \(i=0,1\),
\[
 \mathbb E_r\left|\frac{L^2}X(T_{f_i}-T_g)
                  -(i-1)\mathfrak S e^{-2\lambda_r}\right|\longrightarrow0.
\]
In particular the extra mean lower test in occupied-rows §4 holds for the second set and fails for the first.

## Construction and simultaneous convergence

On each dyad \([B,2B)\) with B a sufficiently large power of 2, put \(w_B=\exp((\log\log(2B))^2)\) and \(p_n=W_{w_B}(n)/\log n\). These are \(O((\log\log n)^2/\log n)\). Use mutually independent Bernoulli inclusions of means \(p_n\) for \(A_1\). For \(A_0\), use independent blocks \(\{6j-1,6j+1\}\) with the same marginals but with the two events disjoint; all other sites are impossible. Take the initial cutoff at a power of 2; no relevant pair straddles it, as the intervening even integer 6j cannot be a power of 2. These are the only pairs at distance 2 not blocked by 2 or 3.

The one-site progression and cube tests follow by [batch23 §§2–4](../batch23/matching-model.md). To spell out the changes, the off-block deterministic factor is \(W_{w_B}\), each test has boundedly many dyad splits, and any finite CRT list can use ordinary Bonferroni at \(C\log L\) since the total root sum is \(O(\log z)\) and the rounding modulus at most \(\exp(O_C(z^3))=X^{o(1)}\). After the common small-prime cutoff in the cube test, distinct vertices give \(O_k(1/\ell^2)\) local costs, while coincidences and separations by 2 occupy \(O_k(1/H)\) of the cubes in an interval of length H. Restricting a test to a residue class fixes unit roots as before; primes dividing the modulus above the large cutoff cost \(O(L/w)\). All concentration estimates apply with maximum block size two. The asserted count for \(A_1\) follows by the same two-root sieve and concentration.

Require q greater than 4: for q=4 two sites from distinct columns can still be at distance two. In the stated range, in each row distinct columns use disjoint blocks. Hence expansion of N without repeated columns shows \(\mathbb E N_{f_i}=N_p\) exactly for both laws, without any degree restriction. For the independent law \(\mathbb E T_{f_1}=T_p\) as well. Each sum has bounded differences: changing a site affects at most two rows and a bounded number of factors of modulus at most one in (1). Thus for fixed q the probability of deviation \(>X^{2/3}\) is \(\le 2\exp(-c X^{1/3})\) for some absolute \(c>0\). Sum over all q and X and apply Borel–Cantelli; no independence across rows or across different tests is required.

It remains to change the dyadic means to the **exact** g of ND. On I we have \(w\le w_B\le w'=w(1+O(z/L))\) for the participating dyads. Brun–Titchmarsh in the interval from w to \(w(1+Cz/L)\) gives \(\sum_{w<\ell\le w'}1/\ell\ll1/(zL)\), since the logarithm of this interval length is \(\sim z^2\). Thus the normalization change costs \(O(X/(zL^2))\) by the ordinary one-site mean. The deleted sites cost at most
\[
 \frac1L\sum_{w<\ell\le w'}\ \sum_{n\in I,\ \ell\mid n}W_w(n)
 \ll X/(zL^2).
\]
Indeed \(W_w(\ell m)=W_w(m)\), and \(X/\ell=X^{1-o(1)}\) permits the same one-site sieve on m. Both polynomials N and T are Lipschitz with an absolute constant for the site-wise sum norm, by telescoping in (1). This proves the uniform comparison and then the final formula by [the model case of the anchored calculation](anchored-saturation.md).
