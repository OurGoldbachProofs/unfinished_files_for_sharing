# R83 · The toolkit's two weights on an integer +2 sample with no nonunit high block

**Purpose.** The two geometric weights in [the attachment audit, §5](../../round82/lead/integer-parity-toolkit-audit.md) cancel the semiprime coefficient. This note uses that idea at .265, not the attachment's proposed estimate for an even reflection and not the older .2 numerical test. The new point is a true frequency reduction: in the high–high integral the result has **no nonunit correction**, including on the top moduli. It does not prove positivity.

## 1. Keep the normalizations distinct

Use the oriented brackets and \(L,N,H\) from [the main note](conductors.md), and write \(G_3\) for the indicator of three prime factors counted with multiplicity, all \(>X^{.265}\). Define
\[
       T(n)=2\,1_{P^-(n)>X^{.265}}
                   \{4\cdot 4^{-\Omega(n)}-2^{-\Omega(n)}\}.
\]
For all sufficiently large X on the dyad, \(4(.265)>1\) excludes every higher layer. Thus
\[
       T=P-G_3/8,\qquad [T,P]=B-[G_3,P]/8.                         \tag{1}
\]
In this file T is the list, not a conductor threshold. The test concerns \(X<n\le2X,\ n+2\) prime, not two endpoints summing to a specified N. The measured Fourier sums have coefficients \(L c(n)\), with denominator \(\mathfrak S_2 X\), equivalent to dividing the actual unweighted integer sum by H. An error merely \(o(X)\) on the unweighted count would not suffice.

For factorization, put \(Y=X^{.265}\) and let \(\psi\) be 0 up to Y, 1 from \(Y(1+L^{-20})\) onwards, with values in \([0,1]\) and a rescaled fixed smooth transition between. Use
\[
    \widetilde G_3(n)=\frac16\sum_{rst=n,\ r,s,t\ {\rm primes}}
                                      \psi(r)\psi(s)\psi(t).
\]
We use *all ordered tuples*, without an order test on the free prime axis. This differs from \(G_3\) only for a repeated factor or a transition prime, on \(O(X^{1-.265}+XL^{-20})\) integers. The second bound follows even by counting multiples of every integer in the strip. Make the replacement before the integral; the resulting change to (1) is \(o(1)\). Below the Fourier side uses \(\widetilde T=P-\widetilde G_3/8\). We may also use the unsmoothed ordered product in the final high projections by §3.

## 2. Add the true triple to the hybrid estimate

For this calculation [R82a (1)](../../round82/lead/hybrid.md) is valid for \(\widetilde G_3\) on \((X,2X]\), and for the ordered double convolution of two \(\psi\)-weighted genuine primes on the necessary secondary dyads \((M,2M]\), \(M\asymp X/r\). We prove the required extension. The distinction between smoothing a single rough threshold and using a second arbitrary-height twist matters here.

Partition all genuine prime factors into smooth dyadic boxes. In a box that can meet the product range, take the prime axis crossing \(\sqrt M\) in the product of the dyadic lower endpoints in a preset order. Take the last axis if needed. The products A,C of the dyadic sizes before and after that prime have \(A,C\ll\sqrt M\), and \(ABC\asymp M\), writing B here only for the size of the crossing prime. End effects are bounded factors. An empty product has size 1. All individual prime axes are \(\gg M^{.25}\).

On that axis first take \(\Lambda(b)\) times the product of the smooth box factor, \(\psi(b)\) and \(1/\log b\). Use the R82a HB10 identity there and remove extraneous prime powers as below. In each term use dyadic boxes on the HB factors meeting the crossing-axis product support, with their product of dyadic lengths \(\asymp B\). Use half-integer Perron on the **total** interval, as in R82a. For the weight on b use ordinary Fourier inversion in \(\log(b/B)\). The smooth function is supported on a fixed compact interval and its first three derivatives are \(O(L^{O(1)})\), so the integral of the absolute transform times \(1+|\tau|\) is \(O(L^{O(1)})\). This second twist \(\tau\) multiplies just the HB axes. At fixed \(\tau\) it does not change any of the grouped squared norms or the hybrid large sieve. For Pólya–Vinogradov and partial summation on a free HB axis with total-product Perron height \(T_0\ge1\), its additional loss is at most \(1+|\tau|\), since \(1+|t+\tau|\ll T_0(1+|\tau|)\) on the height block. Thus this separation costs only log powers. A sharp second Perron cutoff of unrestricted height cannot be dropped in this way.

Now apply R82a §3, keeping the left group first, the HB list next and the right group last. Neither exterior group can be the jump in the no-split case: it would require either group to exceed the exponent \(1-m+h\ge5/9\), where \(m\le4/9\) is the moving cut and h the log-height in R82a. Both exterior groups have exponent at most \(1/2+O(1/\log M)\). Thus a jump must be on a free HB axis, and the proof of the same hybrid loss goes through.

For the removal of higher prime powers put \(R=\max(A,C)\), \(S\asymp M/R\), and combine the powers on the crossing axis with the other exterior group. They give a list of squared norm \(O(S B^{-1/2}L^{O(1)})\), since there are \(O(\sqrt B\log B)\) powers, at most two exterior primes and at most log powers of multiplicity (distinct bases of dividing powers of size \(\gg M^{.25}\) number \(O(1)\)). Ordinary sparse large sieves with \(V=Z^2/g\) as in R82a bound the squared relative cost after total-product Perron by
\[
 L^{O(1)} B^{-1/2}(1+V/R)(1+V/S)
          \ll L^{O(1)}(1+V^2/M).
\]
Indeed \(R\gg\sqrt{M/B},\ S\gg\sqrt M\). This is within R82a (1). The principal character and polylogarithmic nonprincipal conductors also have the required elementary and Siegel–Walfisz bounds: fix all but one genuine prime, use its prime interval with bounded-variation cutoff, then sum bounded harmonic masses. The major integral follows by ordinary prime partial summation in the three genuine variables.

## 3. Exact correction and full high–high reduction

For \(q\le N\), at most one prime \(r>Y\) can divide q, and \(r^2\nmid q\). Put \(v=q/r\). All remaining true primes exceed v, since
\[
             v<X^{.235}<X^{.24}.
\]
As in R82b (2), the correction to the primitive extension of \(\widetilde G_3\) on the reduced numerator u is, up to the repeated-factor term below,
\[
 \frac{r}{r-1}\,\frac{L\psi(r)}{2}
    \sum_{\substack{X/r<st\le2X/r\\s,t\ {\rm primes}}}
       \psi(s)\psi(t)e(rst\beta)e(stu/v).
\]
Here \(3/6=1/2\) chooses the position of the prime dividing q. If r occurs more than once this expression overcounts, but the correction error is a bounded additive sum on multiples of \(r^2\) with coefficients \(O(L)\), evaluated at the original frequency \(u/q+\beta\) since \(1/v=r/q\). Over the disjoint arcs its integrated squared norm is at most
\(O(L^2\sum_{r>Y}X/r^2)=O(X^{1-.265}L^2)\); use Plancherel separately for each r, with at most one such r at each q. Thus its pairing with the prime transform costs \(o(X)\). For the main correction every character has conductor \(\le v<X^{.24}\). The bound of §2 supplies exactly the secondary first moment for R82b (3)–(7), and **the entire correction** drops at the required scale after summing numerators.

For clarity, to revert the G high projection to a sharp \(G_3\), write \(c=G_3-\widetilde G_3\). The true transform and its correction each have integrated squared norm \(O(L^2(X^{1-.265}+XL^{-20}))\): for the correction sum the true lists \(c(n)1_{r\mid n}\) separately in r on the disjoint arcs; every n is used at most three times. Thus \(G_c\), and by orthogonality also its high projection, have the same bound. Their prime pairings are \(o(X)\). This argument avoids asserting a uniform first moment for a sharp moving axis from a pointwise cutoff limit.

Write \(\mathcal R^{\rm keep}_T\) for the R82b residual with c=T, keeping the untouched full complementary integral, but in the other integral keeping only G on **both** sides with both conductors \(>X^{.31}\) and both residual cuts \(m<T_{\rm cut},\ k<K\) in [R83 (1)](conductors.md). Indeed the common-principal projections of G obey the same energy bound, by the exact rescaling there and the disjoint-arc bound for the correction just proved. With the prime main factor and shift unchanged,
\[
 B-[G_3,P]/8=1-m_3/8+\mathcal R^{\rm keep}_T+o(1),
 \qquad m_3=\int_1^{94/53}\frac{\log t}{1+t}\,dt.                 \tag{2}
\]
This eliminates all **nonunit** high pieces on the specified arcs, not all terms where the character values are units. The complementary integral is not claimed small.

## 4. A falsifiable necessary range

By [R27's mass calculation](../../round27/lead/gate.py) and [R76c](../../round76/correlation/cap.md) separately in this orientation,
\(.09750952<m_3<.09750953,\ \limsup[G_3,P]<.316254\).
Thus on every sequence with \(B\to0\), all limiting values of \(\mathcal R^{\rm keep}_T\) lie in
\[
  [-1+m_3/8-.316254/8,\ -1+m_3/8]\ \subset\ (-1.027344,-.98781130).
\]
The width is at most .03953175. On that same sequence R82c also forces \(\liminf\mathcal R^{\rm keep}_{f'}>.33343968\) by its half-band upper bound and R81. These are two **necessary** bounds, not gains to be added. In particular \(\limsup\mathcal R^{\rm keep}_T>-1+m_3/8\) alone would imply \(\limsup B>0\) by (2). No estimate in this note proves that inequality, rules out the displayed interval, or proves the other .333424 sufficient condition.
