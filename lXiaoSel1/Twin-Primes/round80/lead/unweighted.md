# R80 · An unweighted two-composite count with a product-size remainder

**Single-seat follow-up to the RCI route.** This is a paper calculation using the R78 grids and the R79 transfer. It neither estimates the remaining discrepancy with the required sign nor changes any gap program. No sampling, calibration or new sign weight is needed in the final statistic.

## 1. The expansion and the actual inputs

Use the oriented brackets, \(H,M,m_X\) (called m there), prime indicator P and \(B=[P,P]\) of [R79](../../round79/lead/calibrated.md). Thus \(B=H^{-1}\sum_{X<n\le2X}P(n)P(n+2)\) with \(H=\mathfrak S_2X/\log^2 X\). In this note fix
\[
 a=.161,\quad Y=1_{P^->X^a},\quad C=Y-P,\quad
 c=\lim m_X(C),\quad m=1+c.
\]
The actual test row C means that **no** prime up to \(X^a\) divides the integer, and **some** prime at most its square root does. There is no order restriction or multiplicity weighting. Both endpoints use the same cutoff X, including the last two possible shifted integers.

Use the literal minorant L and majorant U of §2, \(L\le Y\le U\). Set \(l=m_X(L)\), \(u=m_X(U)\); these are actual one-variable first moments. The central upper bound follows from
\[
 0\le[Y-L,U-Y]=[Y,U]-[Y,Y]-[L,U]+[L,Y].                           \tag{1}
\]
Here is the ledger **before** any use of a numerical lower or upper price. Each occurrence of \(\simeq\) incurs an arbitrarily small absolute error in the order of limits of R79.

| bracket | divisor expansion | input by true prime-factor lists | main term |
|---|---|---|---|
| \([Y,U]\) | U on the right | Y on the left | \(mu\) |
| \([L,U]\) | U on the right | the signed function L on the left | \(lu\) |
| \([L,Y]\) | L on the left | Y on the right | \(lm\) |
| \([Y,L]\) | L on the right | Y on the left | \(ml\) |
| \([L,L]\) | L on the right | the signed function L on the left | \(l^2\) |
| \([L,P],[P,L]\) | L on its indicated side | P on the other side | \(l\) |
| \([U,P],[P,U]\) | U on its indicated side | P on the other side | \(u\) |

The right expansion uses progression residue \(-2\); the left expansion uses \(+2\). In particular **no comparison with Y is made after multiplying by a signed L**. The third term of (1) must have its actual joint price, not a product of two bounds. From (1) and the separate inequality \(0\le[Y-L,Y-L]\) one now has, up to the small errors,
\[
       -(m-l)^2\le [Y,Y]-m^2\le (m-l)(u-m).                          \tag{2}
\]
In each orientation \(l\le[Y,P],[P,Y]\le u\) up to the same type of error, using the nonnegative P only. Thus the *exact* identity
\[
   [C,C]-B=[Y,Y]-[Y,P]-[P,Y]                                         \tag{3}
\]
has both an upper and a lower price. Once these are combined we use \(0\le m-l+o(1)\), \(0\le u-m+o(1)\) from the pointwise inequalities. This gives product-size error in (2), in place of simply pricing \([C,Y]\) by a separate one-sided sieve as in [R34 (1)](../../round34/lead/short.md).

## 2. Why the full ledger transfers

Take \(y=X^\eta\), \(I=1_{P^->y}\) as in [R79 §2–3](../../round79/lead/calibrated.md): first refine compact cell choices as needed, take small level slack \(\sigma\), then large K and \(\eta=\sigma/K^2\). All estimates in the ledger are in the successive limits X first, K next, then removal of slack and cell losses. Use **the same I on both sides**. A small error below has limsup tending to zero in these auxiliary limits.

* L is the first polynomial of R79 before any convex mixing, using instead the [R78 §2](../../round78/lead/transfer.md) six clipped gains through \(a=.161\). Begin at the scaled \(1/7\) cutoff of [R27 axis §2](../../round27/correlation/axis-lower.md) with the \(4/7\) lower polynomial. Subtract the marked upper terms through a. The intervening vanishing strip from scaling the initial cutoff is as in R27 §3. The second through sixth changes are the nested lower-sieve changes of R78 inside this cutoff, with the exact I multiplying the large-prime polynomial. Thus \(L\le Y\) by the least-prime recursion. There is no extra count of genuine rejected integers.
* U is I times the **unaltered** upper Rosser polynomial at level \(3/5-50\sigma\) on primes in \((y,X^a]\). It majorizes Y. Its upper support is exactly the one in [R5 §2.1](../../round05/repository/prime-support-transfer.md) and [R2](../../round02/repository/pascadi-upper.md); no marked gain or optimality claim is used on this side.

Here are the transfer checks that are needed in addition to the prime-row formulas. The order of each expansion in the table is fixed. For the true input, at fixed choices L,Y,P are bounded on the y-rough lists and determined by finitely many interval, order and prefix-product tests. For L this is a **signed** statement. Apply [CI §3](../../round20/sieve/CI-folded.md), as detailed in R79 §3: box-decompose those lists, discard repeated factors with negligible error, and use a medium SW prime or grouped small factors. The remaining cases use HB3 on at most two long prime coordinates; with no medium axis the \(5/8\) level costs \(O(X^{15/16+26\sigma+o(1)})\) by the rectangular estimate. No prime of exponent near \(1/2\) is assumed to be an admissible medium axis. At \(a=.161\) there can be **six** genuine factors in Y. Nothing in the signed-list transfer requires the three-factor restriction of R79's final application.

For the medium-axis cases \(2\sigma\le v\le1/3+\sigma\), the unaltered upper list uses the positive-support placement of R5. On L use the initial two-bin then middle-slot allocation of R27 §2 and the detached-mark or exchange placement of R27 §3. To be explicit about the differences from R79:

* The revised [pair](../../round74/lead/two-prices.md) has the same \(u+3v'<b_0\) acceptance at descending labels \(u>v'\) and \(\theta(u+v')>b_0\), \(b_0=\max(4/7,\theta(u))\), \(\theta(t)=\min((1+t)/2,1-3t/2)\). The [third](../../round73/lead/ratio-five.md) and both fourth prices change integrations, not the square-prefix routing.
* The [fifth](../../round71/correlation/fifth.md) uses its explicit \(t+g<\theta(t)\) test on the uncovered prefix, including the supplementary fourth insertion after an omission. The [sixth](../../round73/correlation/sixth.md) uses its four such tests and the first lower-tail square test \(S_6+2y'<\theta(t)\), with \(y'\) the sixth exponent. Any detached improvement has \(1/7<t<2/7\), since its total level strictly exceeds \(4/7\). Its remaining list has square prefixes at \(r(t)=\theta(t)-t\): by the displayed tests on unmarked entries, then by the current or preceding Rosser cube tests. For a supplementary fourth insertion this uses the actual old level, which is at least \(b_0\). This is exactly the input to the two placements of R27 §3; if \(v>r(t)-50\sigma\), the detached group goes in slot 1, not in the medium-axis complement. Strict cells and level reductions precede shrinking the discarded boundary strips. No assertion at the endpoint distribution level is used.

The exact I is inserted on the modulus side by the unsigned small-prime error of CI §3 on the absolute input, costing \(O(\Delta_K\eta^{-4})\) in limsup. Integer and shifted means therefore have the same normalized multiplier, after the odd-prime factors and 2 in \(\mathfrak S_2\). The sharp dyad follows by endpoint approximation at fixed choices as in R79 §3. This proves the table of equalities with errors as specified; in particular it does not rely on reversing an inequality multiplied by L or expanding two long divisor polynomials simultaneously.

## 3. Constants and the remaining question

Run unweighted.py, optionally with **--replay** for the six R78 meshes. The six numerator integers in order \(2,3,4_\mathrm{low},4_\mathrm{high},5,6\) are
\[
 57984465959438,\quad2631338749169,\quad1313326109187,\quad
 481870763535,\quad6286962019123,\quad8781689150152
\]
with denominators \(10^{15},10^{14},10^{15},10^{15},3\cdot10^{15},15\cdot10^{15}\). Writing \(\Delta\) for the sum of these six fractions, the signed first moments satisfy up to small errors
\[
 l\ge \tfrac72\log3-4\log(6a/(1-a))+\Delta>3.370104649,\qquad
 u\le\tfrac{10}3\left(1+\int_1^{.6/a-2}\frac{\log v}{1+v}\,dv\right)
       <3.62656751.
\]
The first coefficient is the actual initial main term plus lower bounds for changes of that main term; the second follows directly from the ordinary upper function for \(3<.6/a<5\), as in R34c §2. Apply the R78 mass recursion through j=6; lower bounds use left integral endpoints with the right denominator, upper bounds the reverse. Thus
\(2.4873018<c<2.487351\). With e the upper cost of \(m-l\) and v that of \(u-m\) computed from the **unrounded** rationals, we get
\[
 \boxed{\quad c^2-1.29228<\liminf([C,C]-B)
    \ \le\ \limsup([C,C]-B)<c^2-.74917.\quad}                         \tag{4}
\]
Indeed the absolute deduction on the left is \(1+2v+e^2\), on the right \(1-2e-ev\). The auxiliary errors in (2)–(3) can be sent to zero because (4) concerns only the original functions. In particular
\[
    \liminf [C,C]/c^2>.7911,\qquad
    \limsup [C,C]/c^2\ \ge .879\quad\Longrightarrow\quad
         \limsup B>.00056 .
\]
The threshold follows from \(1-2e-ev-.121c^2>.0005628\). Equivalently, if \(B=o(1)\), the limiting upper ratio is **below .87891**. The missing lower bound .879 is not obtained, and the known .7911 is not a claim about individual dyads at finite X. These ratios refer to the harmonic local normalization \(c^2H\), not percentages of all integers or of prime pairs.
