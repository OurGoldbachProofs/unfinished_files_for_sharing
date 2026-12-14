# A positive second branch with a fixed outside least-prime mark

**Local addendum to the same tool, not another task ID.** Use [least-band §§1–2](least-band.md) and [R95a §§1–2](../../round95/lead/overlap.md) for the normalization, each direction separately. We lower the **shared** reverse price in x on the original integers. This improves an unchanged sufficient test and permits a second test with fewer three-prime terms. Neither test is verified on the primes.

## 1. What the new receipt buys

Set \(b=.206,\ c=71/321,\ \alpha=.568,\ K=3.243310\). Retain \(B,V_j,F,H\) of least-band §1 and put
\[
 Z_a=V_2-\alpha V_2((a,c])+V_3((0,a]).
\]
Using [LD30 (1)](../../round95/long-divisors/pairs.md) and **only the high-band bills** of [R95a §4](../../round95/lead/overlap.md), we obtain
\[
\begin{array}{c|rr}
\text{lower bound on liminf} & \text{either sign} &h=-2\text{ with R93r-A}\\\hline
 B+W,\quad B+W_\diamond &2.77960558&2.77988261\\
 B+W_*                  &2.75145413&2.75173116\\
 B+Z_{.163}              &2.64237512&2.64265215
\end{array}                                                     \tag{1}
\]
All bounds are strict. The first two rows have the **same** tests as R95a (1)–(2), not an additional subtraction on top of this paper's third row. In detail, \(W=V_2-V_2((.182,b])+V_3((0,.182])\), \(W_*=W-\alpha V_2((b,c])\), and \(W_\diamond\) uses the original 274 positive-part debits. Our improvement to either of those rows at an unchanged total budget is \(>.0024687369\); the separate increment \(3.82100113-3.79095\) comes from LD30, not from this addendum. The third row pays **all** triples above .163 and only a fraction of the two-prime weight from .163 to c.

For a fallback using just the earlier total budget [LD13 (4)](../../round90/long-divisors/prices.md), the last row with \(Z_{.169}\) instead gives \(2.67862215,\ 2.67889918\), respectively. This row replaces the last row, not any of its summands.

## 2. A replacement in the joint upper bound

Work throughout \(.163<x\le b\), with \(x=\log_X p\) for the least prime p of the target product. On this compact band the product-box bounds of least-band (3) still hold: x is a genuine medium prime axis, the same opposite test works, and a shared large factor costs \(O(L^{C'}X^{-.163+o(1)})\) after recombination. In particular \(\mu_3\le K\,d\xi\,dt,\ \mu_2\le K\,d\xi\) where \(d\xi=dx/(x(1-x))\) and \(t=\log(z/y)\) on an ordered triple. The extra construction below concerns **not** those boxes but the reverse inequality on \(\mu_2+\pi_*\mu_3\). No transfer of the higher-row discount from R95a below b is used.

As in least-band §2, start with the true prime at \(n+h\), mark \(p\mid n\), and sieve the quotient. Write
\[
 d=(1-x)/2,\quad D=x+d,\quad \theta(u)=\min((1+u)/2,1-3u/2).
\]
Sieve only to \(d/3\), approached from below at level approaching d. This is strictly below x. Every required hit is covered when its actual least prime is marked. Other marked rows, possibly repeated on one integer, are harmless with a nonnegative upper bound. As before the base upper coefficient per \(dx/x\) is \(2/d\), by continuity at level/cutoff 3. Use the same tiny presieve and strictly descending distinct eligible primes of the quotient up to this cutoff.

At each positive second position label the exponents of the two selected primes \(v>w\); put \(b_0=d-v-w>w\). The tail at the original level is the **upper** Rosser sum with cutoff w at level \(b_0\) in the limit. Indeed every first label passes the odd cube test since \(3v<d\); the second is free, and the later odd tests start again at the first label of the tail. For every number with k eligible prime divisors counted distinctly the exact indicator is
\[
  1_{k=0}=1-k+
     \sum_{v>w\ \text{eligible divisors}}1_{\text{no eligible divisor below }w}.
\]
The last sum counts \(k-1\) when \(k>0\). These labels need not be consecutive. Each indicator can independently be majorized by any legal upper tail. Thus changing the tail at this position does not require pointwise monotonicity of Rosser polynomials; the entire large upper bracket stays nonnegative, also after multiplication by the small upper presieve.

For each of the two choices
\[
 (\text{slot-2 mass }u,\ \text{remaining label }e)=(v+w,x),\ (x+w,v)
\]
offer \(D'=\theta(u)\) only if
\[
 D'>D,\qquad s=D'-u>1/3,\qquad s>2e.                         \tag{2}
\]
Choose the better **one** if available. We may take the new upper tail level
\[
 b_*=\min(3w,D'-x-v-w).
\]
Do so only when \(b_*>b_0\), otherwise keep the original term. The three-mark sum in this formula always includes p. The cutoff is still w. Both levels used in any actual change are therefore between w and \(3w\).

Here is the distribution check using the inputs in [R76c §2](../../round76/correlation/cap.md), [CI §3](../../round20/sieve/CI-folded.md), [R27 §3](../../round27/correlation/axis-lower.md).

* The old lists have p in slot 2. The entire upper suffix through \(d/3\) has the square-prefix property at d. The new lists put the two labels in (2) in slot 2. In the other two slots, e fits the first square test by (2), and the upper tail after e satisfies the remaining square tests because \(b_*\le s-e\). The tail primes are smaller than w, so grouping \(x+w\) need not impose any fictitious primality on their product or any slot order against v. The actual ordered reconstruction has bounded multiplicity and comparisons can be separated on fixed cells. At fixed presieve cutoff each list has bounded length.
* For a medium HB3 axis of exponent \(2\sigma\le\rho\le 1/3+\sigma\), first take compact strictly admissible subcells. The two free slots have capacities \(\rho-\sigma,s-\rho-49\sigma\) after shrinking the large levels with slack. Both are nonnegative. The square tests at the reduced total allow greedy packing: failure of both bins on an item would contradict the corresponding square test. The two distribution constraints are \(2s+u\le1,\ 2s+5u\le2\); the same reserve absorbs the small factor of exponent at most \(\sigma/10\) on the first slot. If the attained level is trimmed to \(3w\), one may keep the same slot capacities. Without a medium axis the total exponent is at most \(5/8\) before slack, as required by the one-/two-long-axis estimates. The old level satisfies these tests with \(s=d,u=x\) and \(D\le.603\). Order restrictions, signs, sharp endpoints and removal of margins are as for least-band. In particular the inequalities \(s>1/3,\ s>2e\) are imposed separately, even below \(x=1/6\).
* The ordered first-failure evaluation of [R16](../../round16/lead/folded-upper.md) and [R15 §3](../../round15/lead/two-mark-gate.md) gives the **actual principal upper-polynomial means** \(2/b_0,2/b_*\) on the changed terms, not merely two unrelated upper bounds on the target count. For the upper sieve \(s'F(s')=2e^\gamma\) through \(s'=3\) (also for \(1<s'<2\)). Use the exact small-prime density and its upper approximation before discarding the small cutoff. The three marked primes give \(dx\,dv\,dw/(xvw)\) in the limiting principal sum, by their distinct odd local factors \(1/(p_i-1)\). Every change uses \(w\ge.025\). Hold the mesh fixed, approach its open cells from inside, take X large first, and then remove the small presieve error, distribution slack and cell-edge losses as in the cited arguments. The base calculation can use the full list and the selected old terms with the same cuts. All equalities at the level/cutoff endpoints are interpreted by continuity.

Consequently, writing zero for the following integrand on any unselected cell, we may replace \(4\,d\xi\) in the joint bound of least-band by
\[
 4\,d\xi-\frac{dx}{x}\int\!\!\int
             2(1/b_0-1/b_*)_+\,\frac{dv\,dw}{vw}.                       \tag{3}
\]
This is an integrated bound against fixed nonnegative continuous charges or fixed subintervals, not an individual-prime bound.

## 3. Which weights receive the refund

Write \(G_a\) for the subtracted part of (3) on \(a<x\le b\) against \(\alpha D_2=4\alpha x(1-x)\), where \(D_2,D_3\) are the actual weights in least-band (2). For the old band \(a=.182\) leave the old shadow \(\lambda=D_3(x,r_0)\), \(r_0=4/K-1\), unchanged. It satisfies
\[
 \frac{\lambda}{D_2}\ \ge\
 1-\frac{b}{2(1-b)}-\frac{(1-a)r_0^2}{8a}>.83
\]
by the first band calculation and \(\tanh(r_0/2)\le r_0/2\). Thus decrease .374572497 by at least \(.83G_{.182}/\alpha\). This needs no reoptimization of the excess part of least-band (4).

For \(a=.163,.169\) instead take the common shadow \(\lambda=\alpha D_2\) and charge only the triple excess. Put \(r=\log((2-\alpha)/\alpha)\). The threshold \(r\) is less than \(\log((1-2x)/x)\) and greater than \(-\log(1-2x)\) everywhere on this band. Exactly as in [R95a (4)–(5)](../../round95/lead/overlap.md), \(D_3(x,r)=\lambda\); removing the excess tail gives
\[
 \limsup\{\alpha V_2((a,b])+V_3((a,b])\}
 \le K\big(M(a)-M(b)\big)+4\alpha(b-a)(4-Kr)
 -8K\int_a^b\log\frac{2(1-2x)}{(2-\alpha)(1-x)}\,dx-G_a.           \tag{4}
\]
Here \(M\) is the ordinary weighted triple mass from LD13, and K is the **larger** conservative coefficient of this note. The charge (4) is in place of the entire old .182-to-b bill, not a further discount on top of it.

## 4. Integer receipt and use of high-band inputs

Run `py -3 -B fractional_check.py` here with NumPy. For \(R=3000,\ i,j,k\) the lower indices of the x,v,w cells respectively, use \(j>k\ge R/40,\ 6(j+1)<R-i-1\). For the two slot-2 choices write \(U=j+k,i+k\) and \(E=i,j\), respectively, in units \(1/R\). In units \(1/(2R)\) take
\[
 P=\min(R+U,2R-3(U+2)),\quad
 P>R+i+1,\quad P>2(U+2)+4(E+1),\quad 3P>6(U+2)+2R.
\]
Keep the largest accepted P per cell. Set \(B_0=R-i-2j-2k\) and \(V=\min(P-2(i+j+k+3),6k)\). These bound \(2R b_0\) from above and \(2R b_*\) from below. The directed lower debit for \(G_a\) is
\[
 \frac{4\alpha(R-i-1)}{R^2(j+1)(k+1)}
 \,\frac{4R(V-B_0)_+}{B_0V}.
\]
Floor the second fraction at \(10^{-9}\), then its quotient by \((j+1)(k+1)\) at \(10^{-16}\). The first scaled numerator is below \(4R^2 10^9\) in these cells, the first quotient below \(16\cdot10^9\) since \(B_0\ge R/4\), and the sum for fixed i below \((.14R)^2\,16\cdot10^{16}/(R/40)^2<5.02\cdot10^{18}\). The remaining sum uses Python integers. The program also checks the primitive in R95a §4 via the directed log routine of R84, and imports the LD13 rational mass enclosure. Its printed decimals are diagnostic; inequalities use fractions.

| least cutoff a | positive cells | \(G_a>\) | price (4) below |
|---|---:|---:|---:|
| .182 | 483,613 | .00168944890 | use old shadow, saving \(>.0024687369\) |
| .169 | 1,109,840 | .0053444799 | .414884612 |
| .163 | 1,411,190 | .0075581545 | .481182771 |

The high band \(x>b\) takes **only** R95a §4. For the either/minus columns respectively, charge .669291785/.669014752 for the triples alone, with the same rates for the adaptive high-band correction by R95a (2), or charge .697443233/.697166200 including \(\alpha V_2((b,c])\). In the first two rows of (1) the difference of these rounded charges is .028151448. The tiny .15-source increment of least-band §4 is already subsumed in R95a and is not added. These charges and the relevant middle bill subtracted from LD30 (or LD13 for the fallback) give (1).

For scale, the ordinary value of \(Z_a\) is \(2+4\log2-\pi^2/6-M(a)-4\alpha(c-a)\). It lies in (2.64136960,2.64136963) for .163, in (2.67730048,2.67730050) for .169. Both quoted either-sign tests would be **below** this ordinary comparison without (3), and exceed it by over .001 with it. These comparisons are not estimates on the prime sample. The LD12 odd-layer-zero stress profile still gives \(B=0,\ Z_{.163}=4-8\alpha(c-.163)>3.73\). A liminf of the corresponding remainder no greater than the stated threshold would suffice for \(\limsup B>0\), but is **open**. Do not add gains from another joint sieve on the same marked rows.
