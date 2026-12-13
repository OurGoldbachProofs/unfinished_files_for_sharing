# R28 · Selecting two different true axes at different stages of the same upper sieve

**Scope.** Paper bound under the analytic inputs of [R20](../../round20/correlation/folded-semiprime.md) and [R27](../../round27/lead/endpoints.md), in particular [Pascadi v2, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4). The new estimate applies on the original integers, in both directions. It does not resolve the prime-conditioned sign question.

## 1. The three-prime obstruction

As in R27, count pairs at distance two in units of \(H=\mathfrak S X/\log^2 X\), either on \((X,2X]\) or with a smooth nonnegative weight of mass one. Let \(Y_a=1_{P^->X^a}\), \(P\) the prime indicator and \(F_a,G_a\) the parts of \(Y_a\) with respectively two and three prime factors counted with multiplicity. At the two values a below no fourth factor fits. Both orientations obey
\[
 \begin{array}{c|cc}
 a&\limsup [G_a,Y_a]&\limsup [Y_a,G_a]\\\hline
 .265&<.316948&<.316948\\
 .274&<.236977&<.236977
 \end{array}                                                     \tag{1}
\]
and hence also the corresponding inequalities with P replacing the opposite Y. The .265 figure was .318693. The second row concerns a *different* sample and cannot be substituted for the first figure in an estimate on the .265 sample.

Write \(x<y<z\) for the three actual prime exponents of the G endpoint. Squares have total cost \(O(X^{1-a})=o(H)\) in the target upper count. By the ordinary prime number theorem the limiting marginal density on \(z=1-x-y,\ x\ge a\) is \(dx\,dy/(xyz)\), of total mass
\[
 c_3(a)=\int_1^{1/a-2}\frac{\log w}{1+w}\,dw .
\]
In particular there is no extra factorial in the ordered cell density. All uses below are on fixed cells before taking the large-X limit; integrals and derivative profiles describe limiting sieve main terms, not a conjectured mutual independence of the endpoints.

## 2. Why the opposite-end sieve can use a higher old level

For a true prime exponent \(\sigma\) put \(D(\sigma)=\min(1-\sigma,.4+.6\sigma)\). On every fixed G cell we have the old unconditional choice of [R20 test A](../../round20/correlation/fourth.md), upper cost
\[
             A_0=10/3-.065011441946548 .
\]
Here and below costs multiply the ordinary mass of the G cell. Test A only requires the input's least exponent \(x\le 1/3+o(1)\) as the genuine SW prime axis; the other two primes in fixed boxes have divisor-bounded convolution, and the ordering and endpoint restrictions are separated as in R20 and [R27](../../round27/correlation/axis-lower.md).

There is another valid upper bound on the same cell. Choose any \(d\in(.6,.625]\) for which \(D(\sigma)\ge d\) throughout the cell for one of \(\sigma=y,z\) (apart from arbitrarily small margins, as specified below). Use a base Rosser upper sieve of level exponent d on the opposite endpoint through \(.21\), not .2. This still bounds \(Y_a\); the limiting base coefficient is exactly \(2/d\), since \(1<d/.21<3\). The change in cutoff prevents using the elementary branch beyond its range. Distribution for this step uses the **actual** \(\sigma\in(1/3,.4)\) and the two-bin argument of [R6 §2](../../round06/sieve/r6-parity-axis.md). The only properties needed are square prefixes for the upper list and
\[
                        \sigma+d\le1,\qquad 5d-3\sigma\le2.
\]
These follow from the choice of D. Reserve fixed slack by lowering d and taking a sufficiently fine subpartition, append the small sieve label to the first slot as usual, then let slack tend to zero. The other two input primes remain in the complementary coefficient; no primality assumption about a free integer has been inserted. The base list may be restricted by prescribed positions before the fixed-cell comparisons are separated.

Apply [R20 §§2–5](../../round20/correlation/folded-semiprime.md) **only for first exponent \(p<.2\)**. Thus every retained first position passes its cubic test. Leave all other first positions at the new base d. At the second exponent q below p choose the larger total level between d and \(\theta(p+q)\) where \(\theta(t)=\min((1+t)/2,1-3t/2)\). At a third exponent \(s<q\), compare the same eligible groups \(p+s,q+s,p+q+s\) of R20 with the new old level, including the omitted-term floor \(p+q+3s\). For each profitable modified node, switch the SW input axis to **x**. The new marked group's exponent t satisfies \(.2<t<4/15\), hence \(\theta(t)-t>1/3\) and the old R20 slot-2 proof applies with its square tests. The node being subtracted at its old cost uses its own old assignment. Different SW axes may be used in the two separate distribution estimates because each acts on the identical *true* product cell. No joint SW assertion for two labels, and no pointwise ordering of the upper polynomials, is needed. Equivalently, all decisions are made on a common refinement and then the terminal polynomials are summed by linearity. This is the distinction between switching the genuine input coordinate and combining unrelated upper estimates.

Let \(\Gamma_d\) be the directed two- and three-label price in fold_check.run(2000,1000d). The proof of that script is unchanged: its cap now equals the limiting starting level itself, and \(2/d\) is charged just once. The terminal bound is \(2/d-\Gamma_d\), **without** claiming the fourth-position price. Use the better entire bound between this and \(A_0\). Thin boundary sets may be left on test A; alternatively lower the levels by a smaller fixed slack after refining, then take limits. The small-sieve and Fourier costs are unchanged for any fixed finite partition.

## 3. Integer enclosure

Run triple.py, which imports the existing [fold_check.py](../../round20/correlation/fold_check.py) from the same project. It runs all nineteen choices \(d=.606,.607,\ldots,.624\). In each cell of side \(1/R,\ R=12000\), take the lower x,y indices \(i,j\) and \(k=R-i-j\), so the lower z endpoint is \(k-2\) and upper k in grid units. Keep only ordered cells and take the better of
\[
 \min(1-(j+1)/R,.4+.6j/R),\quad
 \min(1-k/R,.4+.6(k-2)/R).
\]
Round down to a level in thousandths; take any smaller certified level if better. The resulting nonnegative cost reduction from \(A_0\) is rounded down at scale \(10^{15}\), multiplied by \(R/((i+1)(j+1)k)\), then rounded down again. The product before division is below \(12000\cdot10^{14}<2^{63}\). Unretained cells still have cost \(A_0\). The integrated discounts are at least
\[
 .001745007243246\quad(502661\rm\ cells),\qquad
 .001484189090558\quad(378785\rm\ cells).
\]
The same series as [R27 gate.py](../../round27/lead/gate.py), now with argument \((1-3a)/(1-2a)\), bounds \(c_3(a)\) above. Thus (1) follows by subtracting each discount from \(A_0c_3(a)\).

## 4. Changing the lower cutoff

For \(T_a=[Y_a,P]\), and likewise for \([P,Y_a]\), we have
\[
 T_{.274}\ \ge\ T_{.265}-
  2\log\!\left(\frac{.274(1-2.5\cdot.265)}{.265(1-2.5\cdot.274)}\right)
  -o(1)>T_{.265}-.204783-o(1).                                     \tag{2}
\]
Indeed subtract only numbers whose actual least exponent \(v\in(.265,.274]\). Count the corresponding prime divisor, screening the remaining cofactor through a slightly smaller exponent than \(x(v)/2\), with \(x(v)=1-2.5v\). This gives the upper coefficient \(2/x(v)\) per \(dv/v\) because \(x(v)/2<v\). For clarity, the proof of [R26 §2](../../round26/lead/two-slots.md) works throughout this range: \(x(v)\ge.315>v\), \(v+x(v)<.603\), \(2x(v)+5v=2\), \(5(v+x(v))-3x(v)=2\). Place v in slot 2 for a medium SW axis \(u<x(v)-50\delta\); otherwise place it in slot 1, reserving \(u-\delta-v>0\), and split the rest between what remains of slot 1 and slot 2. The upper list has all required square-prefix tests. The no-medium cases in the prime transfer cost no more than with total modulus height .625. Integration gives (2); no new gain on a widened first-position range has been assumed.
