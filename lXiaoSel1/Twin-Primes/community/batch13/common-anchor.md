# A common hit with many interchangeable coordinates

**Paper deduction using the fixed analytic inputs of [R45](../../round45/lead/one-pool.md), §§1–3.** A change on one coordinate means replacing just that prime by another prime in the same pool. We prove a disjunction on the very same hit, not just the existence of a separate configuration for each choice of coordinate.

## 1. Statement

Use R45's notation. Thus \(n\) is any sufficiently large **fixed** integer, \(\alpha=1/(100n),\,J=(\log Z)^\alpha\), \(I=(Z,Z(1+1/J))\), \(\delta=.015\), \(L=\log X\), and
\[
 Y_i=\exp(16^{i-1}L^\alpha),\qquad
 X^{1+\delta}\prod_iY_i=Z(1+1/(3J)),\qquad
 \Delta=L^{-\alpha}/(20(n+2)).
\]
Choose one prime from each interval \((T,(1+\Delta)T]\) at the indicated scales. Let r be at \(X^\delta\), q at X and \(t_i\) at \(Y_i\), and put
\[
 W=\prod_{\ell\le 10^6,\ \ell\ {\rm prime}}\ell,\quad
 S_W=\frac{W}{\varphi(W)}\prod_{\ell>10^6,\ \ell\ {\rm prime}}(1-(\ell-1)^{-2}).
\]
Require \(r\equiv1\bmod W\); for every other axis use the two classes \(+1,-1\bmod W\). Write \(v,\varepsilon_i\in\{-1,1\}\) for the residues of \(q,t_i\). Set
\[
      b=r q\prod_i t_i,\qquad h=-2v\prod_i\varepsilon_i.
\]
An anchor is a tuple with \(b+h\) prime. Both b and \(b+h\) lie in I. The other shift is obstructed modulo 3. By disjointness of the intervals distinct anchor tuples give distinct b and distinct prime outputs (the output modulo W determines the shift).

Call a slot **replaceable** at the anchor when there are more than \(\exp(J/3)\) choices in its **opposite** class such that the new product \(b'\) has \(b'-h\) prime. No other coordinate is changed. For all sufficiently large Z, **more than .0019 of all anchor tuples** have at least one of the following properties:
* the largest prime q is replaceable;
* at least \(.0019n\) distinct small coordinates \(t_i\) are replaceable.

In particular one of these alternatives alone holds on more than .00095 of all anchors. The first would fix every small factor and r; the second permits the choice of which of many small factors is changed **from one and the same starting hit**. Each new product is again squarefree, with \(n+2\) factors, in the same narrow interval. No simultaneous substitution on two or more axes is claimed. The two shifted primes are not asserted to differ by two.

## 2. Accounting for true edges, not just vertex counts

Use R45's product probability: choose the sign of each allowed two-class coordinate uniformly, then a uniform prime in its class, independently. Write \(\mu(E)=(L/S_W)\Pr(E\cap\{b+h\text{ prime}\})\), a finite measure on anchor tuples. Its total tends to \(d=1/(1+\delta)=200/203\) by the unconditioned mean in [R45 §2](../../round45/lead/one-pool.md). Choose i uniformly and independently from \(1,\ldots,n\), and freeze \(e=r\prod_{j\ne i}t_j\). Write \(L_i=\log(Y_i X)\). In a proportion \(>.9\) of the samples \((i,e)\), each of the four allowed \(t_i,q\) rectangles has unrestricted count, normalized by \(L_i/S_W\), at least \(d-\tau\) with \(\tau=.0005\). Call these samples good. For arbitrary subsets of its two sides of proportions x,y (denominators unchanged) each normalized count is at most
\[
                       K(xy+1/(R-2))+o(1),\qquad K=200/51,\ R=10^6.   \tag{1}
\]
These are precisely the inputs of R45. The \(o(1)\) is uniform over the choices for fixed n.

For each vertex, take its normalized degrees into the two partner classes. One tests each sign. Color by the larger degree (ties by a fixed rule). Call a vertex mixed if both degrees are at least \(\lambda=.00005\). In any one rectangle the mass of incident edges whose two ends are **both unmixed** is at most
\[
                       K(c_j+1/(R-2))+2\lambda+o(1),                   \tag{2}
\]
where \(c_j\) is the product of the two proportions correctly colored for this rectangle. Indeed if neither endpoint has the wrong color use (1); otherwise on either side the wrongly colored unmixed vertices have required degree less than \(\lambda\). Unlike a bound on just the number of mixed vertices, this argument does not need to throw away large mixed degrees by Cauchy. We are measuring the incident **edges themselves**.

On a good sample let \(m_j\) be the normalized count of edges having at least one mixed end. By (2),
\[
 m_j\ \ge K(t-c_j)_+-o(1),\qquad
 t=(d-\tau-2\lambda)/K-1/(R-2).
\]
Exactly two diagonal rectangles use one sign, the other two use the opposite sign. Therefore in cyclic order the \(c_j\) are \(u_j(1-u_{j+1})\) as in [CC](finite-interfaces.md). With \(M(t)\) from (1) there, the equal-class average satisfies
\[
              \frac14\sum_j m_j \ \ge\ \frac K4(4t-M(t))-o(1)
                                  \ >\ .0042210-o(1).                 \tag{3}
\]
The edge with **both** ends mixed has been counted only once. Its presence is favorable, not required.

## 3. The same anchor across the choices of i

The event at a mixed \(t_i\)-vertex in §2 is that **q** can be replaced, and at a mixed q-vertex that **\(t_i\)** can be replaced. Indeed at either vertex at least \(\lambda S_W/L_i\) times the opposite cell size qualifies; this exceeds \(\exp(J/3)\) for large Z by fixed-W prime counting, also on the smallest axis. For example \(\log Y_1=L^\alpha\sim (1+\delta)^{-\alpha}J\), and the relative width and normalizations cost at most fixed powers of \(\log Z\). An anchor already supplies an edge of its original sign, so the other sign is the required substitution.

Let \(A_0\) be the indicator of q being replaceable and \(A_i\) that of \(t_i\) being replaceable, as defined **globally on the anchor**, regardless of how i was chosen. Thus even though the normalized degrees use \(L_i\), we can lower-bound the single well-defined statistic
\[
                     H=A_0+(1-A_0)\frac1n\sum_i A_i .
\]
Indeed \(H\) is the fraction of choices of i for which either permissible replacement exists. Average (3) over the random \((i,e)\), bound the other samples below by zero, and switch from \(L_i\) to L at multiplicative cost \(1+o(1)\), uniformly for fixed n. This gives
\[
         \frac{\int H\,d\mu}{\mu(1)}
            \ge \frac{.9 K(4t-M(t))}{4d}-o(1)
            > .0038558-o(1).                                          \tag{4}
\]
Freezing e did not bias the counting: it is just conditioning the original product law after choosing i. On anchors outside the two alternatives \(H<.0019\), and everywhere \(H\le1\). Hence the conditional proportion in the union is at least
\[
                 \frac{.0038558-.0019}{1-.0019}-o(1)>.00195-o(1).
\]
For ordinary tuple counts, the ratio between any two tuple probabilities is \(1+o(1)\), since the two classes on each axis have asymptotically equal prime counts even at the stated width and n is fixed. The asserted .0019 follows. The elementary constants can be checked by [cc_check.py](cc_check.py).

## 4. A grid with separately selectable replacement axes

In the second alternative one can keep a fixed set of \(\lceil .0019n\rceil\) axes on a positive proportion (depending on n) whenever that alternative has proportion at least .00095. In the first case take just the q axis. To preserve a **density** of replacements rather than only their cardinalities, refine \(A_i\) throughout the proof to mean that at least
\(\lambda S_W/(2L)\) times the opposite cell size works. A mixed vertex implies this for sufficiently large X, and this still implies the original replacement count. Thus the disjunction remains true in this stronger sense. Make the finite choices of axis set, anchor signs and classes after this refinement.

Enlarge each such anchor by one independent replacement slot for each chosen axis. A point is accepted if its anchor is prime after the original shift and changing only coordinate i to its corresponding new entry gives a prime with the opposite shift, for **each i separately**. For a fixed anchor the new-slot fiber is a Cartesian product. Relative to integer intervals the enlarged set has density at least \(L^{-O_n(1)}\), by the anchored proportion, the true mean d, class prime counts and the refined replacement proportions. The intervals of the original and replacement slots on an axis coincide, but their classes are opposite so the selected primes cannot coincide.

Apply the one-dimensional progression counting argument of [R44 §4](../../round44/lead/power-grid.md) to freeze three-term progressions independently on all original axes. This uses its cited three-term progression input. The remaining fiber is still a Cartesian product (intersection over the anchor grid) of relative density at least \(\exp(-(\log L)^{C_n})\). Every replacement set works throughout the anchor grid. They can even be given three-term progressions with one common positive difference: translate a shortest interval to start at 1 and align the other sets one at a time by translating for a largest intersection. Each alignment loses at most the factor \(2/\theta_i\) in the current size when the new set has relative density \(\theta_i\), by counting differences. There are only finitely many alignments, so the same progression theorem applies to the final intersection. This does not make distinct replacements commute as prime-preserving operations; each test still changes just one coordinate of its anchor.
