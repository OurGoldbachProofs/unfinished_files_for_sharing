# LD43 · Open only obstructing prefixes of the suffix in a placement test

Internal paper proof. We use the same shifted-prime sample, conditional estimates and sieve normalizations as [LD40](adaptive.md), [LD41](child.md) and [LD42](partial.md). This is an improvement of an upper bound. The twin-prime lower bound remains zero. Neither an optimal packing characterization nor a novelty claim is made.

## 1. A finite routing certificate

Let \(v\in[0,1/3]\) denote the medium-axis design exponent of LD40 §2. There are prescribed unsplittable labels of total b, followed by a nonincreasing suffix with entries \(w_i\le c\), satisfying
\[
    \sum_{j<i}w_j+2w_i\le D,\qquad
    \sum_{j<i}w_j+3w_i\le D\quad
    \text{at odd i (upper), respectively even i (lower), in the second test}.
\]
The square tests apply everywhere. Write \(T=b+D\le5/8,\ Y_0=2T-1,\ Y_1=(2-2T)/3\); only \(T\ge.57\) is used. We seek loads \(A,M,R'\) satisfying
\[
 A\le v,\qquad 2v+M+2R'\le1,\qquad 2v+5M+2R'\le2 .
 \tag{1}
\]
For each ordered partition of the initially prescribed labels into loads \(L,B,R\), keep only \(B\le Y_1\). As two of the intervals offered, take LD40 (3) if \(\theta(B)=\min((1+B)/2,1-3B/2)\ge T\) and LD40 (4) at height T if \(c\le Y_1-Y_0\):
\[
 [L,L+\theta(B)-b],\qquad
 [L,L+\min(T,1-T+B)-b].
\]
Empty intervals are discarded. Also offer
\[
 \begin{split}
 &[\,\max(L,T-Y_1-R),\ \min(1-T-R,T-B-R)\,],\\
 &[\,L,\ L+\min(5/8-T,\ 1-3B/2-T,\ (1-T-L-R)/2)\,].
 \end{split}                                                       \tag{2}
\]
If these intervals together, over all partitions, cover the design axis, the state succeeds. Indeed in the first line of (2) leave R fixed and take capacities \(v,T-v-R,R\); the middle lies in \([Y_0,Y_1]\) and is at least B. In the second leave L fixed, setting \(T'=T+v-L\). At a covered v we have \(T'\le5/8\),
\[
  \max(B,2T'-1)\le\min(T-L-R,(2-2T')/3).
\]
Pick a middle capacity in that interval; the other two are \(v,T'-v-M\), with no suffix entries needed in slot 1. In either case (1) holds even on the capacities, and the two remaining bins have total spare room D. They can take the suffix greedily since any failure contradicts its square test.

## 2. Take a bounded number of large entries as new labels

A failure of that simple certificate does not settle whether the list is placeable. The following rule proves success in more cases; **all branches** must pass. In a state of upper or lower type, let
\[
 U=\min(c,D/r),\qquad r=3\ \text{(upper)},\quad r=2\ \text{(lower)} .
\]
Replace c by U, or by any upper rounding of U. If §1 succeeds, stop. Otherwise:

1. Take \(0<g\le (5-8T)/3\) below the rounded U. Demand success of §1 with cap g. This covers an empty suffix or first entry at most g.
2. Partition the rest of the possible first entries into intervals \((a,z]\). In each case append a **forced** label of load z, make the new residual level \(D-a\), switch upper/lower type, and take the new cutoff z. Demand success at that child, allowing recursion up to a fixed depth.
3. Reject an over-budget child (\(T+z-a>5/8\)) or any branch lacking a certificate. A rejected bid changes nothing in the earlier prices.

For step 2 the remaining entries obey the new squares and alternating cubes, since from each earlier test one subtracts the actual first entry \(>a\); the new label is at most z. Charging the larger endpoint as forced load but subtracting only the smaller one from D is essential. Induction gives (1) on every branch and every medium axis. No prefix is added to the number-theoretic sieve sum. Only the **test of where the existing factors can be placed** changes.

For actual transfer, apply this to the original Rosser list before arithmetic estimation. Lower bids use \(D>2c\) initially, ensuring all squares; upper ones get all squares by the alternating cubic descent. In a child the squares are inherited; the generated children are not independent lower or upper sieves, so they need no extra initial inequality. Take the same fixed compact cells, slacks, scaling and presieve reserve as LD40 §2. In design units choose a witnessing dyadic tuple and the route for its medium axis. Slot capacities before scaling meet (1); the slack after scaling gives the same margins as there. The factorization and period comparisons are the original tests separated in [R27 §3](../../round27/correlation/axis-lower.md), not new restrictions on a summand. The no-medium case still has total level at most 5/8. The arbitrary coefficient of the original prime p moves in just one slot, and the input on \(pm+h\) is still the genuine prime indicator for fixed \(h=\pm2\) separately. Thus these bids can replace individual **level choices**, never the main terms of individual HB3 components.

## 3. Apply to the unit and the singleton of the signed quotient

Use the notation of [LD42 §§1–2](partial.md), including its exact retained test \(F_i^\flat\). Write \(X<n=pm\le 2X,\ p\) prime, \(pm+h\) prime, \(h=\pm2\) separately, \(x=\log_Xp,\ i=\lfloor1000x\rfloor,\ W=X/p,\ V=\max(7,\lceil1000/i\rceil-1),\ Y=W^{1/V}\). Use the same \(H=\mathfrak S_2 X/\log^2 X,\ \sigma_p=1/((p-1)(1-x))\) and p-indexed summation as in (2) there. Our new receipts give that same (2) conclusion on \(.013\le x\le1/7\), with the prices in [prefix43.py](prefix43.py) --prices. New bids occur only on \(52\le i\le142\). In particular we still pay the expanded positive test at \(P^-(m)>Y\) on this branch. Keep the previous cutoffs and all prices of \(d\mid m\) with at least two factors; in particular the LD42 removal and reserve are unchanged. Compare each new bid **inside** the estimate for its term in the signed sum, not by combining two different upper prices on the whole sum.

Operate in increments \(1/N\) with \(N=1000\) in [Prefix43.cs](Prefix43.cs) and [raised43.txt](raised43.txt). Declare the first label \(P=i+1\) and the cutoff \(C=\lceil(1000-i)/V\rceil\), in these units. For each i:

* At \(d=1\), try total T from 622 down through 601 and take the first success for the upper list at residual \(T-P\); default to 600 via LD41. In the unit formula of LD41 §4, replace \(s_0\) in the upper term (including at \(t=1\)) by \(V(T-P)/(999-i)\). This is a lower bound on the ratio since \((T-1000x)/(1-x)\) decreases in x. Use the original v-child subtractions, comparing to the full old option to avoid tiny price-table rounding effects. The reference for the saving is always the old \(V\overline{\mathcal U}(s_0)\) at height 600.
* For \(d=q\) prime, use a second declared load \(Q'\in[C,280]\). Test lower lists from 622 down through 570, retaining only \(D=T-P-Q'>2C\); a zero in the table means no such bid. In the singleton calculation of LD41 use the ceiling \(Q'\) of the upper X-exponent of q in N units. Ignore the new bid outside the range. In the parent receipt (both the original cutoff and every smaller cutoff used in the reciprocal step), take the better of the earlier level and \(D/N\). A certificate at C applies at any smaller cutoff because it merely tests an upper bound on suffix entries. Use the LD41 child prices without modification. For \(52\le i<75\) use just the original cutoff, no reciprocal step on this singleton. For the other i keep all LD41 restrictions, including the \(V=7\) rule on taking a reciprocal step.

## 4. Integer details and result

In explore() the parameter par is 1 for an upper suffix and 0 for a lower one (distinct from the sign indexing in Gain43). The next entry is at most end, the rounded-up value of U in §2. The stop test allows() uses \(\lfloor (2N-2T)/3\rfloor\) on the right, and rounds interval endpoints inward: integer right bounds are floored and left bounds rounded up. In particular division of \(N-T-L-R\) by two is only used if nonnegative. Each loop j assigns the j-bit subset to the first bin and then every subset of its complement to the middle. Intervals starting at L can be merged by keeping the longest; the rest have their own endpoints. Iterate over intervals starting at or before the current reachable endpoint from zero until it stops moving or reaches \(N/3\). For the recursive test set \(g=\lfloor(5N-8T)/3\rfloor\); use all consecutive unit cells above g and within end. The gap price per open cell is one unit of added total. At four extra labels stop and require success of §1. There are at most six labels, so at most \(2^6+3^6\) candidate intervals and all products in the test are small integers.

Run python -B prefix43.py here. The --prefix and --gain options each regenerate and compare one C# ledger, and --replay does both (.NET x64, checked). Prefix43 does 92,836,877 recursive calls, raising 69 of the unit heights. The [Gain43.cs](Gain43.cs) singleton sweep uses the R=3200 mesh of LD41 §4 with all b, cutoffs, slopes and prices rounded in the same directions. The second load is \(\lceil(1000-i)(k+1)/(VR)\rceil\) for \(k/R\le\log_Y q\le(k+1)/R\). The level increment uses numerator \(DVR\) against denominator \(NVR\) and compares down-rounded lower responses at the same actual reciprocal-grid arguments. Bounds now use \(VR\le60800,\ M=NVR\); \(S=10000,\ VRS\le608000000\), the new height times S is computed in 64 bits. LD41's denominator, sum and product bounds otherwise apply. [gain43.txt](gain43.txt) has 1,264,000 singleton cells and 290,300 strict direct price raises before the jumps.

These are upper prices on the B32 two- and three-prime contribution \(\limsup(U_{1/V_0}+E_X+Q_X)\) (true F(n) on squarefree n with those orders, \(1/V_0<\log_X P^-(n)\le1/7\), plus B32's two nonnegative rebates), using the original multiplier menu \(0,.54,.55,.56\) as in LD42. Units are \(10^{-10}\); M does not use Li, I and II retain the distinct extra preprint inputs of LD40. A wider multiplier menu and associated returns require a fresh evaluation.

| \(V_0\) | M | I | II |
|---:|---:|---:|---:|
|75|19188692576|19174587259|19133413561|
|60|18666414232|18652646660|18611885506|
|55|18432061083|18418567132|18378223805|
|50|18145970534|18132888928|18093310211|
|45|17800843385|17788366228|17750042569|
|40|17366918532|17355335223|17318926711|

In particular M at 75 goes from 1.9193014380 to 1.9188692576. The W remainder above 1/7 is not paid by this change.
