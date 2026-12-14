# R95-L1. Crossing the least marker: a 3/5 slot rule and a genuine paired upper price

Internal paper calculation using [R94d](../../round94/literature/least-low.md) and the same sieve/distribution inputs as [square-cap §§1–2](../../community/batch30/square-cap.md). No priority, formalization or twin claim.

Write \(H=2\prod_{\ell>2}(1-(\ell-1)^{-2})X/\log^2 X\), with the product over primes. Fix \(h=\pm2\) separately. Sum over \(X<n\le2X,\ n+h\) prime and divide by H. Let \(U(I)\) be that average of
\(F(n)=\sum_{e\mid n}\mu(e)(1-2\log_n e)_+^2\)
restricted to squarefree n with two or three prime factors, \(\log_X P^-(n)\in I\). We prove
\[
 \limsup U((0,.182])<2.980501,\qquad
 \limsup U((0,.169])<2.777106.                                          \tag{1}
\]
The first number replaces 3.049925 on the identical sample in R94d. The difference is a comparison of upper certificates, **not** a decrease of the actual count. The second price leaves the strip above .169 free for different tests. Neither brings the real sum below the ordinary scale \(1.570262\ldots\) for the first sample.

## 1. Packing lemma with one off-list mark

In this section **multiply all exponents by 15**. Let \(m\le2\) be a positive mark. Append a descending finite list of positive \(w_i\), with the upper Rosser tests
\[
 m+\sum_{j<i} w_j+3w_i\le9\quad (i\ {\rm odd}).
\]
If the list is nonempty assume \(2m+w_1\le6\). Then for each \(u\in[0,5]\) there is a packing with loads
\[
 L\le u,\qquad M\le4,\quad R\le6-u,\quad M+R\le9-u.                       \tag{2}
\]
Equivalently, use capacities \(u,Y,9-u-Y\) for some \(3\le Y\le4\): take \(Y=\max(3,M)\).

The combined list sorted in descending order satisfies the square tests \(S_i+v_i\le9\): check these before sorting by the odd cubics and descent, then exchange adjacent inverted entries. If its largest pair sums to at most 4, this is [square-cap §1](../../community/batch30/square-cap.md). Now suppose their sum exceeds 4. Then \(a=w_1>2\) and \(a\le3\); either \(a+m>4\) or \(a+w_2>4\). Call entries \(>1\) large. There are at most four large entries in the appended list: otherwise the fifth cubic is impossible, using either of these two strict inequalities.

It suffices to place the large entries. Indeed after that, assign small entries in descending order to L or the combined bin \(M+R\) by the square tests. Of the small entries assigned to that bin, feed M until reaching 3 or running out, putting the remainder in R. Thus \(M\le4\); if M did not reach 3 the old R is unchanged, otherwise its new bound follows from the combined capacity.

Label the large entries of the appended list \(a,b,c,d\) in order, using zeros for missing entries. If c is positive then \(a+b+3c+m\le9\). For at most three large appended entries put just a in M. The rest of the large entries fit greedily in L and R of combined size 6: if \(m\le1\) they are b,c with \(2b\le6,\ b+2c\le6\) (use \(a>2,c>1\) when c is present). If \(m>1\), they are b,c,m. Twice any one is at most 6, the sorted square test on b,m follows from \(b+2m\le6\), and when c is present the full test follows from \(b+m+2c\le9-a-c<6\). This also covers the b,c test since \(b\ge c\).

For four large entries and \(m>1\), put \(a+d\) in M. Here \(a<8/3\) and \(c<4/3\): either \(a+b>4\), or \(a+m>4\) implies \(4c\le b+3c<5\). Thus \(M<4\). The remaining b,c,m satisfy the preceding tests at 6, and also at \(9-M\). In detail:
* \(2m+M\le8,\quad 2b+M\le a+b+3c+m\) since \(b+d\le3c+m\).
* \(b+2m+M\le a+b+3c+m\) since \(m+d\le3c\).
* \(b+m+2c+M\le a+b+3c+m\). This covers the full test and the b,c test.

The greedy split into the two bins of sum \(\min(6,9-M)\) is therefore valid.

Finally, let there be four large appended entries and \(m\le1\). We have
\(b+d<4,\ a+c+d\le6,\ b+2c\le6,\ a+b+c+2d\le9,\ 2b+2c+d\le9\).
The first follows from \(2(b+d)+d\le a+b+3c\le9\); the second from \(4c\le9-a,\ a\le3\); the others follow at once from descent and these bounds. Use the **first matching row**:

|condition|L|M|R|
|---|---:|---:|---:|
|\(u\le d\)|0|\(b+d\)|\(a+c\)|
|\(u\le c\)|d|a|\(b+c\)|
|\(u\le c+d\)|c|\(b+d\)|a|
|\(u\le6-b\)|\(c+d\)|a|b|
|\(u\le b+c\)|a|\(b+d\)|c|
|\(u\le6-d\)|\(b+c\)|a|d|
|otherwise|\(a+c\)|\(b+d\)|0|

Indeed in the fifth row \(u>6-b\ge3\ge a\), \(u+c\le b+2c\), \(u+b+c+d\le2b+2c+d\). In the last row \(u>6-d\ge a+c\) and \(u\le5\). The first four rows and the sixth have (2) by the displayed inequalities. This finishes the packing proof.

The extra restriction is substantive, not an assertion that all upper tails have this packing. For example choose \(m=2,\ a=b\in(2,7/3)\), \(4<u<2+a\), no other entries needed. Then each of L and M can contain at most one of these three large entries, and R none. Arbitrarily small strict perturbations are possible. More generally the same obstruction works for \(9/5<m\le2,\ 6-2m<a=b<3-m/3,\ 6-m<u<m+a\). It obstructs (2), not every possible estimate.

## 2. Cumulative sieve on the actual quotient

Return to **ordinary exponents**. Use the limiting true measures and parameters of R94d §2. In a triple \(x\le y\le z\) order the log-exponents to base n, put \(t=\log(z/y),\ T=\log((1-2x)/x)\); conditional on the least coordinate x, the unweighted pair and triple densities divided by H relative to \(dx/(x(1-x))\) and \(dx\,dt/(x(1-x))\) are \(u_2(x),u_3(x,t)\le K=3.243310\). Use
\[
 C_x(t)=u_2(x)+\int_0^{\min(T,t)}u_3(x,w)\,dw,\quad
 G(s)=\int_3^s\frac{\log(v-2)}{v-1}\,dv .
\]
For \(x\le.138\) take \(d=.6-x,\ c=d/(1-x)\), set
\[
 Z(x)=
 \begin{cases}.4-2x&x\le2/15,\\4/15-x& x>2/15,\end{cases}
 \qquad s_0=\max(3,d/Z(x)).
\]
For almost all such x and every \(s_0\le s\le4\),
\[
             C_x(\log(s/c-1))\le 2(1+G(s))/c.                            \tag{3}
\]
For \(x>.138\) keep (3) with the original \(d=\max(4/7-x,(1-x)/2),\ c=d/(1-x),\ s_0=3\) of R94d.

To check the new part, mark a real divisor p of exponent x of \(n\), starting with the true prime \(n+h\), and use the upper list on \(n/p\) through exponent \(d/s\). When \(x<2/15\), §1 applies since \(15(2x+d/s)\le6\). This does not require the quotient cutoff to be below p. When \(x>2/15\), \(d/s\le4/15-x\) gives the original largest-pair condition. The numerical cutoff .138 is only a convenient stitch; it is not claimed optimal. Use the transfer of [square-cap §2](../../community/batch30/square-cap.md) without any other change: reduce .6 to \(.6\alpha,\ \alpha=1-100\sigma\), work on compact mark cells, reduce the residual level also by the cell variation, approach \(2x+d/s<.4\alpha\) on the first branch or \(x+d/s<(4/15)\alpha\) on the second from below, and apply (2) after scaling all actual entries by \(15/\alpha\). Take \(u=15(v-\sigma)\) when the HB3 medium rough axis has exponent \(2\sigma\le v\le1/3+\sigma\). The first slot has spare \(\ge\sigma\) in ordinary units and the other two tests have the identical margins as in square-cap. Regions infinitesimally near \(x=2/15\) may be left out until the last refinement. The original upper cubic tests are on the quotient list, not its rearrangement; the packing only supplies a dyadic routing, with order, collisions, small presieve and no-medium alternative treated as there. Triple hits satisfy \(y\ge d/s\) precisely to the left of this t cutoff and pair hits always qualify. Excess rows only enlarge the upper bound. All coprimality costs are as there; in particular repeated marking of p in the upper polynomial is omitted first. Complete the fixed rational parameter tests before disintegration (use a countable dense set of s and continuity). As in R94d use LD12 (5) to remove small x last.

## 3. Pay only once

Let \(\rho_x(t)\) be the triple/pair weight ratio of R94d §3, and put \(r=2(1+G(s_0))/(cK)-1\), with \(0<r<1/4\) throughout (also checked cellwise by the script for the upper bound; \(c\le.6\) gives positivity). The cumulative envelope starts at the pair price K, increases with slope K to r, is constant to \(t_{s_0}\), then follows (3) to \(t_4\) and can increase at slope K subsequently. Truncate at T even if \(t_{s_0}\ge T\). As \(T>1\) and \(t_{s_0}\ge\log4\), integration by parts as in R94d gives \(4\int P(x)\,dx\) with
\[
 P(x)= K\left(1+\int_0^r\rho_x(t)\,dt\right)
 +\int_{s_0}^{\min(4,d/x)}\frac{4\log(s-2)}{s(s-1)}\,ds
 +2K\log^+\!\frac{1-2x}{1-x-d/4},                                      \tag{4}
\]
interpreting the integral as zero if its upper endpoint is below \(s_0\). This is a new envelope, not an addition of savings from two prices of the same rows.

For either upper integration limit in (1), the last term is supported on \(x<.12\), where its ratio is \((20-40x)/(17-15x)\). The middle term by Fubini costs
\[
 16\int_3^4\frac{\log(s-2)}{s(s-1)}
 \left(\min\!\left(\frac{2s-3}{10s-5},\frac3{5(s+1)}\right)
             +\left(\frac4{7(s+1)}-.138\right)_+\right)ds .
\]
Indeed on the first branch \(x\le(.4s-.6)/(2s-1)\) and \(x\le.6/(s+1)\); these meet at \(x=2/15\). The second branch has \(d/s<x\) and contributes nothing. Above .138 only the original BFI interval remains until \(x=1/7\).

[strong_quotient.py](strong_quotient.py), importing only the directed primitives of [least_low.py](../../round94/literature/least_low.py), uses intervals of widths \(1/210000\) and \(1/40000\) in x and s. The former grid contains all switches; c is nonincreasing and \(s_0\) nondecreasing **on each piece**, so upper r uses the right endpoint with G rounded up on the latter grid, and \(\rho_x\) uses the left. For the middle integral use right log and left denominators; the first width in the min increases, the other two widths decrease, so use right, left and left respectively. The three upper contributions are 2.628149642 (or 2.424755017), .083065234, .269285667. The script additionally tests 67,176 finite placements in the large-pair branch, not the analytic transfer.

For \(0<x\le3/100000\), using \(2/c(3/100000)\), the full middle integral in (4) and \(2K\log(20/17)\) as in R94d §4 gives \(U<.000546107\) in limsup. As before \(u_2=2,\ u_3=0\) still satisfies (3). The unresolved parity allocation on genuine quotients has not been ruled out.
