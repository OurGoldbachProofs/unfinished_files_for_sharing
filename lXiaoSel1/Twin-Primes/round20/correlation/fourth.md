# R20 supplement · A fourth selected prime in two compatible upper procedures

**Paper supplement for review.** This modifies the *inside* of the three-position expansion. We use it first on the [two-prime caps](folded-semiprime.md) (test A), and separately on [CI-folded](../sieve/CI-folded.md) (test B). The two numerals are not to be added to one another. The signed comparison with genuine prime output, and the two-composite test, remain open.

## 1. A replacement after the previous two improvements

Use p,q,r,s for four **descending exponents of distinct prime divisors of the tested integer**, with \(p>q>r>s>0\), and put \(S_4=p+q+r+s\). They are not required to be the largest four prime factors of the integer.

* In test A use \(p<.2\) and unit price. In test B use \(p\le.260,\ q<.154\), price 1 if \(p\le.154\) and \(1/2\) otherwise. In B omit a fixed small neighborhood of .2 when certifying the fourth gain, so the convention for the thin baseline strip there has no effect. In both cases work inside
\[
                       p+q+3r<.6.                                    \tag{1}
\]
Use compact cells with strict margins; all earlier and later decisions are made on a common refinement of their cells with positive slacks tending to zero. Boundaries may retain the earlier choices.
* Before the fourth change the limiting total level \(d_3\) reached after the third prime has the upper bound
\[
 B=\max\{.6,\theta(p),\theta(p+q),\theta(p+r),\theta(q+r),\theta(p+q+r)\},
 \qquad\theta(t)=\min((1+t)/2,1-3t/2).
\]
This overcounts ineligible placements, which is harmless. It follows by taking the union of the previous possible choices; \(\theta(p)\le .6\) for test A. The limiting \(d_3\) is at least .6 on the cells in question. The third term, whose sign is negative, is present by (1). It is a lower tail on primes below r. Its expansion at the next prime s is therefore a **positive upper tail**, with level \(d_3-S_4\) on primes below s. There is no fourth-prime cubic test at this position. Also \(S_4+s<p+q+3r<.6\), so this upper tail has sieve ratio \(>1\).
* For a subset I of the four indices containing the fourth and at least one other index, let t be its exponent sum. Let \(a_1>\cdots>a_j\) be the exponents outside I, with \(0\le j\le2\). Try level \(d=\theta(t)\) only when
\[
        d>B,\qquad t+\sum_{k<i}a_k+2a_i<d\quad(1\le i\le j).
\]
On each certified cell select the largest valid lower level among the seven options, with strict slack. Bound the fourth positive term by the upper polynomial at residual level \(d-S_4\) instead. The replacement follows by expanding the actual survival indicator in the negative third term and bounding its positive children above. The residual positive polynomial has the same odd cubic tests as before. No pointwise comparison between two Rosser polynomials is used.

## 2. Payment, old level and signs

Since \(d>.6\), \(t\in(.2,4/15)\). Put the marked product in slot 2 exactly as in [test A §3](folded-semiprime.md). For the remaining slots the inequalities in §1 give all square-prefix tests on the unmarked positions. After them the positive tail has all square-prefix tests by the odd cubic or preceding odd cubic. This proves the required descending placement, even if the marked positions are nonadjacent. The modulus height is still at most \(X^{5/8}\) including the small label by reserving slack as before. The dyadic witness and finite Fourier separation proofs allow this fixed number of distinguished labels at no change except the fixed log cost. The marked product has identified ordered factors; internal ordering and the small label give the same bounded multiplicity. In A one uses the same low SW and balanced double HB3 cases as before. In B all the transfers of [CI-folded §3](../sieve/CI-folded.md) persist: the input polynomial is still a fixed, finite list of product/log comparisons, the large-modulus coefficient has a single descending decision path, and all one- and two-long-axis estimates use the same total modulus height. In particular the input W is itself changed in that calculation, not merely its comparison constant.

Write \(U(z,s)=e^{-\gamma}F(z/s)/s\). The gain per \(dp\,dq\,dr\,ds/(pqrs)\), before the fixed price, is at least
\[
                         U(B-S_4,s)-U(d-S_4,s).
\]
Indeed the old positive tail has its exact limiting coefficient by the same ordered first-failure integrals, and U decreases. This starts only from the post-third level and does not count any earlier gain twice. The earlier finite mesh lower bounds are retained on a common refinement. In test B, equality on \(P^->X^{.154}\) still holds: the newly changed terms all need at least one eligible small label. The pointwise majorant and the overlap estimate for E are unaffected. As before, first X tends to infinity, then the small-sieve errors vanish, then the level slack is removed and fixed partition decisions are refined.

## 3. Directed replay

Run **py -3 -B fourth_check.py** beside [fold_check.py](fold_check.py). The [new script](../../round16/repository/fourth_check.py) uses the earlier upper derivative profile, with \(R=1400\) cells per unit exponent. Levels use units \(1/(2R)\). It enforces a one-cell gap between ordered exponents, takes an upper enclosure of B, and tests all seven placements at upper endpoints for constraints and lower endpoints for guaranteed levels. The total sum and last prime in the reciprocal differences use lower endpoints, and the harmonic denominators use upper endpoints. This is the positive derivative comparison of [R20 §5](folded-semiprime.md), now with \(t=S_4,\ v=s\) in that formula. Terms on uncertified boxes are discarded. Each integer array price is obtained by flooring a lower gain before summation; integer bounds are checked, with outer totals accumulated as Python integers.

For A the additional total is \(9447478752333/10^{15}\), raising the total to \(.065011441946548\) for the **same outer ranges only**. The earlier balanced cap is replaced by \(.788196\), the core cap by \(2.54530\), and the sufficient budget on the same \(Y_{\rm core}\) becomes .23237. This last improvement comes from the balanced cap only.

For B the additional total is
\[
             (552975393356+9723831300707/2)/10^{15}
                         = .0054148910437095.
\]
The [CI first-moment comparison](../sieve/CI-folded.md) therefore permits
\(G=3.09276\), since \(3.745996-1.233344/2-.0311498049-.0054148910437095<3.09276\).
Substitution in [CI-observable](../sieve/CI-observable.md) gives, separately,
\[
 b_X\ge 6.18552\,c_X-3.633165-Y+o(1),\qquad
 b_X\ge 6.18552\,z_X-3.379645-Y_{\pm}+o(1).
\]
The observed factors C,B, means \(c_X,z_X\), and \(Y,Y_{\pm}\) in that note do not depend on the auxiliary W. The constants in the two statements are rounded outward from \(G(G-2)+(2G+1)(.035282)\) and \(G(G-2)\). No new bound on either observable is asserted.
