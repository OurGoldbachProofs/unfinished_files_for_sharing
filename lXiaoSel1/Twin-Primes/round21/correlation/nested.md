# R21 · A negative-support placement at .6 and one nested correction

**Independent supplement to [unit-price](unit-price.md).** We improve that fixed-threshold test by reusing the older correction on the reverse side. This is not an additive deduction from any alternative joint budget.

## 1. A .6 placement for a negative sieve with small enough first prime

Suppose a true SW input axis has limiting exponent
\[
                \rho\in[.2,.26]\ \cup\ [.308,.4].
\]
The second member could be enlarged down to .300. We claim admissibility of the ordinary lower Rosser support through \(X^{.132}\), at level \(.6-o_{\rm par}(1)\), for [Pascadi's three-slot test](../../round17/repository/product-refund.md) with fixed shift \(2\) or \(-2\). The true input is a bounded prime-product box, with all its prime factors bounded below by a fixed positive power. The result concerns signed weights with the usual sorted tests; it is not a distribution theorem on all moduli of the same size.

To keep strict margins, take total level \(.6\lambda\), \( .99<\lambda<1\), then divide all exponents of selected large primes by \(\lambda\). Write these scaled exponents in decreasing order as \(v_i\), \(S_j=\sum_{i\le j}v_i\). Now \(v_1<2/15\) and \(S_j+2v_j\le .6\) for all even j, whence \(S_j+v_j\le .6\) for all j (use the preceding even test at odd j after the first). In particular any prescribed prefix that has been packed into the three slots with one slot **filled** can be completed in the other two by greedy assignment: failure would force their total residual capacity to be less than twice the incoming exponent.

In scaled units take \(x=\rho\) always. For \(\rho\ge1/3\) use \(y=.6-\rho,\ z=0\); the two-slot greedy test suffices. Otherwise choose
\[
                 .2\le y\le4/15,\qquad z=.6-\rho-y .
\]
These are nonnegative and \(2\rho+y+2z\le1,\ 2\rho+5y+2z\le2\), as required. Fit the first prefix reaching .2 into y, taking the actual prefix sum as its capacity. If no such prefix exists, use \(y=.2\) and assign the entire list there. An overshoot above \(4/15\) is possible **only at index three**: two factors cannot overshoot, and an overshoot would require the crossing exponent to exceed \(1/15\), precluding three preceding exponents with sum less than .2.

In this last case \(8/45<S_2<.2,\ v_3<.1\), and at most five exponents exceed \(1/15\). Indeed if a sixth exists, \(S_3+5v_6\le S_6+2v_6\le .6\), so \(v_6<1/15\). Put the first two in y; skip the intervening exponents exceeding \(1/15\), then fill y consecutively from the remaining smaller ones up to the first crossing of .2. Use this actual sum as capacity (or .2 if the list ends short). It is at most \(4/15\). At most three exponents, each less than .1, were skipped. Three fit x if \(\rho\ge.300\); two fit x in every case. When three were skipped and \(\rho\le.26\), put the fifth in z. For this it suffices to have \(y+v_5\le .34\).
* If the list stops before a sixth term, or never fills y, this is immediate.
* If \(v_6\ge.2-S_2\), then \(y=S_2+v_6\) and \(3(v_5+v_6)\le .6-S_2\) by the sixth test; thus \(y+v_5<1/3\).
* Otherwise \(y<.2+v_6<.2+1/45\) upon filling, which suffices.

Consequently the selected prefix fits and any remaining exponents fit by the greedy test. Scale the three capacities back by \(\lambda\). The first slot now has margin \((1-\lambda)\rho\); the other two inequalities have margins at least \((1-\lambda)(1-2\rho)\) and \((1-\lambda)(2-2\rho)\). Allow a fixed small part of these margins for dyadic enlargements, the small label in slot one and the strict distribution savings. As in [R2 §4](../../round02/repository/pascadi-upper.md) choose one witness for each nonempty dyadic tuple; simultaneous factorability for every split is not needed. The selected tuple length is bounded at a fixed small cutoff. Separate all cross-group order and even cubic tests by finite Fourier; the witness decision itself is frozen and does not require another coefficient test. Coprimality and the true small-presieve replacement are as in [CI §3](../../round20/sieve/CI-folded.md), with one signed lower list and its absolute value. This is also obtained with the small-sign combination in [R5 §3](../../round05/repository/prime-support-transfer.md). Send the slack to zero only after the large-X and small-cutoff limits.

## 2. Reversing twice

Let E be the half-price correction in [e-mass](e-mass.md), with ordinary mass e, and \(E'=E_{a,h}\) the unit-price correction for \(a=.132,\ h=.245\) of [unit-price](unit-price.md), with mass \(e'\). Use either sign in what follows. The previous half-price polynomial gives
\[
 \limsup[I,E']\le 3.09276e'+\limsup[E,E'] .
\]
Indeed I is bounded by the .265 rough indicator; after transposing, the input \(E'\) has a true medium SW prime. The upper polynomial needs to be tested just once.

Resolve the remaining intersection by the exact identity
\[
                         E'=T_a k - T_a+T_h.
\]
Here \(T_h\) is the .245 rough indicator, not primality. For the last term \(\limsup[E,T_h]<.11410901\), by [e-mass §2](e-mass.md): all the tested levels there are through .210. For the middle term the E input has at least three marked primes in \((.154,.26]\); either one has exponent \(\ge .2\), or two together have exponent in \((.308,.4)\). Hence §1 applies (a subproduct is SW by [R17 §1](../../round17/repository/product-refund.md)). It gives
\[
 \liminf[E,T_a]\ge e\,U,\qquad
 U=\tfrac{10}3\log((.6-a)/a).
\]
This is only a lower bound because \(.6/a>4\): integrate the lower-sieve differential equation with \(F(r)\ge 2e^\gamma/r\), rather than asserting the short formula is exact.

For the positive term use a real mark of exponent \(v\in(a,h]\) in slot two and upper-sieve the quotient through a. With \(t(v)=\min((1-v)/2,1-5v/2)\), one has \(t(v)\ge .3775>1/3\). Use a single true marked factor of E for the input axis; its exponent lies in \((.154,.26]\). The unmarked list has all square-prefix tests by its odd cubic tests and fits slots one and three. As in [CI §4](../../round20/sieve/CI-folded.md), the two nontrivial inequalities are \(2t+v\le1,\ 2t+5v\le2\). The output mark is larger than the residual primes, and no uniqueness of a mark on the whole integer is assumed. The upper linear sieve therefore gives \(\limsup[E,T_a k]\le e\,V\), where
\[
 V=\int_a^h\frac{2}{v t(v)}\left(1+\frac{(t(v)/a-3)_+^2}{4}\right)dv.
\]
Here \(1<t(v)/a<5\), and above 3 the exact extra integral of \(\log z/(1+z)\) from 1 to \(t(v)/a-2\) is bounded by integrating \((z-1)/2\).

## 3. Cost

Run nested.py beside [unit_price.py](unit_price.py). It bounds V above on cells of length \(1/200000\) using the lower endpoint of v, the smaller t for the denominator and larger t in the square. Positive logs use the earlier bounds. In particular
\[
 V<3.048277,\quad U>4.218887,\quad
 \limsup[E,E']\le .11410901+(V-U)e<.07293641 .
\]
The last sign requires the **lower** bound \(e>.03517188172\). Thus \(\limsup[I,E']<2.141914\). Combining once with the .132/.245 signed coefficient from [unit-price](unit-price.md) gives
\[
 \limsup\langle I,Y\rangle<6.107192,\qquad
 \limsup\{Q+\tfrac12b+\tfrac12\langle F,F\rangle\}<3.053458,
 \qquad \limsup(\bar D-.26346\bar T)/H<2.248994.
\]
These comparisons use the script's unrounded values and the one paired-price debit of the joint test. No analogous debit is added on the overlap. None of the upper bounds has the sign required for twins.
