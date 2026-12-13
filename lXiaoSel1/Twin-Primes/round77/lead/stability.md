# R77 | A fixed-function obstruction and the cost of changing sparse prime values

The lower and upper inputs here are [the one-fifth estimates (1)](fifth.md). No upstream Elliott theorem is needed. We are testing a possible **extension**, not contradicting the range stated in [00](replacement.zh.md).

Write \(Y=1_{P^->X^{1/5}}\) and \(L=\log X\). For a fixed completely multiplicative g of modulus one define the normalized, symmetrized real statistic
\[
 M_X(g)=\Im[\lambda Y,gY],\qquad [a,b]=\frac{\sum_{X<n\le2X}
       (a(n)b(n+2)+b(n)a(n+2))}{2H}.
\]
The desired mixed test in R77 is on the **specific** function \(g_0=i^\Omega\). For any \(\eta>0\) there exist two fixed functions \(g_+,g_-\) with the following properties.
* \(g_\pm^2=\lambda\). Outside a common set E of primes they agree with \(g_0\), and \(\sum_{p\in E}1/p<\eta\). Even \(\sum_{p\in E,p>y}1/p\ll(\log y)^{-2}\).
* Along a common sequence \(X_j\to\infty\), \(M_{X_j}(g_+)>1.052645\), \(M_{X_j}(g_-)<-1.052645\). On this sequence the difference is exactly \(2T\), where \(T=[P,Y]>2.3697276\). In fact both **individual orientations**, with denominator H, obey their respective strict sign bounds as well.
* Replacing the prime phase i throughout the construction by \(-1\) instead yields fixed real sign functions arbitrarily close to \(\lambda\) in the above prime metric for which at least one has \(\limsup |[\lambda Y,gY]|\ge2.3697276\). This last claim is about modulus, not sign.

## 1. Construction and check

Choose \(X_{j+1}>(3X_j)^6\) with \(X_1\) sufficiently large. In \((X_j,2X_j+2]\) mark exactly those primes p with an endpoint \(m=p\pm2\) from the dyad pairs, \(Y(m)=1\). There is at most one such m per p: one of the two candidates is divisible by 3. Put \(g_\pm(p)=\pm i\lambda(m)\) on these primes and i on the rest; then extend completely multiplicatively. The marked set has \(O(H)\) primes per block. Indeed a dimension-two upper sieve on the two linear forms \(p,p\pm2\) to \(X_j^{1/100}\) suffices; an elementary proof of the required upper estimate is below. Thus the claimed reciprocal tails follow by summing the geometric series in \(1/\log^2 X_j\); if y is in a block, its logarithm is comparable with the block logarithm.

A nonprime with \(Y=1\) on the dyad at \(X_j\) contains no marked prime. Earlier blocks are below its roughness gate, later ones above its size, and any marked prime of the current block would require a cofactor smaller than 3. Thus the prime-right contribution to \(M\) is exactly \(\pm T\) after symmetrization, whether or not the other end is itself prime. All nonprime-right terms are unchanged. The only such terms with nonzero imaginary part are of order 3, with total absolute contribution at most U, and the \(o(1)\) endpoint of order 5. This proves the assertions by (1), including the unsymmetrized bounds. For real signs use \(g_\pm(p)=\pm\lambda(m)\) on E and \(-1\) off E. The two real statistics differ by exactly \(2T\); the triangle inequality and the infinite pigeonhole principle finish.

In particular, even if each fixed function is allowed its **own** implicit constant and starting scale, extending the absolute rough Liouville estimate of 00 to this power cutoff for all such g would fail. The signs can encode the gap on a set of primes of arbitrarily small reciprocal mass.

## 2. A matching stability estimate

For any unit bounded functions on primes extended completely multiplicatively, agreeing off E, and any other weight bounded by one, the variation of the normalized double-rough statistic under replacing one factor is
\[
  \ll \sum_{\substack{p\in E\\ X^{.2}<p\le3X^{.8}}}\frac1p+
  \frac{\#\{p\in E:X<p\le2X+2,\ Y(p-2)+Y(p+2)>0\}}H.                  \tag{1}
\]
For the same weight on both sides apply this twice. Indeed the prime inputs give the second term. For affected composites fix a divisor \(p\in E\) and write the input as \(pv\). Then \(X^{.2}<p\le3X^{.8}\); both v and \(pv\pm2\) must be rough. A dimension-two sieve bounds the number of possibilities by \(O(X/(pL^2))\) uniformly. Hence an \(o((\log y)^{-2})\) reciprocal tail suffices for \(o(1)\) variation, whereas replacing little-oh by big-Oh does not. For mere finite reciprocal mass the composite contribution alone still vanishes.

Here are details of the two upper sieves just used. Write \(M=X/p\) (or \(M=X\) for the first sieve), and consider each sign separately. At each odd prime \(l\le R=M^{1/50}\), precisely two residue classes of the variable are forbidden: in the composite case \(p>R\). Sieve only these odd primes, discarding the prime 2. The elementary Selberg upper sieve with squarefree divisors \(d\le R\) gives
\[
 O\!\left(M/\mathcal G+\sum_{d,e\le R}de\,2^{\omega([d,e])}\right),
 \quad
 \mathcal G=\sum_{\substack{d\le R\\2\nmid d}}\mu^2(d)
                     \prod_{l\mid d}2/(l-2).
\]
Indeed the local density is \(2/l\), CRT gives remainder at most \(2^{\omega([d,e])}\), and the usual minimizing weights have absolute value bounded by \(\prod_{l\mid d}(1-2/l)^{-1}\le d\). The remainder is \(O(R^6)\). For the lower bound on \(\mathcal G\), use only primes up to \(R^{1/10}\). The unrestricted product has size \(\asymp\log^2 R\) by Mertens; its normalized mean \(\log d\) is \(\sum_{3\le l\le R^{1/10}}2\log l/l=(1/5+o(1))\log R\) over primes. Markov retains a fixed fraction. Since \(\log M\asymp L\), this proves the estimate. In the first sieve the same proof also permits the smaller cutoff \(X^{1/100}\) by using \(R=X^{1/100}\).
