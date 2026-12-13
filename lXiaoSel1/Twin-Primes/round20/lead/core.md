# R20 · The actual signed budget, and a composite-only deficit

**Scope.** The new estimates are on the original shift, without dilations. We separate an upper estimate proved here, a linear-projection obstruction, and an unproved sufficient bound. See [R19](../../round19/lead/overview.zh.md) for the calibration. None of the three numbers is the observed sign bias of primes.

## 1. Notation and unconditional upper estimate

Write \(L=\log X,\ S=2\prod_{p>2}(1-(p-1)^{-2}),\ H=SX/L^2\).
Let \(P\) denote the prime indicator. Let \(F_2,U,F_3\) denote, respectively, the two-prime products of least exponent in \((.265,.44]\), those of least exponent \(>.44\), and the three-prime products of least exponent \(>.265\). Exponents are logarithms to base X; factors are counted with multiplicity. On \(X<m\le2X+2\) write \(Y=1_{P^->X^{.265}}=P+F_2+U+F_3\) for X sufficiently large (the same identity holds at the two left neighbors). Write
\[
 [F,G]=H^{-1}\sum_{X<m\le2X}F(m)G(m+2),\qquad b_X=[P,P].
\]
We use unit interval weight here. In each of the M5 transfers below this is legitimate: interval endpoints are included among the thin product cuts, the short CRT count has error at most one, and the prime BV estimate uses two common endpoints. Alternatively smooth inner and outer approximations to the interval at fixed transition width give the result by positivity for nonnegative weights; fix the auxiliary cutoffs before decreasing that width. The same estimates apply to the reflected shift up to negligible translations of the endpoints. Put
\[
 c_2=\log(147/53),\quad q=\log(14/11),\quad c=c_2-q,\qquad
 c_3= .0975095226\ldots
\]
where \(c_3=\int_1^{1/.265-2}\log t\,dt/(1+t)\). The first moments in \(X/L\) units of \(F_2,U,F_3\) are \(c,q,c_3\). Let \(r=.26346,\ s=1-r,\ t=1+r\) and
\[
 Y_{\rm core}=s([F_2,P]-c)-t\{b_X+[F_3,P]-1-c_3\},
 \quad K=t(1+c_3)-s c_2.
\]
This is the same statistic as in R19, where the letter P was used instead for a balanced count.

The [folded-semiprime proof and integer certificate](../correlation/folded-semiprime.md) give
\[
 \limsup[F_2,P]<2.54994,\qquad
 \limsup[U,P]<.790474 .
\]
Thus directly on the original sample
\[
 \boxed{\limsup Y_{\rm core}<2.69105}.                              \tag{1}
\]
This uses \(b_X,[F_3,P]\ge0\); it gives **no cancellation** from those signs. The comparison with the prior integral over the same regions is \(2.71115\) using \(2.577236\) in place of \(2.54994\). Neither combines with a separate upper estimate of the whole rough population by subtracting upper bounds.

Writing \(T=H[Y,P]\) and \(D/H=[F_2+U-F_3-P,P]\), one has exactly
\[
 (D-rT)/H=Y_{\rm core}+s([U,P]-q)-K .
\]
Consequently \(Y_{\rm core}\le .23069+o(1)\) on an unbounded sequence **would** suffice: \(K-s(.790474-q)>.230694\). It would imply \(D/T\le r+o(1)\), and then
\(b_X\ge s(.87048)/2-.320021+o(1)>.00055+o(1)\)
by R16 and R6. The separation of the two displayed thresholds is about 2.46036. This is a separation between estimates, not a claim about the unknown actual value. The .23069 estimate remains open.

## 2. A discrepancy measured without using a twin count

Use **exactly** the fixed-parameter upper sieve polynomial A of [M5](../../community/batch03/M5-switching.md) at level .598, with the true small survival indicator of exponent .000002, and write g for its single-axis coefficient \(g_0\). It is a finite sum of fixed-dimensional integrals. By ordinary counting and the two finite brackets of M5, the limsup discrepancy from \(L X^{-1}\sum_{X<j\le2X}A(j)\) is \(<10^{-29}\). We keep g equal to the coefficient defined in M5. In particular \((2-(\log 2)^{10})/.598\le g\le 2/.598\).

Define the actual nonnegative composite weights
\[
 R(j)=A(j)1_{j\ {\rm composite}},\qquad
 W=t(A-Y)+2F_2+tU.
\]
The formula for W uses only roughness and factor counts. Indeed \(A=1\) on the support of Y by the first cube test, and A is nonnegative throughout. Both weights vanish on primes. Put
\[
 m_W=t(g-1-c_2-c_3)+2c+tq.
\]
This is the coefficient of the single W mass up to the same presieve tolerance. We claim
\[
              Y_{\rm core}=(g-1)m_W-[W,R]+\mathcal E_X,\qquad
                    \limsup|\mathcal E_X|<10^{-23}.                 \tag{2}
\]
The measured bracket uses *two composites only*. To see this, on the dyadic range one has \(R=A-P\) and \(W=tR+sF_2-tF_3\). By [R19 §5](../../round19/lead/balanced-axis.md), \([R,R]=b_X+g(g-2)\) with limsup error below \(10^{-25}\). M5 §3 gives \([F_3,A]=gc_3\) and \([F_2,A]=gc\) within its tolerances, using the same product boxes with the additional exponent cut .265 and, on \((.4,.44]\), R19. These are boundedly many disjoint cuts, and the total absolute transfer error in these formulas is below \(10^{-24}\). Insert in
\[
 [W,R]=t[R,R]+s([F_2,A]-[F_2,P])-t([F_3,A]-[F_3,P]).
\]
The result is (2), not a second source of savings. No distribution theorem on unstructured pairs of long divisors or claim of independence is involved.

For scale, \((g-1)m_W\) is increasing on the specified g interval, with bounds \(7.73043<(g-1)m_W<8.00104\). Thus we have the true lower estimate
\[
 \liminf[W,R]\ge(g-1)m_W-2.69105>5.03938.
\]
The target is a lower bound of \((g-1)m_W-.23069\), along an unbounded sequence, with a fixed numerical margin from §1. It is important not to compare endpoints corresponding to different g. The coefficient in (2) is fixed independently of the actual prime counts. This restates (1) in a purely composite statistic and **does not** close the gap.

## 3. Quantitative test against projection methods

The [R17 continuous models](../../round17/correlation/two-sided-cycles.md) agree on all full-one-side versus selected-parts statistics there, even in both directions, for any fixed exponent budget strictly below 1. In the rough region used here \(d\nu/d(P_\sigma\otimes P_\sigma)\to1-\lambda(U_1)\lambda(U_2)\) uniformly as the part cutoff tends to zero. The prime pair atom is zero, the normalized \(F_3\)-prime term tends to zero, and the \(F_2\)-prime term tends to \(2c\). Substitution in the **original** definition, not an assertion about integer data, gives
\[
 Y_{\rm core}^{\rm test}\longrightarrow s c+t(1+c_3)
                         =1.96040829\ldots .
\]
Hence linear projection data in this model class still allow a value above the target by more than 1.7297. This does not preclude estimates using actual residues, primality or additional joint information. It does give a reason to target a signed interaction, rather than simply extending the individual selected-factor distributions.

Numerical margins are checked by core_check.py.
