# RC · Sharp stability against unknown coupling

## 1. Finite question

Let \(P(t)=u\max(t,0)+v\max(-t,0)\), where \(u,v>0\). Let I and J be nonempty finite sets with positive masses \(r_i,c_j\) of equal total, and \(A_i,B_j>0\). A matrix \(C\ge0\) may have any entries subject to row sums r and column sums c. For real x and y define
\[
 F_C(x,y)=\sum_i A_i P(1-x_i)+\sum_j B_jP(y_j)+\sum_{i,j}C_{ij}P(y_j-x_i).
\]
Find the largest **real** \(\lambda\) for which
\[
 F_C(x,y)-F_C(0,0)\ \ge\ \lambda\left(\sum_i r_i|x_i|+\sum_j c_j|y_j|\right)       \tag{1}
\]
holds for all x, y and C. Determine whether it suffices to test the independent matrix \(C_{ij}=r_ic_j/\sum r_i\).

## 2. Solution

For \(S\subset I,\ T\subset J\), use \(s=r(S)\), \(t=c(T)\) and take the following minimum over all pairs with \(s+t>0\):
\[
 \boxed{\ \min_{S,T}\frac1{s+t}\min\left\{
 \begin{aligned}
 &-u A(S)+u B(T)+P(t-s),\\
 & u A(S)+v B(T)+P(s-t)
 \end{aligned}\right\}.\ }                                                     \tag{2}
\]
Here the inner minimum compares two scalars, not a vector. In the first term \(x=1_S,y=1_T\); in the second \(x=-1_S,y=-1_T\). Each has denominator \(s+t\). Its interaction costs are respectively
\[
 u C(S^c,T)+v C(S,T^c),\qquad v C(S^c,T)+u C(S,T^c).
\]
For either, take \(C(S,T)=\min(s,t)\). This is attainable: the four block masses are this minimum, the two excesses and total minus \(\max(s,t)\); within each positive block allocate its mass in proportion to the product of the corresponding restricted marginals. This preserves each row and column even if a block is empty. The interactions become \(P(t-s),P(s-t)\), proving necessity.

For sufficiency, \(P(1-x)-P(1)\ge-ux\). Write x and y as integrals of their positive threshold vectors minus their negative threshold vectors at levels \(z>0\), with the same z in all coordinates. The linear term and denominator separate in this representation. So does \(P(y_j)\). For fixed i,j with \(y_j\ge x_i\), both
\[
 1_{y_j>z}-1_{x_i>z},\qquad 1_{x_i<-z}-1_{y_j<-z}
\]
are nonnegative; if the order is reversed they are nonpositive. Thus \(P(y_j-x_i)\) equals the integral of the sum of P on these two differences. At each threshold use the corresponding cut bound (2), valid for the given matrix since \(C(S,T)\le\min(s,t)\). Integrating proves (1). The worst coupling need not work for several cuts at once.

In particular the origin is the unique minimizer for **each** admissible C exactly when (2) is strictly positive. If it vanishes, a nonzero cut and one coupling realize equality. If negative, some coupling improves the value.

## 3. Tests one cannot discard

* For a single row and column of unit mass, \(u=1,v=5,A=1,B=20\), the best positive cut ratio is 4 but the negative cut with \(x=-1,y=0\) gives the sharp 2. Coordinates may not be clipped to \([0,1]\) in the stability problem.
* For \(u=v=1,\ r=c=(.5,.5),\ A=(.25,.25),\ B=(.15,.75)\), the independent matrix has strictly positive ratios: for nonempty S and \(|T|=0,1,2\) the smallest positive-sign numerators are respectively .25, .15, .40; for empty S the nonzero cases are positive too. Negative-sign numerators are positive. But \(S=T=\{1\}\) in (2) gives \(-.1\) by diagonal coupling. Even the **sign** of the optimal stability constant can change.

## 4. Why this criterion and the high charge are used

This section is an application, not part of the standalone question. Price each exceptional three-part excess and each separate four-part complementary-pair discrepancy by P with \(u=1.000914,v=2.26991\) as in [the signed transfer](dual-caps.md#3-costs-and-replay). This is a valid upper cost because P is subadditive; it may cost more than first summing signed errors on each four-part list. No global optimality for the latter problem is claimed.

Fix \(D<s<1/2\) with the table parameters in [§1](dual-caps.md#1-a-fixed-observable-weight). An unordered split of s corresponds to a visible pair and a hidden giant \(1-s\) in a three-part row. Similarly a split of \(1-s\) corresponds to the hidden part s. Every split in either class is visible because \(1-D-a<D\). Approximate the split variables by finitely many bins i and j. Normalize their unordered harmonic measures to probabilities \(\pi_i,\nu_j\). Before normalization their masses are \(A/s,B/(1-s)\) where
\[
                 A=\log((s-a)/a),\qquad B=\log((1-s-a)/a).
\]
Write the charge on the first pair as \(x_i\), that on the second as \(1-y_j\). The triple excesses are \(1-x_i,y_j\); the four-part discrepancy of this complementary splitting is \(y_j-x_i\). After extracting \(ds/(s(1-s))\), the three terms have exactly the finite form of §1 with \(A_i=A\pi_i,\ B_j=B\nu_j,\ C_{ij}=AB\pi_i\nu_j\). There is no twofold choice for the smaller total s. The criterion applies even if only the two marginals of this C are fixed.

Indeed \(A<B\) and \(vB>u\), since \(B\ge\log(.315/.185)>1/2\) (already \(2z>1/2\) at the first atanh term). With \(s',t'\) the cut masses for \(AB\pi,AB\nu\), the first numerator of (2) is
\[
              -us'/B+ut'/A+P(t'-s').
\]
It is strictly positive on the three rays \((1,0),(0,1),(1,1)\); the negative-sign numerator is also strictly positive there. Each is linear on the two cones separated by the diagonal. Therefore the minimum ratio on these rays gives the sharp positive stability for this fixed s (all rays are realized by full/empty cuts). This proves the chosen orientation \(x=y=0\): pay the 1 on the **larger** total only. There is no positive uniform stability claim as \(s\uparrow1/2\). The same layer-cake proof covers measurable integrable split charges, with sets replacing bins.

Finally fix the middle and short rules and allow any nonnegative price on pairs with \(1-D<s<1-T\). A triple containing one such pair has all parts visible. For a marked pair \(x<y\) and residual \(r=1-x-y\), the ratio of its four-part harmonic measure to its three-part measure is exactly
\[
 d(r)=\begin{cases}0&r\le2a,\\ \log((r-a)/a)&r>2a.\end{cases}
\]
Indeed replace the residual singleton \(1/r\) by the integral over an unordered pair, \(d(r)/r\). Such a high pair cannot occur on a five-part list. Each triple is identifiable from the observed pair and r off null faces. Thus for the triple the separately priced cost is
\(P(2-\sum w)+v\sum d(r)w\), summed over available omissions \(r>T\). If any omission is available it is optimal to spend exactly 2 on one of minimum d: \(v\log((D-a)/a)<u\) (use \(\log(1+t)<t\) with \(t=(D-2a)/a\)). Larger total is wasteful and smaller total has higher cost. The smallest eligible omitted exponent realizes the minimum, justifying the y cutoff in the signed test. A triple with no such omission remains uncovered. This optimization concerns the stated separated bound, not all possible sieve weights.
