# R84c · A common upper bound and a two-sided three-prime diagnostic

**Scope.** Both signs \(h=\pm2\) separately, or the mean with the same coefficients in both tests. All brackets use **the same** \(X<n\le2X,\ n+h\) prime and divide by \(H=\mathfrak S_2X/\log^2 X\). Keep [R84a](threshold.md) notation. Write \(R=\mathcal R_{f',h}^{\rm keep}\), \(R_T=\mathcal R_{T,h}^{\rm keep}\) for the [R83](../../round83/lead/conductors.md) and [semiprime-null](../../round83/lead/null.md) residuals. The equivalent deletions of [R84b](quotients.md) are optional; they do not pay for the bounds here. Directed odd mixed terms may not simply be removed. Set
\[
  Z=[G_{.265},P]_h,\qquad g=m_3(.265),\qquad
  W=R+\tfrac32 B+\tfrac12 Z.
\]
Then, on the existing paper inputs,
\[
  \boxed{.8719958645<\liminf W\le\limsup W<2.199728663,\quad
         0\le Z,\quad\limsup Z<.315193624.}                    \tag{1}
\]
In particular \(\limsup R<2.199728663\). This is an upper bound on the **whole** signed residual, not its absolute value on a particular arc. Previously dropping the removed positive half-band from R81's \(D_X+1.5B<2.056784+o(1)\) alone would yield only \(\limsup(R+1.5B)\le2.056784-m_{f'}<2.269420\). The new upper bound **does not** reach the sufficient threshold.

## 1. Avoid paying for the same triple twice

Let \(a=.206,\ S=F_{(.161,.170]},\ V=F_{.46}\), and \(D=G_a-G_{.265}+E_a\), a nonnegative list. The exact identities from R84a and R83 give
\[
  2(W+m_{f'})=[Y_a,P]_h+[S,P]_h+[V,P]_h-[D,P]_h+o(1),
 \qquad R_T=B-1+g/8-Z/8+o(1).                                  \tag{2}
\]
Indeed, \(G_{.265}\) is a subset of \(G_a\) on **the same input integer**; only its complement is debited in the first formula. Prime squares and the shifted endpoints are negligible. The condition \(5a>1\) is used here. No hypothesis about independence of the two residuals is made.

Write K for the upper price \(10/3-.090023419712347\) in [R76c](../../round76/correlation/cap.md). The same upper construction through cutoff .2 gives
\[
 \limsup[Y_a,P]_h\le K,\quad
 \limsup[V,P]_h\le K\log(54/46)<.520040906566 .
\]
For the first bound use \(Y_a\le Y_{.2}\) with **genuine prime input on the right** (translate the dyad by h, losing \(O(1)\) in the true count). This is the upper construction, not an invocation of R76c's two-prime statement for a one-prime list. Use the P row of [R80's upper transfer](../../round80/lead/clip.md) with the original, **unclipped** first limit .2. In more detail, in the ordinary upper list the leading cubic \(3p<.6\) is enforced by approaching .2 from below. With the HB3 expansion of the prime, each medium SW axis of exponent \(2\sigma\le u\le1/3+\sigma\) admits the R80 placement. On every improved mark the detached product t lies in \((.2,4/15)\); the remaining level \(x=\min((1-t)/2,1-5t/2)>1/3\). The outer slots \(u-\sigma,x-u-49\sigma\) and middle t pass the two tests \(2x+t\le1,\ 2x+5t\le2\) with room after the reductions. The no-medium case has one or two long free axes; use [R27 §3](../../round27/correlation/axis-lower.md) through \(5/8\), not an asserted level for arbitrary moduli. Use the R80 exact small-prime indicator and its unsigned expansion error before removing slack. Thus all four R76c discounts are charged to a single upper function with the stated cutoff. For V the direct balanced two-prime version of R76c suffices.

For S the true smaller prime u lies strictly within the medium range and supplies the SW axis, with the second prime a single true coefficient. The R76c modulus placement above applies. Some labels can now exceed that smaller input. As in [R82c §2](../../round82/lead/band.md), actual progressions are reduced at every odd modulus d; after recombination the omitted principal terms per input n satisfy
\[
 \sum_{d\le X,\ (d,n)>1}\tau(d)^C/\phi(d)
       \ll (\log X)^{C'}\sum_{r\mid n,\ r\ {\rm prime}}1/r
       \ll(\log X)^{C'}X^{-.161}.
\]
The same reasoning applies for the extra opposed label below. This error is negligible even in H units. We use K as upper price for S **before** a new disjoint subtraction.

## 2. A real surviving band beyond .2

On the opposed argument \(n+h\), start with a price for \(Y_{.2}\). Subtract selected disjoint cases whose **actual least** prime has exponent \(.2<v\le5/24\). These are not prime hits. Using a lower estimate here is allowed by the survivor identity, not by subtracting two upper bounds. The formulas follow [R82c (3)](../../round82/lead/band.md) with a new first limit. Take u to be a genuine axis on the input n:

| input axis u | occupied slot | residual level \(\rho\) |
|---|---:|---|
| \(.161<u\le.170\) on S | 3 | \(\min(1-u-2v,.4+.6u-.4v)\) |
| \(.206<u<.225\) smallest in \(G_a,E_a\), with \(v<u\) | 1 | \(.625-u\) |

Retain only \(\rho>2v\). For slot 3 use capacities \(u,\rho-u,v\), and for slot 1 use \(v,.25,.375-u\). They pass \(x_1\le u,\ 2u+x_2+2x_3\le1,\ 2u+5x_2+2x_3\le2\) respectively. Strict margins, reserve for the small sieve, and square-prefix greedy routing of the lower list into the two unoccupied slots are exactly as in R82c. The remaining genuine factors have bounded convolution multiplicity on fixed cells. The single detached prime contributes \(dv/v\), and the opposed lower sieve contributes \(2\log(\rho/v-1)/\rho\) because \(2<\rho/v<3\). Boundaries are omitted first with a common slack, and then recovered in the integral. These upper costs are applied for each sign on the same true cell.

For the triple price also admit the [R81 §2](../../round81/lead/bridge.md) choices. The R74 medium option on either of the two smaller genuine axes bounds \(Y_{.2}\): its starting upper sieve, including the [R71](../../round71/lead/three-slots.md) and [R72](../../round72/lead/fourth-slots.md) substitutions, always uses first exponent below .2. Thus one may take the **better** of K and this option then subtract the true band above .2. The [R28](../../round28/lead/triple.md) option on the second or third axis starts through .21. It is an alternative entire bound only when the least exponent exceeds .21. We do **not** add the new subtraction to that option. All comparisons are made on fixed cells; underlying upper functions need not be pointwise ordered.

## 3. Directed certificate

Run *py -3 -B round84/lead/joint.py*. It reads only the integer arrays from R72 and R74 as text and uses the exact fractions in [threshold.py](threshold.py), not the old grid programs. Let \(r=18000,\ Q=10^{15}\), use \(i/r<u\le(i+1)/r,\ (j-1)/r<v\le j/r\). Take \(t/(5r)\) as a lower level, with
\[
 t=\min(5(r-i-1-2j),2r+3i-2j)
 \quad\text{or}\quad
 t=5(5r/8-i-1)\quad(j\le i),
\]
respectively. Define \(d_i\) by summing
\[
     \left\lfloor\frac{20rQ(t-10j)}{j t^2}\right\rfloor\qquad
     (.2r<j\le5r/24,\ t>10j).
\]
This uses the first positive term of \(2\operatorname{atanh}((t-10j)/t)\), monotonicity of the lower price in the indicated range, and harmonic width at least \(1/j\). On S the integrated discount is at least \(\sum_i d_i r/(Q(i+1)(r-i))>.00056042430\). For \(E_a\), using just the slice with smallest exponent between .206 and .21 gives discount at least
\((m_4(a)-m_4(.21))\min_i d_i/Q>.00001628421\), with the minimum over that slice.

For the triple, use the identical ordered triangles and upper harmonic denominators of R81 restricted to least \(x>.206\). If the three axis intervals have lower indices \(i,l,k-2\) and \(k=r-i-l\), use \(l\ge i+2,\ l+1\le k-2\). In Q units let M be the best nonnegative R74 discount relative to K and A the best nonnegative R28 discount relative to K, with A=0 when \(i<.21r\). With \(d_i=0\) outside the stated range, the saving is
\(\lfloor r\max(M+d_i,A)/((i+1)(l+1)k)\rfloor\). The integer sums below are relative to K; the new term on the first strip improves this mesh by \(362940923827/Q\) **already included**.

| least true exponent | sum in Q units |
|---|---:|
| \((.206,.265]\) | 1560526552499 |
| above .265 | 1059978160277 |

Use the R84a directed simplex calculation at each endpoint. The four caps needed, in the order S, V, D and \(G_{.265}\), are respectively below .210835524696, .520040906566, .902658617 and .315193624. In particular
\[
 [D,P]_h\ \le\ K\{m_3(a)-g+m_4(a)\}
 -1560526552499/Q-\text{four-prime discount}+o(1).
\]
Combining the unrounded bounds with \(\liminf[Y_a,P]_h>2.2213793660250\) from R84a in the lower direction of (2), and K in the upper direction, proves (1).

## 4. What is and is not excluded

The lower estimate and the cap on Z give
\[
           \liminf(R+\tfrac32B)>.7143990529 .
\]
Thus the **unproved sufficient** condition \(\liminf R\le .71439\) would imply \(\limsup B>.000006\). This modestly relaxes the .71307 condition on the **same** residual; it is not a demonstration of actual cancellation.

Equation (2) also gives, in either orientation,
\[
 4.823241103<\liminf(R-4R_T+5.5B)
 \le\limsup(R-4R_T+5.5B)<6.150973902.
\]
If \(B\to0\) along a sequence, the limiting values of \(R_T\) lie in \((-1.027210513,-.987811309)\). If in addition \(R\le.80+o(1)\) there, then \(\liminf Z>.143991729\), hence \(\limsup R_T<-1.00581027\). These are restrictions on **joint** limits. They do not permit mixing subsequences from two separate liminf assertions.

There is no independent positive floor on Z from this ledger. In [R81's nonnegative abstract table](../../round81/lead/parity-ledger.md), every odd-odd term vanishes, so \(B=Z=0\). Each even layer against P has twice its ordinary mass. Thus the analogous residual after subtracting the same major term is \(R^*=2+m_{f'}=1.7873645101\ldots\); this is compatible with all the one-sided prices here, including the new band subtractions. The table concerns only the transferred factor-list first moments and positivity, not a coherent assignment of Fourier coefficients or an example on consecutive integers. Beating that obstruction requires additional joint information. No strictly positive lower bound for B has been obtained.
