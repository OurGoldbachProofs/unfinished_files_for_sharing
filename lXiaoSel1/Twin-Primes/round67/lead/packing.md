# R67 · A packing argument for attaching one more prime test

**Status.** Paper argument, taking the proof-level estimate [small-balanced (4)](../../round66/lead/small-balanced.md) as input. Its register modifications are not the printed statement of Hughes. The tensor powers in §2 below are elementary and have nothing to do with the tensors inside the register proof. The optional last application also uses the separate [R52 comparison](../../round52/lead/joint-rows.md). No formal verification or priority assertion.

## 1. What is compared

Write \(L=\log Y,\ \ell=\log L,\ U=\exp(L^{1/4000})\). Take either all odd integers \(Y<q\le 2Y\) and \(k=7\), or all primes there and \(k=9\). Use the uniform law on this row population; write \(\delta=0,1\) respectively. Let \(\mathcal D\) be the set of products d of k **distinct** primes in
\[
                      (U,1.1^{1/k}U].
\]
Use uniform measure on \(\mathcal D\). Fix \(h=2\) or \(-2\).

An extra test is a primitive form \(F(q)=a q+b\), with integer \(1\le a\le Y^C,\ |b|\le Y^C\), for fixed \(C\ge2\), and \(F(t)\ge Y^{.1}\) throughout \((Y,2Y]\). Exclude \(F(t)=t\). Let \(W=\Lambda_{w}\) in the sense of R66: split the row interval into a bounded number of fixed ratio-1.1 pieces starting at Q, and on each piece set \(x=.95QU^k,\ w=(\log x)^{B_0}\), for a sufficiently large fixed \(B_0\). Thus \(W(n)\) is the indicator of no prime divisor \(\le w\) times \(\prod_{p\le w}(1-1/p)^{-1}\).

Except for at most \(O_C(\exp(L^{.40}))\) forms, for every interval \(I\subset(Y,2Y]\),
\[
 \mathbb E_d\left|
     \mathbb E_q 1_I(q)\,L\,1_{F(q)\ \mathrm{prime}}
            \left(\Lambda(qd+h)-W(qd+h)\right)\right|
                         \ll_C L^{-.018}.                             \tag{1}
\]
The exceptional list is **absolute** in size, not a percentage of a preselected family. Both signs can share the list. The interval may depend on the extra form but is taken outside the d-average. The test may be much sparser than its natural density; (1) is an absolute estimate. When q itself is prime, (1) alone gives no asymptotic for the number of primes q with \(F(q)\) prime. In particular the extra form \(q+2\) might be exceptional.

## 2. A finite family estimate

Use probability norms, with real inner products. Suppose \(\|y_i\|^2\le L\ell^c,\ |\langle y_i,y_j\rangle|\le\ell^c\) for \(i\ne j\), \(n\ge\exp(L^{.40})\). For any orthogonal projection H of rank at most \(R=\lceil L^{2.05}\rceil\), put \(t=\lfloor L^{.40}/(5\ell)\rfloor\). Then
\[
                   \frac1n\sum_i\|H y_i\|^2
                      \ll_c \ell^c\sqrt{R/t}.                        \tag{2}
\]
Indeed the positive operator \(Z=n^{-1}\sum_i y_i^{\otimes t}(y_i^{\otimes t})^*\) on the t-th symmetric tensor power has Hilbert–Schmidt norm squared
\[
         n^{-2}\sum_{i,j}|\langle y_i,y_j\rangle|^{2t}
           \le \ell^{2ct}(1+L^{2t}/n).
\]
Pair with the projection onto the symmetric power of the range of H. Its rank is at most \(\binom{R+t-1}t\le(2eR/t)^t\). This bounds the mean of \(\|Hy_i\|^{2t}\) by Hilbert–Schmidt Cauchy; take the t-th root and use Jensen. In particular (2) does not assume independence or orthogonality of the original vectors.

Suppose \(T\) is the operator
\[
          T\xi(q)=\mathbb E_d \xi(d) X(q,d),\qquad
          \|T\|_{\infty\to2}\le L^{-.434+o(1)},\quad
          \|T\|_{\rm HS}^2\le L^{1+o(1)}.
\]
Take H to project onto the first R left singular directions (the whole range if smaller). For each i choose \(|\xi_i|\le1\) to realize \(\mathbb E_d|\langle X(\cdot,d),y_i\rangle|\). The H-part of the mean of \(\langle T\xi_i,y_i\rangle\) costs at most
\[
 L^{-.434+o(1)}(R/t)^{1/4}=L^{-.0215+o(1)} .
\]
The complementary part costs at most \(L^{1+o(1)}/\sqrt R=L^{-.025+o(1)}\), since the next singular value is at most \(\|T\|_{\rm HS}/\sqrt R\). This proves that fewer than \(\lceil\exp(L^{.40})\rceil\) members of any family with the above pairwise bounds can violate the threshold \(L^{-.018}\), for large L.

## 3. Verification on the prime array

Use \(X(q,d)=\Lambda(qd+h)-W(qd+h)\). The Hilbert–Schmidt bound follows from \(|X|^2\ll L(\Lambda+W)\), \(W\ll\ell\) and R66 (4) with unit weights. Here \(\#\mathcal D\asymp_k U^k/(\log U)^k\) by the prime number theorem.

We record explicitly the sparse use of R66 (4). For \(|\xi|\le1\), and any subset of the rows of relative size \(v\ge L^{-4}\), take the sign of \(T\xi\) on that subset and zero elsewhere. This gives
\[
            \mathbb E_q 1_{\rm subset}|T\xi(q)|
                \ll v^{1/2}L^{1+.001+\delta/2-E_*/2}
                \le v^{1/2} L^{-.434}.                               \tag{3}
\]
Here \(E_*=2.90,3.87\) respectively. In detail, in [few-tags §2](../../round50/repository/few-tags.md), the only occurrence of row support is outside \(Q_Y^\xi\) in the initial Cauchy square; one retains the **actual** count there. In each piece it is \(\ll v Y L^{-\delta}\), and all pairs of supports are inside the stipulated output dyad. This saves \(v^{1/2}\) relative to the §2 bound in R66. Absolute Type I or coincident terms not carrying this factor have arbitrary fixed log saving at the present sizes, so one can use precision 30. No inference about restriction to a subset follows merely by restricting the final stated right side of R66 (4); the initial Cauchy step is essential. Ordering \(|T\xi|\) decreasingly and summing squared bounds in dyadic rank ranges costs \(O(1+\log L)\). The top \(L^{-4}\) fraction costs \(\ll L^{-2}\) in squared norm by the trivial bound. Thus T has the required \(\infty\to2\) estimate.

For each distinct form choose a possibly form-dependent interval and set \(y_F(q)=L1_I(q)1_{F(q)\ {\rm prime}}\). These vectors satisfy the family bounds in §2. For either one or two distinct forms, upper-sieve on the entire interval \(Y<q\le2Y\), including q as an extra form precisely in the prime population. The one to three forms are pairwise nonproportional by primitivity, positivity of their slopes and the excluded form. Outside the prime divisors of the product of their leading coefficients and pairwise determinants, there is one distinct forbidden residue per form. This product has size \(Y^{O_C(1)}\) and is nonzero; its exceptional Euler cost is \(\ell^{O_C(1)}\), by Mertens up to \(L^2\) and a trivial count beyond. More explicitly, for r forms one may ignore those exceptional primes and primes \(\le 3\). Sift to \(Y^{.001}\) by the fixed-dimensional upper-bound sieve, with level \(Y^{.2}\); on squarefree moduli m the remainder is \(O(r^{\omega(m)})\), with even any additional fixed divisor weight harmless. This bounds the number of simultaneous hits by \(\ll_C Y\ell^{O_C(1)}L^{-r}\). No prime hit is lost since all arguments exceed the sifting level. Dividing by population size proves the asserted bounds. Now choose a worst interval for each F and apply §2. This proves (1).

## 4. Two consequences with explicit prime main terms

**Translations and seven tags.** For all but \(O(\exp(L^{.40}))\) even integers \(|b|\le Y/2\), outside \(O(L^{-.004}\#\mathcal D)\) seven-factor d, for both signs and **every** interval \(I\subset(Y,2Y]\) of length \(\ge YL^{-.002}\), the number of q in I with \(q+b\) and \(qd+h\) prime is
\[
 \left(1+O(L^{-.004})\right)
 \mathfrak S(d,h-bd)
 \int_I\frac{dt}{\log(t+b)\log(dt+h)},\qquad
 \mathfrak S(d,c)=2\prod_{p>2}(1-(p-1)^{-2})
                           \prod_{p\mid dc,\ p>2}\frac{p-1}{p-2}.        \tag{4}
\]
The first case of (1) applies; primality of \(q+b\) forces q odd. On replacing \(\Lambda\) by W the weighted sum is \(\mathfrak S(d,h-bd)\int_I dt/\log(t+b)+O(YL^{-10})\) (without the factor L). Indeed in the prime variable \(q+b\) exactly one unit is forbidden at each odd prime \(p\nmid d(h-bd)\), and none at 2 or the excluded divisors, since \((d,h)=1\). The integer \(h-bd\ne0\). Use consecutive Bonferroni orders near \(100\ell\), maximal prime Bombieri–Vinogradov on moduli up to \(\exp(O(\ell^2))\) at scale Y, and then the \(O(L/w)\) completion of the Euler product, as in R66 §3.

Take initial intervals at the endpoints of \(\lceil L^{.007}\rceil\) equal pieces. By (1) and Markov the exceptional fraction at threshold \(YL^{-1-.007}\) in the weighted sum is \(O(L^{-.004})\) after all endpoints. Monotonicity of true partial sums and \(\mathfrak S(d,h-bd)\gg1\) extend the estimate to all intervals with absolute error \(O(\mathfrak S(d,h-bd)Y L^{-1-.007})\). Higher powers in the output cost \(Y^{1/2+o(1)}\) per d; removal of the logarithm of \(qd+h\) by partial summation gives (4).

**A single common prime and two multipliers.** Fix \(D=\exp(L^{.45})\), and take odd integers \(e\in(D,2D]\) divisible by 3. Outside \(o(D)\) such e, for all but \(O(L^{-.004}\#\mathcal D)\) nine-factor d, the number of primes \(q\in I\) with
\[
                     qd+h,\quad qe+h'\qquad\text{both prime}
\]
is, simultaneously for all four \(h,h'\in\{2,-2\}\) and the same interval lengths as above,
\[
 \left(1+O(L^{-.004})\right)\mathfrak S_{d,e}
       \int_I \frac{dt}{\log t\log(dt+h)\log(et+h')}.
                                                                    \tag{5}
\]
Here \(\mathfrak S_{d,e}=\prod_p(1-1/p)^{-2}(1-\nu_p/(p-1))\), with \(\nu_p\) the number of distinct **unit** roots of the last two forms together. It depends also on the signs. No factor vanishes, because \(3\mid e\); the product is bounded below uniformly by comparison with the product for two roots at \(p\ge5\). The excluded e may depend on Y, and no rate of decay of their fraction is asserted.

To prove this, apply (1) to \(F(q)=eq+h'\); the absolute exceptional list is \(o(D)\). The mean over d of the absolute difference in the sum over q prime between \(\Lambda(qd+h)\Lambda(qe+h')\) and \(W(qd+h)\Lambda(qe+h')\) is \(\ll Y L^{-1-.018}\). Indeed the proper powers of the second form contribute \(Y^{1/2+o(1)}\) per d and \(\log(qe+h')/L\) on primes is bounded monotone, so (1) over all subintervals gives this bound by partial summation **in the mean over d**, without an extra maximum.

For the second replacement use [joint-rows §§2–4](../../round52/lead/joint-rows.md) on the e variable only. In detail, for any fixed tolerance \(\epsilon>0\) its finite cover on the class \(3\bmod 6\) excludes at most \(\epsilon+o(1)\) of the e. On the remaining assigned sets its (3) allows as row weight \(1_I(q)1_{q\ {\rm prime}}W(qd+h)/O(\ell)\) for each fixed d, independent of e. The absolute error, summed over e and averaged over d, is \(\ll_\epsilon YD L^{-100}\) at each grid endpoint. With both forms replaced, the same proof as R52 (5) gives the displayed singular series times \(\int_I dt/\log t\), to error \(O_\epsilon(YL^{-50})\). Indeed the two cutoffs may differ, all combinations of cutoff pieces are fixed in number or \(O(\ell)\), the nonzero determinant \(dh'-eh\) has size \(Y^{o(1)}\), and the two-root Bonferroni terms have at most \(2^{100\ell+1}\) unit classes per modulus, acceptable in maximal prime BV with fixed enlarged precision. Thus except for a further \(o_\epsilon(D)\) rows e, the mean absolute error due to this second replacement and model evaluation is below \(YL^{-2}\) at all grid points. Apply the same threshold and grid as in (4) for the remaining mean over d, remove powers and use partial summation. The numerical tolerance and the constant in the exceptional d fraction can be fixed independently of \(\epsilon\). Letting \(\epsilon\) tend to zero proves (5).

The two witnesses in (5) use the **same** prime q, but different multipliers of very different sizes. No step identifies them, chooses a special e, or proves a fixed-gap prime pair.
