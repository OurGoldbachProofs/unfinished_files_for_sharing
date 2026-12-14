# R94r-C · Common-mean pricing of the fifth position

With [A](lift.md)'s notation, analytic inputs and order of removing margins, **replace** the low and high entries of [R74c](../../round74/correlation/high5.md). This is a new price, not another application of a distribution theorem or a new input to the upper estimate on the opposite products. The source debit .15 from [R93r-A](../../round93/repository/lean-triangle.md) is used only for \(h_0=-2\). No Lean execution or priority claim.

## 1. Legal cells

Use \(u>v>w>h>z>0\) and the accepted region, \(b_0,B_3,C_4,B_4\) of [R71c §§1–2](../../round71/correlation/fifth.md) and A §1. Put \(S_4=u+v+w+h,\ S=S_4+z\). Require
\[
                   S_4+2h<\max(b_0,C_4).
\]
In particular the code does **not** assume that the envelope \(B_3\) is realized. The old fourth may be kept or an unpaid fourth inserted as in R71c, at \(d_4\in(S_4+2h,B_4]\). Thus \(d_4-S>z\) and a negative upper comparison is available. Offer \(D=\theta(t)\) when \(t+g<\theta(t)\), with rows
\[
 \begin{array}{c|c}
 t & g\\ \hline
 u+z& \max(2v,v+2w,v+w+2h)\\
 v+w+z&\max(2u,u+2h)\\
 u+h+z&\max(2v,v+2w)\\
 v+h+z&\max(2u,u+2w)\\
 w+h+z&\max(2u,u+2v).
 \end{array}
\]
Use only gains above \(B_4\) where the chosen D beats it, zero otherwise. For a strict upper envelope \(B\ge B_4\) the same holds above B. These are comparisons of limiting means. One can refine cells along the exact inequalities before taking limits; no pointwise comparison of two different polynomials is made. The pointwise best legal fifth choice (or no change) is no worse than any such price and stays within the old fifth envelope. All deeper R75 charges remain valid. The extra [R93r-D §3](../../round93/repository/early.md) lies where \(u+v+h<1/4\) and \(B_4\ge\theta(u+v+h)\); every t in this table is then smaller, so no fifth gain here is charged there.

## 2. Mean price

Each index stands for a uniformly distributed exponent in the corresponding \(1/R\) cell until harmonic weights are restored. Take \(A=B-S,\ A_0\ge{\bf E}A\), \(M=10^5,\ K=512\), \(s_i=3+i/K,\ 0\le i\le N=4K\). Use the **upper** profile slopes \(c_i\), \(c_{N+1}=0\), of [R93r-D](../../round93/repository/slopes93.py), through ratio 7. With \(d_+=\theta(t_-)-S_-\), \(d_-=\theta(t_+)-S_+\), use (1) of A with h replaced by z,
\[
 i=\max\{0,\lfloor K A_0/\bar z\rfloor-3K+1\},\qquad
 P(d,z)=\sum_{j=i}^{N}(c_j-c_{j+1})\max(1/d,1/(s_j z)).
\]
If \(i>N\) drop the cell. Discard also if \(d_-<z_-/2\) or \(d_++d_-\le 2A_0\). The proof in A applies verbatim to the increasing negative-upper profile: the secant of \(\theta(t)\) lies below it, the residual surrogate has midpoint mean and extrema as displayed. Drop positive parts after keeping only slopes \(j\ge i\), Jensen the old reciprocal, and charge the two opposite corners of the max by separate convexity and submodularity. The resulting nonnegative bound can be multiplied by the **minimum** harmonic density in each five-dimensional product box.

**Low strip.** On \(u<.2\) take \(B=B_4\). Require the original pair test on the whole box. For the initial four positions take the lower maximum from \(b_0\) and those fourth offers passing \(t_++g_+<L_t\) with \(L_t\) as in A, using their lower \(L_t\). This maximum must exceed \((S_4)_++2h_+\). For \(A_0\) take the average of B over all **16** corners of the first four coordinates, then subtract the midpoint of S. Allow the five conditional entries (one from \(B_3\), four from \(C_4\)) at all corners if \(t_-+g_-<U_t\), and at every peak-straddling argument of \(\theta\) put \(5/8\) at every corner. As in A this upper surrogate is a convex maximum of affine functions. Of the five fifth offers passing \(t_++g_+<L_t\), choose a single one with maximal sum of endpoint values.

**High strip.** As in R74c §2, \(1/5\le u<1/4,\ u+h>1/4\); take \(B=\max((1+u)/2,1-3(u+h)/2)\ge B_4\), and use the first offer only. Average B at the four corners of u,h and subtract the midpoint of S. The same convexity gives a valid \(A_0\). Note that proposals not using u must have \(t+2u<\theta(t)\), forcing \(t<1-4u\le.2\); the other candidates with at least two terms are on the decreasing side. This explains why the high strip needs no four-dimensional corner maximum.

## 3. High-strip aggregation and both integer rules

In [FifthHigh94.cs](FifthHigh94.cs) use integer lower indices \(u,v,w,h,z\), upper \(U,V,W,H_1,Z\) one larger. Put \(m=v+w\), \(b=R+u,\ c=2R-3(u+h)\), \(d=\min(R+u+z,2R-3(U+Z))\), all levels scaled by \(2R\). Keep
\[
 v_{\max}=\lfloor (b-2U-1)/6\rfloor-1,\quad
 m\le\lfloor(\max(b,c-6)-1)/2\rfloor-u-3h-6 .
\]
For \(q_5=\lfloor(d-1)/2\rfloor-U-Z\), require \(m+2h+4\le q_5\). Use \(q=q_5\) when \(2(u+m+3h+6)<b\); otherwise take
\(q=\min(q_5,\lfloor(c-7)/2\rfloor-u-h-2)\). This requires the whole-box fourth offer on \(u+h\) if \(b_0\) alone cannot ensure the prefix. As in R74c §2 the remaining conditions are
\[
 l=\max(\lfloor m/2\rfloor+1,2m+3-q)
 \le v\le r=\min(v_{\max},m-h-1,\lfloor q/2\rfloor-1),
\]
since \(2V,V+2W\le q\); in particular \(V<u\) here. Price all v in this range with the same bound, since the residuals use only m. Use the downward harmonic multiplier \(W_0/F\) from R74c, \(F=10^7\),
\[
 P_j=\sum_{i=1}^j\lfloor F/i\rfloor,\qquad
 W_0=\left\lfloor(P_{r+1}-P_l+P_{m-l+1}-P_{m-r})/(m+2)\right\rfloor .
\]
This is bounded by \(F/h\) before dividing by F. The low code [FifthLow94.cs](FifthLow94.cs) uses the full fivefold upper-product denominator. All further prunings may freely omit cells.

For either strip take \(Q=10^{11}\). The unit of residuals is \(1/(kR)\) with \(k=32,8\) respectively low, high. Thus, if bar denotes the sum of the corner levels in \(1/(2R)\) units, the integer representing \(A_0\) is bar minus \(k(u+v+w+h+z+5/2)\). For reciprocals use numerator \(2kRQ\), with the extra factor of two canceled in the index division. As in A the credit uses a floor and the charges ceilings. Pay splits the prefix at the count of \(s_j<d/z\) clipped to \([i,N+1]\). Each final price is rounded down to units \(10^{-16}\). For the stated meshes \(2kRQK\le5.51\cdot10^{18}\), all level, cut and cut times level computations fit 32 bits. Since the fifth coordinate has real lower edge \(\ge1/83\), \(A_0\ge\bar z,\ d_-\ge z_-/2\), each charged or credited integer is at most \(10^5(332Q+2)\); the sum of either two fits 64 bits and charges are subtracted successively. The high-strip harmonic numerator multiplication after division by \(2U H_1 Z\ge2\cdot281\cdot36\cdot18\) is checked, as are total additions.

## 4. Ledger and replay

| mesh | low priced boxes | low receipt | mesh | high priced slices | high receipt |
|---:|---:|---:|---:|---:|---:|
|560|4925635|34661078575513|1400|8928768|55881107408811|
|1120|182870159|47854951626394|4200|753300731|61769583911534|
|1680|1451653429|52479730811977|5600|2392610818|62462522103893|

Take the final row only: the fifth-position improvement is
\[
 (52479730811977+62462522103893)/10^{16}
 -12096880298734/(3\cdot10^{15})-11720989572750/(2\cdot10^{15})>.00160143707230.
\]
Keep the remaining ledger as in A (including its cited receipts). Thus
\[
 \liminf T_{.265}/H>.92152515145034,\qquad
 \liminf N_{.304786}/H>.00000557\quad (h_0=\pm2\text{ separately}),
\]
\[
 \liminf N_{.304839}/H>.00001150,\qquad
 \liminf N_{.3045}/H>.00518364779969\quad(h_0=-2\text{ only}).
\]
The last inequality also strengthens [B](rows.md): in that paper's statement replace 1/900 by **1/620** and the retained lower coefficient by .00001089, since .00518364779969 minus \(3.207105388/620\) is larger. As in B, leave \(B<1\) for the literal source proof or use the log-power adaptation for arbitrary fixed B. All N bounds concern a prime or semiprime, not the prime-only count.

Run **py -3 -B fifth94.py --replay** here for both tables with PowerShell 7. Use **--short** for their first line only, or no flag to use all stored integers. The coarsest row is just diagnostic (worse than R74c); the middle row alone already yields .304804 for \(h_0=-2\) and .304751 both ways. No claim of an effective finite threshold.
