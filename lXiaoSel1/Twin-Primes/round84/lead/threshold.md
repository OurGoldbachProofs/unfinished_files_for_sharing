# R84a · Direct cover for the unchanged signed residual

**Paper implication, not a bound on the residual.** This note replaces the older **sufficient threshold** .333424 by .71307 on the **same** R83 residual. It does not decrease that residual. No new prime distribution theorem is needed; the inputs are listed below. Do not add the two thresholds or subtract the R82 band price again.

## 1. The same test and the exact direction

Put \(L=\log X,\ \mathfrak S_2=2\prod_{p>2}(1-(p-1)^{-2}),\ H=\mathfrak S_2X/L^2\).
Take \(P=1_{\mathbb P},\ [c,P]_h=H^{-1}\sum_{X<n\le2X}c(n)P(n+h)\), for **each** \(h=2,-2\). Write \(B=[P,P]_2\); \([P,P]_{-2}=B+o(1)\) by the two endpoints. The numbers in a true product are primes throughout. \(F_I\) means \(n=rs,\ r<s,\ \log_X r\in I\), with no count of different representations. Set \(F_s=F_{(s,\infty)}\), \(Y_s=1_{P^-(n)>X^s}\), \(G_s=Y_s1_{\Omega(n)=3}\), \(E_s=Y_s1_{\Omega(n)=4}\), and
\(N_{s,h}=[P+F_s,P]_h\). In particular these N are **already divided by H**.

Use precisely the signed list of [R83 §1](../../round83/lead/conductors.md):
\[
 f'=-P+\tfrac12 F_{(.161,.46]}+F_{.46}-\tfrac12 F_{(.170,.206]}
    =-P+\tfrac12\left(F_{.206}+F_{.46}+F_{(.161,.170]}\right).
\]
The identity is exact including the band endpoints; primes in the gap \((.170,.206]\) receive no factor-list weight. Consequently
\[
 [f',P]_h+\tfrac32 B
 =\tfrac12\big(N_{.206,h}+[F_{.46},P]_h+[F_{(.161,.170]},P]_h\big)+o(1)
 \ \ge\ \tfrac12 N_{.206,h}+o(1).                            \tag{1}
\]
Dropping the two positive terms is safe. Dropping a negative term, or adding a second charge for the removed band, is not. This uses the actual support of the surviving half-list instead of the R81 floor on a larger, different list followed by an absolute estimate on the removed band.

## 2. Direct cover at \(a=.206\)

For each h, start from [R77 §1](../../round77/lead/fifth.md), the genuine shifted-prime lower test through .2. Keep its six **stored** positive increments, whose sum is \(J\ge .14644506276867\). Now subtract only the dyad hits with an actual least prime \(p\in(X^{.2},X^a]\). The upper sieve on the quotient at \(v=\log_Xp\) is the unaltered first-mark routing of [R15 §1](../../round15/lead/two-mark-gate.md): put p in slot 2, with residual level approaching \(\rho=(1-v)/2\), cutoff v. Indeed \(2\rho+v=1,\ 2\rho+5v=1+4v<2\), \(2v>\rho\) inside the strip and \(1<\rho/v\le 2\) including its left endpoint. Use the allowed cutoff \(\min(v,\rho/2)\) for an **upper** estimate (absence up to the smaller cutoff is required). Either calculation gives upper coefficient \(2/\rho\); no lower-tail gain is taken here. As in R15, take slight losses before placing the small presieve, then remove them. The individual label has harmonic price \(dv/v\). Thus
\[
 \liminf [Y_a,P]_h\ \ge\
 \tfrac72\log 3-4\log(3/2)+J-\int_{.2}^{a}\frac4{v(1-v)}\,dv
 =\tfrac72\log3-4\log(6a/(1-a))+J>2.2213793660250.               \tag{2}
\]
The new subtraction is on **true** least-prime classes outside the old lower count at a; all increments retained from .2 were already proved for that count at .2. Nothing from a different trial is credited against this charge.

Since \(5a>1\), for large X the only layers to remove from \(Y_a\) to reach \(P+F_a\) are \(G_a,E_a\) and the prime squares, which cost \(O(\sqrt X)=o(H)\). For the two removed layers use the **same** [R76c](../../round76/correlation/cap.md) upper sieve to .2 with the [R77 extension to four factors](../../round77/lead/fifth.md), at
\[
 K=10/3-(14699938849160+52407103242165+16631354715032+6285022905990)/10^{15}.
\]
The opposing endpoint is really prime, hence is .2-rough. Each input prime exceeds every individual sieve prime; the least input prime is a genuine SW axis of exponent in \([.206,1/k+o(1)]\) for k=3,4. The other primes have bounded convolution multiplicity and the exponent cuts are fixed. The R77 handling of equal factors, rectangular order tests, and limiting margins applies, now with the extra strict gap .006. The admissible odd residue is \(-h\bmod d\) when the left product is the input, and h for the right-prime input in (2), with the same local prices. In particular one can use (1)–(2) in **either** orientation of the original gap, not only on average.

For \(m_k(a)\), the ordinary mass of the k-prime input in units \(X/L\), put \(b=1/a-k\). PNT integration on ordered factors, or the change \(x_i=a(1+bw_i)\) on the exponent simplex, gives
\[
 m_k(a)=\frac{b^{k-1}}{a k!}
   \int_{\substack{w_i\ge0\\\sum w_i=1}}\prod_i(1+bw_i)^{-1}\,dw_1\cdots dw_{k-1}.
\]
Thus \(m_3(a)<.36626812920558,\ m_4(a)<.01004158564759\). The respective limsup charges are at most \(Km_k(a)\), below \(1.18792105449583\) and \(.03256797427925\). Subtracting the two disjoint charges gives
\[
                      \liminf N_{.206,h}>1.00089033724 .           \tag{3}
\]
This is a count of true prime **or** semiprime alternatives, not a count of twins.

## 3. The actual residual threshold

By [R82b](../../round82/lead/signed-arcs.md) and [R83](../../round83/lead/conductors.md), with \(e(-h\alpha)\) in the integral and the same retained pairs, \([f',P]_h=m_{f'}+\mathcal R_{f',h}^{\rm keep}+o(1)\). Their Gauss estimates use only \(|h|=2\), and the major term is unchanged by its sign. Neither the logarithmic factor L on each side nor the division by \(\mathfrak S_2 X\) changes. The actual major term is
\[
 m_{f'}=-1+\tfrac12\log\left(\frac{839}{161}\cdot\frac{54}{46}
                    \cdot\frac{17}{83}\cdot\frac{397}{103}\right)
       =-.21263548986245\ldots .
\]
Indeed the last two factors remove \(m_{(.170,.206]}\) **once**. From (1) and the unrounded bounds of §2 we get
\[
 \liminf_{X\to\infty}\left(\mathcal R_{f',h}^{\rm keep}+\tfrac32B\right)
      > .7130806584 .                                             \tag{4}
\]
Hence the still unproved condition
\[
               \liminf_{X\to\infty}\mathcal R_{f',2}^{\rm keep}\le .71307
\]
would imply \(\limsup B>.0000071\). The same implication holds for the opposite orientation, the minimum of the two at each X, or their average: (4) holds for both on all sufficiently large X before choosing a subsequence. The paired average is an alternative sufficient test, not an equality of the directed residuals. Under \(B\to0\), each residual must instead have lower limit \(>.7130806584\).

**Replay.** From this report root run *py -3 -B round84/lead/threshold.py*. Fractions only. The log series uses \(v=(x-1)/(x+1)\) through the 203rd power with the geometric upper remainder from 205. Each simplex reciprocal uses 73 terms of \(2(2+b)^{-1}\sum_j (b(1-2w)/(2+b))^j\), relative remainder at most \((b/(2+b))^{73}\); integrate monomials by \(\prod i_j!/(k-1+\sum i_j)!\), and divide the product integral by the corresponding lower and upper factors. The printed outward bounds use \(10^{-14}\) spacing. This replays the new numerical claims from the recorded R77 and R76c grids, not their old grid searches, and does not verify the upstream analytic inputs. No Lean run.
