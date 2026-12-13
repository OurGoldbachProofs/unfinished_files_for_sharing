# R9: a compensated nonleast-marker identity supported on three or more factors

**Paper theorem for review.** This modifies [the R8 positive marker](../../round08/lead/positive-marker.md). The new small-label term pays its own base square to absolute \(o(1)\) in both measures. Consequently an additive discrepancy on a nonnegative weight supported on \(\Omega\ge3\) recovers the exact twin density up to \(o(1)\), with no fixed residual. The resulting lower-bound problem is **equivalent**, not solved. No conjectural distribution or marked Type II theorem is used here.

## 1. Definition and exact result

Let \(I=(X,2X],\ L=\log X,\ j=\log L,\ M_0=X/L,\ S=\mathfrak S_2,\ H=SM_0/L\), and denote \(M(F)=\sum_I F(m)\), \(N(F)=\sum_I F(m)1_{\mathbb P}(m+2)\), with B the true twin count. Choose any \(8\le T=T_X\le j\); the moving version will require \(T\to\infty\), arbitrarily slowly. Put
\[
 b=\tfrac12-1/T,\quad y=L^8,\quad z=X^{1/6}e^{-\sqrt L},\quad
 r(u)=\min(u,(.5-u)/2),\quad z_q=\exp(Lr(\log_Xq)-\sqrt L).
\]
For \(Z=z\) or \(z_q\), let \(\mathcal D_Z\) consist of squarefree \(d\le Z\) with \(P^-(d)>y\), including 1, and use
\[
 G_Z=\sum_{d\in\mathcal D_Z}\frac1{\varphi(d)},\quad
 \lambda_{Z,d}=\frac{\mu(d)d}{\varphi(d)G_Z}
       \sum_{\substack{h\in\mathcal D_Z,\ h\le Z/d\\(h,d)=1}}\frac1{\varphi(h)}
 \quad(d\in\mathcal D_Z)
\]
and zero otherwise. As in R8, \(\lambda_{Z,1}=1,\ |\lambda_{Z,d}|\le1\). Define
\[
 U_Z(n)=1_{P^-(n)>y}\Big(\sum_{d\mid n}\lambda_{Z,d}\Big)^2,\qquad
 \omega_z(m)=\#\{p\mid m:y<p\le z,\ p\text{ prime}\}.
\]
Use the **same** base square for every small label, not a separate one on each cofactor. Our nonnegative test is
\[
 \boxed{Q(m)=U_z(m)(\omega_z(m)-1)_+
       +\sum_{\substack{z<q\le X^b,\ q\ {\rm prime}\\q\mid m,\ q>P^-(m)}} U_{z_q}(m/q).}       \tag{1}
\]
Then Q vanishes identically on primes and semiprimes. For \(T\to\infty\),
\[
 \boxed{\quad M(Q)/M_0=1+4\log(T-2)+o(1),\qquad
 N(Q)/H=B/H+4\log(T-2)+o(1).\quad}                                  \tag{2}
\]
In particular
\[
 B/H=1+N(Q)/H-M(Q)/M_0+o(1).                                        \tag{3}
\]
The errors here are **absolute**, even though the common term can grow. For fixed \(T\ge8\), add \(c_T=\log((T+2)/(T-2))\) to the first main term and \(Y_T=N(A_b)/H\) to the second, where \(A_b=\{m\in I:P^-(m)>X^b,\ \Omega(m)=2\}\) and \(0\le Y_T\le4c_T+o(1)\).

To check the exact combinatorics, set \(W_s=U_z\omega_z,\ W_l=\sum_{z<q\le X^b,\ q\mid m}U_{z_q}(m/q)\) with primes q. Then
\[
 Q=W_s+W_l-U_z+1_{\mathbb P}+1_{A_b}.                               \tag{4}
\]
Indeed if \(P^-(m)\le y\), the base square and small term vanish and every larger label is nonleast. If \(y<P^-(m)\le z\), the least small label contributes exactly \(U_z(m)\), including repetitions counted once. If \(z<P^-(m)\le X^b\), the base and the least label contribution are both one since \(z_q<q\). For larger least factor there is no label and \(U_z=1\); this last set is exactly primes and \(A_b\) for large X. Two distinct small labels alone cannot exhaust m since \(z^2<X\), and a nonleast q in a semiprime would force \(m<q^2\le X^{2b}<X\). This proves the support assertion without using output primality.

## 2. The small-label cancellation

Take independent Bernoulli variables \(X_p\) of means \(1/p\) for \(y<p\le z\) and write \(X_d=\prod_{p\mid d}X_p\) on squarefree indices. The square root \(f=\sum_d\lambda_{z,d} X_d\) has the exact orthogonal expansion
\[
 f=\frac1{G_z}\sum_{k\in\mathcal D_z}\frac{\mu(k)k}{\varphi(k)}
                 \prod_{p\mid k}(X_p-1/p).                         \tag{5}
\]
Indeed the coefficient of \(X_d\) on the right is obtained by writing \(k=dh\), giving the defining formula. Orthogonality yields \(\mathbb E f^2=1/G_z\). Conditioning on \(X_p=1\), the k and pk terms of (5) cancel **exactly** for \(k\le z/p,\ p\nmid k\), by the factor \(-p(1-1/p)/(p-1)=-1\). The unpaired terms give
\[
 J_p:=\mathbb E[X_p f^2]=
 \frac{1}{p G_z^2}
   \sum_{\substack{k\in\mathcal D_z,\ z/p<k\le z\\p\nmid k}}\frac1{\varphi(k)}.
                                                                    \tag{6}
\]
This is a computation of the independent model main term. We still have to show it controls both arithmetic measures.

Write \(V(y)=\prod_{p\le y}(1-1/p)\). Uniformly for \(1\le Z\le z\),
\[
 G_Z=V(y)\log Z+O((\log y)^2).
\]
Indeed the convolution with \(1/n\) in [R8 §3](../../round08/lead/positive-marker.md) has remaining coefficient local polynomials \(1-t/p\) for \(p\le y\), \(1+(t-t^2)/(p(p-1))\) for \(p>y\). Its total absolute mass is \(O(\log y)\), its absolute log moment \(O((\log y)^2)\), and its sum \(V(y)\). The harmonic series approximation with bounded additive error proves the formula, including small Z. Terms excluded in (6) with \(p\mid k\) cost at most \(G_z/(p-1)\) inside the k-sum. It follows that
\[
 \begin{split}
 \sum_{y<p\le z} J_p
 &=\frac1{G_z^2}\left(
       V(y)\sum_{y<p\le z}\frac{\log p}{p}
       +O\big((\log y)^2\log\log z+G_z/y\big)\right)\\
 &=\frac{1+o(1)}{G_z}.
 \end{split}                                                       \tag{7}
\]
This uses Mertens, \(G_z\asymp L/j\), and \(\log y=8j\). In particular \(LV(y)(\sum J_p-1/G_z)=o(1)\), the exact precision needed for (4).

## 3. Both arithmetic directions, with the small-label multiplicity

Expand the base square and, in \(W_s\), the additional distinct prime. The large-prime modulus is respectively \(d_0=[d,d']\) or \(d_0=[p,d,d']\), **not necessarily** \(p[d,d']\). Its coefficient in absolute value is at most \(3^{\omega(d_0)}\) or \(\omega(d_0)3^{\omega(d_0)}\le6^{\omega(d_0)}\). The primitive integer main terms \(\sum c_{d_0}/d_0\) are \(1/G_z\) and \(\sum J_p\) by (5)–(6). The true prime local denominator is \(\varphi(d_0)\). Replacing it by \(d_0\) costs at most
\[
 \prod_{y<p\le z}(1+6/(p-1))-\prod_{y<p\le z}(1+6/p)\ll L^6/y.
\]
To see the last bound, telescope the products, bounding the larger product by \(O(L^6)\), with differences \(O(1/p^2)\). Even multiplying by \(LV(y)\) gives \(o(1)\) since \(y=L^8\).

Impose \(P^-(m)>y\) by consecutive pointwise Bonferroni truncations of orders \(2J,2J+1\), \(J=\lceil C\log L\rceil\). Multiply first by the **nonnegative** square, or by the nonnegative marked square, before expanding. Include 2 in the integer case and omit it in the prime case where m is automatically odd. The small-prime product e is at most \(\exp(O_C(j^2))\), and
\[
 d_0e\le z^3\exp(O_C(j^2))\le X^{1/2}\exp(-3\sqrt L+O_C(j^2)).
\]
It determines e and \(d_0\) uniquely. Thus integer rounding costs \(O(X^{1/2}L^{O(1)})\). In the true case the output prime is in the **reduced residue 2** modulo \(d_0e\); ordinary [Bombieri–Vinogradov](https://personal.science.psu.edu/rcv4/Bombieri.pdf) at \(X+2,2X+2\) has room for arbitrary fixed log savings. To pay the weight, sum absolute discrepancies by Cauchy using the unweighted BV sum and the trivial bound \(O(XL^2/k)\) at modulus k with \(\sum_{k\le X}36^{\omega(k)}/k\ll L^{36}\). Choose the requested BV savings first. The main term truncation errors are smaller than any needed fixed inverse power of L by the factorial tail on the odd products \(1/(p-1)\) or integer products \(1/p\), with total \(O(j)\); the outer absolute divisor cost is only \(O(L^6)\). Consequently
\[
 \frac{M(W_s)}{M_0}=\frac{M(U_z)}{M_0}+o(1)=6+o(1),\qquad
 \frac{N(W_s)}H=\frac{N(U_z)}H+o(1)=6+o(1).
\]
The main normalizing factors on the independent models are \(LV(y)\) in the integer case and \((1+O(1/L))LV(y)S_y/S\) in the prime case, \(S_y/S=1+O(1/y)\).


## 4. Uniform large-label payment and removing the residual

The large-label calculation is [the R8 proof §3](../../round08/lead/positive-marker.md) with its bounds tracked **additively**. For \(z<q\le X^b\), \(qz_q^2\le X^{1/2}e^{-2\sqrt L}\) and \(z_q<q\). Thus the combined modulus \(q[d,d']e\) identifies q as its largest prime. The same two-sided Bonferroni proof applies on \(h=m/q\), and the weaker multiplicity \(3^{\omega(k)}\) is paid by the preceding argument. The odd-prime residue of the output is again 2. The factors \(1/q\) in the integer main term and \(1/(q-1)\) in the prime main term differ by \(O(1/q^2)\). Since \(\sum_{q>z,\ q\le X^b}1/q=O(1)\) over primes, the \(O(L^3/y)\) local-density replacement costs \(o(1)\) even with the full normalization.

Uniformly on this range \(r(u)\ge1/(2j)\) for sufficiently large X. With \(u=\log_X q\) the common summand multiplier is
\[
 \frac{LV(y)}{G_{z_q}}
 =\frac1{r(u)}\left[1+O\!\left(\frac{j}{\sqrt L}+\frac{j^4}{L}\right)\right].
\]
Here the first error is the level loss \(e^{-\sqrt L}\); the second follows from the harmonic convolution error and \(V(y)\asymp 1/j\). Even with \(1/r(u)\le2j\) the error is \(o(1)\) after harmonic summation. The relative PNT error \(O(1/L)\) and \(S_y/S-1=O(1/y)\) likewise cost absolute \(o(1)\). Mertens in the form \(\sum_{p\le x}1/p=\log\log x+C+O(1/\log x)\) and partial summation with total variation \(O(j)\) give
\[
 \frac{M(W_l)}{M_0}=\frac{N(W_l)}H+o(1)
 =\int_{1/6}^b\frac{2\,du}{u(.5-u)}+o(1)
 =4\log(T-2)+o(1).
\]
The omitted interval near the lower bound, \(1/6-L^{-1/2}<u\le1/6\), has cost \(o(1)\).

For fixed T the ordinary semiprime count and [R1 product BV upper sieve](../../round01/repository/two-shell.md) give \(M(A_b)/M_0=c_T+o(1)\) and \(0\le Y_T\le4c_T+o(1)\). When \(T\to\infty\), dominate both populations by the corresponding fixed-\(T_0\) sets for any \(T_0\ge8\), then send \(T_0\to\infty\). No moving-boundary uniformity theorem is needed. Substitution in (4) proves (2)–(3).

## 5. What the compensation buys, and what it cannot buy

For example \(T=64\) **fixed** gives \(c=\log(33/31)\), \(U=4\log62\). Thus \(M(Q)/M_0=1+c+U+o(1)\), \(N(Q)/H\ge U+o(1)\) by bare positivity. An eventual ratio \((N(Q)/H)/(M(Q)/M_0)\ge .954\) even on an unbounded sequence would give \(B/H\ge .954(1+c+U)-U-4c+o(1)>.004+o(1)\). This open ratio is only an illustration: increasing T makes both the forced ratio and the target ratio tend to one by **dilution**, not by detecting more correlation.

The moving form is cleaner: a lower inequality \(N(Q)/H-M(Q)/M_0\ge-1+\epsilon\) at unbounded X implies a positive twin lower density there, and conversely. Despite the exact small-label cancellation, neither term of the positive Q is paid independently at that precision. Its first summand equals \(W_s-U_z+1_{P^-(m)>z}\), hence its normalized discrepancy is that of the ordinary \(z\)-rough inputs up to \(o(1)\). This is a useful check against trying to turn the cancellation for \(W_s-U_z\) into cancellation for its positive part. Any lower comparison that recognizes only ordinary residue classes must still control the true nonleast-factor boundary. No additive test in this note has been established.
