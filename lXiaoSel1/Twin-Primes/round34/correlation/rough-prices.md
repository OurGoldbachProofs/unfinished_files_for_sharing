# R34 · Upper and lower prices for a true rough pair

**Paper reductions using the same analytic inputs as R20/R27.** We price one prime row from below and one true composite row from above. The comparison left at the end is a signed sum on the original shift. None of its required lower bounds is proved.

## 1. Arithmetic statement

Take V, H and the bracket of [batch 05](../../community/batch05/arithmetic-targets.md), with either sign h of the shift, and write \(m(A)=\lim_X(\log X/X)\sum V(n/X)A(n)\) for the ordinary scalar mass. Use
\[
 Y_a=1_{P^->X^a},\quad P=1_{\mathbb P},\quad C_a=Y_a-P,\quad c_a=m(C_a),\qquad
 m_j(a)=m(Y_a1_{\Omega=j}).
\]
All variables are on the fixed dyad, so \(C_a\) counts genuine composites. For \(1/6\le a\le1/4\) and \(1/7\le b\le .2\) we have
\[
 \liminf [Y_a,P]\ge L(a),\qquad \limsup[A,Y_b]\le m(A)U(b),           \tag{1}
\]
where A is any fixed nonnegative box weight on prime products of exponents above \(1/6\), including \(C_a\), its fixed layers and fixed polyhedral restrictions in these exponents. The same holds with the slots reversed. The two prices are
\[
\begin{aligned}
 L(a)&=\tfrac72\log3-4\log(6a/(1-a))+\Delta_-(a),\\
 U(b)&=\tfrac{10}3\left(1+\int_1^{.6/b-2}\frac{\log v}{1+v}\,dv\right)-\Delta_+(b).
\end{aligned}                                                         \tag{2}
\]
Take the last applicable row in each column:

| initial exponent cut | \(\Delta_+\) if \(b\) at least the cut | \(\Delta_-\) if \(a\) at least the cut |
|---|---:|---:|
| \(1/7\) | .010287323139883 | not used |
| \(1/6\) | .030438709633953 | .08871853282407 |
| .18 | .046163463704636 | .10847357958622 |

For instance \(L(.2)>2.33175,\ U(1/7)<3.973202\). Here U is an **upper bound on Y**, not just on P. The savings in a column are alternatives, not cumulative across its rows.

## 2. Why the prior transfers suffice

For L use [R27 §§2–3](../../round27/correlation/axis-lower.md) with the same actual small presieve and the original least-prime peel at \(1/7\). The initial level tends to \(4/7\) at cutoff \(1/7\), giving \((7/2)\log3\). A peeled least label \(u\in(1/7,a]\) receives an upper sieve of remaining level \((1-u)/2\) through cutoff at most u. Its price is \(4/(1-u)\), since the level to cutoff ratio lies between 1 and 3 (use the cutoff reduced as in [R15 §1](../../round15/lead/two-mark-gate.md)). Integration against \(du/u\) gives the subtraction in (2). The shrinking strip at \(1/7\) is handled as in R27. This baseline is the one actually expanded below.

Retain the second-, third- and fourth-position gains of [R27](../../round27/lead/endpoints.md) and [R16](../../round16/repository/fourth-mark.md) **only for first exponent u below the indicated cut**. Each improvement is on an actual positive or negative tail attached to that u; subsequent labels are smaller than u. Reducing the terminal upper bound a in the first peel from .265 to the selected value at least the cut therefore loses none of these chosen cells. The initial \(1/7\) component is unchanged. The old second-position acceptance and the upper envelopes of the levels used before a later improvement are unchanged too. In particular for second-position cells parametrized by \(t=u+v,v\) use the upper bound \(T-v\) for u, not the upper bound T for t. No change to \(4/7\) support or to the transfer for detached products is required.

For U take test A of [R20](../../round20/correlation/folded-semiprime.md) with [its fourth supplement](../../round20/correlation/fourth.md), but stop the ordinary positive Rosser polynomial at b, not necessarily .2. The starting upper coefficient in (2) is the exact usual limiting upper value for \(3\le.6/b\le4.2\), by integrating \((sF(s))'=f(s-1)\) with the explicit lower function through 4. The comparison used for the prime output in R20 holds for the indicator of **no prime factor through b**: each replaced subexpression is a one-sided bound on a survival event, by R20 §2, not an inequality specific to primality. The first cube always passes off the shrinking endpoint strip. Retain improvements only for the first exponent p below the cut; the second through fourth variables are then strictly smaller than p. Their old terms, any original omissions and the envelope used in charging the new terms are exactly as before. All changes are at a common fixed positive distribution slack and on compact subcells first; take the same successive limits as [CI §3](../../round20/sieve/CI-folded.md).

For the A input use the genuine smallest prime if its exponent is at most \(1/3+\delta\), with the other primes in their prescribed boxes. Otherwise there are at most two axes. In the two-prime case use both Heath-Brown expansions as in [R19](../../round19/lead/balanced-axis.md) and [R27 §3](../../round27/correlation/axis-lower.md). In the absence of a medium axis, each original prime contributes a long one, with at most two in total and short product \(\ll X^{24\delta}\). The maximum improved level is \(5/8\), so the rectangular Weil cost \(X^{15/16+24\delta+o(1)}\) suffices. With a medium axis use the very same R20 placements; they do not depend on which original prime supplied that axis. A singleton uses [R5 §2](../../round05/repository/prime-support-transfer.md) as in R27. For all these genuine inputs, primary coprimality corrections for a coincident large prime cost \(o(1)\) after recombination, and the separate small modulus is coprime to every input. Fixed polyhedral restrictions follow by bounded box approximation with nonnegative majorization. Null ties, repeated primes and a possible sixth part at \(1/6\) cost \(o(1)\) by the same box estimates (one may first enlarge the input cutoff slightly downwards). This proves the applicability of the directed gains to (1); it does not assume any individual discrepancy estimate for two independently long moduli.

## 3. Directed replay of the incremental gains

Run [cut_folds.py](cut_folds.py) with Python 3 and NumPy, assertions enabled. It copies the directed routines from R20 fold_check and fourth_check, R27 second and third, and R16 fourth_check. Only whole cells with first label below the selected cut are charged. For the second position of L the old t-grid still starts at .18; only the \(T-v\) test changes. Mesh sizes: U23 3000, U4 1400, L2 28000, L3 2800 with 64 slope intervals, L4 1400 with 20 intervals. All numerator batches and slice bounds are as in the source routines; the final sums use Python integers. The positive-side denominators below are \(10^{15}\) and the negative-side denominators \(10^{14}\).

| cut | U23 | U4 | L2 | L3 | L4 |
|---|---:|---:|---:|---:|---:|
| 1/7 | 9854722182647 | 432600957236 | | | |
| 1/6 | 29292556312914 | 1146153321039 | 5627344837286 | 3135161650985 | 109346794136 |
| .18 | 42786666099148 | 3376797605488 | 5802292745540 | 4709891850337 | 335173362745 |

The two independent prices in (1) may be used together because they apply to separate terms of an exact identity. Third-position gains never repay a second-position gain, and the fourth-position envelope includes earlier possibilities even on grids of a different size.

## 4. Companion signed comparisons

For a fixed factor statistic B on the \(Y_a\) side define its centered measurement
\[
 D_h(B;b)=
 \sum_n V(n/X)B(n)
     \left\{C_b(n+h)/H-c_b\log X/X\right\}.
\]
The exact formula \(PP=[C_a,C_b]-[C_a,Y_b]+[Y_a,P]\) implies, whenever \(B\le C_a\) up to null boundary terms,
\[
 \liminf_X (PP-D_h(B;b))
       \ \ge\ L(a)-c_a(U(b)-c_b)-c_b(c_a-m(B)).                    \tag{3}
\]
The implication needs only \(C_b\ge0\), not any shifted five-factor equidistribution. The following B's do not explicitly test whether n is prime. Keep the **true** condition \(Y_a\) in all three. Let N count its labels of exponent \(x\le1/2\), and take
\[
 B=Y_a\Big(N-\sum_{x<y\le1/2} w(x,y)\Big).
\]
For \(w_0\) use [two-label §2](../repository/two-label.md): a charge 1 if \(x+y<1/2\) and a charge 2 if \(a<1-x-y<x\). Its ordinary loss \(c_a-m(B)=6m_5(a)\) still holds for every \(1/6\le a\le1/4\) by the very same case analysis. In particular its largest selected product is at most \(X^{1-a}\). For reference the zero-loss column below uses simply B equal to \(C_a\), or its full exact factor expansion. It does not give a separate way of proving a prime-row lower estimate.

A shorter choice for \(.2\le a\le.25\) is
\[
       w_2=1_{x+y<1/2}+2\,1_{\{x+y>1/2,\ y<1-x-y\}}.               \tag{4}
\]
The second term selects the smallest pair of a three-part list without a giant. In particular \(x+y<2/3\). On a three-part list with a giant only the short pair contributes. On four parts every label is below \(1-3a\le.4\) and every complement of two has mass above \(2a\ge.4\). There are three short and three long pairs, giving \(B=4-3-6=-5\). The loss is exactly \(6m_4(a)\); a possible fifth part at .2 is a null boundary. The comparison uses actual multiples by a single prime or product of two primes, with divisors only up to \(X^{2/3}\). The roughness requirement on the whole multiple **remains**.

For a different trade-off on the same range of a, replace the second term in (4) by \(2\,1_{\{x<1-x-y<y\}}\). This omits the middle exponent of a three-part list without a giant. That exponent is at least .25 since the largest is at most .5. The other two complementary exponents on four parts have sum above y, so the second charge then vanishes. Thus this variant is exact up to boundary terms with cap \(X^{3/4}\). It is not to be added to (4).

All table entries are strict lower bounds on the right of (3). A joint upper limit of \(D_h\) at least the **negative** of a listed number would suffice for infinitely many twins, with that row's actual B. This is open.

| a=b | zero loss | \(w_0\) |
|---|---:|---:|
| 1/6 | .48801 | .47558 |
| .18 | .21656 | .21515 |
| .185 | .08333 | .08290 |
| .188 | .00110 | .00093 |

| a; fixed \(b=1/7\) | middle omitted, cap .75 | (4), cap 2/3 |
|---|---:|---:|
| .20 | .44662 | .18485 |
| .21 | .34055 | .20869 |
| .22 | .23017 | .17524 |
| .225 | .17365 | .14202 |
| .23 | .11637 | .10024 |
| .235 | .05843 | .05165 |

At \(a=.25,\ b=1/7\) even the zero-loss **certificate** from these constants gives about \(-.11847\), not a positive allowance. This says nothing about the true signed discrepancy. For a diagnostic on deleting all the long pairs with \(.2\le a\le.25\), the price becomes \(C_a+2G_0\), where \(G_0\) denotes three parts with no giant. Subtract \(2[G_0,C_b]\le 2m(G_0)U(b)+o(1)\): after centering, this costs \(2m(G_0)(U(b)-c_b)\), not \(2m(G_0)U(b)\). At .2 this still fails with the above estimates.

## 5. Scalar certification

Run [rough_prices.py](rough_prices.py) after the incremental certificate. For the ordinary j-factor density at variable total t above cutoff a use \(T_j(t)=t f_j(t)\). Multiplying the symmetric harmonic simplex integral by the sum of the j coordinates and forgetting one gives
\[
 T_1(t)=1\quad(t\ge a),\qquad
 T_j(t)=\int_{(j-1)a}^{t-a} T_{j-1}(v)\,dv/v,\qquad m_j(a)=T_j(1)
\]
with empty integrals zero. Monotonicity gives a lower step by taking the left numerator and right denominator on each cell; take the reverse for the upper step. Mesh \(1/126000\) includes every a and b evaluated. Each integer step rounds outward at scale \(10^{14}\). Sum \(m_j\) from two upward for c.

The integral in U at endpoint \(x=.6/b-2\) is
\(\int_0^{(x-1)/(x+1)}\log((1+v)/(1-v))\,dv/(1-v)\). For the half-cap diagnostic the ordinary mass of triples with a giant is
\(\int_{2a}^{1/2}\log((t-a)/a)\,dt/[t(1-t)]\) by eliminating the giant of mass \(1-t\), and the same logarithmic integral uses upper limit \(1-4a\) and denominator \(1-2a-v\). For a denominator \(c-v\) the power coefficients have \(d_0=0,\ d_n=(d_{n-1}+2\,1_{n\ {\rm odd}}/n)/c\), and \(d_n\le 2n/c^n\) for \(0<c\le1\). The integrated tail past degree 100 at \(z<c\) is below \(2z(z/c)^{101}/(1-z/c)\). Standalone logs in L use the positive atanh series through degree 65 and its geometric tail. All decisions are rational; outputs displayed as floating point are diagnostics only.
