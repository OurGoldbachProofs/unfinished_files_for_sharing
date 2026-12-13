# R75c · A sixth increment with common-coordinate pricing

Replace only the sixth contribution from [R73c](../../round73/correlation/sixth.md), preserving its four offers. The fifth contribution used here is the [R74c](../../round74/correlation/high5.md) replacement. The other entries are from [R74](../../round74/lead/two-prices.md). This does not require new estimates on primes in progressions.

## 1. Reaching the sixth replacement

Use distinct descending selected primes with logarithmic exponents \(u>v>w>h>z>y\), first i sums \(S_i\), \(b_0=\max(4/7,\theta(u))\), \(\theta(t)=\min((1+t)/2,1-3t/2)\). Take \(u<.265,\ u+3v<b_0\) and require
\[
 S_4+2h<\max(b_0,C_4)
\]
with \(B_3,C_4,B_4\) from [R71c §1](../../round71/correlation/fifth.md). This allows the fourth lower polynomial if necessary by unpaid insertion. Its total level \(d_4\in(S_4+2h,B_4]\) ensures the existence of a fifth upper polynomial (with negative sign in the trial), initially at \(d_4\), possibly repriced at an R74c offer, and with actual total level \(d_5\le B_5\), the envelope in R73c §1. In particular \(d_5-S_5>z\).

Exactly as in R73c §§1–2, the sixth term either was absent or was a positive lower tail under the fifth one. In either case the expansion by least divisor allows replacement by a lower polynomial for this child, on strict cells with \(D=\theta(t)>\max(B_5,S_6+2y)\). The four mark sums used are
\[
 u+y,\quad v+w+y,\quad u+h+y,\quad u+z+y.
\]
The descending remaining exponents \(a_1,\ldots,a_j\) must satisfy \(t+a_1+\cdots+a_{i-1}+2a_i<D\) at each i. This is precisely R73c's square test, with the same two-bin placement and marked slot; \(1/7<t<2/7\) is automatic. Use the analytic inputs, finite truncation and limiting order there, intersecting the open cells of all six choices and taking interior approximations before passing to limits. No pointwise monotonicity of polynomials in the level is used. In particular these choices preserve the R73c upper envelope for a possible subsequent position. They avoid the separately priced rejected pairs.

## 2. Common primitive

Write \(G(a,y)=e^{-\gamma}f(a/y)/y\) above \(2y\), zero at and below \(2y\), for the dimension-one lower profile f. The increase of the limiting mean per \(du\,dv\,dw\,dh\,dz\,dy/(uvwhzy)\) is at least \(G(D-S_6,y)-G(B-S_6,y)\) for any upper envelope \(B\ge B_5\) with \(D>B\). Take the nonincreasing lower slopes \(c_i\) of [R74 §1](../../round74/lead/two-prices.md) at \(s_i=2+i/64,\ 1\le i\le192\), with slope scale 1000 and \(c_{193}=0\). Define
\[
 P_y(b,d)=\frac2{1000}\sum_{i=1}^{192}(c_i-c_{i+1})
          \left(\frac1b-\frac1{\min(d,s_i y)}\right)_+,\qquad b\ge2y .
\]
If \(B-S_6\ge2y\), evaluate \(P_y(b,b+g)\) at a lower y, an **upper** value b for \(B-S_6\), and a lower gap \(g\le D-B\). This is a lower estimate since \(1/b-1/(b+g)\) decreases with b, as does \(1/b-1/(s_i y)\). If \(B-S_6<2y\), use \(P_y(2y,d)\) at an upper y and lower \(d\le D-S_6\); both \(1/(2y)-1/d\) and \((1/2-1/s_i)/y\) decrease with y. If both cases can occur take the smaller of the two **entire** sums.

The programs use integer lower coordinates \(u,\ldots,y\) divided by R and upper indices \(U=u+1,\ldots,Y=y+1\). Levels, residuals and gaps are in units of \(1/(2R)\), so the threshold \(2y\) in this convention is the integer \(4y\). For \(u<R/5\), Low6.cs retains R73c's lower and upper enclosures and four proposals, extending the slopes to ratio five. It uses \(B\) constant on the box, the upper enclosure of \(B_5\), and the lower enclosure of D. The difference of the latter and the former is the gap. The new cutoffs \(14z>B_4-2S_4,\ 12y>B_5-2S_5\) with index sums and enclosed levels, and all other auxiliary cutoffs, discard gains only.

## 3. A joint gap and one harmonic interval on the upper strip

In real coordinates restrict to \(1/5\le u<1/4,\ u+z>1/4\). Then
\[
 b_0=(1+u)/2,\qquad B=\max\{b_0,1-1.5(u+z)\}\ge B_5 .
\]
Indeed every constrained offer omitting u must have \(t+2u<\theta(t)\), forcing \(t<1-4u\le.2\), and so cannot beat \(b_0\). Every earlier multi-prime offer containing u has \(t\ge u+z>.25\), including the unrestricted \(u+v,u+w\). Use only the new \(D=\theta(u+y)\).

For the remainder of this section return to the **integer** convention of §2. Take \(m=v+w,\ S=u+m+h+z+y\) and
\[
 B^-=\max(R+u,2R-3(u+z)),\quad B^+=\max(R+U,2R-3(U+Z)),\quad
 A_0=R+u,\quad A_h=2R-3(U+H),\quad A_y=\min(R+u+y,2R-3(U+Y)).
\]
Here \(B^-,B^+\) are values **at** the two faces, not the minimum and maximum of the level. The residual \(B-S_6\) decreases in each variable, so it lies between \(B^+-2S-12\) and \(b=B^--2S\). Use
\[
 g=\min\{y,\ R-4U-3Y,\ 4u+y+3z-R,\ 3(z-Y)\}>0.
\]
These are the four differences between the defining lines of D and B minimized jointly, as in R74c §2; the common u cancels in the last one. Price by the first rule of §2 if \(b\ge4y\) and by the second with \(d=A_y-2S-12\) if \(B^+-2S-12<4Y\), taking the minimum whenever both are requested.

Set \(a_x=\lfloor(A_x-1)/2\rfloor-U-(x+1)\), \(x=h,y\). Require
\[
 2(u+m+3h+6)<\max(A_0,A_h),\qquad 2(S+2y+8)<A_y,\qquad
 m+2+H+\max(H,2Z)\le a_y.
\]
The third test enforces the last two unmarked square conditions for the sixth proposal. If the first test already holds with \(A_0\), put \(j=a_y\); otherwise require the fourth proposal \(u+h\) by using \(j=\min(a_h,a_y)\). All remaining v,w conditions in High6.cs then read
\[
 l=\max\{\lfloor m/2\rfloor+1,2m+3-j\}\le v\le
 r=\min\{\lfloor(A_0-2U-1)/6\rfloor-1,\ m-h-1,\ \lfloor j/2\rfloor-1\}.
\]
These are \(v>w>h,\ 2U+6(v+1)<A_0,\ 2(v+1)\le j,\ v+1+2(w+1)\le j\); they imply \(v<u\). All credited cells in this interval have the **same** lower price. Aggregate their v,w weights by [R74c §3](../../round74/correlation/high5.md), i.e. \(F=10^7,\ P_i=\sum_{k\le i}\lfloor F/k\rfloor\),
\[
 W=\left\lfloor(P_{r+1}-P_l+P_{m-l+1}-P_{m-r})/(m+2)\right\rfloor
 \le F\sum_{v=l}^r\frac1{(v+1)(m-v+1)} .
\]
Multiply a positive lower price by \(W/F\) after dividing by U H Z Y, rounding down at each stage.

## 4. Integer scale and replay

As in R73c the prefix formula evaluates the primitive after merging the identical uncapped endpoint terms. Round down the reciprocal of the positive endpoint and up the subtracted reciprocals. Nonpositive totals per cell or slice can be dropped. Use \(Q=15\cdot10^{12}\) on the low strip and \(Q=2\cdot10^{12}\) on the high strip, dividing the final integers by \(1000Q\). For meshes \(420,1120\) (low) and \(840,2800\) (high), the largest numerator \(4R\cdot64Q\) does not exceed \(4.31\cdot10^{18}\), and \(y\ge\lfloor R/100\rfloor\) bounds each reciprocal by \(105Q+1\). The positive parts of any sum of two endpoint/prefix terms total at most \(4000(105Q+1)\), within signed 64 bits, and likewise the negative parts. The low upper-index products are at most \(280^6\). On the high strip \(W/F\le\sum_{k>h}k^{-2}\le1/h,\ h\ge21,\ U H Z Y\ge168\cdot22\cdot15\cdot9\), so even multiplying a positive bound \(4000(105Q+1)\) after index division by W fits signed 64 bits. Prefix harmonic totals are below \(F(1+\log R)\). The cumulative final additions are checked.

Run **py -3 -B high6_check.py --replay** with Python 3, NumPy and PowerShell 7; without this flag only the two diagnostic small meshes are rebuilt. Upstream tables have their own replays. 

|strip|R|cells contributing to the count of eligible indices|numerator|denominator|
|---|---:|---:|---:|---:|
|low|1120|1,008,493,832|15,409,688,529,763|\(15\cdot10^{15}\)|
|high|2800|224,315,619,230|10,171,986,714,873|\(2\cdot10^{15}\)|

Their sum .006113305926087… **replaces** \(59991608595706/(15\cdot10^{15})\). Including the separate R74c fifth adjustment gives \(\liminf T_{.265}/H>.91392698770\). Here \(T_a\) counts \(X<n\le2X\) with \(P^-(n)>X^a\) and \(n+h_0\) prime, \(H=\mathfrak S_2X/\log^2X\), \(h_0=2\) or \(-2\) fixed separately. Write \(N_\beta\) for the same count with threshold \(\beta\) and \(\Omega(n)\le2\). The R74 strip, triple and pair debits are unchanged. This yields
\[
 \liminf N_{.304}/H>.0033423,\qquad
 \liminf N_{.3042}/H>.00028339,\qquad
 \liminf N_{.30421}/H>.00013047 .
\]
The last pair debit is below .394795590006. No contribution from higher positions is included. In particular no conclusion isolates the prime case or requires the two shifts simultaneously.
