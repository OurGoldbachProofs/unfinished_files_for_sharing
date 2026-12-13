# R85b · Same-list upper sieve beyond the fifth position

**Paper calculation, not a prime-pair proof.** This uses the same analytic distribution inputs, true-factor transfer and limiting order as [R76c](../../round76/correlation/cap.md) and [R84c](../../round84/lead/joint.md). It neither changes the signed test nor uses the algebraic compression in [R85a](phases.md) as an estimate.

For each \(h=\pm2\) separately retain the R84c quantities
\[
 H=\mathfrak S_2X/\log^2 X,\quad [f,g]_h=H^{-1}\sum_{X<n\le2X}f(n)g(n+h),\quad
 B=[P,P]_2,\quad Z=[G_{.265},P]_h,\quad W=R+\tfrac32B+\tfrac12 Z.
\]
Here \(P\) is the prime indicator, \(G_a,E_a\) are the three- and four-factor layers of \(Y_a=1_{P^->X^a}\), and \(R=[f',P]_h-m_{f'}+o(1)\) is the **same** retained signed residual as in R83 and R84. No odd quotient terms are discarded in a directed test. We get
\[
 \boxed{.87215293702<\liminf W\le\limsup W<2.19871993639,\quad
        \limsup Z<.31515273131,\quad \liminf(R+1.5B)>.71457657136.}       \tag{1}
\]
This reduces the previous upper endpoint \(2.199728663\) on W and hence on R. The separate **unproved** sufficient threshold \(\liminf R\le.71457\) would give \(\limsup B>.00000438\). These limits also hold for the mean of the two orientations, with the corresponding R and Z.

## 1. Extra marks in the upper tree

Keep the single upper sieve through .2 from R76c, starting level .6. The descending labels below are on the *opposed* argument in that expansion, not the factors of a genuine input \(n\). In positions \(m+2\) with \(m=4,5\) use
\[
 p>Ax_1>\cdots>Ax_m>AY,\quad 3/16<p<1/5,\quad
 A=.6-p,\qquad e=(.2-p)/A\in(0,1/33).
\]
Thus \(p=.2(1-3e)/(1-e),\ A=.4/(1-e)\). Set \(a_*=x_m,\ S_i=\sum_{l\le i} x_l,\ S=S_m\). Require
\[
 S_i+2x_i<1\quad(i\ {\rm even}),\qquad
 S_i+x_i+Y<1\quad(i\ {\rm odd}),\qquad
 S+3Y<1\quad(m\ {\rm odd}).                                      \tag{2}
\]
The order of the cubic tests is opposite to [R75](../../round75/lead/rolling.md): the **starting** sieve is upper here. In the exact survivor recursion an upper polynomial permits the first mark on its odd cubic test; the following lower polynomial opens unconditionally, and so on. Thus \(3p<.6\) and the even-i tests ensure that the earlier odd positions are present even at the base level. In particular \(p+Ax_1+3Ax_2<.6\), the guard on positions 4 and 5. A new odd position itself passes its cubic test by the final inequality in (2). The old residual at the new position, divided by A, is greater than Y for even m and greater than \(2Y\) for odd m, using \(x_m>Y\).

Take the first and current marks together. Put \(\theta(t)=\min((1+t)/2,1-3t/2)\), and define an offer D and an upper envelope C on the *previous* total level by
\[
 \begin{split}
 D&=\theta(p+AY)=.6+A\min((Y-e)/2,\ 1/4+5e/4-3Y/2),\\
 C&=\max(1-2p,\ 1-3(p+Aa_*)/2)=.6+A\max(2e,\ 1/4+5e/4-3a_*/2).
 \end{split}
\]
Indeed a prior detached group of total t omitting p needs \(t+2p<\theta(t)\le(1+t)/2\), which forces \(\theta(t)<1-2p\). A prior group containing p has at least one other mark, so \(t\ge p+Aa_*\) and \(\theta(t)\le1-3(p+Aa_*)/2\). This covers every historical choice in R76c, including the second position, and the sixth choice here when upgrading the seventh. It is the **actual** prior level that C bounds; coarse numerical overestimates of other cells are not additional choices.

Use only the cells with \(g=(D-C)/A>0\). Equivalently
\[
       4g=\min(2Y-10e,\ 1-6Y-3e,\ 6a_*+2Y-1-7e,\ 6(a_*-Y))>0.       \tag{3}
\]
Then \(Y>5e\), so \(x_1<(1-Y)/2<p/A\) by (2). Also \(a_*>1/8\) and the even-i condition at \(i=6\) would be impossible. Hence only positions six and seven can pay this particular offer beyond the old tree.

### Delivery to the distribution input

For \(t=p+AY\), \(D>.6\) implies \(1/5<t<4/15\). In particular the new group is of the same allowable type as R76c; \(x=D-t>1/3,\ 2x+t\le1,\ 2x+5t\le2\). Every omitted prefix mark passes the square test
\(t+A(S_i+x_i)<.6<D\), using (2) and \(x_i>Y\). For even m the positive child has an upper tail with its usual odd cubic tests. For odd m the negative child has a lower tail and the initial square test is available since \(S+3Y<1\); subsequent tests follow from the even cubic tests. Thus R76c §2's descending two-bin argument applies, with the t group in the middle slot, the outer capacities \(\rho-\delta,x-\rho-49\delta\) for the medium SW exponent \(\rho\), and the small presieve reserve. Require strict slack in all comparisons before routing. The finite mesh pays only labels bounded below independently of X. The no-medium case uses precisely R84c §1's rough free-axis expansion through \(5/8\), since \(D\le5/8\). For S in R84c, the correction for noncoprime principal terms remains \(O((\log X)^{C'}X^{-.161})\) per true input, since only boundedly many labels were added. A fixed true G or E cell has its true least prime as medium axis; P and balanced V use R84c's HB3. No extra distribution assumption for an arbitrary sequence or arbitrary moduli is made.

As in R76c, choose strict interior exponent cells before transferring, remove small-prime errors and then slack in the stated order. Removing ordering restrictions only costs a fixed factorial in this finite construction. A changed child is reached by expanding the exact surviving indicator, with nonnegative presieve multiplier, and using the sign-correct upper or lower test there. Its **own old child** is a restriction of the old polynomial and retains the old placement. The change in limiting mean is charged against the previous level, not against a pointwise difference of two candidate polynomials. Hence both new changes can be used in order on the one tree, along with the new integration of its earlier positions. No improvement on a different upper option is added to this one.

## 2. Directed price

The new residual divided by A is at most \(x_*=1-S-Y/2\) and exceeds the old one by at least g. With \(s\) the residual ratio to the last mark, c the nonnegative decreasing derivative bracket, use the upper bracket for even m and the lower for odd m. Exactly the profiles of R76c §3 are used: [R72 §1](../../round72/lead/fourth-slots.md) for the former and [R74 §1](../../round74/lead/two-prices.md) for the latter, set to zero after 5. Retain only cells with \(x_*/Y\le5\). Integrating the derivative on the final interval of normalized length g yields the conservative gain
\[
                 \frac{2}{A}c(x_*/Y)\frac{g}{x_*^2}.
\]
The harmonic measure contributes \(|dp|/(pA)=5\,de/(1-3e)\ge5\,de\) and the other factors remain \(dx_i/x_i,dY/Y\).

In Price85.cs, mesh R is 3000 and \(Q=10^{13}\). In this paragraph use integer lower indices \(i_l\) and y, \(S_i=\sum_{l\le i}i_l,\ S=S_m,\ a_*=i_m\). Use strictly descending indices. Blocks of at most eight y values end just before J, so \(Y\le J/R\). The state weight \(w_{S,a_*}\), in units of \(1/Q\), is initialized with \(\lfloor Q/(i_1+1)\rfloor\) if \(2(i_1+1)+J<R\). Add all previous weights with fixed previous sum and larger final index and divide down by \(i_l+1\); impose
\[
 S_l+l+2(i_l+1)<R\quad(l\ {\rm even}),\qquad
 S_l+l+i_l+1+J<R\quad(l\ {\rm odd}).
\]
If m is odd demand \(S+m+3(y+1)<R\). For each \(1\le t\le\lfloor R/33\rfloor\) with \(e\in((t-1)/R,t/R]\), (3) gives \(4Rg\ge U\) where
\[
 U=\min(2y-10t,\ R-6(y+1)-3t,\ 6a_*+2y-R-7t,\ 6(a_*-y-1)).
\]
Sum positive U to \(V(a_*,y)\). Only \(a_*\ge\max(y+2,\lfloor(R-2y)/6\rfloor+1)\) need be considered. Put \(b=2R-2S-y\), so \(x_*\le b/(2R)\). The profile index \(i=\lceil128b/(2y)\rceil\) is rounded up. Discard \(i>640\). Use numerator \(c_i\) from offset \(\max(0,i-384)\) for upper or \(\max(0,i-257)\) for lower and denominator M equal to 1000 or 10000 respectively. The total at this S,y is incremented by
\[
        \left\lfloor
           \frac{10c_i\sum_{a_*} w_{S,a_*} V(a_*,y)}
                {M(y+1)b^2}
        \right\rfloor
\]
in Q units. This uses \(dY/Y\) integrated at least \(1/(y+1)\), a full angular cell \(1/R\), and only the lower bound 5 on the Jacobian factor. All extra cutoffs discard credit. Code uses checked integers and decimal on an integer numerator and denominator with explicit remainder removed; the numerator is at most \(10\cdot20000\cdot 2^{63}<10^{25}\).

## 3. Receipts and the common ledger

The driver pins R76c's unchanged MarkedA.cs. For the three earlier grids the **entire** old entries are replaced, not supplemented. Position two is unchanged. In these reruns \(4R\cdot128Q_{\rm old}\le2.6624\cdot10^{18}\), each reciprocal after scaling by the old unit is \(\le124Q_{\rm old}+1\), weight differences total at most 20000 (odd) or 1000 (even), \(Q_{\rm old}=10^{11}\) (odd) or \(10^{12}\) (even); signed 64-bit bounds and checked additions suffice. Denominator products are at most \(4000^3,1040^4,304^5\).

| position | R | positive boxes if directly enumerated | numerator | denominator |
|---|---:|---:|---:|---:|
| 2 | inherited | |14699938849160|\(10^{15}\)|
| 3 |20000|1817901684|52725872551465|\(10^{15}\)|
| 4 |5200|3219045007|17161467319450|\(10^{15}\)|
| 5 |1520|628366075|7068462952969|\(10^{15}\)|
| 6 |3000| DP |138763586|\(10^{13}\)|
| 7 |3000| DP |207|\(10^{13}\)|

Subtracting the six entries from \(10/3\) yields
\(K'=1215623893230371/375000000000000<3.241663715281\).
The deeper tree supplies .0000138763793 of the price decrease; the rest is finer discretization. In particular this is not a new conductor estimate.

Repeat [R84c §§2–3](../../round84/lead/joint.md) **with fresh per-cell comparisons** in joint85.py. For clarity, write \(a=.206,\ D=G_a-G_{.265}+E_a,\ S=F_{(.161,.170]},\ V=F_{.46}\). Then
\[
 2(W+m_{f'})=[Y_a,P]_h+[S,P]_h+[V,P]_h-[D,P]_h+o(1).
\]
The .2 survivor price is now \(K'\). The genuine survivor subtractions beyond .2 on S and on the lower true triple/quadruple cells remain disjoint from this cutoff. The relative R74 and R28 alternative prices change: reset the integer baseline to \(10^{15}(10/3-.065011441946548-K')\), take the maximum of the R74 discount (or zero) plus the R84c survivor discount against the R28 discount (or zero), and forbid the R28 option through least exponent .21. The re-evaluated triple discounts for least exponent \((.206,.265]\) and above .265 are respectively \(1415711099865,940350017850\) in \(10^{-15}\) units. The R84c discounts \(>.00056042430\) on S and \(>.00001628421\) on E remain. Consequently the four caps on S, V, D, \(G_{.265}\) respectively are
\[
 .21072822701,\quad .51977695077,\quad .90234447171,\quad .31515273131 .
\]
With the old lower limit \(>2.2213793660250\) for \([Y_a,P]_h\), dropping the nonnegative S and V gives the lower direction of (1); taking \(K'\) on \(Y_a\) and dropping D gives the upper. The same true list and mass \(m_{f'}\) are used throughout. R84c's parity-table value \(R^*=1.7873645101\ldots\) still fits these bounds. The required upper estimate remains open.

Replay with *py -3 -B round85/lead/mesh.py --replay* (all new grids), *--late* (just the DP), or no option (small DP, stored totals). Then *py -3 -B round85/lead/joint85.py* for the updated comparisons with Python, NumPy and the existing R84a exact simplex calculator. No Lean or external submission.
