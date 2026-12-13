# DY · How much of a count survives a twice-differenced logarithmic average?

## 1. A discrete question and its sharp answer

Let \(a_i\) be nonnegative integers, \(A(n)=\sum_{i=1}^n a_i\),
\(F(n)=\sum_{i=1}^n A(i)/i\). Fix \(0<\alpha<2,\ 0<\nu\le1\). Suppose
\[
 F(4n)-2F(2n)+F(n)=n+O(n^{1-\alpha})
 \quad\text{for } n=\lfloor j^{1/\nu}\rfloor,\quad j=1,2,\ldots.       \tag{1}
\]
Find the least \(\beta\) forcing \(A(n)=n+O(n^\beta)\) on **all** integers. Prove sharpness even with \(a_i\in\{0,1,2\}\).

The answer is
\[
                  \beta=\max\{1-\alpha/2,\ 1-\nu\}.                   \tag{2}
\]
In particular an error tending to zero in (1) can still conceal unbounded absolute fluctuations. The analogous continuous transform occurs when counting repeated labels on two prime lists. This is an abstract sharpness theorem, not a construction of prime indicators.

## 2. Recover increments, not absolute levels

Write \(E(n)=A(n)-n,\ G(n)=F(n)-n,\ R(n)=G(4n)-2G(2n)+G(n)\). Put
\[
                 M(N)=\max_{1\le i\le N}|E(i)|/i^\beta .
\]
Every large x has a preceding sample within \(O_\nu(x^{1-\nu})\) by the mean value theorem. Subtracting the observations at x and that sample gives, for \(4x\le N\),
\[
 |R(x)|\le C x^{1-\alpha}+C_\nu M(N)x^{\beta-\nu}.                   \tag{3}
\]
Indeed each of the three increments of G is a sum of \(E(i)/i\) on one of these short intervals. If \(4x>N\), the same estimate remains valid with \(M(N)\) replaced by any bound for \(|E(i)|/i^\beta\) through \(4x\). We deal with this possible overhang below.

Fix a large integer k. For any positive multiple w of \(2^k\), telescoping gives
\[
 G(w)=kG(w/2^{k-1})-(k-1)G(w/2^k)
                  +\sum_{j=2}^k(j-1)R(w/2^j).                       \tag{4}
\]
Unlike summing all the way back to 1, this identity will also work for \(\alpha\ge1\).

Fix a large n and a constant B to be chosen. Use \(a<b\) both multiples of \(2^k\) with length
\(h=2^k\lceil B n^\beta/2^k\rceil\). For an upper bound round n up to a and set \(b=a+h\); for a lower bound round n down to b and set \(a=b-h\). For large n each such interval lies in \([n/2,2n]\) because \(0<\beta<1\). Put \(H=\sum_{a<i\le b}1/i\ge h/(2n)\). Monotonicity of A gives, respectively,
\[
        \pm E(n)\le h+2^k \ \pm\ (G(b)-G(a))/H .                     \tag{5}
\]
For example on the upper interval \(E(i)\ge E(n)-(h+2^k)\) throughout. Use (4) on the last quotient. On every contracted interval the corresponding sum of reciprocals is at most H: group successive indices in groups of \(2^j\) and compare with the last term of each group. Thus if \(n\le N\), the two G terms have total absolute contribution at most
\[
         (2k-1)2^{(2-k)\beta} M(2N)n^\beta .
\]
By (3), the remaining terms total at most
\[
 \frac{C_{k,\alpha,\nu}}B
       \left(n^{2-\alpha-\beta}+ M(2N)n^{1-\nu}\right)
 \le \frac{C_{k,\alpha,\nu}}B (1+M(2N))n^\beta .
\]
The constant may include the constant in (1), but not B, n or N. First choose k, then B, so the two coefficients of \(M(2N)n^\beta\) sum to at most \(1/8\). Taking the maximum, including finitely many small n separately, gives \(M(N)\le C'+M(2N)/8\).

To iterate one must exclude a growth condition at infinity. It is automatic from the original **nonnegative** data. The expression on the left of (1) equals
\[
 \sum_{n<i\le2n}\left(\frac{A(2i-1)}{2i-1}
                      +\frac{A(2i)}{2i}-\frac{A(i)}i\right).
\]
Every summand is nonnegative and dominates \((A(2i-1)-A(i))/i\). For \(7n/5\le i\le3n/2\) this bounds \(A(\lfloor5n/2\rfloor)-A(\lceil3n/2\rceil)\) after multiplying by i. Hence that increment is \(O(n)\) along the samples. For any sufficiently large N choose a sample \(n=(.45+o(1))N\); it follows that \(A(N)-A(\lfloor.8N\rfloor)=O(N)\). Iterating gives \(A(N)=O(N)\), so \(8^{-j}M(2^jN)\to0\). This proves the asserted upper bound.

## 3. Sharpness forced by the observation error

Use \(a_i=1\) except on blocks just after \(N=16^j\), starting at a large j. For \(h=\lfloor N^{1-\alpha/2}\rfloor\) take h entries equal to 2 followed by h entries equal to 0. These give a triangular excursion of E of height h and discrete area \(h^2\). Each interval \((n,4n]\) meets at most one such block. Its contribution to \(R(n)\) is bounded by \(h^2/N=O(n^{1-\alpha})\) if it meets the interval and is zero otherwise. Hence (1) on all n cannot force a smaller exponent than \(1-\alpha/2\).

## 4. Sharpness forced by unsampled gaps

It remains to consider \(0<\nu<\alpha/2\), so \(\nu<1\). For \(N=16^j\) mark in \([N,2N]\) the integers \(n,2n,4n\) with n sampled as in (1). There are \(O(N^\nu)\) marks, leaving a run of at least \(cN^{1-\nu}\) consecutive unmarked integers for some fixed \(c>0\). In that run make the following block with \(h=\lfloor cN^{1-\nu}/100\rfloor\). All unspecified entries again equal 1.

First make a positive triangle of height h as in §3. Let T denote its weighted area \(\sum E(i)/i\), with \(h^2/(2N)\le T\le h^2/N\). Immediately afterwards append a negative triangle (k zeros then k twos) of height k. Call its positive absolute weighted area \(V(k)\). These areas increase with k: growing k by one increases the absolute values pointwise on the old support, and the unweighted area increases by \(2k+1\). Thus
\[
 V(0)=0,\quad V(2h)\ge (2h)^2/(2N)>T,\quad
 V(k+1)-V(k)\le (2k+1)/N.
\]
Choose the largest \(k<2h\) with \(V(k)\le T\). The remaining positive difference is at most \(4h/N\). Append negative triangles of height 1 until the difference is nonpositive, unless it is already zero. Each reduces it by between \(1/(2N)\) and \(1/N\), so at most \(8h+1\) are needed. The total length is less than \(100h\) for large h and the final absolute weighted area is at most \(1/N\). All entries stay in the allowed alphabet.

At a sampled n no endpoint \(n,2n,4n\) lies inside the block, so either it is unused or a **whole** block contributes with one sign. At most one block can do so, and its contribution is \(O(1/n)=O(n^{1-\alpha})\) by \(\alpha<2\). Yet the first triangle has height \(\asymp N^{1-\nu}\). This proves sharpness of (2).
