# FR application · Real two- and four-label payments

**Paper note, conditional only on the same distribution inputs as R27–28.** This is a lower estimate for parts of the [batch 05 measurements](../batch05/arithmetic-targets.md). No estimate for two primes is asserted. We retain the same \(X,V,H,[\, ,\,],P,T,C,E,F,L,Z\) and write \(L=L_2+L_4\) for the two allowed chain lengths, \(\mathcal P=[P,F]+[F,P]\). In particular L is a **count**, not a log. Use \(m(A)\) for ordinary limiting mass in that note. In either orientation we obtain
\[
 \begin{split}
 \liminf [C,L]&>.00840417, \qquad \liminf[L,L]>.00218201,\\
 \liminf [E,L]&>.00030104,\qquad
 \liminf\big([Z,Z]-[C,C]\big)>.00894967.                              \tag{1}
 \end{split}
\]
The last bound may be used only with a bound on \([C,C]\), **not added** to a lower bound on the whole of ZZ. Instead, by *replacing* the \(E,L_2\) payment in [R28, (2)–(3)](../../round28/repository/zz-floor.md),
\[
 \liminf([Z,Z]-[P,P])>2.21603,\qquad
 \liminf([Z,Z]+\mathcal P/2-[P,P])>2.44950.                           \tag{2}
\]
These are alternative comparisons. Neither reaches the required lower price.

## 1. Common residual sieve

An output witness is a mark of exponent q in \((.144,.272]\) and lower prime factors of descending exponents \(.144\ge r_1>\dots>r_j=r>.01\) for \(j=2,4\), satisfying the actual failure and preceding strict test from ZZ. The last factor must be the least prime, so **sieve out precisely factors below r**, not through the first mark. Count each labelled choice once even when the integer admits other choices. The input is a nonnegative genuine product box with fixed positive factor cutoffs. Only fixed finite sums and interval or polyhedral restrictions are used. An exponent throughout is to base X.

Let \(M=q+\sum r_i\). For a cell, suppose the indicated labels and a remaining negative Rosser list through r pass the three-slot transfer at limiting total level d with \(D=d-M>2r\). For clarity, the first square is valid by \(2r<D\); every other square-prefix test follows from the even cubic and descent. With the same H normalization as [R28 §3](../../round28/repository/zz-floor.md), a lower price per unit of ordinary input mass per \(dq/q\prod dr_i/r_i\) is
\[
   \frac2D\log((D-r)/r)\ \ge\ \frac{4(D-2r)}{D^2}.                    \tag{3}
\]
The log price is exact in linear-sieve normalization for \(2<D/r\le4\), and remains a lower bound for larger ratios since \(sF_{\rm lin}(s)\ge2e^\gamma\) for \(s\ge1\), by the defining differential equations. Integrate \((sf_{\rm lin}(s))'=F_{\rm lin}(s-1)\) from 2. The rational lower price follows from the first positive odd term with argument \((D-2r)/D\). The factors \(1/(p-1)\) on labelled primes are equivalent to the harmonic weights with vanishing error on these fixed power ranges.

Use [R27 §§2–3](../../round27/correlation/axis-lower.md), [CI §3](../../round20/sieve/CI-folded.md) and the **same** three bounds from Pascadi v2 Prop. 4.4 (4.15): if u is the input Siegel–Walfisz axis and \(x',y',z'\) the full output slots, we require
\[
           x'\le u,\quad 2u+y'+2z'\le1,\quad 2u+5y'+2z'\le2           \tag{4}
\]
with a fixed margin before the estimate. All displayed levels are limits. On strict interior cells shrink the level, reserve first-slot room for the small presieve and take sufficiently fine prime boxes; full details for the moving split are in §3. The strict presieve is inserted before the comparisons. The two small-presieve approximations and unsigned-list estimates of CI apply at fixed cutoff and finite number of variables. Order comparisons and label restrictions across slots use the finite box separation there. A placement can depend on dyadic size boxes, not on a discrepancy sign. At fixed cutoff there are only boundedly many factorizations per output modulus for each shape, so summing the large-list expansions has the same divisor bounds. Repeated large prime factors can be discarded at power cost; input-output collisions of odd primes are impossible at shift two and the corresponding centre adjustment is negligible. The input includes no arbitrary row coefficients. As there, first take X to infinity, then remove small-presieve errors and the fixed margins, refining and exhausting the admissible cells. Dropping a genuine positive witness cell is legal **before** lower sieving it. Both orientations use the same constants.

## 2. A detached subset, uniform on the genuine inputs

Partition the labelled exponents into a detached nonempty subset of sum y and its complement. Take
\[
  1/7<y<2/7,\qquad d=\min((1+y)/2,1-3y/2),\qquad s=d-y .
\]
Require the remaining labels \(w_i\) in descending order to satisfy \(\sum_{h<i}w_h+2w_i<s\). They may therefore prefix the residual list, since its square budget is \(D=s-\sum w_i\). For a medium axis up to \(1/3+O(\delta)\), the [R27 §3 two placements](../../round27/correlation/axis-lower.md) apply without requiring the detached subset to consist of consecutive factors. Put it in slot 2 and split the others into 1 and 3 when u is below the reduced s. Otherwise put it in slot 1 and split the others into 1 and 2; here \(s>y\) on compact interior cells and \(y>1/4\) for sufficiently small slack. Choose **one** subset per output box, regardless of input or direction. The level is at most \(5/8\).

Here the genuine inputs used are \(C,L,E\), or the related prime input P. Each distinguished L tuple has a genuine mark in \((.144,.272]\), usable as the axis, as does E. For C the one-mark part also has this property. The unmarked three-prime part has a genuine least axis up to \(1/3+o(1)\). For the unmarked semiprime part use a genuine smaller factor when possible; otherwise rough HB3 on both factors as in R27, with no medium axis leaving two long variables and short product at most \(X^{24\delta+o(1)}\); the rectangular error is \(O(X^{15/16+26\delta+o(1)})\). For P use the one-prime version. Crucially this **one output price** works for all decomposed axes. We do not pick the best lower bound separately on the signed HB3 pieces.

detached-witness.py, denominator \(N=1000\), gives in both directions
\[
 \liminf[A,L_2]\ge .00108525610\, m(A),\qquad
 \liminf[A,L_4]\ge .00278512135\, m(A).                                \tag{5}
\]
For length two 5,338 of 21,476 interior boxes pay. For length four 9,478,989 of 16,066,933 pay. The latter measurement is separate, even if an integer has qualifying witnesses of both lengths.

## 3. A genuine axis allows different placements

For length two on an original **positive** input box with a specified genuine prime of exponent u, use its location. Put the three labels into slots with sums \(x,y,z\), so \(M=x+y+z\). The following levels all require \(x<u\), the final test \(M+2r<d\), and nonnegative remaining capacities. Strict inequalities on the grid leave room for the small modulus.

* Freeze z. Take \(d=\min(1-u-z,.4+.6(u+z))\) with \(u+y+z<d\), the [original third-slot rule](../../round28/repository/zz-floor.md). The two free capacities are \(u-x,d-u-y-z\).
* Freeze y. Take \(d=\min((1+y)/2,1-3y/2)\) with \(u+y+z<d\). The free capacities in slots 1 and 3 are \(u-x,d-u-y-z\).
* Freeze x. For \(y<.25,\ u+z<.375\), take \(d=.625+x-u\). The free capacities in slots 2 and 3 are \(.25-y,.375-u-z\).

In each case (4) holds, and two-bin completion follows from the square prefixes. Both free capacities may be decreased before applying the estimate. For the third rule one uses the initial strict \(x<u\), not a fictitious assignment of weight u to the first bin.

**Movable reserve.** A further placement follows from [FR](finite-interfaces.md), with reserve h (not the arithmetic H). For
\[
  A_0=u-x,\quad B_0=2d-1-y,\quad C_0=(5d-2)/3-u-z,\quad h=(5-8d)/3
\]
the sum is \(D=d-M\). Slots for the residual list may use any split \(A_0,B_0+t,C_0+h-t\), \(0\le t\le h\), since the final second capacity lies in \([2d-1,2(1-d)/3]\). Require \(A_0,B_0,C_0>0\). The first-item test in FR is available as soon as
\[
 35d\le20+3M,\qquad
 r\le\max\{u-x,\,2(1-d)/3-y,\,1-d-u-z\}.
\]
Explicitly the middle **capacity** in the maximum is \(2(1-d)/3-y\), so the test used is
\[
  r<u-x\quad\text{or}\quad d\le\max\{1-3(y+r)/2,\,1-u-z-r\}.          \tag{6}
\]
The first inequality \(35d\le20+3M\) is \(h\ge D/4\). Use the strict first alternative or the weak second, which becomes strict upon reducing d. To see the transfer with margins, divide all large exponents and the limiting level by \(\lambda=1-100\delta\) after first reducing d by a fixed small amount; use \((u-\delta)/\lambda\) as available first capacity. The hypotheses of FR now persist by continuity on each retained box. After returning to the original scale, the last two tests are at most \(\lambda+2\delta,2\lambda+2\delta\); an extra small modulus of exponent at most \(\delta/10\) fits the first. Rounding actual dyadic boxes takes \(o(1)\). The same reduction works on compact subcells at the boundary \(r=u-x\) by the strict alternative in (6) or by omitting a null face.

placements.py compares the frozen rules. reserve.py also uses (6), **taking one level per box**, never their sum. A grid axis i means \(u\in[i/1000,(i+1)/1000]\). On the 190 cells \(144\le i<334\), respective minimum lower prices per unit input for freezing z only, using any of the three, and adding the movable reserve are
\[
       .00000563881,\qquad .00134530193,\qquad .00149263724 .
\]
For \(144\le i<272\) the last value improves to .00191567781. We use only the last two group bounds and individually labelled entries, not a lower bound over an unavailable axis.

## 4. Replay and combination

All scripts are local, Python 3 with NumPy, assertions enabled. The grid proof follows R28 §3. A cell label n represents \([n/N,(n+1)/N]\). The upper endpoint for \(q+t(q)\) is bounded by .6 before .2 and by the minimum of the upper endpoints of \((1+q)/2,1-3q/2,5/8\) thereafter. Use the lower endpoint for \(t(q)\) in the earlier length-four strict test. Select the last label strictly below the preceding one in index and high enough for the last test even at the lower cell edges. Equality of adjacent factors on a common cell face is excluded. With d in units \(1/(10N)\), use
\[
  g=d-10(\textstyle\sum n_i+2n_{\rm last}+j+3)>0,\quad
  D_+=d-10\textstyle\sum n_i .
\]
The lower numerator uses **all** upper label endpoints (j+1 labels plus two copies), the upper denominator all lower endpoints. Thus each counted cell pays at least
\[
  10^{-11}\left\lfloor\frac{40N\,10^{11}\,g}{D_+^2\prod_i(n_i+1)}\right\rfloor .
\]
All powers and integer sums are range checked before using machine integers. For the movable reserve the upper slot labels and upper u enter the admissibility tests except for strict first capacity, which uses the lower u. The reserve test uses the lower M, and the checks \(B_0,C_0>0\) use upper loads.

Run witness-sum.py after checking (5). For the two-prime part of C let i encode the smaller factor exponent. The harmonic density is \(1/(u(1-u))\) with weight \(1/2\) on \((.144,.272]\) and one on \((.272,.5]\). Take the **better** of (5) and the specified-axis price when \(i<400\), and only (5) elsewhere. On each cell use the right endpoint for a lower mass, the left for an upper. The remaining C mass is at least \(1.72318\) less the upper semiprime mass, exceeding .33840884. Its true least factor has exponent between .144 and \(1/3+o(1)\), so use .00149263724. This yields the first line of (1) with the independent length-four price in (5). On L and E the designated mark gives .00191567781 at length two; use also (5) for length four and the ordinary masses \(m(L)\ge 2(.22762)(.5608/.55)\), \(m(E)>.064041\) from [R28 §4](../../round28/repository/zz-floor.md).

The difference in (1) is \(([C,L]+[L,C])/2+[L,L]/4\). In (2) the transferred positive term was \(([E,L]+[L,E])/2\), of which R28 kept only the length-two part. Replace its old lower coefficient .00108835149 by \(.00191567781+.00278512135\) on the same positive input, giving an increment above .00023134476. No cross term is used twice. This improvement concerns a true signed-reduction **budget**, not the unresolved parity cost.
