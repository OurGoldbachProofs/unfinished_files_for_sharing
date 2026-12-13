# R16 supplement · A fourth selected prime, including initially omitted terms

**Paper deduction for review.** Read [third-mark.md](third-mark.md) first. We keep precisely its certified minorant (including the [R15 baseline](../../round15/lead/two-mark-gate.md)) and compare it with a further replacement. The benefit below is incremental, not the benefit of running a parallel sieve. It strengthens the **actual total lower bound**, still not a proof of the needed upper sign estimate.

With \(T,D,B,H\) exactly as there, the bounds become
\[
          \liminf T/H>.87048,\qquad
          \liminf(D+2B)/H>.23043 .                                \tag{1}
\]
Thus **if** \(D/T\le .264\) along unbounded X, then \(B/H\ge .00031564+o(1)\) there, since \(.368\cdot .87048-.320021=.00031564\). This is a sufficient condition allowing at most 63.2% two-factor hits in the .265 rough population; its premise remains open.

## 1. Fourth-order change without double counting

Use descending logarithmic exponents \(u>v>w>h>0\) of four **selected distinct** primes; unlike the third-mark note, h denotes the exponent of the fourth one. Write \(S=u+v+w+h\). Work only inside the original strict accepted-pair region \(u+3v<B_0(u),\ u\le .265\). With \(B_0,\theta,r\) as in that note, the total limiting level \(d_3\) paid for the chosen third-prime branch before this new change is at most
\[
 b=\max\left(B_0(u),\theta(u+v),\theta(u+w),
               1_{2u+v+w<\theta(v+w)}\theta(v+w)\right).          \tag{2}
\]
This holds also on any cells omitted by the earlier certificates, where the actual old level may be lower. Refine the finite chosen regions of the earlier two notes simultaneously with this one, using their limiting decisions and shrinking the analytic slack after the large-X and presieve limits. The bound (2) is why none of the previous gain is charged again.

The third-prime term has negative sign times the upper tail. Expanding the upper tail at its first prime (the fourth selected prime overall) yields a **positive** lower tail at level exponent \(d_3-S\) if \(S+2h<d_3\). Otherwise its fourth-prime term is absent. Both choices are pointwise legal: in the identity \(1_{\text{no eligible prime}}=1-\sum_{p\ {\rm eligible}\mid j}1_{\text{none below }p}\), each indicator in the sum can be replaced by a lower polynomial or by zero to form a majorant. This also permits adding a previously omitted fourth term. The new choice preserves all earlier inequality directions even if the changed upper polynomial itself is not pointwise smaller.

Let I be one of the subsets of positions
\[
               \{1,4\},\quad \{2,3,4\},\quad
               \{1,3,4\},\quad \{1,2,4\}.
\]
Write t for the total exponent of I and \(a_1>\cdots>a_j\) for the unmarked exponents among the four. Candidate new level \(d=\theta(t)\) is used only if
\[
        d>b,\quad d>S+2h,\qquad
        t+\sum_{k<i}a_k+2a_i<d\quad(1\le i\le j).               \tag{3}
\]
These are **square** prefix conditions on the unmarked positions, not relaxed cubic tests on the new signed tail. The new fourth-prime choice is the ordinary lower sum through exponent h (strictly smaller primes), at remaining level \(d-S>2h\).

To check distribution, route the product of the marked primes as a single identified label, of exponent t. The other selected positions in decreasing order followed by the new negative Rosser tuple obey all square tests at \(r(t)=d-t\): use (3) at the already selected positions, \(2h<d-S\) at the first new position, and the preceding or current even cubic test thereafter. On fixed cells use the lower capacity \(r(t_{\max})\) less \(50\delta\), subtracting the sum of upper endpoints of the unmarked positions for the tail level. This allows exactly the slots and, if needed, the slot switch of [third-mark §2](third-mark.md), since \(d>b\ge4/7\) implies \(1/7<t<2/7\). The marked positions may be nonadjacent and number three; their product in a fixed slot has a unique assignment in descending order before Fourier separation, and bounded factorial multiplicity afterwards. The labels are not SW coefficients. The small-presieve part, no-medium cases, and separation of tests use the same [R5 transfer](../../round05/repository/prime-support-transfer.md). For the old fourth-prime terms the restriction to these cells is just an interval selection on the fourth prime in the old expansion. At the old rejection surface use a finite partition and the zero-measure boundary, or take half-integer cuts at finite X. All density comparisons below refer to the resulting limiting main terms.

## 2. Lower area

For \(y\le2h\) set \(G(y,h)=0\); otherwise put \(G(y,h)=e^{-\gamma}f(y/h)/h\). This convention encodes the **omitted** old fourth-prime terms, without assuming that a negative Rosser weight mechanically run below its lower-sieve range has mean zero. Above the cutoff, [R15 §3](../../round15/lead/two-mark-gate.md) gives the actual limiting lower-tail coefficient G. It is nondecreasing in y because \(s f'(s)=F(s-1)-f(s)\ge0\) for \(s>2\). With \(s=y/h\in(2,4]\),
\[
  \partial_y G(y,h)=\frac2{y^2}
                 \left(\frac{s}{s-1}-\log(s-1)\right).
\]
The parenthesis decreases to \(4/3-\log3>0\). Thus the gain per \(du\,dv\,dw\,dh/(uvwh)\) is at least
\[
 G(d-S,h)-G(b-S,h)
 \ge \sum_{i=1}^K 2(c_i-c_{i+1})
 \left(\frac1{\max(b-S,2h)}-\frac1{\min(d-S,s_i h)}\right)_+ ,    \tag{4}
\]
where \(K=20,\ s_i=2+2i/K,\ c_{K+1}=0\) and \(c_i\) is the parenthesis at \(s_i\) rounded down to .001 or slightly below. The weight of the four distinct ordered primes is their ordinary product harmonic measure; no order factorial appears.

## 3. Mesh certificate and verification

Run **py -3 -B fourth_check.py**. [Script](fourth_check.py) SHA-256 D15BCE85F529B305E0D5AADFD56530C49DBC1572E6064A82663FD8A69B88AE1C. This is a directed integer calculation using NumPy only for batches and exact rational denominators for the logarithm prices. The rational upper bound on \(\log(s_i-1)=2\operatorname{atanh}(i/(K+i))\) uses 18 terms and a geometric remainder.

For mesh \(1/R,\ R=1400\), write \([u,U], [v,V], [w,W], [h,H_1]\) for a box, \(S_l,S_r\) for the sums of its four lower and upper coordinates. For \(\theta\) use the min/max rules in [third-mark §4](third-mark.md). In (2) include the last option whenever it can pass, using the lower left side \(2u+v+w\) and upper right side. Take the resulting upper b, and the best lower d from the choices passing (3) at adverse endpoints. Cells not certified with strict margins are discarded. To bound each reciprocal difference in (4), take the minimum of
\[
 \begin{split}
 &\frac1{\max(b-S_l,2h)}-\frac1{d-S_l},
 \qquad\frac1{\max(b-S_l,2h)}-\frac1{s_i h},\\
 &\frac1{2H_1}-\frac1{d-S_r},
 \qquad\frac1{2H_1}-\frac1{s_i H_1}.
 \end{split}
\]
Indeed the difference before taking the positive part is a minimum of four differences. For the first two terms using \(1/(b-S)\), the minimum occurs at lower S and lower fourth coordinate: \(b>S\) by \(S<u+3v<B_0(u)\), and \(1/(b-S)-1/(d-S)\) increases in S. Clipping the first reciprocal from above by \(1/(2h)\) at the lower corner only reduces these bounds. For the last two terms using the active \(1/(2h)\) cap, the minimum is at the upper corner. The cut \(b<S_l+4h\) in real exponent units merely discards cells without positive guaranteed benefit. Divide by the upper harmonic denominator \(UVW H_1\) and multiply by the box volume. The mesh factors cancel. Costs are rounded outward, integer ranges are checked, and per-slice totals accumulate as Python integers.

The script retained 10,245,686 eligible cells (some may have zero rounded gain), giving
\[
               \text{increment}\ge1432004088461/10^{14}>.01432004.
\]
With the R15 floor \(>.80205\) and [R16 third gain](third-mark.md) \(>.05411896\), this proves (1). No extrapolation beyond the finite chosen cells is needed.
