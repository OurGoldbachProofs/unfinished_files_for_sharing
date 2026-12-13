# WP · Capturing a genuine pair of errors on both sides of one cutoff

The nonnegative term \([D,D]\) dropped in [E-correction §4](E-correction.md) is not just a formal square. We give two disjoint-in-label contributions to the very same term on the original integers, with
\[
 \liminf_X[D,D]>
 \begin{cases}
 .00000722 & \text{half},\\
 .00000152 & \text{unit}.
 \end{cases}                                                        \tag{1}
\]
This holds at each sufficiently refined fixed auxiliary choice for the indicated polynomials; the contributions themselves need no auxiliary choices. It is small. In particular it does not estimate either unknown composite upper test. It is not a second payment of [M6](../batch03/M6-exact-low-factors.md), whose positive region had different supports and a different polynomial.

## 1. A missing third descendant

Use the notation of [E-correction](E-correction.md), including the specific fourth-position replacement in W and its two parameter rows. Here \(\lambda=1/2\) or 1 is the mark price. We use **only** marked first branches. For an integer n in range choose three different prime divisors \(q,p,r\) of exponents
\[
                  a<u\le h,\quad a>v>w>.06.
\]
They need not be consecutive factors. Write
\[
 \theta(t)=\min((1+t)/2,1-3t/2),\quad
 B=\max\{.6,\theta(u),\theta(u+v),\theta(u+w),\theta(v+w),\theta(u+v+w)\},
 \qquad R=u+v+3w.
\]
If \(P^-(n)=r\) and \(R>B\), this triple contributes at least \(\lambda\) to \(D(n)=W(n)-K(n)\). The statement is additive over **all** such triples in the fixed compact cells used below.

To see it, on a y-rough input (y the small presieve, \(y<X^{.06}\)) expand the marked negative survival indicator in the exact arithmetic K at q. After extracting its constant, each v contributes a positive survival test below p. Its exact expansion is 1 minus the sum over smaller w of the survival indicator below r. In W, at this positive node, a w is either omitted or given a valid lower test for that survival indicator, with a minus sign. Thus the error is a sum of nonnegative differences, with the **whole** survival indicator on each omitted branch. The inequality \(R>B\) forces omission: [R16 §§1–2](../../round16/lead/folded-upper.md) cannot reach the odd cubic threshold even ignoring all eligibility constraints in B. The [fourth replacement](../../round20/correlation/fourth.md) only works inside \(R<.6\). No omitted label counted here can be reopened. The factor y causes no loss since \(P^-(n)=r\); the survival below r is then exactly one. Individual descendant occurrences belong to distinct pairs of q and p and to their corresponding third child. The unmarked part has nonnegative error separately. Slack, thin transition strips and boundary cells leave these conclusions intact by the strict margins in §2. The same reasoning explains why a single omitted descendant with a smaller prime present gives no credit.

## 2. Two subweights of D

Use exponent cells \((i/N,(i+1)/N]\), \(N=2000\), with i,j,k denoting respectively the three exponents u,v,w; k in this section is a cell index, not a mark count. Use the selection of [witness_check.py](witness_check.py). All cells are strictly ordered globally, away from .2 on u, and satisfy \(R>B\) on the whole closure. The test for an interval \([i/N,(i+m)/N]\) replaces \(2N\theta\) by the upper bound \(\min(N+i+m,2N-3i)\). Put \(d=.620\) and distinguish:

* **A**: \(R>d\) everywhere, and throughout the cell either \(u+v\) or \(u+w\), called t, satisfies \(\min(1-t,(2+3t)/5)>d\). Count only inputs \(n=qpr\ell\) with the last factor \(\ell\) a prime. Its exponent is \(1-u-v-w+o(1)>h\).
* **B'**: \(R<d\) everywhere, and the remaining quotient \(n/(qpr)\) has no prime factor through \(X^{(k+1)/N}\). In particular \(P^-(n)=r\). We require neither exactly four factors nor any ordering above this cutoff.

Each count has its own multiplier \(\lambda\); sum over all selected triples, not over the union of their supports. Thus \(A+B'\le D\) by §1, because every individual witness lies strictly on only one side of d. We do not posit disjointness on the level of physical integers. In particular
\[
                       [D,D]\ge[A,B']+[B',A].                     \tag{2}
\]
The cross-terms here use the two different assignments of branches, not a presumption that shifted sums coincide.

## 3. Actual lower prices

The A-input mean \(m_X(A)\) has a limit bounded below by
\[
  m_*=\sum_{\text{A cells}}\frac{\lambda N}{(i+1)(j+1)(k+1)(N-i-j-k)} .
\]
Indeed the PNT on the final prime contributes \(1/(1-u-v-w)\) and the selected three primes have harmonic densities \(du/u,dv/v,dw/w\); use their respective lower rectangle values. The fourth prime is larger than all three, and those three are distinguished by their disjoint cell intervals. There is no ordering factorial. This computation uses the ordinary smooth weight with integral one. Unique factorization or a fixed labeling multiplicity suffices for the A-input SW boxes; the axis of exponent t is a product of two true primes as in [E-correction §2](E-correction.md).

For any B' cell define
\[
 b=(k+1)/N,\qquad
 l=\min\{3(k+1),dN-i-j-k-3\}>2(k+1).
\]
On an A input lower-sieve the opposite quotient after selecting the three prescribed labels (in their own intervals) with limiting residual level \(l/N\) through \(X^b\). The selected sequence satisfies the preceding-product-times-current-square tests at level d: the first and second tests are explicit in the script, and the third follows from \(R_{\max}<d\). The first square in the remaining lower list fits since \(2b<l/N\); all further square tests follow from the even cubes. The combined level does not exceed d.

For precision use the [M6 §§2–4](../batch03/M6-exact-low-factors.md) placement with capacities \(t-\delta,d-t+\delta\), reducing the residual level first by fixed slack to keep the first-square margin; all A axes have strict uniform room in both distribution constraints. Choose one axis per input box. Attach the small label to the first slot as there. Freeze the witness within each dyadic tuple and separate the actual order and prefix tests. The selected r is eligible **again** for the lower tail on the quotient; the actual modulus is the product, even if a prime appears in both lists. The marked preselection followed by the decreasing sieve list is not a single globally decreasing sequence. All selected primes exceed the small cutoff by a fixed power. Harmonic corrections for overlaps and for input coprimality are negligible by M6 §4 and E-correction §2. This is an application at fixed finitely many boxes, using either reduced shift separately. After X grows, send the small-sieve error to zero and then remove slack. There is no shrinking cutoff depending on X in either A or B'.

The lower price for B' per unit A input is consequently at least
\[
 \begin{split}
 n_* &=
   \sum_{\text{B' cells}}\frac{\lambda}{(i+1)(j+1)(k+1)}
       \frac{4N(l-2(k+1))}{l^2}.
 \end{split}
\]
Here \(2N\log(l/(k+1)-1)/l\) is the lower multiplier in the range \(2<l/(k+1)\le3\); use \(\log x\ge2(x-1)/(x+1)\) for \(x\ge1\). Again each label belongs to its prescribed interval, with no factorial. Each orientation in (2) therefore has liminf at least \(m_* n_*\).

## 4. Reproduction and accounting

The [integer script](witness_check.py) floors each rectangle **after** multiplying its own mark price at precision \(10^{-17}\); all operations determining the sets and sums are integer or exact rational. The replay gives:

|price|A cells|B' cells|lower \(m_*\)|lower \(n_*\)|lower \(2m_*n_*\)|
|:--|--:|--:|--:|--:|--:|
|half|243,833|38,306|.0081942301316|.0004410173610|.0000072275954|
|unit|13,386|31,433|.0009750424459|.0007811261002|.0000015232622|

The cell counts are computational partitions, not theorem counts or independent community tasks. This proves (1). In [NS continued](negative-cutoff.md) one may keep this positive term on the right in addition to the already included E-to-K and K-to-E terms. Unlike the older unmarked witness count, these are errors of the fourth-fold signed polynomial, not of the raw upper sieve. Each endpoint has an actual prime smaller than \(X^a\). The result cannot be credited against a composite test restricted to two endpoints above \(X^a\); it enters through the identity for the signed comparison, once.
