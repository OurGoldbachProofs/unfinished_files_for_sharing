# R27 · Endpoint parity on the unextended rough pairs at distance two

**Scope.** This is a paper deduction using the same distribution inputs as R15–R26, including [Pascadi v2, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4). There is no artificial multiplier, auxiliary sample or finite prime count in the conclusions. The two one-variable proportions below are proved to be bounded away from 0 and 1. **None of the three sufficient conditions for twin primes is proved.** In particular, no assertion that the fraction of equal-parity edges is bounded away from zero is made.

## 1. Population

Use [R24's normalization](../../round24/lead/rough-pairs.md), \(H=\mathfrak S X/\log^2 X\), \([A,B]=H^{-1}\sum_{X<m\le2X}A(m)B(m+2)\) or the corresponding nonnegative smooth weight of mass one. Fix \(Y=1_{P^->X^{.265}}=P+F+G\), where P denotes primes, F products of two primes and G products of three, on this rough support. Count factors with multiplicity. Let \(O=P+G,\ b=[P,P],\ N=[Y,Y]\). For \(X\) large the following are defined, since R24 gives \(\liminf N>3.37213\):
\[
 B_L=[O,Y]/N,\qquad B_R=[Y,O]/N,\qquad B=(B_L+B_R)/2,
 \qquad A=([O,O]+[F,F])/N .
\]
Thus B is the odd fraction among all endpoints; A is the fraction of edges of equal parity. All conclusions are for the **original** edges \((m,m+2)\), neither endpoint required in advance to be prime. Each orientation obeys
\[
 \liminf B_i>.22740,\qquad \limsup B_i<.79686,\quad i=L,R.                \tag{1}
\]
Equivalently the individual Liouville means on these edges are strictly between −.59372 and .54520 in the limiting sense. This need not remain true after conditioning the opposite endpoint to be a prime.

## 2. Lower inputs with the same preceding cells

The common lower coefficient used here is \(t=.8767367\). For \(Z=P,F,G\) respectively, and separately for either orientation,
\[
 \liminf[Z,Y],\ \liminf[Y,Z]\ \ge t\,c_Z,\qquad
 c_P=1,\quad c_F=\log(147/53),\quad c_G=\int_1^{94/53}\frac{\log w}{1+w}\,dw .
                                                                    \tag{2}
\]
For P use [R15](../../round15/lead/two-mark-gate.md), [R16 third](../../round16/repository/third-mark.md) and [fourth](../../round16/repository/fourth-mark.md), with the numerical refinements below. The extension to F and G uses [the actual-axis lower transfer](../correlation/axis-lower.md), which also gives a separate optional refinement not needed in (1). The key is that a lower list at total level \(4/7\) with entries at most \(1/7\) splits into the three slots even on an arbitrary positive medium axis \(u\le1/3+o(1)\). Greedily first use two capacities u and \(4/7-u\), using square prefixes. In the latter group accumulate to \(1/7\) for slot 2, with overshoot at most \(1/7\); if it remains below \(1/7\), use the whole group there and leave slot 3 empty. With the full capacities the two remaining conditions are \(2u+y+2z\le1,\ 2u+5y+2z\le2\): for \(y\in[1/7,2/7]\) insert \(z=4/7-u-y\); in the short case use \(z=0\). As usual, reserve strict fixed slack first. For a detached label of size v with remaining capacity \(x=\min((1-v)/2,1-5v/2)>v\), use the [R26 slot exchange](../../round26/lead/two-slots.md), working on compact interiors. The axis is a genuine SW prime coordinate for G or the small factor of F; the balanced F part uses the R19 double HB3 split. The test is of the opposite survival indicator, not a restriction of the prime estimate to an arbitrary subset.

The coefficients in (2) are obtained as follows.

* [second.py](second.py) uses exactly R15's guard inequalities and downward logarithmic quadrature at step \(2/28000\). The starting lower term plus this contribution is at least .8034209503919.
* [third.py](third.py) repeats R16 third (3)–(5) with \(R=11200\) and \(K=128\) slope intervals. At \(s_i=3+i/K,\ 0\le i\le K\), use \(c_i\) equal to \(1-s_i\log(s_i-2)/(s_i-1)\) rounded **down** to .001 by a positive-series logarithm upper bound. Append \(c_{K+1}=0\). The positive integral in the exact derivative is still ignored. These are valid decreasing lower slopes. For each sw (the lower third-label grid index) the old and new residual denominators B,D in units \(1/(2RK)\) are compared with \(U_i=(6K+2i)\mathrm{sw}\). Indices with \(U_i\le B\) pay nothing; for \(B<U_i<D\), cumulative sums store the upward-rounded reciprocal weighted by the consecutive slope difference; for \(U_i\ge D\), the common upper reciprocal at D suffices. Thus the prefix implementation is just the sum in (5) with positive reciprocals rounded down and subtracted reciprocals rounded up. Clipping **only the final sum** at zero is still a lower bound. The reciprocal unit is \(10^{-11}\), and nonnegative grid contributions are accumulated with the additional slope scale 1000. Integer batches check their ranges and final sums use Python integers. The 202,445,558 retained cells give at least .05899573835789.
* [R16 fourth_check.py](../../round16/repository/fourth_check.py), without any change, contributes at least .01432004088461. R16 third used an upper envelope including all potential second replacements, and fourth used one including all possible earlier replacements. Neither took credit for agreement with a specific coarser partition. Use a common refinement of the fixed cells before taking limits. In particular these are three consecutive payments, not three estimates for the same step.

The sum is .8767367296344. The first two transfer estimates, P and G, also imply the improved unextended one-end bound \(\liminf(D+2b)>.23935\), where \(D=[F,P]-[O,P]\) is normalized in H units: use \([Y,P]-2[G,P]\) and (3) below. This lower bound uses no sign cancellation.

## 3. Upper inputs and the common correction

By the [test A calculation](../../community/batch04/rough-neighbours.md), in either orientation,
\[
 [G,P]\le [G,Y]\le (10/3-.06501144)c_G+o(1)<z+o(1),\qquad z=.318693 .       \tag{3}
\]
For any of \(M=F,O,F+G\) use R20's signed test \(W\ge K,\ E=T_{.154}(k/2-1)_+\) with marks in \((.154,.260]\), so \(Y\le K+E\le W+E\). By [CI §3](../../round20/sieve/CI-folded.md), [fourth B](../../round20/correlation/fourth.md) and [R21 e-mass](../../round21/correlation/e-mass.md),
\[
 \limsup[M,Y]\le g\,c_M+e,\quad g=3.09276,\quad e=.11410901.            \tag{4}
\]
Here \(c_M\) is additive on the disjoint factor classes, and e is the **entire shifted** multiple-mark bound, since \(0\le M\le Y\). The estimate is also valid in the other orientation. In particular when \(M=F+G\) one pays e only once. All transfers are statements with nonnegative terminal counts; for sharp dyads take upper and lower smooth approximations before forming any ratios.

It follows that
\[
 \begin{array}{c|cc}
 M&\liminf[M,Y]\text{ greater than}&\limsup[M,Y]\text{ less than}\\ \hline
 O&.96221&3.50845\\
 F&.89439&3.26916
 \end{array}
\]
and \(\limsup[F+G,Y]\le j_*:=g(c_F+c_G)+e<3.570733\). Using the unrounded inputs in
\[
 \frac{t(1+c_G)}{t(1+c_G)+g c_F+e}\ \le\liminf B_i
 \le\limsup B_i\le\frac{g(1+c_G)+e}{g(1+c_G)+e+t c_F}
\]
proves (1).

For an optional numerical refinement, use §4 of [axis-lower](../correlation/axis-lower.md) on the **same** F and G branches. This gives \( [F,Y]>.90251868,\ [O,Y]>.96463386\) in each orientation in the limiting sense. With the table's upper bounds this sharpens (1) to
\[
  \frac{.96463386}{.96463386+3.26916}>.22784,\qquad
  \frac{3.50845}{3.50845+.90251868}<.79540
\]
as a lower and an upper threshold, respectively. This change does not strengthen the prime-conditioned estimate below.

## 4. Three independent sufficient conditions

These statements use a limsup or liminf along an unbounded sequence; any one would suffice, with the indicated lower bounds on \(\limsup b\).

1. **A alone:** if \(\limsup A\ge.75\) then \(\limsup b>.002109\). In fact let \(\tau=([P,Y]+[Y,P])/2\). Then \(N\le\tau+j_*+o(1)\), whereas \((1-A)N/2\ge([P,F]+[F,P])/2\ge\tau-b-z-o(1)\). Consequently
\[
 b\ge (1+A)\tau/2-z-(1-A)j_*/2-o(1)
 \ge (1+A)t/2-z-(1-A)j_*/2-o(1).
\]
In particular any sequence with \(b\to0\) has \(\limsup A<.749052\) there. Paying two separate e corrections for F and G is not necessary.
2. **B alone:** if \(\limsup B\ge.595\) then \(\limsup b>.003318\). Use \((2B-1)N=[O,O]-[F,F]\le b+2z+o(1)\) and R24's lower bound on N.
3. **A prime-conditioned test:** if \(\liminf [F,P]/[Y,P]\le.636\) then \(\limsup b>.000439\). Indeed \(b\ge [Y,P]-[F,P]-z-o(1)\). Either orientation suffices. This improves the earlier .632 condition; (1) is for a different sample and **does not prove** this condition.

The separate joint test of R24 with both \(A,B\) large is not needed in any one of these three deductions. The arithmetic is in [gate.py](gate.py), using positive series and rationals. For the triple integral its substitution is \(x=1-1/w\), giving the integrand \(-\log(1-x)/((1-x)(2-x))\). No measurement of A from finite examples, or assertion that .75 is statistically expected, is used.
