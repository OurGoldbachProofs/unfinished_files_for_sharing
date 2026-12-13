# R37 · Four upper replacements with an arbitrary selected multiplier

**Scope.** A paper supplement to [Chen rows](../lead/chen-rows.md), using the very same distribution inputs, including [Pascadi v2, Propositions 4.4 and 5.2](https://arxiv.org/html/2505.00653v2#S4). The improvement is to *exclude cofactors having at least three prime factors*. Neither remaining cofactor type, prime or semiprime, is individually forced. This is not a proof of twin primes or a claim of novelty.

## 1. The uniform row statement

Use \(L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\),
\(W=W_d=\log_X(X/d),\ G(d)=\prod_{p\mid d}(p-1)/(p-2)\) for odd d. For either \(h=\pm2\), put
\[
 N_d(s;h)=\#\{X<dm\le2X:\ dm+h\ {\rm prime},\
              P^-(m)>(X/d)^s,\ 1\le\Omega(m)\le2\}.
\]
For any fixed \(A>0\), in every \(D<d\le2D,\ D\ge1/2\), all but
\(O_A(D/L^A)\) odd integers d satisfy the following for **both** h and every row for which \(d\le X^\beta\):
\[
                      N_d(s;h)\ge c\,H G(d)/(dW).
\]

| β | s | c |
|---:|---:|---:|
| .2635 | .17 | .0111 |
| .2638 | .17 | .0031 |
| .2639 | .17 | .00040 |
| .25 | .18 | .3310 |
| .261 | .18 | .0614 |
| .25 | .20 | .2459 |
| .25 | .22 | .0281 |

There is no primality, squarefreeness, or lower prime divisor condition on d. In particular the bound applies at d=1 eventually. For dyads of growing d the exceptional set must be retained.

## 2. From a rough lower count to a true input for the upper count

Fix one row, a dyad and an arbitrary choice \(0\le\xi_d\le1\) on the indicated d. Put \(z=X^{s\log_X(X/D)}\), \(v=\log_Xd\), \(T(v)=\min((1-v)/2,1-5v/2)\) and \(\lambda=T(\beta)/(1-\beta)\). For given fixed \(\varepsilon,B>0\) use [Chen rows §2](../lead/chen-rows.md) without any restriction on the number of factors of m. With \(R_d\) the rough count at the common stronger cutoff z, this gives
\[
 \sum_d\xi_d R_d\ \ge\
 \left(\frac{2}{\lambda}\log(\lambda/s-1)-\varepsilon\right)
 \sum_d\xi_d \frac{H G(d)}{dW} - O_{\varepsilon,B}(X L^{-B}).
 \tag{1}
\]
For the larger β we check the changed margins explicitly: \(T(v)\ge .34025>1/3\), \(T(v)+v\le5/8,\ 2T(v)+v\le1,\ 2T(v)+5v\le2\), and \(2<T(v)/(sW)<3\) in every row. Thus in the lower proof the entire d still goes in slot 2, with the first square of every lower tuple fitting and both remaining capacities positive after a small enough fixed reduction. The price \(2\log(u/s-1)/u\) increases for \(2<u/s<3\); \(u=T(v)/W\ge\lambda\). The modulus of the prime progression in (1) is de for a divisor e of m, not an lcm. In particular its local conditional probability on m at an odd \(p\mid d\) is \(1/p\), by the ratio of the two totients. These details concern the *lower* part only.

Let \(E_d\) count the rows of \(R_d\) where \(\Omega(m)\ge3\); write \(M(s)\) for the ordinary prime-product mass in [Chen rows §3](../lead/chen-rows.md). We improve the estimate for this actual set to
\[
 \sum_d \xi_d E_d\ \le\
 \big(K M(s)+\varepsilon\big)\sum_d\xi_d \frac{H G(d)}{dW}
                  +O_{\varepsilon,B}(X L^{-B}),\qquad K=3.268322 .
 \tag{2}
\]

## 3. Why the folded upper estimate applies in (2)

Here the input to the distribution theorem is **dm**, the output being sieved is \(dm+h\), and **d is not part of the modulus**. Use exactly test A of [R20](../../round20/correlation/folded-semiprime.md) with its [fourth change](../../round20/correlation/fourth.md). Its quoted estimate for semiprimes by itself is insufficient; it is the medium-axis proof, not the stated sample, that transfers.

* Organize \(m\) into \(j\ge3\) prime factors, \(j\le5\) for large X. Repetitions within m cost \(O(X/(dz))\) per d before any output test. Use full tuples grouped by their occupied dyads, dividing by the within-dyad factorials, choosing one coordinate of the least occupied dyad as in Chen rows §3. The factorial convention on repeated inputs may also be retained: this alters the upper target by at most the same negligible error. The chosen prime axis of scale \(X^\rho\) has \(.125<.17(1-.2639)\le\rho+O(1/L)\) and \(\rho\le1/3+O(1/L)\), since at least three factors fit. It is a genuine rough SW axis, with interval clipping and auxiliary coprimality as in Chen rows §3. There is no phase from imposing order on this axis. The other j−1 prime factors and **all of d with its arbitrary row coefficient** go into the complementary variable. For any fixed value of that variable the list of the prime factors assigned to m has boundedly many choices since each exceeds \(X^{.125}\); the leftover d is then determined. This works even if d shares factors with m. Product endpoints are separated with the clipped rectangles of [R5 §2.2](../../round05/repository/prime-support-transfer.md); the recombined progression kernel is \(O_\eta(\tau(dm+h))\) and the comparison kernel \(O_\eta(L)\). Arbitrary log savings survive all boundary cuts by taking their mesh fine enough.
* The upper sieve on \(dm+h\) through exponent .2 uses a common small nonnegative upper factor through \(X^\eta\) and a descending large-prime list at limiting level .6. The old list is admissible by R5 §2.1. For every improved term, the subgroup of output primes placed in slot 2 has total exponent \(t\in(.2,4/15)\); put \(\theta(t)=\min((1+t)/2,1-3t/2)\), \(x=\theta(t)-t>1/3\). The R20 square-prefix tests on the unmarked list place it in slots 1 and 3 of total capacity x, reserving fixed slack first on compact cells, with slot 1 of capacity \(\rho-\delta\) before adding the small weight of level \(\delta/10\). Indeed \(2x+t\le1,\ 2x+5t\le2\), and the unmarked square tests hold also in the nonadjacent fourth replacements of R20. These are the same test-A output positions (not the input prime factors of m). All higher-level admissibility tests concern only this genuine medium axis and the output labels. No second genuine input prime, no HB decomposition of d and no SW assumption on a d-selection are required. The fixed residue for the convolution discrepancy is \(-h\). Use the same dyadic witness, bounded multiplicity and exact finite Fourier cuts as R20. Each terminal term has an error \(O_{\varepsilon,B}(XL^{-B})\) after summing over all selected d, by the arbitrary log saving with all margins fixed.
* For a fixed input value, the comparison at a squarefree odd modulus e is \(1_{(dm,e)=1}/\varphi(e)\). Equivalently the local selection probability is now **zero** for \(p\mid dm\), \(1/(p-1)\) otherwise. This differs from the lower-sieve probability. Every prime of m exceeds the presieve limit. On the small part the upper sieve estimate is uniform as in R5 §3, since removing local probabilities only improves the dimension-one product ratios. Its survival product divided by the unmodified product is
\[
 \prod_{\substack{p<X^\eta\\p\mid d}}\frac{p-1}{p-2}
       =G(d)(1+O_\eta(X^{-\eta})).
\]
On the large part, the removal of the \(O_\eta(1)\) primes dividing dm changes the expectation by \(O_\eta(X^{-\eta})\) absolutely: the sum of absolute weights of affected lists is bounded by a fixed multiple of \(\prod_{X^\eta\le p\le X^{.2}}(1+1/(p-1))\sum_{p\mid dm,\ p\ge X^\eta}1/(p-1)\). Thus the old first-failure integrals and the new ones are unchanged. This argument is **per input**, including for very thin selections, and concerns just the comparison, not an independence assertion on the integers.
* On a common refinement of the strict cells take the R20 changes successively, each relative to the previous stage. The limiting price is at most \(10/3-.055563963194215-.009447478752333<K\). These savings are the two- and three-position total and then the fourth-position gain of test A alone. The upper factor on small primes is nonnegative; the modified large polynomial is itself a majorant of the large survival indicator by the recursive first-failure construction. Therefore the main term per input is at most \((K+o(1))SG(d)/L\) with any prescribed additional fixed slack, using the same order of limits: fix strict cells and distribution slack, take \(\eta\) small enough, then X large. Ordinary PNT on the prime products at scale \(X/d\) bounds the mass per d by \((M(s)+o(1))X/(dWL)\) uniformly, since replacing z by the weaker \((X/d)^s\) only increases it. This proves (2).

## 4. Directed constants and the exceptional set

Run [folded_rows.py](folded_rows.py) with Python 3 and assertions enabled. In the exponent coordinates of the cofactor let \(F_j(u)=u f_j(u)\) where \(f_j\) is the ordinary j-prime density at total u, giving
\[
 F_1(u)=1_{u>s},\qquad F_j(u)=\int_{(j-1)s}^{u-s} F_{j-1}(t)\,\frac{dt}{t}
\]
on \(u\ge js\), zero below. The factor j from summing the coordinates cancels the factorial. Each \(F_j\) is nondecreasing. Using the right endpoint numerator and left endpoint denominator on each cell, with ceiling at scale \(10^{14}\), bounds \(M(s)=\sum_{j\ge3}F_j(1)\) above. The lower price uses the first 25 positive terms of the atanh series at \((\lambda/s-2)/(\lambda/s)\). In particular at \((.2639,.17)\), \(M(s)\le .7170841253258\), the price is \(>2.34407268475\) and the net is \(>.00041086\).

Take \(\varepsilon\) below one third of the gap to the stated c. For each sign and row choose the indicator of violating d in both (1) and (2). Since \(N_d\ge R_d-E_d\), the selected main mass is \(O_{\varepsilon,B}(XL^{-B})\). Each such d contributes at least \(H/(2D)\); choose \(B>A+2\) and take the fixed finite union. In particular there is no loss of a fixed row-density factor when the selected d form only a thin subset.
