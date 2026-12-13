# R72 · Reopening the fourth level and charging the same choice on true triples

This is a paper deduction for a fixed shift \(h=\pm2\). Keep the notation, limiting order and analytic inputs of [R71](../../round71/lead/three-slots.md), in particular the **unmodified** Pascadi v2 Prop. 4.4 for modulus slots, not a Hughes operator extension. We obtain the following strict lower bounds for \(\liminf N_\beta/H\):
\[
\begin{array}{c|ccccc}
\beta&.300&.302&.30230&.30235&.30236\\\hline
 &.0363&.00555&.00094&.00017&.000019 .
\end{array}
\]
Thus \(X<n\le2X,\ n+h\) prime, \(P^-(n)>X^\beta,\ \Omega(n)\le2\). We do not replace the last inequality by \(\Omega(n)=1\).

## 1. Directed prices for the positive tails

For \(s=x/v\), put \(U(x,v)=e^{-\gamma}F(s)/v\) as in [R20](../../round20/correlation/folded-semiprime.md). On \(1\le s\le3\), \(-\partial_x U=2/x^2\). Up to 5 the subsequent derivative is \(2c(s)/x^2\), i.e. the derivative of **minus** U, with
\[
 c(s)=1+\int_2^{s-1}\frac{\log(w-1)}w\,dw-\frac{s}{s-1}\log(s-2).
\]
This follows from the first two branches of the linear sieve delay equations. On [3,5], \(c'=\frac{s}{(s-1)^2}(\log(s-2)-(s-1)/(s-2))<0\). Use the grid \(s_i=3+i/K\), \(0\le i\le2K\), with right-endpoint thousandths slopes and zero thereafter. For an explicit lower price on the integral put \(x'=s-1\). The first two terms of the positive atanh series at \((w-2)/w\) integrate to
\[
 2\log(x'/2)+4/x'-2+
 \tfrac23(\log(x'/2)+6/x'-6/(x')^2+8/(3(x')^3)-11/6).
\]
Use lower logs here, an upper log for the term being subtracted, and take running minima after flooring. All logs use the positive series with the geometric tail as in R71. With these integer slopes \(c_i\), terminal zero \(c_{2K+1}\), a lower improvement replacing positive tail level B by D, after marks of total t with last mark v, is
\[
 2\sum_i\frac{c_i-c_{i+1}}{1000}
   \left(\frac1{B-t}-\frac1{\min(D-t,s_i v)}\right)_+ .
 \tag{1}
\]
This applies on cells with \(D>B,\ B-t>v\). As before use upper B, lower D,t,v and upper harmonic denominators. The parent and child charges are the exact limiting prices from ordered sieve expansions before applying these directed bounds.

For the two marks \(p>q,\ p<.2\), take \(B=.6,\ D=\theta(p+q),\ v=q\), as in R20. The firstprice calculation uses \(K=256\), mesh \(1/18000\), \(q\ge.05,\ p\ge.1\); its new total increment is .014699938849160. Independently rerun R71's three-mark increment at mesh \(1/6000\), still with its lower slopes and .001 input bins. The upper price refinement is **not** a level change, so the same third-level decision applies.

## 2. A fourth mark after the three-slot decisions

Work on the actual input prime-axis range \(.279\le u<.309\). For \(p>q>r>s>0,\ p<.2\) opposing marks, impose
\[
 p+q+3r<.6,\qquad n_4=p+q+r+s.
\]
Thus the third negative term is present and the fourth positive term has residual level greater than s. There is no additional cubic test at this position. Expand the actual survival indicator in the negative term before majorizing the positive child, as in [R20 fourth](../../round20/correlation/fourth.md). The third total level has the following upper enclosure B: take the maximum of .6, \(\theta(t)=\min((1+t)/2,1-1.5t)\) for any two or all three of p,q,r, \(D_3(t)=\min(1-u-t,.4+.6(u+t))\) for any singleton of p,q,r, and \(D_1(t)=.625-u+t\) for any two or three totaling \(t<u\). Cap the result by .625. This is an envelope even if earlier certified gains were only taken on some cells.

Choose a subset of marks **including s**, totaling t, and take the largest valid new level greater than B:
* In slot 2, take any subset of size at least two at \(\theta(t)\). A remaining singleton fits slot 1. If two remain, \(y>z\), require either \(y+z<u\), or \(z<\theta(t)-u-t\), or both \(2y<\theta(t)-t,\ y+2z<\theta(t)-t\). These alternatives place both in 1, put y in 1 and z in 3, or use descending square tests.
* In slot 3, take a pair or s alone at \(D_3(t)\). As in R71 the other slot capacities are u and \(D_3(t)-u-t>.2\). For a pair, one leftover fits each. For s alone require \(q+r<\max(u,D_3(t)-u-t)\), leaving the other slot for p.
* In slot 1, take two or more totaling \(t<u\), at \(D_1(t)\). A remaining singleton fits slot 2. For two leftovers \(y>z\) require either \(y+z<.25\) or \(z<.375-u\); put y in 2.

In each case the occupied group and the two residual bins use precisely the capacities and limiting-slack argument of R71 §2. The subsequent upper list passes all square-prefix tests by its odd cubic or preceding odd cubic, so it fits the two residual bins. Input axis u remains an actual prime. The strict cells allow slack for the small weight in slot 1 and finite dyadic witness losses. Ordered restrictions, as in R20, use finite separated comparisons after placement. Apply (1) with \(t=n_4,v=s\), K=32. This does not debit any old fourth increment from a different expansion.

Fourth.cs uses mesh \(1/1200\) and the 13 u bins starting at \(111/400\) with step \(1/400\); use only their intersection with the stated axis range. All exponent indices p,q,r,s are lower endpoints and separated by at least two units. The upper enclosure of \(D_1\) is obtained by reversing both endpoint pairs in Fit, so a possibly admissible group is kept whenever its **lower** endpoint is below the upper u. The Mark s loop discards cells where \(p+q+r+6s\le B\) at the adverse endpoints. This merely drops a zero in (1). The optional lower cutoff on r and one-cell gaps only discard improvements. In the prefix computation l and h count thresholds at or below the starting residual and strictly below the final residual respectively. Floors on positive reciprocals and ceilings on negative ones give directed integer lower increments, divided by the upper index products. Prefix arrays for s as small as one remain below \(10^{18}\) at R=1200; only s with \(6s>B-(p+q+r)\) enter a charge. Final additions are checked. For the third computation the R71 numerator at R=6000 is \(3.84\cdot10^{18}\), still in signed 64-bit range. For the new first computation it is \(1.8432\cdot10^{18}\) at scale \(10^{11}\) before the thousandths multiplier, with explicit code assertions.

## 3. Same-axis choice for real three-prime products and final debit

Denote the combined two-, three- and four-mark price by P(u), i.e. \(10/3\) minus the three increments, on half-millesimal cells. For real two-prime products use it directly. For **three** real primes with exponents \(x<y<z\), use the identical sieve price P(x) wherever available: the remaining two actual primes make a bounded convolution, and the smallest actual prime supplies the same SW axis as above, by [R28 §2](../../round28/lead/triple.md). On each interior cell take the best of this, R28's base \(A_0\), and R28's static tables using an axis y or z. In particular these improvements on the triple count use a maximum, not a sum. Mesh \(1/18000\) divides all x boundaries. The unused region uses \(A_0\) on its exact mass, bounded as in R28.

With lower cutoff .279, the triple gain is at least .001971948374521 over \(A_0 c_3(.279)\), leaving cost below .197246840101. The two-prime debit through .30236 is below .367109716428. Together with the unchanged R71 starting budget and .265 to .279 strip these give the table. [bounds.py](bounds.py.txt) computes the rational profiles, first increment and last two integrals; **py -3 -B bounds.py --replay** also reproduces R28's table, R71's finer run and the fourth run. Python 3, NumPy and PowerShell 7; keep assertions enabled. No revalidation of the earlier starting budget is implied.
