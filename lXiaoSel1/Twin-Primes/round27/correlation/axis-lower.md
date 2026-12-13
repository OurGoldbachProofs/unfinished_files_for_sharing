# R27 · A common one-sided lower test on all original prime-product rows

**Scope.** This is a paper transfer at the true shift \(+2\) or \(-2\). It uses the analytic input of [CI §3](../../round20/sieve/CI-folded.md), especially Pascadi v2, Prop. 4.4 and its tests (4.15). The calculation does not use Hughes, a dilated sample, the distribution of the original parity, or a second unproved correlation hypothesis. It supplies marginal restrictions only, not a twin-prime conclusion.

## 1. Statement and prices

Use the normalization, fixed nonnegative smooth weight of integral 1, two orientations and \(H\) of [R26](../../round26/lead/two-slots.md). Put \(a=53/200\), \(Y=1_{P^->X^a}\), \(P,F,G=Y1_{\Omega=j}\) for \(j=1,2,3\). Here \(P\) is just the primes, and \(\Omega\) counts multiplicity. On the dyad \(Y=P+F+G\). Write \(m(A) = \lim (\log X/X)\sum V(n/X)A(n)\) for the ordinary one-variable mass. We obtain, separately for **both** shifted orientations,
\[
       \liminf [A,Y],\ \liminf[Y,A]\ \ge L_0 m(A)
                  \quad(A=P,F,G).                                      \tag{1}
\]
The estimate also holds for a fixed nonnegative bounded weight on any of these classes obtained by finitely many fixed interval tests on the ordered prime exponents, including a fixed finite union of such cells. No arbitrary integer-row sign is allowed.

Two interchangeable values of \(L_0\) are:

* \(.87048\) using the [R15 two-mark](../../round15/lead/two-mark-gate.md) and [R16 three-](../../round16/repository/third-mark.md) and [four-mark](../../round16/repository/fourth-mark.md) certificates;
* \(.8767367\) using the same minorant construction and the refined [second](../lead/second.py) and [third](../lead/third.py) grids of R27, keeping the [R16 fourth](../../round16/repository/fourth_check.py). The three directed contributions for this line are respectively \(.80342095039190,.05899573835789,.01432004088461\); the first includes the starting coefficient. Their sum exceeds the stated price.

The new point of (1) is that **the entire lower price** transfers to every listed genuine input, including the balanced two-prime inputs in F. It is not enough to appeal to a well-factorable prime-only estimate for that purpose. The integral in §4 below strengthens (1) on two disjoint types of actual input.

## 2. A full-axis placement at the initial level \(4/7\)

Work at a fixed positive margin \(\delta\) sufficiently small, with the small presieve modulus of exponent at most \(\delta/10\). Choose \(\lambda=1-100\delta\). Take the initial lower Rosser level and first cutoff
\[
                D=4\lambda/7,\qquad b=\lambda/7.
\]
Use exponents to base X and retain all level tests at their actual reduced values. Suppose a medium Siegel–Walfisz axis has exponent \(2\delta\le u\le1/3+\delta\). Denote the three modulus-slot exponents before the small presieve by \(x,y,z\), reserving \(x=u-\delta\). For a descending selected list \(w_i\le b\), the even-prefix cubic tests imply
\[
             \sum_{j<i} w_j+2w_i\le D .
\]
Indeed the first test uses \(2b<D\), at even i use its cubic test, and at odd \(i>1\) use \(w_i\le w_{i-1}\) and the preceding cubic. Partition into two bins of capacities \(x,\ R=D-x\) by placing each item in either bin that fits. The square inequalities prevent both bins from failing. We have \(R\ge b\) for all these axes.

* If \(R\le 2b\), take \(y=R,z=0\).
* If \(R>2b\), fill the second slot from the R-bin until the selected mass is at least b. Every item has size at most b, so this takes at most \(2b\) in mass. Set y equal to that mass, or to b if the list was exhausted below b. Use \(z=R-y\) for the rest.

Thus \(b\le y\le2b\). In **both** cases
\[
 2u+y+2z=2D+2\delta-y\le\lambda+2\delta,\qquad
 2u+5y+2z=2D+2\delta+3y\le2\lambda+2\delta .
\]
Appending the small label to the first slot leaves fixed slack in \(x<u\) and in the last two inequalities. One can decide placements on the lower dyadic exponents of a witnessing tuple and enlarge each slot by the finitely many factors of two needed to cover that product box. At fixed presieve cutoff these are \(X^{o(1)}\); neither the sizes nor coefficients require a moving-modulus selector. Order and prefix comparisons across slots are separated by the finite Fourier argument in [R2 §4](../../round02/repository/pascadi-upper.md). The prescribed two-label restrictions of the later replacements may be imposed on the old expansion as well. Bounded tuple length, recombination, signs and multiplicities are unchanged.

This allocation is special to the initial \(4/7\) profile and first cap \(1/7\) after common scaling. It is **not** a claim of uniform negative support at level .6 with first cap \(1/7\).

## 3. All other branches and genuine inputs

For the initial mark \(v\in(b,a]\), upper-sieve the quotient as in R15. When \(b<v<1/7\), take the reduced remaining level just below \(3v\), with cutoff no greater than v and ratio tending to 3. This is admissible since \(3v<(1-v)/2\) there; the strip has width \(O(\delta)\), bounded price and vanishing cost. On the other cells take the old remaining level \(r(v)\) with the usual reductions. In particular, after \(\delta\to0\) this gives the same unaltered coefficient
\[
       \tfrac72\log 3-4\log2-2\log(53/45).
\]
Here \(r(t)=\min((1-t)/2,1-5t/2)\) and \(\theta(t)=t+r(t)\). In the improved second, third and fourth branches every detached product with a gain above the old envelope has exponent \(1/7<t<2/7\), by \(\theta(t)>4/7\). The cited R15–16 constructions guarantee the square prefixes for the **remaining** list, including any intervening selected primes, at level \(r(t)\) with strict margins on the retained cells: for the second use the old acceptance and improved remaining level, for the third use [R16 §2](../../round16/repository/third-mark.md), and for the fourth use its [test (3)](../../round16/repository/fourth-mark.md). The larger grids change no comparisons. For the initial detached mark the remaining upper list already has all square prefixes. The tests are on selected primes, which need not be consecutive prime factors of the integer.

For clarity, put \(s=r(t)\) using the upper cell edge of t and work with remaining exponent \(s-50\delta\), as in [R26 §2](../../round26/lead/two-slots.md). The argument also covers the initial strip with \(s=3v\), using lower cell levels. If \(u\le s-50\delta\), put the detached group in slot 2; the remaining list splits into slots 1 and 3 of capacities \(u-\delta\) and \(s-u-49\delta\). The tests use \(2s+t\le1,\ 2s+5t\le2\). Otherwise \(t>1/4\) for small \(\delta\), so use the detached group in slot 1, residual capacities \(u-\delta-t,\ s+t-u-49\delta\) in slots 1 and 2, and no slot 3. The first is positive since \(s>t\) on compact cells below \(2/7\). The second is positive since \(s+t>4/7\). The two tests are
\[
       u+s+t-49\delta<.97,\qquad
       5(s+t)-3u-245\delta\le 2-95\delta .
\]
All slots have the same small-label reserve as before. The thin strip can be treated using the first case after narrowing its cells. Use compact refinements of the improving regions, shrinking slack first for the retained regions; the indicator endpoints of the finitely many grids and all comparison equalities have null limiting volume. The first-mark switch at \(1/7\) causes no price jump. First take X to infinity at fixed choices, then the small-presieve accuracy to infinity, then remove slack and boundary losses in the usual successively refined sense. One can discard arbitrarily thin boundary layers of a fixed grid before the slack choice. In particular, no positive amount is charged on a newly scaled strip.

Here are the input details. Use the genuine product rectangles, two-stage clipping and rough HB3 steps of [CI §3](../../round20/sieve/CI-folded.md) and [R19 §§2–4](../../round19/lead/balanced-axis.md). For P one uses HB3 on the single original prime. For G use the least prime of exponent between a and \(1/3+o(1)\) as the SW input. For F use that least-prime choice whenever its dyadic exponent is at most \(1/3+\delta\). Otherwise **both original primes** have exponents between \(1/3+\delta-o(1)\) and \(2/3-\delta+o(1)\). Take HB3 on each; there are at most twelve variables. Any axis in \([2\delta,1/3+\delta]\) is one of the rough \(\mu,1,\log\) inputs after the usual logarithmic normalization. Complements of bounded divisor multiplicity are clipped by the R19 moment argument. With no such axis, neither original prime can consist only of six small variables of total exponent at most \(12\delta+o(1)\), and neither can contain two variables above \(1/3+\delta\). Thus there are exactly two free long variables, one from each prime. For P there are at most two, and at least one. The other product has exponent \(\le24\delta+o(1)\). At total modulus exponent \(\le 5/8\) the two-variable rectangular discrepancy after the rough brackets is at most \(X^{15/16+26\delta+o(1)}\) by the Weil calculation of R19, including the short assignments. A single free long axis costs less by elementary interval distribution. The Bonferroni errors there have any prescribed log saving. This verifies the balanced range without treating a prime near \(X^{1/2}\) as itself a permissible medium axis.

At fixed small presieve exponent, repeated input factors cost a power saving under divisor bounds. The smooth weight and original-cell boundaries are controlled before HB3 and the resulting product boundaries once more after HB3, exactly as in CI. Apply the transfer also to the unsigned large-list expansions for the presieve error. All large primes on the modulus side are above the fixed presieve cutoff, so coincidences with the true input cost \(o(1)\) after recombination. The odd local factors are \(1/(p-1)\), and the normalized multiplier is the same as for the prime input times the ordinary mass of the genuine box. Thus the R15–16 **equalities** for the old first-failure means apply before any comparison. The new levels are legal by survival recursion, not by subtracting two independent upper or lower inequalities. The third-position calculation pays its old upper envelope including the entire second-position candidate, and the fourth pays the corresponding envelope including the third. This is why the grid refinements can be combined. This proves (1).

## 4. Independent refinement on a genuine axis and a real odd-endpoint cap

Use a true factor of exponent \(\sigma\in(1/3,.4)\) in the genuine input: the smaller prime for F and the largest for G. With \(d=\min(1-\sigma,.4+.6\sigma)\), the **direct** negative sieve through a at level tending to d is available: \(2a<d\) starts its square-prefix test, and the remaining tests follow as in §2. Use slots 1 and 2 with limiting capacities \(\sigma,d-\sigma\) (shrink the level first and reserve slot 1 slack). The tests are \(\sigma+d\le1,\ 5d-3\sigma\le2\). The SW property is that of one true prime in a fixed interval. Its price
\[
                  L(d)=\frac2d\log((d-a)/a)
\]
is exact since \(2<d/a<4\). It is increasing here by \(d/(d-a)>\log((d-a)/a)\). On each input cell take the better **one** of this direct lower bound and (1). The gains per unit \(d\sigma\) are \((L(d)-L_0)_+\) times the ordinary densities
\[
 \frac1{\sigma(1-\sigma)}\quad(F),\qquad
 \frac{\log((1-\sigma-l)/l)}{\sigma(1-\sigma)}
       \quad(G),\qquad l=\max(a,1-2\sigma).
\]
For G, once the largest factor is fixed, the least exponent x runs from l to \((1-\sigma)/2\); integrate \(dx/(\sigma x(1-\sigma-x))\). The three genuine factors are ordered once.

Run [axis_lower.py](axis_lower.py) with Python 3. The script bounds the full ordinary masses \(c_2=\log(147/53), c_3=\int_1^{1/a-2}\log t\,dt/(1+t)\) from below by positive series. On each cell of width \(1/60000\) it uses the lower d, the larger denominator at the right edge, and the larger l at the left edge together with the smaller \(1-\sigma\) at the right edge. A negative lower log for G is replaced by zero. Ordinary PNT densities are thus sufficient; no pair-density assumption is used. For the second line of (1), the gains are at least .00812391441679 and .00240698762379, respectively. Therefore in both orientations
\[
 \liminf [F,Y]>.90251868,\qquad \liminf [G,Y]>.08789716,\qquad
 \liminf [P+G,Y]>.96463386 .
\]
For an upper estimate on the odd endpoint use the independent [R17 prime cap](../../round17/repository/product-refund.md) and [batch 04 triple cap](../../community/batch04/rough-neighbours.md) of \(3.21264+.318693\), in each orientation. The former first stated on a sharp dyad uses a nonnegative test and its ordinary main terms; alternatively for a smooth test freeze V in the CI rectangles of that proof (both the credit and upper price are integrated against the same V). For sharp sums the smooth triple estimate passes by smooth majorization on slightly enlarged dyads, or use the same transfer with the endpoints as extra rectangle cuts. Thus on the original smooth sample the fraction B of odd endpoints satisfies
\[
 \limsup B \le \frac{3.21264+.318693}{3.21264+.318693+.90251868}<.79644816 .
\]
No lower bound on the **equal-pair** fraction follows from this marginal cap. The statements are independent of the expanded-window laws.
