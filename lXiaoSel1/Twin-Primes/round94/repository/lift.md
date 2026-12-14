# R94r-A · Fourth-position reprice at the original prime input

Paper certificate, with the analytic inputs and limiting order of [R72c](../../round72/correlation/two-corners.md), [R73](../../round73/lead/ratio-five.md), R75 and [R93r-D](../../round93/repository/early.md). No Lean execution or new assertion of distribution. For each fixed \(h_0=\pm2\) separately use \(X<n\le2X,\ n+h_0\) prime, \(H=2\prod_{p>2}(1-1/(p-1)^2)X/\log^2 X\). Let \(T_a\) require \(P^-(n)>X^a\); \(N_a\) also requires \(\Omega(n)\le2\). Then the resulting lower bounds are
\[
 \liminf T_{.265}/H>.91992371437803,\qquad
 \liminf N_{.304681}/H>.00000593
 \quad (h_0=2,-2\text{ separately}),
\]
and
\[
 \liminf N_{.304734}/H>.00001171\qquad(h_0=-2\text{ only}).
\]
The last uses [the source theorem at cost .15](../../round93/repository/lean-triangle.md), not an unproved extension to the other direction. It means **p prime and p+2 prime or semiprime**, not a lower bound for the prime-prime subset.

## 1. One replacement, not a new branch

Exactly [R71c §1](../../round71/correlation/fifth.md) and R72c §1: keep \(u>v>w>h>0,\ u<.265,\ u+3v<b_0=\max(4/7,\theta(u))\), \(\theta(t)=\min((1+t)/2,1-1.5t)\), \(S=u+v+w+h\). At the old upper envelope
\[
 B_3=\max\{b_0,\theta(u+v),\theta(u+w),\theta(v+w)[2u+v+w<\theta(v+w)]\}
\]
consider the offers \(D_*=\theta(t)\) satisfying \(t+g<\theta(t)\), with
\[
 (t,g)=(u+h,\max(2v,v+2w)),(v+w+h,2u),(u+w+h,2v),(u+v+h,2w).
\]
Only the positive part of the lower-profile difference above \(A=\max(B_3-S,2h)\) counts. Indeed the old fourth profile is zero when its level gives residual at most \(2h\); otherwise its level is at most \(B_3\). Choose the best legal offer or do nothing as in R72c. Thus \(G(D_*-S,h)-G(A,h)\) with negative values replaced by zero is a lower bound for the pointwise best **limiting gain**. We have not required \(D_*>B_3\) everywhere on a box; where it fails the retained actual gain is nonnegative. Refinements along the strict boundaries are taken before removing the margins. No pointwise comparison between different polynomials is used.

We replace **both** historical fourth entries .018552215675486 (R72c) and .001405067302318 (R73). All choices remain below \(B_4=\max(B_3,C_4)\) with \(C_4\) the maximum offer, so there is no new charge on R74c/R75c or the deeper positions. The small extra [R93r-D §3](../../round93/repository/early.md) begins at \(B_4\) and is unchanged, not newly charged here. We do not alter a fourth term of the opposite-axis upper sieve.

## 2. The corner of a maximum

Use [R93r-C §§1–2](../../round93/repository/cusp.md) with \(K=512,M=10^5,s_i=2+(i+1)/K,\ 0\le i<N=4K\); write \(c_i\) for the corresponding lower slopes (zero-based, \(c_N=0\)). Integrate over a uniform independent box of side \(1/R\) before restoring harmonic density. Minus and plus subscripts on arguments denote smallest and largest values. An upper bound on \(\theta(t)\) is
\[
 U_t=\min(5/8,(1+t_+)/2,1-1.5t_-);
\]
the lower bound \(L_t\) uses the increasing at low and decreasing at high. Form \(B^-\le B_3\le B^+\) by these extrema and the analogous bounds for \(b_0\). For the conditional entry only include it below when \(2u_++(v+w)_+<L_{v+w}\), above when \(2u_-+(v+w)_-<U_{v+w}\).

An upper bound \(\bar B\) for the mean \(B_3\) is the average over the eight corners of the first three coordinates of its maximization formula, allowing the conditional entry whenever possible on the box (use the upper test). At a \(\theta\)-argument **straddling** \(1/4\) put the constant \(5/8\) at **all** corners. This is a maximum of affine functions on the box, so successive upper secants justify the mean. Use \(A_0\ge \mathbf E A\) as follows:
\[
 A_0=
 \begin{cases}
 \bar B-\bar S & B^- - S_+\ge2h_+,\\
 2\bar h & B^+-S_-\le 2h_-,\\
 \frac12\big(\max(B^+-S_+,2h_+)+\max(B^+-S_-,2h_-)\big)&\text{otherwise}.
 \end{cases}
\]
The last assertion follows by taking a secant for \((B^+-z)_+\) in \(z=S+2h\) and adding \(2\bar h\). No independence between S and h is needed here.

Only consider offers passing \(t_++g_+<L_t\). Select one maximizing \(\theta(t_-)+\theta(t_+)\). Write \(d_+=\theta(t_-)-S_-,\ d_-=\theta(t_+)-S_+\); these are the extrema of the affine surrogate obtained by replacing \(\theta(t)\) by its endpoint secant and subtracting S (all coefficients are negative). Its mean is their midpoint. Discard boxes if \(d_-\le0\), \((d_++d_-)/2\le A_0\), or \(A_0\ge6\bar h\).
Let \(i=\lfloor K A_0/\bar h\rfloor-2K\) and
\[
 P(d,h)=\sum_{j=i}^{N-1}(c_j-c_{j+1})\max(1/d,1/(s_j h)).
\]
A lower bound for the mean increment is
\[
 M^{-1}\Big(2c_i/A_0-P(d_+,h_-)-P(d_-,h_+)\Big)_+ .                    \tag{1}
\]
Indeed keep only the indicated slopes from the integrated derivative lower bound, drop individual positive-part restrictions in forming a signed lower bound, use Jensen on \(1/A\), then independent secants in the two arguments of each max. For fixed marginals on the four endpoint pairs the opposite assignment maximizes the expectation, by submodularity; both midpoint marginals are \(1/2\). Finally the mean is also nonnegative. Multiply (1) by the reciprocal of the product of the four **upper indices** to cover the harmonic integral from below.

## 3. Replay

[Lift94.cs](Lift94.cs) uses lower mesh indices \(u,v,w,h\), upper indices one greater. \(v< R/7\) follows from acceptance and \(v<u\). Low cuts \(R/14,\lfloor R/22\rfloor,R/35,R/56\) and all search prunings may omit arbitrary cells since the omitted gains are nonnegative. Level unit \(1/(2R)\) for extrema, \(1/(16R)\) for A0 and d. In particular the possible conditional fourth parent is held in the upper envelope even where it may not be eligible throughout. The integer split in Pay uses the count of cuts strictly below d/h, clipped to [i,N]. Prefix reciprocal factors are rounded up; the credit reciprocal is rounded down. With \(Q=10^{11}\), the unit \(32RQ\) prices **twice** Q times the reciprocal; the final denominator uses twice the upper index product. A cell is paid to scale \(MQ=10^{16}\), rounded down.

For \(R\le4200\), \(32RQK<6.89\cdot10^{18}\); \(16h(2K+i+1)<3\cdot10^7\) and all 32-bit level products fit. Since \(h_-\ge1/56,\ A_0\ge2\bar h,\ d_-\ge h_-\) (last condition checked), the credit and either endpoint charge are at most \(200000(112Q+2)\); the sum of their absolute values stays below \(6.73\cdot10^{18}\). The two endpoint values differ by at most 136 level units, ensuring the last check as h index is at least 25. Total addition checked.

| R | priced | positive before final division | new fourth |
|---:|---:|---:|---:|
|1400|25220092|25095770| .0205614850350302 |
|2800|412339198|411967807| .0216048872459257 |
|4200|2102180526|2101665063| .0219323938133339 |

Run **py -3 -B lift94.py --replay** in this directory for all three receipts; **--short** for the first one only, no flag to use the recorded integers. Previous entries from R93r-D with its fine third receipt. Use the last row **instead of** the first two, not cumulatively. Net increase
\[
 .0219323938133339-.018552215675486-.001405067302318=.0019751108355299.
\]
The previous two- and three-prime upper costs are unchanged: the additional C credits stop at .3045 and R74's last cell still covers through .305. The R=1400 replacement already supports .304591 both directions, .304644 for \(h_0=-2\); the R=2800 one supports .304659 and .304713 respectively. As usual these are limiting, not effective small-X statements.
