# Audit 55, independent numerical check of the paired boxes

12 December 2026. Reviewer nt_scout, second item of audit 55. **Pass for the three numerical lower bounds in the draft.** I take the cap and sign transfer in [the draft](paired-boxes.md) as the analytic inputs of the separate paper review. I did not use any hypothesis on the missing signed sums.

All five input digests matched. The [draft](paired-boxes.md) is 5442f0f1e0edc34f1eb9819f1a9e8b4fc5e3b81b2fd2ff2422f5428d3cf4e6b6. I read and ran [the box code](paired-boxes.py), f04a4cfbdc81ac62b030867898f2dc5c944e85e61731b72c8b7675490ef0d439, and [the baseline code](paired-baseline.py), d6b875c35b98b9a69021d228ac090693fe89be1dfc2c0e3fc90efc34e858722f, both with exit code zero.

[Independent Python implementation](audit-paired-boxes-numeric.py), SHA-256 b0e808d1ed63bf50fb317ebe0024cf79edd877148f4e7c5f61ad37130022f488. I ran it with Python 3, exit code zero. It imports only fractions and itertools. It reverses the sorted enumeration, counts permutation types explicitly, prices intervals with exact fractions, constructs truncated integral prefixes in separate directions and works on the local grid in physical rational coordinates. Expected values in its last block are assertions on the independently computed results. Section 5 reports an optional sharpening on the very same boxes.

## 1. Geometry and integer restrictions

Write the four sorted bin indices as $i\le j\le k\le l$. Let $M=100000$, $e=75$ and $U_b=v+(b+1)e$ be the upper endpoint in integer units. The fifth coordinate obeys
\[
 Mt_5\ge M-U_i-U_j-U_k-U_l\ge U_l
 \quad\Longleftrightarrow\quad
 i+j+k+2l+5\le\left\lfloor\frac{M-5v}{e}\right\rfloor
\]
where the equivalence refers to the displayed lower-endpoint test. The first three coordinates sum to at least $(3v+e(i+j+k))/M$, so the second test puts even the two largest strictly below half in sum. To enumerate these sufficient boxes independently, take $l,k,j$ first with $0\le j\le k\le l\le165$. In all three cases $A=335$. The full remaining interval is
\[
 \max(0,B-j-k)\le i\le\min(j,330-2l-k-j),\qquad
 B=1+\left\lfloor\frac{50000-3v}{75}\right\rfloor .
\]
Here $B=68,68,69$ in table order. In the forward implementation the bounds $5i\le A$, $4j+i\le A$, $k+2l+5\le A$ are necessary, with the final mask restoring the exact two tests. No selected box is lost by its preliminary triangular grid.

The measure is projected onto four coordinates. Permuting all five preserves this measure, including exchanges with the fifth coordinate since the absolute determinant is one. Sorting thus cancels $1/120$ away from ties. Inside a block of $r$ equal bins the order restriction retains $1/r!$ of the cube up to null faces. For four bin indices the five multiplicity types give the following orbit counts. The weight is $24/\prod r!$, which multiplies the common volume $(e/M)^4/24$.

| multiplicity type | weight | boxes at .14975 and .14970, each | boxes at .14965 |
|---|---:|---:|---:|
| 4 | 1 | 44 | 44 |
| 3+1 | 4 | 4708 | 4696 |
| 2+2 | 6 | 2881 | 2858 |
| 2+1+1 | 12 | 306008 | 302438 |
| 1+1+1+1 | 24 | 3120564 | 3086321 |

In the original vector code, the count of equal earlier entries plus one runs through $1,\ldots,r$ within each block. The first comparison in each array sum is explicitly integer-valued, so the additions count all equalities. Integer division of 24 by the product is exact.

## 2. Direction of the cap and the volume price

For a first-four pair of index sum $r$, take the closed hull $[2v+re,2v+(r+2)e]$. A pair including the fifth has complementary triple of index sum $r$ and hull $[M-3v-(r+3)e,M-3v-re]$. Use all six of the first kind and all four of the second. If a hull divided by $M$ is not contained in $[.37,.43]$, zero gain is safe. Otherwise let $b,c$ denote the normalized endpoints. In [the paired cap](../scout/paired-prime-cap.md) the third term $1/2+p/4$ is redundant, since $1-p$ is no larger for $p\ge.4$ and $57/160+3p/5$ is no larger for $p\le.4$. For every point in the hull the remaining minimum is bounded below by
\[
 h_0=\min(1-c,57/160+3b/5).
\]
This gives an upper price $2/h_0$. The exact rational unit gain
\[
 \max\bigl(0,\lfloor 10^6(3443/1000-2/h_0)\rfloor\bigr)
\]
equals the draft's subtraction of the ceiling because $3443000$ is integral and $W=160Mh_0$. Use the maximum over the ten candidate gains once. The comparison holds pointwise even when the best pair changes inside the cell.

The integer gain is bounded by $10^6$ since $h_0\le .63$. Hence $24\cdot10^6\cdot336^4=305892163584000000<2^{63}$ bounds even a crude full-grid sum. The original price table is built with unbounded Python integers and the vector multiplications and reductions fit signed 64 bits. Final rational operations are also unbounded. In the scalar check all integers are unbounded throughout.

| $\nu$ | sum of weights | positive weighted count | $Z$ | floor of gain in $10^{-15}$ |
|---|---:|---:|---:|---:|
| .14975 | 78601794 | 73879425 | 5018737533507 | 1240593689618 |
| .14970 | 78601794 | 73879425 | 5013894707233 | 1239396579851 |
| .14965 | 77736936 | 72868992 | 4964388963118 | 1227159137001 |

These reproduce the original outputs. The factor $6$ comes from the common positive coefficient on the no-large-pair region, $3125=5^5$ from AM–GM, $24$ from the orbit scaling and $10^6$ from the gain units. The result is $6\cdot3125(e/M)^4Z/(24\cdot10^6)$.


## 3. Baselines and local rule

For this section set $M=400000$, $a=M\nu=4v$ and $Q=10^{15}$. Start the lower and upper arrays for $F_1$ with bounds $QM/(i+1)$ and $QM/i$ rounded outwards on cells $i\ge a$. At layer $r$ let $P_j$ sum the previous integer array on $[0,j)$ for the direction in question. The bounds on $QF_r$ for cell $i\ge ra$ are
\[
 \left\lfloor\frac{rP_{i-a}}{i+1}\right\rfloor,\qquad
 \left\lceil\frac{rP_{i+1-a}}{i}\right\rceil.
\]
Below support use zero. These are direct lower and upper bounds from the integral recursion $F_r(t)=r t^{-1}\int_0^{t-\nu}F_{r-1}(u)\,du$. At one use $rP_{M-a}/(MQ)$ for $F_r(1)$. Reflection of the open cell $i$ gives index $M-1-i$. Thus lower cross-products supply the positive integral in $B_3$ and the $J$ term, with $J$ independently reflected to $\frac16\int_{3\nu}^{1/2}F_3(t)F_2(1-t)\,dt$. Use upper end values for the subtracted $F_3(1), F_5(1), F_6(1)$ and an upper cross-product for $W_4$.

For the star integrals in [the K5 window, (7)](../scout/k5-window.md) the interval in integer units is $[i,i+1]$. Put $b_-=\max(a,M/2-i-1)$, $b_+=\max(a,M/2-i)$,
\[
 d_j^+=(M-i-jb_--(4-j)a)_+,\qquad
 d_4^-=(M-i-1-4b_+)_+ .
\]
The upper contributions before rounding for $T_3,T_4$ are
\[
 \frac{M(d_3^+)^3}{36i b_-^2 a(b_-+d_3^+)},\qquad
 \frac{M(d_4^+)^3}{144i b_-^3(b_-+d_4^+)}.
\]
The lower contribution for $T_4$ is $256M(d_4^-)^3/[144(i+1)(M-i)^4]$. This includes the cell width. Each quotient is rounded outwards in $1/Q$ units. Use monotonicity of $d^3/(b+d)$ for the upper bounds. With $k=3.443$, the common part is $B_3-(k-1)F_5(1)/20$. Add $(k-1)J-2kT_4$ for the first rule and $\frac32(k-1)J-3k(T_3-2T_4)-W_4-F_6(1)/72$ for the second. In particular the first uses upper $T_4$ while the second needs lower $T_4$.

For the last rule, [the local pricing audit §4](audit-local-triple-paper.md) applies with the updated range. The largest upper-cell edge for $s$ is at most $.550955$, so $(s-\nu)/\nu<2.7<e$ throughout the positive range of $F_2$. This proves $F_2$ itself increases there and the same follows for $F_3$ by the integral recursion. Hence use of the right mesh cell while multiplying by the original $s$ remains valid. In the independent code each $128^2$ cell has rational endpoints $t,T$ and $u,U$. With $m(t,u)=\nu+u(t-3\nu)$ take the lower price log from the smaller of the two ratios at $(t,U),(T,U)$ and the lower density log from the smaller of the two applicable ratios at $(t,u),(t,U)$. Monotonicity of the integer log recipe preserves this minimum. Each log uses the first ten odd terms with downward rounding. The volume factor is $3(T-t)(U-u)(t-3\nu)$ divided by $(T-m(T,u))m(T,U)(1-t)$. The independent check uses rational arithmetic before the last cell floor. It gives 4459 selected cells and a lower increment of $382520259851/Q$.

| $\nu$ | floor of $QC_1$ | floor of $QC_2$ | floor of $Q$ times the selected baseline |
|---|---:|---:|---:|
| .14975 | −1174229592111 | −564217989690 | −1174229592111 |
| .14970 | −1681382943256 | −1067948554952 | −1067948554952 |
| .14965 | −2189018612835 | −1572169681444 | −1189649421593 |

## 4. Totals and margins

| $\nu$ | sum of displayed floors | floor after exact addition | stated usable coefficient | target on a miss |
|---|---:|---:|---:|---:|
| .14975 | .000066364097507 | .000066364097507 | .00006636 | .000060 |
| .14970 | .000171448024899 | .000171448024900 | .00017144 | .000160 |
| .14965 | .000037509715408 | .000037509715408 | .00003750 | .000035 |

Taking the sum of floors is conservative by one last unit on the second row. There is room for the two asymptotic losses totaling less than $.00000636,.00001144,.00000250$ respectively, in the order of limits stated in the draft. These totals pertain to the three different prescribed tests.

## 5. Supplementary density improvement on the same boxes

No change to the baseline, cap or box selection is needed. For $t_5=1-\sum_{i=1}^4 t_i$ the derivative of $\log\prod_{i=1}^5 t_i$ in coordinate $t_j$, $1\le j\le4$, equals $1/t_j-1/t_5\ge0$ throughout each full retained four-dimensional rectangle. Indeed even its smallest possible fifth coordinate is at least the largest upper endpoint for the first four. The upper corner therefore maximizes the product. With $U_b$ as in §1, take
\[
 D_{ijkl}=\left\lfloor
 \frac{M^5}{U_i U_j U_k U_l(M-U_i-U_j-U_k-U_l)}
 \right\rfloor\ge3125.
\]
Replace the factor $3125Z$ in §2 by the sum $Z_D$ of each individual weighted gain multiplied by this integer density. The script checks the fifth-coordinate inequality and density floor on every nonzero cell. It gives

| $\nu$ | $Z_D$ | gain rounded down | sum with the original baseline floors |
|---|---:|---:|---:|
| .14975 | 16727844101703988 | .001323198605701 | .000148969013590 |
| .14970 | 16715623476607226 | .001322231935161 | .000254283380209 |
| .14965 | 16547436126177570 | .001308928052949 | .000119278631356 |

This last sharpening is a supplementary derivation by this reviewer. It has no second independent review here. It changes neither the analytical assumptions nor the need to bound each actual signed sum.
