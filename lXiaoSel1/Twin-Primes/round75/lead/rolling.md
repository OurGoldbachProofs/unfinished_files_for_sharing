# R75 · Twelve further positions with the same residual variable

The starting price for the **true** .265-rough count is [R74c](../../round74/correlation/high5.md) on top of [R74](../../round74/lead/two-prices.md). We first keep the [R73c sixth](../../round73/correlation/sixth.md) untouched. This extra gain also works when that sixth price is **replaced**, not supplemented, by the finer R75c evaluation of the same branches. We use the same shift \(h_0=\pm 2\), taken separately, and the same analytic inputs and limiting order as [R16 §2](../../round16/repository/third-mark.md). All positions below are in the auxiliary lower trial, not distinct actual large factors on a sifted hit.

## 1. Reachability and a common envelope

Inside the original accepted pair take the first exponent \(1/5<u<1/4\). Write
\[
 b_0=(1+u)/2,\qquad A=b_0-u,\qquad
 e=(1/4-u)/A,\quad 0<e<1/8,\qquad
 \theta(t)=\min((1+t)/2,1-3t/2).
\]
For an integer \(5\le m\le16\) we offer to upgrade position \(m+2\) in the descending list
\[
 u>Ax_1>\dots>Ax_m>AY>0,\qquad a=x_m,\quad S_i=x_1+\cdots+x_i,\quad S=S_m.
\]
Impose
\[
 S_i+2x_i<1\ (i\ {\rm odd}),\quad S_i+x_i+Y<1\ (i\ {\rm even}),\qquad
 S+3Y<1\ \text{if m is even}.                                      \tag{1}
\]
The first bound ensures \(u+3Ax_1<b_0\), \(Ax_1<u\). The positive positions of the expansion are the even ones; each such old child is present by its cubic test in (1), with the negative child after it then always present. Indeed in expanding an upper polynomial the first prime must pass the odd cubic test and leaves a lower polynomial; in expanding a lower polynomial there is no first test and it leaves an upper polynomial. This can also be seen directly by dropping position one in the defining Rosser tuple. Every ancestor starts at total limiting level \(b_0\) or higher. This uses only the original accepted pair, never the R36b separate rejection price.

Offer
\[
 D=\theta(u+AY)=b_0+A\min(Y/2,2e-3Y/2), \qquad
 B=b_0+A(2e-3a/2)_+,\qquad g=(D-B)/A.
\]
Work only when \(g>0\). This implies \(e<(Y+3a)/4<a\) when the parenthesis is positive, and \(e\le 3a/4<a\) otherwise. Thus \(u+Aa>1/4\). **Every** earlier possible level at that prefix is at most B. The unaltered level is \(b_0\); a new group containing u and one or more earlier labels has exponent at least \(u+Aa\), on the decreasing branch. A group omitting u must pass \(2u+t<\theta(t)\), implying \(t<1-4u<1/5\) and \(\theta(t)<.6<b_0\). This checks all prior choices through six in R73c, including the finer comparison of the same choices, and by induction the present ones at all intermediate positions.

Put the first and current labels together in the distinguished slot. Their sum \(t=u+AY\) is in \((1/7,2/7)\) since \(D>b_0>.6\). Every unmarked position obeys \(t+A(S_i+x_i)<b_0<D\) by (1). For m odd the child is negative times an upper tail, and \(1-S-Y>Y\); the new tail obeys all subsequent square tests by the odd cubic tests. For m even it is positive times a lower tail, and \(1-S-Y>2Y\); the first square test then holds and the rest follow by the even cubic tests. These are precisely the inputs to the two-bin placement and possible switch in R16 §2. The argument has no requirement of adjacency. Keep ordered labels, strict interior cells and fixed slack, finite subdivision first, with all chosen exponents bounded below. The conditions may be cut to ordinary exponent rectangles inside their boundaries before applying the old transfer; all omitted boundaries have measure zero. For example on this mesh \(AY\ge(3/8)\lfloor R/100\rfloor/R\). A fixed number of selected variables gives at most a fixed factorial loss on removing order restrictions. The old child to be replaced is a restriction of the previously paid tail by its first position, and the old grouping can still be used for it.

At each reached position the exact survivor identity (one minus a sum, over divisors, of smaller survivor indicators) permits the new choice of the correct sign at that child. The nonnegative presieve multiplier is retained. No pointwise improvement over an old polynomial is needed. The previously paid **whole** mean is adjusted by the difference between the new mean and that of its own old child, bounded conservatively using B. Common refinements and then vanishing slack give these comparisons of limiting means for all twelve positions on the same tree.

## 2. One-dimensional credit inside a cell

In normalized units the new residual is at most \(x=1-S-Y/2\), and it exceeds the old by at least g. Let \(c(s)\) denote the nonnegative decreasing bracket in the derivative of the upper coefficient with sign reversed for odd m, or of the lower coefficient for even m. Use only \(s\le5\), with R73 and R74's certified right-endpoint lower bounds. The upper bracket is 1 through 3 and \(1+I(s-1)-s\log(s-2)/(s-1)\) thereafter; the lower bracket is R74 §1. Integrating the derivative over a terminal interval of normalized length g gives at least
\[
          \frac{2}{A}\,c(x/Y)\,\frac{g}{x(x-g)}.
\]
Indeed increasing the residual lowers both the bracket and the inverse square. In the selected harmonic measure \(|du|/(u A)=4\,de/(1-2e)\), while the other factors stay \(dx_i/x_i,dY/Y\).

Take a mesh of width \(1/R\) on \(x_i,Y\). In the rest of this section S and a mean the **integer lower-index sum** and last lower index, y the lower index of Y. Let
\[
 b=2R-2S-y,\quad d=2R-3(y+1),\quad
 T=R/2-3(y+1),\quad P=y,\quad D'=3(a-y-1).
\]
On writing \(t'=4Re-3(y+1)\in[0,T]\), put \(H(t')=[\min(t',P)-(t'-D')_+]_+\).
Then \(x\le b/(2R)\), and if \(H>0\), \(g\ge H/(2R)>0\), since the first minimum is bounded below using the low Y in its increasing part and the high Y in its decreasing part. Also \(1-2e=(d-t')/(2R)\). Select \(c_i/M\le c(b/(2y))\) with ratio rounded **up** to the next multiple of \(1/128\), discarding ratios above 5. Using
\[
 \frac1{(1-H/b)(1-t'/d)}\ \ge\ 1+H/b+t'/d
\]
and \(dY/Y\) integrated at least \(1/(y+1)\), the credit before the other m harmonic weights is at least
\[
 \frac{4R c_i}{M d(y+1)b^2}
 \left(V+\left\lfloor\frac{A_6}{3d}\right\rfloor+
          \left\lfloor\frac{2B_3}{3b}\right\rfloor\right),          \tag{2}
\]
where \(V=2\int_0^T H,\ A_6=6\int_0^T t'H,\ B_3=3\int_0^T H^2\).
For \(p=P+D',\ r=\min(P,D',T),\ l=\min(r,(p-T)_+)\), the slices \(H\ge z\), \(0<z\le r\), are \([z,\min(T,p-z)]\). Thus
\[
 V=2Tl-l^2+2p(r-l)-2(r^2-l^2),\quad
 A_6=3T^2l-l^3+3p^2(r-l)-3p(r^2-l^2),\quad
 B_3=3Tl^2-2l^3+3p(r^2-l^2)-4(r^3-l^3).
\]
The equivalent second-difference formula for V is checked in the code.

## 3. Counting all ordered prefixes

Roll.cs uses \(Q=10^{13}\) and a descending-label recurrence. In each disjoint block \(L\le y<J\) use only decreasing integer indices \(i_1>\dots>i_m>y\). Build the prefix weights for all indices above L; the last-index test against the actual y occurs in (2). At depth j retain only
\[
   S_j+j+2(i_j+1)<R\quad(j\ {\rm odd}),\qquad
   S_j+j+(i_j+1)+J<R\quad(j\ {\rm even})
\]
in lower integer indices, so (1) holds. For even m also demand \(S+m+3(y+1)<R\). With fixed previous sum, accumulate the previous weights whose last index is strictly larger than i, divide down by \(i+1\), and write this as the entry at the new sum and last index i. Initialize at one index with \(\lfloor Q/(i+1)\rfloor\). By induction each entry divided by Q is a lower bound on the sum of harmonic volumes of its prefixes. For (2) sum these integers times the parenthesis over a first, using only \(S\ge(m+1)y\) (an optional discard). Round down the resulting credit at scale Q for each m,S,y. There is neither permutation multiplicity nor addition of two grids at the same position.

All ordinary integer calculations are checked, with explicit integer numerators and denominators in the final quotient represented exactly in decimal (scale zero). Even for \(R\le4800\), \(4R c_i\) times a nonnegative signed 64-bit sum is below \(3.55\cdot10^{27}\); the denominator is smaller. Subtract the remainder before exact integer division.

## 4. Certificate

Run **py -3 -B round75/lead/run75.py --replay** at the project root, with Python 3, NumPy and PowerShell 7. Without the flag it uses the dense stored integers and recompiles a smaller diagnostic grid. The separate sixth replay certifies the changed sixth price. The script asserts exact integer equality, not a tolerance on printed decimals. With \(R=4200\) and block length 8 the twelve numerators at scale \(10^{13}\), in order from the seventh to the eighteenth position, are
\[
 12816569622,\ 6907097464,\ 3015802431,\ 1513373588,\
 626789509,\ 203438120,\ 65452633,\ 9713309,\
 2565551,\ 202850,\ 45896,\ 1593.
\]
Their sum gives .0025161052566 in addition to [R75c](../correlation/high6.md). Thus with
\(H_X=2\prod_{p>2}(1-1/(p-1)^2)X/\log^2 X\), we obtain
\(\liminf T_{.265}/H_X>.91644309296\).
As before \(T_a\) counts \(X<n\le2X\) with \(P^-(n)>X^a\) and \(n+h_0\) prime, and \(N_a\) further requires \(\Omega(n)\le 2\). Leave the least-factor strip, true three-prime and true two-prime removals exactly as in R74. At \(\beta=.30438\) they cost less than .321932377354, .197068543947 and .397394802731 respectively. Consequently
\[
 \liminf N_\beta/H_X>
 \begin{cases}
 .06725 & \beta=.300,\\
 .02116 & \beta=.303,\\
 .005858 & \beta=.304,\\
 .001270 & \beta=.3043,\\
 .00004736 & \beta=.30438,\\
 .00000150 & \beta=.304383.
 \end{cases}
\]
Without the sixth refinement the price added to R74c alone already leaves more than .0006856 at .3042. This does not yet bound the prime component below by any positive fraction.
