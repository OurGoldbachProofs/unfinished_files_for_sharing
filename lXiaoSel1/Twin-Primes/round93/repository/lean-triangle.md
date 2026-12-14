# R93r-A · A true three-prime source call sharpens the one-sided R75 window

Paper bridge. The repository input is a pinned Lean **statement and implementation**, read statically, not a fresh Lean build. Project sieve inputs retain their own proof status. Neither the new bookkeeping nor its tightening in §5 is formalized. No claim of priority or positive twin count.

## 1. The two source calls, at their actual quantifiers

Use [CGandGameEngineLearner/goldbach-proofs at b7915e0f7172b5a939700f953cc5a8b577d6841e](https://github.com/CGandGameEngineLearner/goldbach-proofs/tree/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/ThreePrimeSwitchLoss). All Lean line numbers below use **this commit**, directory lean/Conjectures/TwinPrimes/ThreePrimeSwitchLoss/, parent entry [lines 8–11](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/ThreePrimeSwitchLoss.lean#L8-L11). Entry blob bbd888a0b726c9cecd99cfc3ee3894cf665e1205, subtree 8fd48b0bf94d046f7e7da03e42277389f4a714d9. [Desk record](https://www.goldbach.tech/api/v1/tasks/L-twin-primes-three-prime-switch-loss) marked proved in our R80 snapshot `desk-proof.tsv`, submission sub_87d43981e658a565fcdec25e26169812; exact entry SHA256 913ab5a2de86642f9aa9c905bc98d0e22e91e2de9277292e0a63fe7b1f81569b. That status or entry hash alone would not certify its imports. This pass follows the two internal branches beyond the alias.

**Call 1.** Conjectures.TwinPrimes.ThreePrimeSwitchLoss uses Tri.Price.grid_of_certificates and [GridChargeBound.finish, TriangleBudget.lean:635–643](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/ThreePrimeSwitchLoss/TriangleBudget.lean#L635-L643). For every positive real \(\epsilon\), for every sufficiently large natural \(U\), simultaneously all natural \(Y\le U\),
\[
 \#\{Y<p\le U:p\ \mathrm{prime},\ p+2=rst,\ r<s<t\ \mathrm{primes},\
                 U^2\le r^7,\ rs^2<U\}
 \le { (3/20)\mathfrak S(U-Y)+\epsilon U\over\log^2 U},
 \quad \mathfrak S=2\prod_{\ell>2,\ \ell\ {\rm prime}}(1-(\ell-1)^{-2}).
\tag{1}
\]
This counts p, not ordered permutations and not prime values weighted by log. The independent lower endpoint is essential.

* PriceArithmetic.lean:10–29 obtains slabs from the checked moments and finite invoices. PriceVerified.lean:48–208 forms price_verified by Invoice.cons on paid0,…,paid158 then nil, in the order of RowData.lean. Example: PriceCheck29.lean:237–247 handles row \((3,27,29,378,318724,31995,1000)\), grid \((6,54,0)\), using a lifted LevelCertificate 0 6 34804998, decide +kernel, then .down, LevelCertificate.finish and the positivity checks. A slice branch is PriceCheck00.lean:5–18; see PriceReceipt.lean:7–34 for joining and paying. The integer numerator is 834950718925554 against whole \(=10^{18}\) (PriceEngine.lean:2196). MomentBounds.lean:715–752 uses uRowsChecked and uRowCheck_sound (:556); StageComparison.lean:436–440 uses source_of_core, stageCore (:306–323), with C=4000000 here. MeshConvergence.lean:205–212 obtains meshLevelLimit_all via meshLevel_limit_of_pointwise, with a.e. cube control and sample convergence.
* TriangleBudget.lean:797–809 turns these into gridChargeBound_of_invoice via stageTotal_of_slabs and gridChargeBound_of_stagePayments (:765–795). The directed inequality at :723–763 is \(.000835+.000030/8+.000001\le.000840\). At :576–579 the resulting bound allows any **additional** positive tolerance for finding a fine mesh. The proof of GridChargeBound.budget (:600–633) takes tolerance \(10^{-6}\), seed order 30, small parameter .001, sieve error \(10^{-9}\), sieve margin \(10^{-6}\), base \(K=3.200004\), outer mass \(M=.046611\), tie cap \(B=10^{17}\). Numerically \(KM+.000841/.999999=.14999638728500084\ldots<.15\); (1) only promises .15. See §5 for an explicitly separate deduction.
* finish_triangle_symmetric (:465–474) uses toCenteredBudget (:431–456), losing \(O(B/m)\) for tied cells and dividing the symmetric sum by six. finish_triangle (:392–409) uses globalMassUpper_num (OuterCertified.lean:668–669), eventual_switch_upper_triangle and triangle_fixed_bound (:138–149), first fixing the mesh and padding, then taking \(U\) large. The analytic inequality is uniform in Y, not an effective small-X bound.

**Call 2.** [Tri.triple_rect, Cross.lean:710–732](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/b7915e0f7172b5a939700f953cc5a8b577d6841e/lean/Conjectures/TwinPrimes/ThreePrimeSwitchLoss/Cross.lean#L710-L732) is a genuinely averaged dispersion estimate, not a pointwise prime-pair bound. For fixed natural A,B, margin \(\delta\in[10^{-8},1]\), \(u_0>0\), all sufficiently large X, \(t\in[.28,.44]\), nonnegative \(q,r,s\) satisfying (DispMoments.lean:15–21)
\[
 q+\delta\le t,\quad 2t+2r+s+\delta\le1,\quad 2t+2r+5s+\delta\le2,
\]
the short factor runs over primes in \((N,V]\), \(X^t/2\le N\le 2X^t,\ N\le V\le2N\); the other is any **set** \(J\subset[M,2M]\), \(X/3\le NM\le2X\). The odd columns have size caps \(2X^q,2X^r,2X^s\), independent complex weights bounded by divisor count to B. Active products of the last two columns have factors \(\ge X^{u_0}\) and are coprime to every short prime; every m in J must be coprime to every active full product. The **weighted sum** of discPrimeRect discrepancies is \(O(X/\log^A X)\). Example \(t=.302,q=.301,r=.073,s=.249,\delta=.0001\) yields .3011, .9991, 1.9951 and total .623: take the other factor a product of two larger primes, last columns prime factors \(>X^{.01}\). This is not an arbitrary signed matrix, and \(t=.279\) fails its stated lower endpoint.

Actual proof calls: Cross:732 applies triple_rect_of_wFour to wFour_input; :641–697 uses padding, Double.eventually_ready, wFour geometry, diagonal, Cross.fixed_sum and wFour_le_of_unit. DispFinal.lean:1002–1028 is the conversion via eventually_wordBulk. In the other direction SieveColumn.lean:50–75 uses triple_rect with coprimality restriction; SieveCell.lean:631–662 supplies eventually_cellColumnTest with half margin and half roughness. SievePlan.lean:485–498,597,658,724,758–796 assembles payload → signed → recipe → Plan.upper → plan_of_grid → eventually_triangle_upper; this is the actual call at TriangleBudget:602. TriangleSymmetry.lean:34–39 and OuterFinish.lean:870–874 keep the geometry and the direction product **minus** two prime. No local axiom/sorry/admit/native_decide declaration found in this subtree by source scan; external imports and every leaf proof were not independently rechecked. Nothing here grants an upper bound on arbitrary .2-rough numbers in place of prime p in (1).

## 2. Apply (1) to the same dyad, without doubling it

Use the notation of [R75](../../round75/lead/rolling.md), \(H=\mathfrak S X/\log^2 X,\ X<n\le2X,\ h=-2,\ p=n-2\) prime. Let \(T_a\) require \(P^-(n)>X^a\); \(N_a\) further requires \(\Omega(n)\le2\). Divide all limiting prices below by H. The inherited lower bound for \(T_{.265}\) is .91644309296 and the cost to raise .265 to .279 is at most .321932377354. Four factors are now impossible. Repeated factors cost \(O(X\sum_{j>X^{.279}}j^{-2}+\sqrt X)=o(H)\). Write G for the remaining three-prime inputs, F for the two-prime inputs with least exponent in \((.279,\beta]\); remove G and F disjointly.

For \(n=rst,\ r<s<t\) set \(U=\lfloor2X\rfloor,\ Y=\lfloor X\rfloor-2\). Then \(Y<p\le U-2,\ rs^2<rst=n\le U\). If \(r^7\ge U^2\) every condition in (1) holds, with a unique p per n. As \(U-Y=X+O(1)\), first taking \(X\to\infty\), then \(\epsilon\downarrow0\), gives .15, **not .30**. For \(r^7<U^2\) pay the least-exponent interval \((.279,2/7]\) separately below. There is a transition \(X^{2/7}<r<U^{2/7}\). Enclose it by \((2/7,2/7+\delta]\) for any fixed small \(\delta>0\), pay by the same bounded upper sieve times its ordinary mass, then let \(\delta\downarrow0\). It cannot be omitted just by asserting \(U\sim X\) or by ordinary PNT alone.

At \(X=2^{21}\), [the source check](lean_triangle_source.py) gets 257, 244 and 352 actual triples in the left, transition and (1) portions: e.g. \((p,r,s,t)=(2135891,67,71,449)\) is in transition; \((2314619,79,83,353)\) enters (1). This tests support, not asymptotic constants.

## 3. Two independent prices on the remaining cells

For \(I_i=[i/2000,(i+1)/2000],\ 558\le i\le617\), use the designated smallest true prime, exponent \(u\in I_i\), as the fixed SW axis. The remaining factors form a nonnegative bounded-multiplicity input; use the same fixed-box approximation as [R71 §§1–2](../../round71/lead/three-slots.md) and [R74 §§3–4](../../round74/lead/two-prices.md). The R74 folded price through .2, keeping only that alternative, is
\[
 K_i=\frac{10}3-10^{-15}\big(14699938849160+
 {\rm rows}[\lfloor i/2\rfloor-279]+{\rm rows4}[\lfloor i/5\rfloor-111]\big).
\]
The constant is the replacement two-position entry, not added to the old two-position entry. We use neither the R28 alternative nor any off-axis refinement. Importantly the R20 Test A upper indicator is through .2 on the opposite side (from below at open inequalities). Both F and the left G can use it. It is **not** the Lean cost on the high G region.

On these same cells there is a further price
\[
 K_i^+=K_i-10^{-15}{\rm PRICE}[\lfloor i/2\rfloor-206].
\tag{2}
\]
This is a paper transfer of [R86b §§1,2,4](../../round86/lead/fixed-axis.md), including to the unbalanced **two**-prime case, not a literal citation of its statement for three/four primes. Here is the justification. On the true product input count the opposed **least** exponent \(v\in(.2,.206]\) from below. This set is contained in the old upper target, disjoint from the desired prime. The nonnegative input permits a separate lower comparison before subtraction. We have \(v<u\), so none of these marks or smaller marks can collide with the genuine input. Both lists admit the single designated axis \(u\in(.279,.305]\) without a Heath-Brown expansion: the other factor consists of one or two larger primes, with the same boundedness. In particular no claim for balanced inputs is being imported.

More explicitly take \(d=(1-v)/2,\ w=.101\), sieve first through w and remove exact least \(w<y<v\) after fixing the mark v as in [R86 §1](../../round86/lead/shoulder.md). Detach v in slot 2, y fits slot 1, \(\tilde y=\min(y,(d-y)/2)\) may replace y in the upper suffix. Then \(2\le(d-y)/\tilde y<3\), giving the ordinary signed baseline per \(dv/v\), \(2d^{-1}\log((d-v)/v)\le0\). On the negative y component use the R86b improvements at \(z<\tilde y\), keeping the suffix tests \(2z<D-v-y-z\le4z,\ D>\theta(v)\). Slot 2 may use \(t=v+z,y+z\) at \(\theta(t)\); slot 3 uses \(t=y,z,y+z\) at \(\min(1-u-t,.4+.6(u+t))\); slot 1 uses \(t=v,v+y,v+z,y+z,\ t<u\) at \(5/8-u+t\). The remaining marks fit exactly as in R86b §2: in slot 3 offers the free second capacity is at least \(2D-1>v\), and for slot 1 the singleton v offer cannot win for these u. The other two open bins absorb the suffix by that proof. The PRICE table subtracts the signed baseline cost **before** clipping a whole v slab, not a pointwise favorable portion. Use fixed common refinements and strict interior levels, take X large, then remove margins. This gives (2) without using (1) twice or applying any subtraction to a prime-only upper bound.

## 4. Directed numerical evaluation

Let \(m_2(l,r)=\log(r(1-l)/(l(1-r)))\), \(m_3(l,r)=g(l)-g(r)\) with
\(g(a)=\int_1^{1/a-2}\log v\,dv/(1+v)\). These are the ordinary input masses with least factor in \((l,r]\), by the ordered product integrals in [R76c](../../round76/correlation/cap.md). In particular the triple derivative is \(-g'(a)=\log((1-2a)/a)/(a(1-a))\), with no extra 2. With \(K\) standing for either row above, pay
\[
 G/H\ \text{in limsup}\ \le .15+\sum K_i\,m_3(I_i\cap(.279,2/7]),\qquad
 \limsup F/H\le\sum K_i\,m_2(I_i\cap(.279,\beta]).
\]
For the transition use the first row alone. [lean_triangle_check.py](lean_triangle_check.py) reads only the original integer arrays from R74 price.py (ebe5459e78b6) and R86 fixed86.py (4c3f76f42b70), using their established directed grids as inputs, not rebuilding the large grids. For the log use 18 odd atanh terms and a geometric remainder. For g set \(x=(1-3a)/(1-2a)\); the transformed density is \(-\log(1-x)/((1-x)(2-x))\), coefficients \(c_j=(H_j+c_{j-1})/2\le j\) with \(H_j\) the harmonic number. Integrate through term 79, add at most \(x^{81}/(1-x)\). Empty intersections cost zero.

| prices | beta | G upper | F upper | strict lower on liminf \(N_\beta/H\) |
|---|---:|---:|---:|---:|
| (1), R74 | .304429 | .19636309972041 | .39814383595950 | .00000377 |
| (1), R74 + (2) | .30438 | .19630109240974 | .39684039026590 | .00136923 |
| (1), R74 + (2) | .304469 | .19630109240974 | .39819888280471 | .00001073 |

This is .91644309296 minus .321932377354 minus the two upper costs. R75 had G upper .197068543947 before this split. At .304470 the (1)+(2) certificate alone is **negative** by .00000452230090…; no contradiction follows.

## 5. Optional sharper paper use of the actual mesh lemma

The following refinement does **not** follow from (1) in isolation. No alteration to a checked file is claimed. In the implementation of GridChargeBound.budget, replace just the call at TriangleBudget:607 to the quantified grid lemma by the *permitted* tolerance \(10^{-8}\) instead of \(10^{-6}\); keep every other fixed parameter and margin unchanged. Rather than returning the weakened target at :633, use the witnesses directly:

1. For arbitrarily large m, with \(A=21m\), :609–629 gives \(S=f=\mathrm{nodeCharge}/.999999\ge0\), symmetric, true cell estimates at \(K+S\), tie bound \(10^{17}\), independent of the choice of extra tolerance. By :592–598 the price of f against the full polynomial mass divided by six is at most \((.000840+10^{-8})/.999999\).
2. The symmetric-to-centered summation at :431–456 adds at most \(256B/(21m)\); the centered-to-zero estimate at :281–294 multiplies that extra price by at most \(1+14/(21m)\), which tends to one. Neither inequality uses equality to .15. Choose the independent AngleCover of mass \(\le M+\eta\) by globalMassUpper_num. Hence the zero-padding price by trianglePrice_zero is at most
\[
 C_*+K\eta+o_m(1),\qquad
 C_*=3.200004\cdot.046611+.00084001/.999999<.14999539728402 .
\]
3. For fixed witnesses, continuity and the domain assertions at :370–386 give arbitrarily small admissible padding \(b>0\). Use the **unrounded** triangle_fixed_bound :138–149, not finish_small_d: the enlarged length is \(U-Y+12bU\), extra numerator \(1274(b+b(1+b))U\) plus the cutoff and \(O_b(U/\log^4 U)\) after normalization as in that lemma. Take U to infinity at fixed b, then b to zero, then the mesh and \(\eta\) limits. The normalized upper on the portion \(r^7\ge U^2\) is thus \(C_*\), not the printed .15.

The rational script obtains a saving \(>.00000460271598\), so the full combination including (2) gives
\[
 \boxed{\liminf N_{.304470}/H>.000000080\quad(h=-2\ {\rm only}).}
\]
For a less sensitive conclusion use the .304469 row without this extra argument. For every fixed \(\gamma<\beta\), \(X^\beta>(p+2)^\gamma\) eventually. This concerns p prime and \(p+2\) prime **or** a product of two sufficiently large primes. Neither sign reversal to p−2 nor positivity of the prime-only layer follows.

From this folder, run `py -3 -B lean_triangle_source.py PATH_TO_GIT_CLONE` and `py -3 -B lean_triangle_check.py`. Supply a Git clone containing the pinned revision and its local blobs. The former reconciles the header rows and the sum of all 159 payments against the pin, not their internal geometric inequalities. The latter uses exact fractions for every displayed test; printed decimals are truncated, not assertions of rounding direction.
