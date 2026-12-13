# R71 · Three choices of the occupied modulus slot on the original Chen sample

This is a paper deduction using the original, unmodified [Pascadi v2, Prop. 4.4](https://arxiv.org/html/2505.00653v2#S4) for the new step. The lower starting budget includes the older transfers cited in [R38](../../round38/lead/rough-302.md). No Hughes register modification, auxiliary gap, variable difference or extra multiplier is used here. Not a novelty or formal verification claim.

## 1. Cost and target

For either fixed \(h=\pm2\), \(H=\mathfrak S_2 X/\log^2 X\), let
\[
 N_\beta=\#\{X<n\le 2X:n+h\text{ prime},\ \Omega(n)\le2,\ P^-(n)>X^\beta\}.
\]
Then in the limit inferior \(N_\beta/H\) strictly exceeds
\[
\begin{array}{c|ccc}
 \beta&.300&.302&.30225\\\hline
 \text{bound}&.0348&.00396&.00011 .
\end{array}
\]
The same holds with a fixed nonnegative smooth weight of integral one in the open dyad. Work first with such weights and then approximate the sharp indicator from below. A surviving two-prime product is not a prime.

Use R38 §§2–3 through its divisor subtraction to \(a=.279\). This gives the full rough budget \(.886308685031935-.321932377354\), still including true triples. On the true triple part use exactly [R28 §§2–3](../../round28/lead/triple.md), now on \(x\ge a\). The discount from its old price \(A_0=10/3-.065011441946548\) is at least .001322703015559 in H units. The total triple cost is below .197896085460. There is no input from a different cutoff here: joint.py calls R28's gain(a,...) on the indicated .279 triangle.

For each actual two-prime product being subtracted at \(a<u\le\beta\), u is the exponent to base X of the **smaller real prime**. Use the ordinary mass \(du/(u(1-u))\). Sieve the opposite endpoint for primality as in [R20 Test A](../../round20/correlation/folded-semiprime.md). We keep its base \(10/3\) and two-position gain .010182458782883, and **replace its entire subsequent calculation**, including its fourth contribution. Letters p,q,r in the rest of this note are descending exponents of selected distinct prime divisors of this opposite endpoint, not the two input primes.

## 2. Lower tails after three selected divisors

Put \(S=p+q+r\), \(0<r<q<p<.2\), \(\theta(v)=\min((1+v)/2,1-3v/2)\). After the second position the old upper tail has total level \(d_2=\max(.6,\theta(p+q))\). Its term at r is negative, a lower sieve through r with residual level \(d_2-S\) if \(d_2>S+2r\), otherwise omitted. Thus the baseline for this charge, including zero, is
\[
 B=\max(d_2,S+2r).
\]
Whenever a new D exceeds B, use the negative of a lower polynomial with residual level \(D-S\), including the previously omitted terms. This is the same true survival identity, times the nonnegative small-prime majorant, as in R20 §2. Comparisons below always mean positive margins on fixed compact cells, with the earlier cutoff .2 approached from below; as usual take X to infinity before removing the margins. Different levels need not give ordered polynomials.

Use the best of these **three** families, only at a strict improvement. Write the modulus slot capacities as \(x,y,z\) in that order. For our input \(a\le u\le.309\) the limiting tests are
\[
 x\le u,\qquad 2u+y+2z\le1,\qquad 2u+5y+2z\le2 .
\]
* **Slot 2:** choose t equal to \(p+r,q+r\) or S. Use the corresponding selected primes in slot 2, \(D=\theta(t)\), capacities \(x=u,y=t,z=D-u-t\). Then \(.2<t<4/15\) and \(D-t>1/3\). The remaining selected prime if any goes directly into slot 1, since it is smaller than u. No square test for that particular prime is needed.
* **Slot 3:** take any \(v\in\{p,q,r\}\) alone there. Use
\[
 D=\min(1-u-v,.4+.6(u+v)),\quad x=u,\quad y=D-u-v,\quad z=v .
\]
Indeed \(1/3<u+v<.4\), so \(y>.2\). The other two labels fit separately, one in slot 1 and the other in slot 2.
* **Slot 1:** take any two or all three labels with sum \(t<u\) in this slot, using
\[
 D=.625-u+t,\quad x=t,\quad y=.25,\quad z=.375-u .
\]
Any singleton left goes in slot 2. This choice intentionally leaves the excess \(u-t\) unused.

In each case **only the two slots not fixed by the chosen group** receive the further lower-sieve list. The room left in those two sums to \(D-S>2r\). The first suffix prime passes a square test because its exponent is below r. All others pass by the even cubic or preceding even cubic. Thus decreasing greedy placement works: if no bin fits v the remaining combined capacity is below \(2v\), contradicting the square test.

The limiting capacities use a reduced total before applying Prop. 4.4. Reduce each nonfixed slot by a sufficiently large constant times the distribution margin, retaining all strict marked-prime and singleton margins, and reduce the suffix level accordingly. In the slot-1 case there is already strict room below u. In all cases reserve the small sieve exponent in slot 1. At least one nonfixed slot is 2 or 3, so both last inequalities acquire strict margins. Refine sufficiently for the dyadic witnesses and u variation before reducing margins. The SW factor is the genuine smaller prime in each input box. All modulus assignments use the ordered restriction and separated finite comparisons of [R2 §§2,4](../../round02/repository/pascadi-upper.md) exactly as in R20 §3. Opposite labels do not meet the input primes. No general statement about arbitrary moduli of level .625 is used.

## 3. Integer certificate

Write \(s=x/r\) for a residual level x. On \(2\le s\le4\), the limiting lower coefficient is \(G(x,r)=2\log(s-1)/x\); by monotonicity ignore gains thereafter. Its derivative in x is
\[
 \frac{2}{x^2}\{s/(s-1)-\log(s-1)\}.
\]
Use the decreasing brace's right-endpoint lower floors \(c_i/1000\) at \(s_i=2+i/32,\ 1\le i\le64,\ c_{65}=0\), checked with rational upper series for the log. Thus the gain per \(dp\,dq\,dr/(pqr)\) is bounded below by
\[
 2\sum_{i=1}^{64}\frac{c_i-c_{i+1}}{1000}
  \left(\frac1{B-S}-\frac1{\min(D-S,s_i r)}\right)_+ .
\]
As in R20 §4 this starts from the actual limiting main terms, not a difference of upper estimates.

Selector.cs uses mesh \(1/R,\ R=4000\), and u bins of width .001. In the sum use lower S and r, upper B and lower D over the entire cell. This is valid by monotonicity in each entry of the reciprocal difference. The three descending cells are disjoint with one-cell gaps; \(r\ge.04,\ r<.125\) are optional restrictions. For a threshold between the two residuals the subtracted reciprocal has denominator \(s_i r\); for larger thresholds it has denominator \(D-S\), and for smaller thresholds the summand vanishes. The prefix array sums the first of these charges. Positive reciprocals round down at \(10^{12}\), subtracted reciprocals up. Divide by the product of the three upper indices, rounding down (mesh volume cancels). At this mesh the largest common numerator is \(20\cdot32\cdot4000\cdot10^{12}\); each reciprocal is below \(26\cdot10^{12}\), and each prefix or aggregate is below \(10^{17}\). The final additions are checked.

Run **py -3 -B joint.py --replay** here with Python 3, NumPy and PowerShell 7. Without the flag only the signed-integer slope list, stored subtotals and last computation are checked. At .30225 the new total two-prime charge is below .366367415135. The remaining lower bound is \(>.00011280\). These estimates alone do not distinguish the two possibilities for the surviving n.
