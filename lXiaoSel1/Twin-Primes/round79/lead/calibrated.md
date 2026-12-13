# R79 · Calibrating a genuine lower sieve on its rejected composites

**Parallel round 2, lead. Paper transfer, conditional on the same analytic inputs as R20 and R27.** Neither of the final tests is estimated here. This is a change of reference distribution, not an improvement of the bound for the old reference, and not an application of a general indistinguishability assertion.

## 1. Result on a single interval

Let \(L=\log X,\ M=X/L,\ H=\mathfrak S_2 X/L^2,\ \delta_0=H/M\), where
\(\mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2})\). For functions defined also at the shifted endpoint let
\[
 m(F)=M^{-1}\sum_{X<n\le2X}F(n),\qquad
 [F,G]=H^{-1}\sum_{X<n\le2X}F(n)G(n+2).
\]
Brackets are **oriented**, not averaged. Write \(P=1_{\mathbb P}, B=[P,P]\), so B counts only true prime pairs at distance two in units H. Fix
\[
 a=.2593,\qquad Y=1_{P^->X^a},\qquad C=Y-P,\qquad A(n)=P(n+2).
\]
All identifications with P are on the dyad including shifts of at most two.

For any prescribed \(\epsilon>0\) there are fixed sieve choices and, for all sufficiently large X, a signed W with
\[
 W\le Y,\quad W=1\text{ on }Y=1,\qquad m(W)=1.
\]
Define \(R=Y-W,\ Z=C-R=W-P\). Then C and R are disjoint nonnegative weights supported on **genuine composites**, \(m(R)=m(C)+o(1)\). The ordinary mass of C tends to a constant \(1.16467<c<1.16469\). For a nonnegative weight F write \(\Pr_F A=[F,P]\,\delta_0/m(F)\). The assertions are
\[
 \boxed{\left|B-1+c\,\frac{\Pr_C A-\Pr_R A}{\delta_0}\right|<\epsilon,\quad
        \left|[Z,Z]-(B-1)\right|<\epsilon,\quad
        |[W,Z]|,\ |[Z,W]|<\epsilon .}                                      \tag{1}
\]
The reference is not fitted to the values of A; only ordinary integer first moments enter its calibration. For \(\epsilon=10^{-5}\), either
\[
 \liminf\frac{\Pr_C A-\Pr_R A}{\delta_0}\le .8585
       \quad\text{or}\quad \limsup[Z,Z]\ge-.9999                              \tag{2}
\]
would give \(\limsup B>.0001036\) or \(\limsup B\ge .00009\), respectively. The decision is **open**. No conclusion about a different reference, e.g. the R78 unsifted comparison, follows. The new reference and the new correlation need not be easier. Indeed (1) forces nearly exact equality at the opposite threshold if \(B=o(1)\).

## 2. Two genuine minorants and the calibration

First choose the compact cells, level margins and large integer K in the order of [CI §§2–3](../../round20/sieve/CI-folded.md), with the small margin denoted by \(\sigma\), \(y=X^\eta,\ \eta=\sigma/K^2,\ K\ge50\). Write \(I=1_{P^->y}\) and let k count the **distinct** primes dividing its argument in \((y,X^a]\).

* Use the lower polynomial of [R27 axis §§2–3](../../round27/correlation/axis-lower.md) with its refined second through fourth cells in [R27 endpoints §2](../../round27/lead/endpoints.md), but stop the first mark at a instead of .265. Use the **exact** small survival I: in the R15 notation replace both \(U_0,L_0\) by I, so the correction \(L_0-U_0\) disappears. Call this signed function \(W_h\). It is the initial lower polynomial on the scaled \(1/7\) interval minus each subsequent marked upper polynomial, with precisely the nested replacements on the retained cells. The [R15 §2](../../round15/lead/two-mark-gate.md) least-factor identity and the signs in R16 show pointwise \(W_h\le Y\). With no eligible factors its value is 1. With just one distinct factor in the counted range and \(I=1\) its value is zero, since that factor is either the only initial loss or the only later mark; all improvements take at least two factors.
* Put \(W_l=I(1-k)\). This is another minorant and also equals 1 on Y. It vanishes, as does \(W_h\), if \(I=0\).

Here and below “small error” means a limsup of the absolute value made arbitrarily small by the ordered choices, not a uniform limit for moving parameters. The same ordinary first moment calculation as R27 gives
\[
   \liminf m(W_h)\ \ge\
 .8767367+2\log\!\frac{.265(1-5a/2)}{a(1-5\cdot .265/2)}
       -\text{small error} .                                                \tag{3}
\]
Indeed on the deleted strip \(a<u\le.265\) the remaining upper level is \(1-5u/2\) with cutoff at half the level, so its price is \(2/(1-5u/2)\), integrated against \(du/u\). There are **no** improved cells on that strip. A detached product of exponent t containing the first mark u cannot improve the old total \(\theta(u)\) since \(\theta(t)=\min((1+t)/2,1-3t/2)\) decreases there. If it does not contain u the residual square test requires \(t+2u\le\theta(t)\le(1+t)/2\), impossible. Null boundaries cost nothing. The product model for (3) uses \(1/p\) densities in the ordinary mean; the justification for the common actual I and for the normalizations is in §3. This calculation uses the **signed main term** proof of R27, not a deduction about a signed weight from a bound on \([Y,P]\).

For the low polynomial the ordinary first moment is
\[
  m(W_l)=e^{-\gamma}\eta^{-1}(1-\log(a/\eta))+\text{small error}+o_X(1),
\]
by the same small sieve and Mertens. Thus after the choices, \(m(W_l)<0\) and \(m(W_h)>1.0029\) for all sufficiently large X. Set
\[
  t_X=\frac{1-m(W_l)}{m(W_h)-m(W_l)},\qquad
  W=t_X W_h+(1-t_X)W_l .                                                     \tag{4}
\]
There is no scalar rescaling of W on surviving integers. Both endpoints take the value 1 there, and \(0<t_X<1\). Therefore \(m(W)=1\) **exactly**, and \(R=Y-W\) is supported precisely where \(I=1,\ k\ge2\), entirely disjoint from Y. In particular no prime can carry weight in R. Its size is bounded at fixed \(\eta\), independently of X. The positive and negative parts of Z are C and R. The signed correlation in (1) uses no prime-prime atom.

## 3. Why the two uses of the same W are allowed

For \(U\in\{W_h,W_l\}\) and \(F\in\{P,W_l,W_h,Y\}\), in **each order**, one has
\[
                  [F,U]=m(F)m(U)+\text{small error}+o_X(1).                  \tag{5}
\]
Here are the transfer details needed beyond the prime case. Use [CI §3](../../round20/sieve/CI-folded.md) for the treatment of a *signed input*, and [R27 axis §§2–3](../../round27/correlation/axis-lower.md) for the different lower-sieve **moduli**. In particular one does not expand two long modulus lists against one another.

1. At fixed choices every input F and its absolute value vanishes unless I is one, and is a bounded function of the actual ordered prime list, defined by finitely many product comparisons. On the prime input this is the one-entry list. For \(W_h\) the signs come from the fixed descending prefix decisions; for \(W_l\) only k is needed. Use CI's box decomposition on this **input** side, ignoring repetitions at cost \(O_\eta(X/y)\) integers. The discrepancy loss on boundaries is controlled by divisor moments after recombining the original modulus: the pointwise discrepancy kernel is \(O_\eta(\tau(n\pm2)+L)\). The multiplicative mesh exponent is chosen after the fixed list length. Thus neither an arbitrary sequence of signs nor a new equidistribution statement for the W weights is invoked.
2. As in CI, use one medium prime or a grouped SW axis of exponent \(2\sigma\le u\le1/3+\sigma\) whenever available. Otherwise the product below \(2\sigma\) has exponent \(<2\sigma+o(1)\), and at most two true primes remain. Applying [R19 §§2–4](../../round19/lead/balanced-axis.md) separately to them, with the second, finer box decomposition of CI, either supplies a medium HB axis or finishes by one or two free variables. The latter cost through \(X^{5/8}\) is \(O(X^{15/16+26\sigma+o(1)})\). This part does not depend on the sign of the input.
3. For each medium axis use exactly the R27 placements in [Pascadi v2, Proposition 4.4](https://arxiv.org/html/2505.00653v2#S4). The scaled \(4/7\) lower list splits first at capacity \(u-\sigma\) and gives the middle slot in the scaled \([1/7,2/7]\); every improvement uses \(1/7<t<2/7\) and square prefixes for the remaining list. If that list's reduced capacity falls below u, exchange the detached product into slot 1 as in R27 §3. The shorter outer cutoff changes no test. For \(W_l\), the only large modulus is one prime of exponent \(\le a\), so it and the small modulus satisfy the simpler tests as well: use just slot 2 of capacity a, with the small label in slot 1 **only if** the medium-axis inequalities permit, or use the ordinary detached-mark placement by reducing the unused capacities. In fact the two displayed tests give \(2u+a<1,\ 2u+5a<2\) for \(u\le1/3+\sigma\) at \(a=.2593\). The term with no large prime fits with the other slots empty. All placements admit the small exponent budget \(\sigma/10\) and the fixed comparison losses of CI. In all cases total level is at most \(5/8\).
4. Use the exact-I approximation on the modulus side as in CI §3, small relative error \(\Delta_K\) with support below \(X^{(4K+6)\eta}<X^{\sigma/10}\). Each descending tuple is determined by its distinct prime divisors; after recombination the absolute large coefficient harmonic sum is \(O(1/\eta)\) by Mertens. This also works for \(1-k\). The small approximation is applied to the unsigned large sum and \(|F|\) in the error. CI's bound \(O(\Delta_K\eta^{-4})\) follows, since the unsigned mass is \(O(\eta^{-2})\) on either side. Integer rounding in the ordinary mean costs a negligible amount at this level. For large labels \(p>y\) the change from \(1/(p-1)\) to \(1/p\), and omission of primes dividing F's argument, are negligible at fixed \(\eta\); the latter uses \(O_\eta(1)\) such factors per argument. The small densities on a rough odd input are \(1/(p-1)\) at odd p; 2 requires no additional sieve. Dividing the small survival product by its integer counterpart gives \(2\prod_{2<p\le y}(1-(p-1)^{-2})\to\mathfrak S_2\). This proves the identical main normalization for (3) and (5).
5. For the literal dyad, fix the choices, work first with smooth interior cutoffs and pass to the interval by approximation. The endpoint strips of relative width \(\xi\) contain \(O_\eta(\xi M)+o_X(M)\) y-rough integers and \(O_\eta(\xi H)+o_X(H)\) simultaneous y-rough pairs by the elementary upper sieve with fixed positive power level below y (two distinct roots away from 2). All weights are bounded at these fixed choices. The small-sieve main errors in step 4 can be bounded with a fixed smooth majorant of the whole dyad, independently of the transition width. Thus this endpoint limit precedes the K limit and costs no fixed constant. Shifting the endpoints by two is negligible.

Since (5) is a finite table of estimates, taking the same X-dependent convex coefficients (4) on both sides is legal. Hence \([W,W],[W,P],[P,W]\) all equal \(1+\text{small error}+o_X(1)\), since \(m(P)=1+o_X(1)\). Subtraction gives the two cross bounds in (1), and
\[
 [Z,Z]=[W,W]-[W,P]-[P,W]+B=B-1+\text{small error}+o_X(1).
\]

## 4. The single RCI test and the directed constants

By PNT and the three-factor integral of R27,
\[
 c=\log((1-a)/a)+\int_1^{1/a-2}\frac{\log v}{1+v}\,dv;
\]
there is no fourth factor since \(4a>1\). The program calibrate.py checks (3), this integral and (2) with rational bounds; its optional **--replay** recomputes the three input grid prices. For the integral use \(x=1-1/v\), \(b_j=(H_j+b_{j-1})/2,\ b_0=0\) for the resulting power series, as in R78. Since \(b_j\le j\), the integrated remainder after term 79 is bounded by \(x^{81}/(1-x)\).

To see the relation to [ConservationBridge.lean, weighted wrapper](https://github.com/OurGoldbachProofs/anon-manuscript/blob/66d7489e5d813a3902999a437c9fa6b7950aa173/conditional-reductions/11-rci-hardness-implies-goldbach-and-hl/lean/ConservationBridge.lean#L44-L64), give \(P\cup C\) unit weight and the reference R its own nonnegative weight. Use the **actual** two hit counts for the two rates. Because \(m(R)-m(C)=m(P)-1=o(1)\), and all normalized hits here are bounded at fixed choices by the same two-root upper sieve,
\[
 c\,\frac{\Pr_C A-\Pr_R A}{\delta_0}
       =[C,P]-[R,P]+o_X(1)=[W,P]-B+o_X(1).
\]
Likewise the threshold in the absolute-advantage wrapper is
\(\delta_0\{[W,P]/c+o_X(1)\}\). The identity gives the useful **one-sided** variant directly. Use (5) with individual error tolerances below \(\epsilon/10\) to obtain (1). In particular the first margin in (2) is at least \(1-1.16469\cdot .8585-10^{-5}=.000103635\). Neither (5) nor the wrapper supplies the needed comparison of C and R against A: the error bound is for a column W, not for a column C or R separately. Their disjoint supports in fact make unrestricted statistical indistinguishability impossible.
