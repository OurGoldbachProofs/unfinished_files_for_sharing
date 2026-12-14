# Broad alternative: the three actual even layers above \(m^{2/17}\)

**Same sample and sign as [quarter.md](quarter.md).** This is an alternative absolute bound, not an add-on to its ordinary-relative result. Write \(c=2/17,\ I_k^-=\int_{\min x_i>c}(-Z_k)_+\,d\nu_k\), where
\[
 d\nu_k=\frac{dx_1\cdots dx_{k-1}}{k!\prod x_i},\quad
 \sum x_i=1,\quad
 Z_k=\sum_{J\subseteq[k]}(-1)^{|J|}\Bigl(1-2\sum_{j\in J}x_j\Bigr)_+.
\]
The simplex is labelled, without ordering constraints. We obtain
\[
 \boxed{\qquad \liminf_X T_{>2/17}>-.49525283.\qquad}                \tag{1}
\]
This does not bound the total T: no nonnegative sign has been shown below the cutoff. Even a loss of .005 in the remaining range would exceed the slack in this absolute estimate.

## 1. Applying the same switch

Only \(k=4,6,8\) occur since \(9c>1\). Keep only the negative part and bound its magnitude. Dropping the \(P^+<\sqrt m\) test here changes nothing by [B33 §3](../batch33/center.md). On each genuine k-prime input box the least-prime Siegel–Walfisz axis has exponent in \([c,1/k]\) up to vanishing shifts. Enlarge to \([.11,.26]\) instead of \([.16,.26]\) in [quarter §2](quarter.md). The complement has multiplicity \(\le(k-1)!\); \(u\ge.11>2\sigma\) and \(D-u-49\sigma>0\) on the altered modulus prefixes there. The original upper construction still fits, and the nonunit correction is \(O(L^{C'}X^{-.11})\) per product. In the exceptional p-strip the simultaneous two-root bound remains applicable because \((X/p)^{1/1024}<X^{.11}\). Thus (3)–(4) there apply to each \(f=(-Z_k)_+1_{\min x_i>c}\), and
\[
 \limsup_X(-T_{>c})\le 3.57326\,(I_4^-+I_6^-+I_8^-).                \tag{2}
\]
The contributions are disjoint by the number of prime factors of the same m.

## 2. A sign restriction on the six-prime layer

For k=6, no five of the coordinates have sum below \(1/2\). Pair the two-element and complementary four-element terms to get
\[
 Z_6=2+4\sum_{i<j}(x_i+x_j-1/2)_+
        -2\sum_{i<j<l}(1/2-x_i-x_j-x_l)_+ .
\]
When \(M=\max x_i\le1/3\), the triple sum is convex on the cut simplex \(c\le x_i\le1/3,\ \sum x_i=1\). At a vertex all but at most one coordinate are endpoints. Two upper endpoints do not fit, and five lower endpoints would force the last one above \(1/3\). Thus each vertex is a permutation of
\((1/3,2/3-4c,c,c,c,c)\).
Triples containing \(1/3\) exceed \(1/2\), and each other triple is below \(1/2\), since \(1/3+2c>1/2\). The triple sum is exactly \(10/2-6(1-1/3)=1\). Hence \(Z_6\ge0\) throughout the cut simplex.

If \(M>1/3\) the maximum is unique, and the same strict split of triples holds. Their sum is \(5-6(1-M)=6M-1\). We conclude
\[
 (-Z_6)_+\le12(M-1/3)_+,\qquad
 I_6^-\le\frac{36(2/3-5c)^6}{5!\,6!\,c^5}<.000004304 .
\]
Indeed choose the maximum in six ways, bound its inverse by 3 and the other inverses by \(1/c\). After translating by \(1/3,c,\ldots,c\), the integral of the first coordinate on the remaining simplex is \((2/3-5c)^6/6!\).

For k=8, every three coordinates sum to less than \(1/2\), every five to more than \(1/2\). The terms of sizes 0 to 3 total \(1-6+14-14=-5\), and four-element terms are nonnegative. Thus
\[
 I_8^-\le\frac{5(1-8c)^7}{7!\,8!\,c^8}<.000000001634.
\]

## 3. The larger four-prime integral

Here the largest factor can cross the half line, so the untruncated polynomial moment of quarter §3 cannot be used directly. With \(\delta=1-4c=9/17,\ x_i=c+\delta y_i,\ P=\prod_i(1-\delta+4\delta y_i),\ v=(1-\delta)^3(1+3\delta)\), set
\[
 D_+=\bigl(1-4\delta\max|y_i-1/4|\bigr)_+,\qquad
 I_4^-=\tfrac{16}9\delta^3 {\bf E}(D_+/P).
\]
This is the true negative magnitude divided by the ordinary simplex factors: inside \(x_{\max}<1/2\) use the four-prime identity, outside it the true ramp vanishes.

Use \(M_j={\bf E}[D_+(1-P)^j]\). Then
\[
 \sum_{j=0}^N M_j\le {\bf E}(D_+/P)
 \le\sum_{j=0}^{N-1} M_j+M_N/v.                                  \tag{3}
\]
For the rational evaluation, compute the moments \({\bf E}[D_+P^j]\) by the sorted-gap formula of quarter §3 for D without positive part, and **add**
\[
 16\delta t^4\,{\bf E}\bigl[y_4\,P(t y_1,t y_2,t y_3,1-t+t y_4)^j\bigr],
 \qquad t=1-\frac{1+\delta}{4\delta}=\frac5{18},                     \tag{4}
\]
where this last expectation uses unsorted uniform y. In fact the only clipped region has some \(y_i>1-t>1/2\); those four vertices are disjoint. Each change of variables has Jacobian \(t^3\) and restores the negative excess \(4\delta t\,y_i\). Expand \(M_j\) by binomial inversion.

With \(N=7\) the exact arithmetic in [eight_check.py](eight_check.py) gives
\[
 .13854261<I_4^-<.13859542.
\]
Using the unrounded rationals in (2) gives (1). Already \(N=4\) gives the weaker .498708. As a separate, sufficient remainder test, \(\liminf T_{\le 2/17}\ge-.00456\) would combine with (1) to clear the T bound of B33. This remainder test is not established or predicted to be sharp. Neither this nor the narrow estimate bounds \(A_2\) from below.
