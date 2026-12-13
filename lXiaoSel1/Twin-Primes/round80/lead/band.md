# R80 supplement · Both least prime factors in one prescribed band

**A different test, not a better ratio on the R80 sample.** Keep the notation, sharp dyad and orientation of [R80](unweighted.md), in particular \(H=\mathfrak S_2 X/\log^2 X\), \(B=[P,P]\), \(Y=Y_a\), \(a=.161\), \(m=1+c\). Choose once and for all \(.459\le b<1/2\) and put
\[
 Y_b=1_{P^->X^b},\qquad A=Y-Y_b,\qquad V=Y_b-P,\qquad
 d=\log((1-b)/b),\qquad m_A=c-d.
\]
The numerator tested is just the **number of integers \(X<n\le2X\) for which both least prime factors of \(n,n+2\) lie in \((X^{.161},X^b]\)**. Neither primality testing nor a factor cutoff at the square root occurs in this numerator. It equals \(H[A,A]\), and its local product normalization is \(H m_A^2\), not \(Hc^2\). Indeed V consists of products of exactly two primes above \(X^b\) since \(3b>1\). The ordinary prime number theorem on the smaller factor gives \(m_X(V)\to \int_b^{1/2}du/(u(1-u))=d\); squares and the \(O(1/\log X)\) endpoint sliver make no contribution to the limit. Thus \(m_X(Y_b)\to 1+d\), \(m_X(A)\to m_A\).

## 1. Oriented residuals and mixed prices

First expand **exactly**, keeping \([Y_b,Y_b]\) separate:
\[
  [A,A]=[Y,Y]-[Y,Y_b]-[Y_b,Y]+[Y_b,Y_b].                         \tag{1}
\]
In the middle two terms use \(L\le Y\le U\) against the genuine nonnegative \(Y_b\), never against a signed divisor polynomial. The first mixed term uses L or U as the left divisor expansion (residue \(+2\)) and \(Y_b=P+V\) as right input; the second reverses these (residue \(-2\)). The prime and two-prime inputs are included in R80 §2: on a balanced two-prime input one uses HB3 on the two actual axes if no medium prime is present. The results are separately between \(l(1+d)\) and \(u(1+d)\) up to the arbitrarily small errors there. The first term uses R80 (2), not an independence hypothesis.

For the last term define
\[
 K=\tfrac{10}{3}-
 \frac{14699938849160+52407103242165+16631354715032+6285022905990}{10^{15}}
 <3.243310.
\]
The disjoint residual split and the two one-way estimates, with the original count scale displayed, are
\[
 \begin{split}
 H([Y_b,Y_b]-B)&=H[V,P]+H[Y_b,V],\\
 0\le H[V,P]&\le(Kd+o(1))H,\qquad
 0\le H[Y_b,V]\le(Kd+o(1))H .                                    \tag{2}
 \end{split}
\]
Indeed the first counts \(V(n)P(n+2)\) with input V and shift \(+2\); the second, on putting \(r=n+2\), counts \(V(r)Y_b(r-2)\) with input V and shift \(-2\), up to at most four endpoints. The cutoff parameter remains X in both. On the **tested** side \(0\le P,Y_b\le Y_{.2}\) here. On the **input** side both factors of V exceed \(X^b>X^{.265}\), and the mass is d. Thus both bounds are exactly within [R76c §1](../../round76/correlation/cap.md), a single shifted upper sieve on a genuine ordered product input. Its two-long-axis treatment, small presieve and marked three-slot placement are unchanged: no claim of a direct estimate for the smaller cutoff \(Y_a\) from that cap, and no invocation of a prime distribution theorem for the tested \(Y_b\). In particular the second term includes \([V,V]\) once, not twice. Reflecting gives the alternative split \([P,V]+[V,Y_b]\) and the same individual bounds. These alternatives must not be added.

## 2. Directed prices

Use the unrounded rational upper bounds \(e,v\) for \(m-l,u-m\) from R80, \(w=1-2e-ev\), \(k=1+2v+e^2\). In (1) the upper is \(m^2+ev-2(m-e)(1+d)+B+2Kd\), the lower \(m^2-e^2-2(m+v)(1+d)+B\), with all auxiliary errors removed in the R80 order. Consequently
\[
 m_A^2-k-2(1+v)d-d^2\ \le\ \liminf([A,A]-B)
 \le\limsup([A,A]-B)\ \le\
 m_A^2-w+2(K-1+e)d-d^2.                                         \tag{3}
\]
In particular a limsup ratio at least r gives
\[
 \limsup B\ \ge\ w-2(K-1+e)d+d^2-(1-r)(c-d)^2.
\]
The following strict checks use band.py, which reads the R80 directed fractions and takes the log by its lower and upper rational series. The only arithmetic inputs beyond R80 are (2) and the ordinary two-factor mass.

| b | \(d\) (approx.) | proved lower bound on \(\liminf[A,A]/m_A^2\) | sufficient \(r\) on \(\limsup[A,A]/m_A^2\) | then \(\limsup B\) |
|---|---:|---:|---:|---:|
| .460 | .1603426501 | \(>.6891\) | .997 | \(>.00164\) |
| .470 | .1201443118 | \(>.7179\) | .965 | \(>.00027\) |

The sufficient column is **open**, not a derived least-factor correlation estimate. Different b change the numerator, the normalizing constant and the missing balanced semiprime strip; ratios should not be ordered just by their decimal values. For example the .460 condition would itself imply the R80 .879 condition, but requires a calculation: \([C,C]-[A,A]=[V,C]+[A,V]\ge 2d(l-K)\) up to small errors, by \(C=Y-P,\ A=Y-Y_b\), the two oriented lower prices of Y against V and (2). The .997 condition therefore puts the limsup of \([C,C]\) above \(.879c^2+.00085\); (3) uses the band directly. Neither sufficient condition is proved. This is a single-seat paper consequence of the cited inputs, not a formal verification.
