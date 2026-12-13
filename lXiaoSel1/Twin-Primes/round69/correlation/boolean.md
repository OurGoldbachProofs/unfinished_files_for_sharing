# R69b · A single low-degree sandwich for all high-match masks on a path

**Scope.** This finite lemma concerns the line-register method at the proof level of [Hughes v1 §§4–8](https://arxiv.org/html/2612.15815v1#S5). It is not a statement lifted from Hughes, not itself an operator-norm bound, and not a prime-pair lower bound. The approximation concerns the product of the masks, **not** a product of approximants made at individual times. In particular the degree below is paid once per whole path or prefix.

## 1. Hypotheses and conclusion

Let \(L\to\infty,\ R=\lceil L^r\rceil\), with \(0<r<1\) fixed. Write \(M\asymp R^{1-\zeta}\) for an integer threshold, \(0<\zeta<1/3\); \(\zeta=.02\) suffices. There are at most \(C_0R\) times. The register alphabet at each prime \(p\in\mathcal P\) is \(\mathbb P^1(\mathbb F_p)\), under independent uniform laws, and
\[
 \mathcal P\subset[2,L^{C_0}],\qquad W=\sum_{p\in\mathcal P}(p+1)^{-1}
       \le R^{o(1)} .
\]
For example one may take a fixed number of prime slots of comparable heights \(P=L^F\) with F large fixed. Constants throughout may depend on \(r,C_0,F,\zeta\). Condition on an arbitrary common set S of at most \(C_0R\) prime labels, fixed consistently, and consider only the remaining product law. In the path application this includes all visited lists, so in particular every current list. No randomness of the prescribed labels or of the path is needed here.

At each time there are at most \(L^{C_0}\) candidate tests H. A test counts one match at each prime of an arbitrary allowed set where the label is a prescribed value, and forbids \(M\) or more total matches. The choices, including the allowed sets (e.g. outside the current list), are fixed independently of unexposed labels. We allow repetitions or restrictions of a common type: one type assigns at most one value at each prime, and each test of this type uses just a subset of its primes. Assume that **different** types occurring at times i,j can agree on at most
\[
                         C_0(1+|i-j|)                               \tag{1}
\]
primes **permitted by both occurrences**. The determinant bound need only apply after removing a factor supported on primes not permitted by both. A sufficient condition for (1) with lines is that in common coordinates two different rational lines at these times have nonzero determinant of size \(\le P^{O(1+|i-j|)}\), with all primes at least P. Use primitive representatives, or omit a test's primes of zero reduction. Repeated occurrences of an identical rational direction are of one type. The count in (1) needs to hold in each short contiguous block, not just at individual times.

Let F be the indicator that **all** tests pass. For every fixed \(A>0\) there are an integer \(T=\lceil C_A R\rceil\), a real polynomial Q and a nonnegative polynomial E, both sums of cylinders on at most T unexposed primes, such that
\[
                    Q-E\le F\le Q+E,\qquad
             \|E\|_{2}\le \exp(-AR\log L).                         \tag{2}
\]
Here a cylinder is the indicator of a single prescribed assignment on its support. Their total number of terms and absolute coefficient sums are at most \(\exp(O_A(R\log L))\), hence the same bound holds for the moduli of every cylinder. Inequalities are pointwise, including at exceptional assignments. If a prescribed label on S is inconsistent the path contributes nothing; otherwise (2) is uniform in those labels. In particular the conditional \(L^2\) error bounds the distance to the orthogonal subspace of degree \(\le T\) (components involving at most T nonconstant register factors). Restoring S costs only \(|S|\) extra degree, or just the factor of the corresponding cylinder measure in a squared \(L^2\) estimate.

## 2. Few active types under every partial assignment

Let \(\sigma\) be any assignment on at most T additional primes. A test is active if its matching count on \(S\cup\operatorname{supp}\sigma\) is already at least M. Put \(n=C_0R+T\). Partition the times into consecutive blocks of length
\[
                      b=\left\lfloor \frac{M^2}{16 C_0 n}\right\rfloor
\]
and a possible final shorter block. For large L, \(b\to\infty\). In a block, choose one active occurrence for each distinct active type. Select M of its matching primes for each occurrence. If there are h such sets, each pair intersects in at most \(M^2/(4n)\) primes by (1). Summing the squared multiplicities and applying Cauchy–Schwarz gives
\[
           (hM)^2/n\le hM+h(h-1)M^2/(4n),\qquad h\le 2n/M.
\]
Hence over all times at most
\[
             h_*=\left\lceil(1+C_0R/b)2n/M\right\rceil
                         =O_A(R^{3\zeta})                           \tag{3}
\]
different types can be active. This is deterministic, valid also on assignments selected after seeing the candidate family.

## 3. Möbius truncation with a completion certificate

Define \(F(\sigma)\) on partial assignments by counting only matches on the fixed S and the indicated additional primes. Set
\[
 c_\sigma=\sum_{\tau\subseteq\sigma}(-1)^{|\sigma|-|\tau|}F(\tau),
 \qquad Q(\xi)=\sum_{|\sigma|\le T} c_\sigma\,1_{\sigma\subseteq\xi}.
\]
The subsets here are restrictions of the assignment; \(\xi\) denotes a full assignment outside S. One has \(|c_\sigma|\le2^{|\sigma|}\), and untruncated inversion is exact. If \(c_\sigma\ne0\), **every** assigned prime of \(\sigma\) matches some test active on \(\sigma\): otherwise dropping that prime cannot change \(F(\tau)\) for any \(\tau\subseteq\sigma\), since no inactive test can become active upon restriction, and the two signs cancel.

Call an assignment \(\omega\) of exactly T exterior labels coverable if all its labels match the prescriptions of a collection of at most \(h_*+1\) types. The types need not be simultaneously active on \(\omega\). Write
\[
 E(\xi)=(1+3^T)\sum_{\omega\ {\rm coverable}}1_{\omega\subseteq\xi}.
\]
To prove the pointwise bound, fix \(\xi\) and let U be the set of its exterior primes matching some test active on the full assignment. If \(|U|<T\), all nonzero terms in the inversion are retained. Otherwise, each nonzero retained term \(\sigma\subseteq\xi\) extends to a coverable \(\omega\subseteq\xi\). Starting at \(\sigma\), take any fully active test with at least one matching exterior prime not yet present. Append *all* its remaining matched exterior primes unless this would overshoot T, in which case stop upon reaching T. This continues to size T, by the definition of U. All used tests except possibly the very last are active on the resulting \(\omega\). The initial support is covered by tests active on \(\sigma\), hence on \(\omega\). Now (3) proves coverability. This reasoning works even if one step appends very many matches. There is at least one completion starting from the empty assignment whether or not \(c_\varnothing=0\). Each coverable assignment of size T accounts for a total absolute coefficient sum at most \(\sum_{\sigma\subseteq\omega}2^{|\sigma|}=3^T\), which proves \(|F-Q|\le E\).

## 4. Relative price and complexity

A compatible pair of coverable assignments has union of size \(T\le u\le2T\) covered by at most \(h'=2h_*+2\) types. There are at most \(4^u\) ordered pairs giving any one union. The choices of a family of types cost at most \(\exp(O(h'\log L))\); for this family each prime has at most \(h'\) acceptable label values. Independence and summing over unordered prime supports give
\[
 \mathbb E E^2
 \le (1+3^T)^2\exp(O(h'\log L))
       \sum_{u=T}^{2T} \frac{(4h' W)^u}{u!}
 \le \exp\{-(1-3\zeta-o(1))T\log R\}.                              \tag{4}
\]
This uses \(h'=O_A(R^{3\zeta})=o(R)\), after the constant \(C_A\) is fixed. Thus any \(C_A>2A/((1-3\zeta)r)\) works. We may in particular take \(A=100KF\) where F in that expression denotes the prime-height exponent. Trivial enumeration of all assignments on at most T labels costs \(\exp(O_A(R\log L))\), including the factor \(1+3^T\). If an arithmetic comparison already tests one fixed cylinder of bounded projective labels at a cost exponential in its log modulus, summing these terms has the stated cost; it does not require taking products over all candidate tests.

The exponent \(r<1\) and fixed F in \(P=L^F\) are convenient here: \(\exp(O_{A,F}(R\log L))=x^{o(1)}\) at \(L=\log x\). A change to super-polynomial P or to a family of types depending on unexposed labels is not automatic. Likewise (2) bounds a **path or prefix** for the given full test product; it does not assert that multiplying repeatedly by independent degree-T approximants keeps the intermediate degree at T.

## 5. An additional frozen path and the stretched-log version

Choose the **same** Q and E from the original S, but now fix any additional \(S'\) of at most \(C_1R\) exterior labels and any values there, without rebuilding the polynomials. Assume both prime heights and number of candidate occurrences are at most \(P^{C_2}\), where
\[
  L\le P,\qquad R^{3\zeta}\log P=o(R\log R),\qquad R\log P=o(L),
  \qquad W\le R^{o(1)} .
\]
All other hypotheses, in particular (1), remain. For \(P=\exp(L^\alpha)\), it suffices that \(\alpha<\min(r(1-3\zeta),1-r)\). This covers \(\zeta=.02,\ r\) close to 1 and sufficiently small fixed \(\alpha>0\).

The proof through §3 is unchanged. For each compatible pair in §4 fix the restrictions of the two assignments to \(S'\), at total cost \(\le 4^{C_1R}\) since those labels have already been prescribed. Their union outside \(S\cup S'\) now has size \(T-C_1R\le u\le 2T\), still covered by at most \(h'=2h_*+2\) types. Taking \(C_A>C_1\), the new conditional bound is
\[
 \mathbb E(E^2\mid S')
 \le (1+3^T)^2\,4^{C_1R}\exp(O(h'\log P))
       \sum_{u\ge T-C_1R}^{2T}\frac{(4h'W)^u}{u!}
 \le\exp\{-(1-3\zeta-o(1))(T-C_1R)\log R\}.
\]
Thus \(C_A>C_1+2A/((1-3\zeta)r)\) suffices for (2), uniformly even for this extra conditioning. The degrees remain T, and the cylinder term counts, coefficient sums and moduli cost at most \(\exp(O_A(R\log P))=x^{o(1)}\). The hypotheses allow the constants to depend on the fixed \(C_1,C_2\). For two different path prefixes, one may take either prefix's visited labels as the extra prescription for the other (when consistent); Cauchy–Schwarz then bounds the product of their errors under the joint prescription. The bound is uniform over each fixed prescription, not a guarantee for adaptively selecting the extra set after inspecting the entire random exterior.
