# R73c · A sixth replacement in the same lower test

Use the notation, analytic inputs and limiting order of [R16 fourth](../../round16/repository/fourth-mark.md), [R71c](../../round71/correlation/fifth.md) and [R72c](../../round72/correlation/two-corners.md). This is a change to the actual minorant, not a second independent estimate on its support. The price at the fourth position can include both the R72c ratios up to 4 and the R73 supplementary interval to 5.

## 1. Which sixth position can be reached?

Take distinct descending selected primes of logarithmic exponents \(u>v>w>h>z>y\). Write \(S_i\) for the first i sum. Work inside \(u<.265,\ u+3v<b_0=\max(4/7,\theta(u))\) with \(\theta(t)=\min((1+t)/2,1-1.5t)\). Let \(B_3,C_4,B_4\) be exactly as in R71c §1 and demand
\[
                S_4+2h<\max(b_0,C_4).
\]
This supplies a fourth lower polynomial with total level \(d_4\in(S_4+2h,B_4]\), including the unpaid supplementary insertion there when necessary. This is compatible with any of the earlier second-, third- and fourth-order prices so long as the same envelopes are respected. Let \(C_5\) be the largest eligible level from the **five** proposals of R71c §2 (zero if empty), and put \(B_5=\max(B_4,C_5)\). The fifth negative term exists with an upper polynomial of total level \(d_5\le B_5\): \(d_5=d_4\) on untreated cells, or a fifth proposal otherwise. It has residual exponent \(d_5-S_5>z\). Fifth proposals can be restricted further without affecting any of this.

Expand that particular upper polynomial in its first available large prime, below the fifth. Its negative enters the minorant, so the sixth child has positive sign and is an ordinary lower polynomial through y (strictly smaller primes) with remaining exponent \(d_5-S_6\) if \(S_6+2y<d_5\), and absent otherwise. This follows by dropping the first odd cubic test after it has passed: the remaining tests are just the even ones. The exact indicator of no hit at the fifth node has the same decomposition into one minus a sum over least divisors. Thus the positive sixth term may be inserted or changed to **any** valid lower polynomial for that child, independently at each prefix. No order between old and new weights is claimed. The dominating presieve multiplier is still nonnegative.

## 2. Four admissible offers

Take the greatest available \(D=\theta(t)\) in the following list, requiring \(t+g<D\) and
\[
                       D>B_5,\qquad D>S_6+2y .
\]
\[
\begin{array}{c|l}
 t&g\\ \hline
 u+y &\max(2v,v+2w,v+w+2h,v+w+h+2z)\\
 v+w+y &\max(2u,u+2h,u+h+2z)\\
 u+h+y &\max(2v,v+2w,v+w+2z)\\
 u+z+y &\max(2v,v+2w,v+w+2h)
\end{array}
\]
The group of sum t occupies the dedicated marked slot; \(1/7<t<2/7\) follows from \(D>4/7\). The unmarked positions in descending order obey the successive square-prefix tests at total remaining capacity D−t by the expression for g. Subsequent positions of the negative (lower) Rosser polynomial satisfy them by \(2y<D-S_6\) at the first position and the current or preceding even cubic test thereafter. Consequently R16's two-bin placement after extraction and the possible medium-axis swap apply verbatim. Sizes of chosen factors need not follow the order of slots. Old restrictions upon the sixth prime are merely first-tail interval cuts before Fourier separation. Use fixed strict interior boxes, subdivide their intersections with earlier certificates, retain finite slack first, and use the old small-sieve approximation before letting it and the boundary cuts vanish. The new replacement does not affect the separately priced initial pair rejections in R36b.

## 3. Positive area

Writing \(G(a,y)=e^{-\gamma}f(a/y)/y\) for \(a>2y\) and zero otherwise, the change of limiting means per \(du\,dv\,dw\,dh\,dz\,dy/(uvwhzy)\) is bounded from below by
\[
 G(D-S_6,y)-G(B_5-S_6,y)
       \ \ge\ P_y\big(\max(B_5-S_6,2y),D-S_6\big),
\]
where \(P\) is R72c §2, with the same 128 lower slopes. Monotonicity allows the envelope even when the old term was absent. There is no factorial: the selected descending positions are distinct. Apply precisely R72c's two-corner estimate with \(S_6\) in place of S, and y in place of h. The fifth-level improvement had already priced the **whole** fifth upper polynomial at \(d_5\). The sixth price compares against its **own** sixth child, not against the original third or fourth level; imposing \(B_5\) pays for all prior changes.

Floor6.cs uses lower indices u,v,w,h,z,y and width \(1/R\). Distinct open cells may touch at endpoints, treated by interior cuts. Units for levels are \(1/(2R)\). For a sum of n exponents with lower index sum t, the offered level is bounded by L(t,t+n) below and H(t,t+n) above. The functions C and E test eligibility with adverse endpoints for a lower and upper enclosure, respectively. In particular E retains every potentially admissible offer of an earlier level. The lower fourth check is mandatory, whereas only an **upper** fifth check is needed. Auxiliary cuts such as \(z>(B_4-S_4)/6\) in the lower-index convention discard contributions; no estimate on their complement is needed. With J the lower sum through z, the final test reads \(D>2(J+3y+8)\) in level units. If the corners straddle the old acceptance threshold, use the smaller whole primitive, with the high sum larger by 12 level units.

Reciprocal scale \(Q=15\cdot10^{12}\), slope scale 1000. At the quoted \(R=420,840,1120\) the numerator \(4RKQ\) with \(K=64\) never exceeds \(4.31\cdot10^{18}\). For every y in the prefix table \(y\ge\lfloor R/100\rfloor\), so the individual unweighted reciprocals are \(\le105Q+1\), and all positive pre-subtraction terms together are bounded by \(4000(105Q+1)\), below \(2^{63}-1\). Upper products are at most \(280^6\). Prefix additions, differences and final checked additions are thus integer operations of the indicated sign. Divide by the six **upper** indices, rounding down.

## 4. Replay and price

Run **py -3 -B sixth_check.py --replay** with NumPy and PowerShell 7 from the script directory. Without the switch only the smallest diagnostic mesh is recompiled; R73 has a separate replay for the earlier tables.

|R|visited cells|eligible cells|sixth numerator (divide by \(15\cdot10^{15}\))|
|---:|---:|---:|---:|
|420|4,605,402|950,511|13,821,510,000,685|
|840|610,102,720|163,875,354|45,280,122,792,176|
|1120|4,061,536,318|1,168,385,234|59,991,608,595,706|

Add **only the last** to the R73 total .9000295115680541. This yields a normalized .265 lower bound exceeding .90402895214. Keeping the directed [R72](../../round72/lead/fourth-slots.md) charges unchanged, for either fixed shift \(h_0=\pm2\), \(H=\mathfrak S_2X/\log^2X\), we obtain
\[
 \liminf_{X\to\infty}H^{-1}\#\{X<m\le2X:\ m+h_0\ {\rm prime},
       \ P^-(m)>X^\beta,\ \Omega(m)\le2\}
   > \begin{cases}
       .00791 & \beta=.303,\\
       .0002378 & \beta=.30350,\\
       .0000844 & \beta=.30351 .
      \end{cases}
\]
The .30350 two-prime removal costs less than .384611928065. These are individual prime-or-two-prime counts. No simultaneous condition on the opposite shift and no separation of the prime case is established by this estimate.
