# A denominator for two parity questions without a prescribed prime

**Paper lower bound. The two parity estimates are open.** No prime condition is imposed on either member of this sample. This replaces the .245 cut in the unit case of [the auxiliary estimate](E-correction.md), and uses **different prices on the two cross terms**. It is not the bound on the one-prime-neighbour sample.

## 1. Observables

Keep the smooth nonnegative V of integral one, \(H=S X/\log^2X\), the ordered bracket \([A,B]\) and the single-axis mass \(m_X(A)\) of [E-correction §1](E-correction.md). Put
\[
 a=.132,\qquad h=.265,\quad T=1_{P^->X^a},\qquad Y=1_{P^->X^h}.
\]
In range, \(Y=P+F+G_3\), respectively the prime, two-factor and three-factor classes of Y, counting with multiplicity. Indeed \(4h>1\). We prove
\[
 \liminf [Y,Y]>2.61317,\qquad
 \limsup \max([Y,G_3],[G_3,Y])<.325032 .                              \tag{1}
\]
For integers \(j\) with \(Y(j)Y(j+2)=1\), call an edge equal if \(\Omega(j),\Omega(j+2)\) have the same parity. Count each edge with weight \(V(j/X)\). Let A be the fraction of equal edges and B the fraction of **odd endpoints**, counting both endpoints of every edge, so their respective denominators are \(H[Y,Y]\) and \(2H[Y,Y]\). The first part of (1) makes them well-defined for all sufficiently large X. We show that
\[
              \limsup A\ge\tfrac12,\qquad \liminf B\ge\tfrac12          \tag{2}
\]
for the same V would suffice to prove infinitely many twin primes. Neither assertion in (2) is proved here.

## 2. Signed comparison at the new outer cutoff

Write k for the number of distinct prime divisors of exponent in \((a,h]\), and use
\[
       K=T(1-k),\quad E=T(k-1)_+,\quad Y=K+E,\quad e=\lim m_X(E).
\]
The last row of [the unit-price calculation](../../round21/correlation/unit-price.md), **not** the first row, supplies the upper polynomial W for K, with
\[
        \limsup m_X(W)\le g=1.723964,\qquad e<e_*=.828563,
\]
in the successive parameter limits for W. In particular \(D=W-K\ge0\). Its inputs include K and W themselves by the [CI transfer](../../round20/sieve/CI-folded.md) as used in E-correction §4. To check the changed endpoint: on the single detached mark the residual level satisfies \(\min((1-v)/2,1-5v/2)\ge.3375>1/3\), and \(2a=.264<.3375\). The first residual square on a negative tail fits, the subsequent squares follow from even cubes, and the available margin over \(1/3\) permits all the old medium axes. The required strict slacks can be chosen small compared with this margin. All later modified subbranches have detached exponent strictly between .2 and \(4/15\) on their compact cells, unchanged total level at most \(5/8\), and cutoff on later labels at most a. The signed weight on rough input boxes is still a bounded function of fixed ordered monomial cuts, with bounded lengths at each fixed presieve exponent. The grouped small-axis, two-long-axis and absolute presieve discrepancy arguments therefore apply unchanged. No claim of uniformity for arbitrary large-modulus coefficients is needed.

In the identity
\[
 [Y,Y]=2g_X m_X(K)-g_X^2+[D,D]+[E,Y]+[K,E]+\mathrm{err},\qquad
                 g_X=m_X(W),                                        \tag{3}
\]
the comparison for \([K,K]\) is exactly the one in E-correction §4. The remaining expansion is \([Y,Y]-[K,K]=[E,Y]+[K,E]\), not two copies of the all-mark estimate. The transfer error vanishes in the successive limits of CI. Also
\[
 m_X(K)\longrightarrow 1+c_2+c_3-e,\qquad
 c_2=\log((1-h)/h),\quad c_3=\int_1^{1/h-2}\frac{\log t}{1+t}\,dt
\]
by the prime-product integration of [R6 §3](../../round06/lead/rough-parity-gate.md) or [the preceding two-band calculation](../batch03/arithmetic-targets.md). The smooth weight has mass one. Since \(m_X(K)\le g_X\) at each fixed auxiliary choice, the quadratic in (3) can be bounded below by substituting the upper cap g in the limits, just as in E-correction.

## 3. All marks versus the unique least mark

On the E input choose a true mark as SW coordinate. Its exponent lies in \([.132,.265]\) up to dyadic error. For lowering T, [the sharp slot criterion](negative-cutoff.md) permits level .6: \(a/\lambda_0<2/15\) for fixed \(\lambda_0<1\) sufficiently near one, and all these input axes are in the good range. The signed transfer and the lower bound on \(sf(s)\) for \(s>4\) there give in either orientation
\[
             \liminf [E,T]\ \ge\ e L_0,\qquad
                        L_0=\tfrac{10}{3}\log(.6/a-1).
\]
For the mark prices put \(x(v)=\min((1-v)/2,1-5v/2)\). For any prime q of exponent \(a<v\le h\) marked on the opposite endpoint n we have two different tests:
\[
 \begin{array}{ll}
 K=T-\displaystyle\sum_{q\mid n}1_{\{P^-(n/q)>X^a\}},&
 Y=T-\displaystyle\sum_{q\mid n}1_{\{P^-(n/q)\ge q\}}.
 \end{array}                                                       \tag{4}
\]
Only marks in that band occur in the sums. The second equality holds because every survivor of T failing Y has exactly one **least** prime, and this prime is a mark. The weak inequality on the quotient retains repeated copies of q. The first equality counts all distinct marks on T.

In both cases place q in slot two and use the detached upper argument of [E-correction §3](E-correction.md). The first quotient uses level \(\min(3a,x(v))\) at cutoff a, giving sieve ratio in \((2,3]\). The second uses level \(l(v)=\min(3v,x(v))\) at cutoff \(\min(v,l(v)/2)\), giving ratio in \([2,3]\). Take slightly lower cutoff where needed for a strict upper comparison at q. More precisely on a fixed cell \((v_0,v_1]\) with lower level envelope \(l_0\) reduced by slack, use cutoff \(\min(v_0,l_0/2)\). Its survival test on the quotient contains every required input. For the least price choose the envelope \(\min(3v_0,x(v_1))\) before subtracting slack. The unmarked residual levels are all strictly above \(1/3\) in the limit. As in E-correction, odd upper-tail prefixes imply square tests, \(2l+v\le1,\ 2l+5v\le2\), the input axis is smaller than the residual level, and coprimality errors are negligible. The small-presieve limit is taken at fixed cells before removing slack and refining. The upper multiplier is \(2/l\) at residual level l.

Consequently
\[
 \liminf[K,E]\ge (L_0-U)e,\qquad \liminf[E,Y]\ge(L_0-U_*)e,
\quad U=\int_a^h\frac{2\,dv}{v\min(3a,x(v))},\quad
 U_*=\int_a^h\frac{2\,dv}{v\min(3v,x(v))}.
\]
The first switch is at \(t=1-6a=.208\) for U but at \(1/7\) for \(U_*\). Both then switch at .25. With \(b=(3h/2)/(1-5h/2)\) these become
\[
 U=\frac{2}{3a}\log(t/a)+4\log\frac{1-t}{3t}+2\log b,
 \quad
 U_*=\tfrac23(1/a-7)+4\log2+2\log b .
\]
Replacing the least price by another copy of U would lose the needed margin for the clean half thresholds below.

## 4. Absolute lower bound and triple loss

Use \(\rho=2L_0-U-U_*>1.37653\). Dropping \([D,D]\) in (3) and using \(2g-\rho>0\) gives
\[
 \liminf[Y,Y]\ \ge\ 2g(1+c_2+c_3)-g^2-(2g-\rho)e_*
 >2.61317 .
\]
This is not based on independence or on positivity of an indefinite signed form. For the other half of (1), the true triple input has a least-factor SW axis in \([h,1/3+o(1)]\). The unaltered .6 **upper** Rosser test through .2, with the usual small reductions of the level and cutoff, majorizes the opposite Y. Its limiting coefficient is \(10/3\) by the upper profile at ratio 3, with both signs of the shift as in [R6 §3](../../round06/lead/rough-parity-gate.md) and [R21 §2](../../round21/correlation/e-mass.md). Thus each orientation costs at most \(10c_3/3<.325032\). The directed arithmetic uses the certified g and \(e_*\) above as inputs; it does not regenerate those two analytic constants.

## 5. Two measurements, one implication

If the four normalized edge fractions are \(o o,o e,e o,e e\) by endpoint parities, then
\[
        A=oo+ee,\quad 2B=2oo+oe+eo,\quad
        oo=(A+2B-1)/2 .
\]
Both orientations are included in B even if V is not symmetric. By (2) there is an unbounded subsequence with \(oo\ge1/4-o(1)\). Each odd endpoint is prime or a genuine triple. Removing edges having a triple at one or both ends costs at most the two terms of (1); double removal is harmless for a lower bound. Thus on that subsequence
\[
       b_X\ge 2.61317/4-2(.325032)-o(1)>.00322
\]
eventually. This implication is conditional. The actual signed observable underlying A is \([Y\lambda,Y\lambda]\), a two-bit correlation of \(\lambda(n)=(-1)^{\Omega(n)}\); the one for B is \(([Y,Y\lambda]+[Y\lambda,Y])/2\). Although both use the same rough edges, controlling one does not algebraically force the other. The [two research cards](arithmetic-targets.md) must retain the same V, cutoffs and H units.

## 6. Relaxed version for the two local questions

One may replace the plain upper polynomial in §4 by [R20 Test A](../../round20/correlation/fourth.md), without changing the .265 input. It still majorizes Y: on Y no eligible prime through .2 occurs, and all its signed replacements preserve the upper comparison. On \(G_3\), take the least prime (exponent at most \(1/3+o(1)\), at least .265) as a true SW axis on each ordered box. The level and placement argument therefore applies with room after fixing each strict cell, including the nonadjacent fourth choices. The endpoint and principal coprimality losses are as in the [reverse unit estimate](../../round21/correlation/unit-price.md) §2. We use **no** gain attached only to a particular output class: Test A covers every tested neighbour surviving through .2. Consequently each of the two triple costs is at most
\[
          (10/3-.06501144)c_3<.318693 .
\]
With this *replacement*, it would suffice to prove \(\limsup A\ge .496\) and \(\liminf B\ge .496\) for the same V. The joint odd fraction on the resulting subsequence is at least \(.244-o(1)\), giving \(b_X>.000227\) eventually there. The two half thresholds instead give \(b_X>.01590\). These are conditional numbers; the directed replay checks both. The cards below use the relaxed version.
