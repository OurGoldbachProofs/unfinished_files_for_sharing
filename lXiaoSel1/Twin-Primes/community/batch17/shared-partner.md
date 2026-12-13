# SP · A common center and a common second position

**Research question.** For integers \(m\ge3\) and large X let
\[
 L=\log X,\quad Q=2^{\lfloor\log_2(\log L)\rfloor},\quad
 Y_i=\exp(16^{i-1}L^{1/m}) .
\]
Except for \(\log_2\), logs are natural. Independently draw uniform primes
\[
 b\in(X^{1/3},1.05X^{1/3}],\quad h\in(X,1.1X],\quad
 t_i\in (Y_i,(1+.01/m)Y_i]\qquad(1\le i\le m).
\]
Set \(N=6bh\prod_i t_i\). Replace \(t_1\) by a uniformly chosen **different** prime \(t'_1\) in its interval congruent to \(t_1\bmod Q\). Independently draw a uniform \(j\in\{2,\ldots,m\}\). For each sign let
\[
 r_\pm=\frac{\#\{t'_j:\ N(t'_1/t_1)(t'_j/t_j)\pm1\text{ prime}\}}
                   {\#\{t'_j\}},
\]
where numerator and denominator both range over **different** primes \(t'_j\ne t_j\) in the original j-th interval, congruent to \(t_j\bmod Q\). Is
\[
          \liminf_{m\to\infty}\liminf_{X\to\infty}
          L\,\Pr\{N-1\text{ prime},\ \min(r_+,r_-)>1/(32L)\}>0?       \tag{SP}
\]
All ranges are nonempty for X large at each fixed m. The same j must work for both signs but the successful new primes in that position **need not coincide**.

## 1. The paid part and the missing overlap

Here the log bin per position is the whole interval. Keep only the unit residue modulo Q. The proof of [shared-center](shared-center.md) applies directly with \(J=1,\ H=\varphi(Q)\): the number \(H^K\) is now at most \((\log L)^K\); the single-slot coefficient bound in §2 there uses [batch16 §5](../batch16/two-metrics.md) with just the congruence, no extra localization. Indeed \(H/T\) still costs a fixed log power at \(Y_j\), and the factor \(m\tau\) for the window length in the main term is now replaced by an absolute constant since the entire j-th interval is used. This gives \(H/\varphi(Q)=1\). Moreover \(V=G=P_Q=1\). The price of omitting the unchanged entry in any of these line averages is \(O(HL/\min_j n_j)=o_m(1)\).

Use center \(i=1\) and all \(d=m-1\) other partners. Each sign separately already satisfies the strict lower condition in (SP), on a set of probability \(\gg1/L\): on the good redrawn records, a positive fraction of j for that sign have \(P_j F_\pm>D/4\), so since each output log is at most \(2L\), their success fraction after omitting the old value is \(>1/(32L)\). The lower bound \(\Pr(N-1\text{ prime})\asymp1/L\) uses the actual initial prime. Nothing says these two positive fractions of j intersect.

One route is an upper bound on the joint quadratic from [JO](finite-interfaces.md) for \(x_j=Z_{j,+}/\bar Z_+\), \(y_j=Z_{j,-}/\bar Z_-\). For instance \(\mathcal E_0<8/11\) on a fixed positive fraction of the redrawn records would suffice, with the averages at least \(3/4\), by [§4 there](shared-center.md). A signed choice of \(\rho\) trades the variance against the mixed moment; both have to be measured on the *same* records. An alternative is to bound the mixed first moment of the two line counts from below, control second or higher tails, and show that the portion on the two low strips is insufficient. The latter route should separate \(t'_j=t''_j\) (the original gap-two difficulty) from distinct primes. The diagonal in this expansion is negligible even with the trivial weight bound \(4L^2\), since its probability is \(O(H/n_j)\).

A positive answer would provide many prime triples on each of many anchored records: a first true minus prime and two further outputs of opposite signs sharing the **new** center and every component except the final small prime. Take different last primes for the two outputs; their difference is two modulo the shared factor times Q, yet not two. This is different from [FP](../batch16/fixed-pair.md), which requests just one new output but prescribes both positions, and from [AX1](../batch15/one-switch.md), which shifts the factor h as well and changes one entry. This is not an implication to actual twins.

## 2. An integer-position test that retains the unaltered diagonal

For \(m=2^r,\ r\ge2\), the following synthetic obstruction applies on the **actual integer positions** of this sample. It is not an assertion that prime indicators have these properties. For any desired fixed precision R and sufficiently large X at each such m, binary labels on the numbers \(N\pm1\), multiplied by their logarithms to form \(\widetilde F_\pm\), can have all the following properties:

* For either sign and any at least two free small positions S, the error \(\widetilde F_\pm-W_\pm\) passes every test of a bounded function of the S entries times a bounded function of the rest, with absolute expectation at most \(L^{-R}\). The bound on each function is one. Here \(W_\pm\) are the pre-sieved weights of shared-center §2. The single-cell conditional second moments \(\|P_j\widetilde F_\pm\|_2^2\) have a uniform limiting bound. Thus the one-sign averages used above can be retained.
* For fixed original and second small-prime vectors, the mean over b,h of the product of the opposite-sign weights agrees with the analogous model product to within \(L^{-R}\) if the vectors are identical or differ in at least two entries. At equality the **overall** model mean is positive asymptotically by [FP §2](../batch16/fixed-pair.md). We are not claiming any lower bound for the true diagonal.
* There is **no** pair of simultaneous high fractions in (SP), even without the condition that the original minus label was one. Hence these bounds alone do not establish SP.

Index the small positions by \(v\in\mathbb F_2^r\). For each b,h and each v give each prime u in its interval an independent uniform vector \(x_v(u)\in\mathbb F_2^r\). A record has a color if
\[
                    \sum_v x_v(t_v)=0;
\]
the color sign is the parity \(\sum_v v\cdot x_v(t_v)\) (zero denotes plus). This is the geometry of [AX §3](../batch15/finite-interfaces.md), pulled back by independent tables. For any fixed values of the other positions, a single varying prime can produce **at most one** color: its required vector is fixed. Each particular color has probability \(1/(2m)\). Indeed the contribution of two distinct positions to the sum-vector and the parity is jointly uniform, by surjectivity of the linear map. Two records differing in at least two positions have independent color states, by conditioning on the shared vectors. If just one position changes, the probability of both records having a *specified* common color is \(1/(2m^2)\): once the first color occurs the changed vector must match the old vector. These statements are over the random tables, including for distinct primes in the same residue class.

For each record set
\[
      p_\pm=W_\pm/\log(N\pm1),\qquad \delta=p_+p_- .
\]
From a fresh independent random number per record activate both labels with probability \(\delta\); on a disjoint part of the draw of length \(2m(p_\pm-\delta)\) activate only the indicated label if its corresponding color holds. These rules are valid since \(p_\pm\ll(\log L)/L\) and m is fixed. The two signs give distinct residues modulo 3 and \(N\) determines its record, so this is a single labeling of integers. Its marginals are \(p_\pm\), its joint activation at one record is exactly \(\delta\) and cross-record products differing in two or more entries have the model expectation. For distinct records differing in just one entry, the same-sign product has expectation at most **twice** its model prediction by expanding the two \(\delta\)'s and using the common-color probability.

## 3. Simultaneous realizations and what fails

The line second-moment calculation is now bounded in expectation by twice the model one with an additional \(O(L^2H/n_j)\) for the equal draw. The model mean on each cell is \(D+o_m(1)\) uniformly by shared-center §2. The empirical second moments, and the individual cross-product comparisons for fixed pairs of small vectors, concentrate over independent b,h blocks. There are \(\gg X^{4/3}/L^2\) blocks, terms are \(O(L^2)\), and there are only \(X^{o_m(1)}\) small vectors. Hoeffding with tolerance \(L^{-R-3}\) allows all these conclusions simultaneously.

For the rectangle tests fix a real sign pattern on the free input tuples. At fixed complementary values the variance of the signed average of the errors over the free coordinates is \(O_m(L^2 H/\min_i n_i)\): two free draws have zero covariance if at least two coordinates differ, and the chance of agreeing in at least one coordinate is at most \(m/\min n_i\). The absolute value therefore has arbitrarily small log-power expectation. Average these absolute values over the complementary variables, which removes any need to enumerate signs on that side. This average again concentrates by b,h blocks with failure probability at most \(\exp(-X^{1/2})\) for tolerance \(L^{-R-3}\). There are at most \(\exp(X^{o_m(1)})\) free sign patterns. Apply a union bound, use convexity on real unit intervals, then split complex inputs into real and imaginary parts. The same proof allows restricting the free variables to any fixed tuple of cells; the polynomial number in \(\log L\) of cell tuples at fixed m is harmless.

Finally the double activations on any line in any residue have independent indicators of means \(O((\log L)^2/L^2)\), regardless of the vector table. The number of entries in such a line is at least \(n_j/(2H)\), exceeding every fixed power of L. A direct Hoeffding bound puts their fraction below \(1/(100L)\) simultaneously on all such lines with probability tending to one: there are \(O_m(X^2)\) lines and the failure exponent for each is \(\gg n_j/(HL^2)\). Removing the old value increases the fraction by at most a factor of two. On each line at least one sign can occur **only** by double activation. Hence the asserted failure of (SP) in this synthetic test holds, despite the correct expectation on the unaltered diagonal. This identifies a missing line-overlap estimate, not a prime counterexample.
