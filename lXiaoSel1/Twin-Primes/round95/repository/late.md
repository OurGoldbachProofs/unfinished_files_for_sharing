# R95r-B · One further child of a restored positive term

Use the notation and the paper inputs of [R95r-A](slice.md), in particular its **full** ledger (not the sensitivity variants). This is another piece of the lower comparison for \(T_{.265}\), not a separate improvement to the three-prime cost. All shifts and normalizations as in A.

## 1. A disjoint region

Take odd \(m=5,7,\ldots,15\). Retain \(S_i+2x_i<1\) for all odd \(i<m\), but require
\[
 a=x_m\ge(3m-5/2)^{-1},\quad x_{m-1}<2a,\qquad
 \delta=S+2a-1\ge0,\quad S=S_m.
\]
At the next position \(Y<a\) use a slice \(0<v<Y/2\) satisfying
\[
 \max(1.5Y+v,\ \delta+1.5a)<2e<\min(1/4,\ v+1.5a).
 \tag{1}
\]
Then \(d_0=2e-1.5a>\delta,\ d=\min(Y/2,2e-1.5Y)>v>d_0,\ e<a\).
These conditions make **two successive** choices possible:
* the positive position \(m+1\), with mark \(a\) and offer \(b+A d_0=\theta(u+Aa)\);
* the negative position \(m+2\), with mark \(Y\) and offer \(b+A d=\theta(u+AY)\).

In detail, \(x_1<1/3\) and the earlier cubic tests ensure arrival at the former. The unmarked square tests there require \(S_i+x_i+a<1+d_0\) for \(i<m\). For odd i this follows from the old cubic, and for \(i=m-1\) from \(x_{m-1}<2a\). For even \(i\le m-3\) we have \(x_i\le(m-i+1)a\): otherwise
\[
 S>\{m+i(m-i)\}a\ge(3m-4)a,
 \qquad S<1-1.5a
\]
by \(\delta<v<a/2\), a contradiction. Thus \(S_i+x_i+a\le S+2a<1+d_0\). The same final strict inequality permits the lower tail at \(a\). The second set of square tests follows from the first for \(i<m\), and for \(i=m\) from \(S+a+Y<S+2a<1+d_0\). The old residual at Y is \(1-S-Y+d_0>Y\); the new one is larger. Both offers are in the same open two-bin range as A, and their subsequent square tests are covered by the same cubic-tail argument.

To specify a single policy on the tree, choose the positive offer where these conditions have **some** extension \(Y,v\), before splitting by Y. No earlier level exceeds this offer: \(e<a\) places \(u+Aa\) on the decreasing branch, and the other cases are exactly as in A §1. At \(m=5\) the offer at \(a\) is the first sixth-position choice in [R94r-D](../../round94/repository/sixth.md); at \(m>5\) it is the even-m predecessor in A. It may be inserted where missing, or preferred to the old positive child by comparison of their whole means. If the predecessor was credited already, **keep its existing gain, never add it again**. All other lower-priced substitutions can be retained: historical debits for a child bound its actual old price by the optimum parent envelope, and the masks used to pay them remain supported. Position \(m+2\) is then paid only by the difference of upper means as in A. A did not use this difference when \(\delta\ge0\); neither do A's deeper terms survive a failed earlier cubic on this branch. The first failed odd index identifies m uniquely. All restrictions are interior linear inequalities or their projections (discard zero-measure boundaries); use the same fixed refinement and limiting order as A.

## 2. Integral and directed grid

In A §2 keep \(Y,v\) instead of \(W,v\). With \(L_0,U_0\) the endpoints of (1), the additional positive credit on the new domain is at least the integral against \(dY\,dv\prod dx_i/x_i\) of
\[
 \frac{4c((1-S-Y+v)/Y)}{(1-S-Y+v)^2 Y}
 \log\frac{1-L_0}{1-U_0}.
\]
For [Late95.cs](Late95.cs) let axis letters stand for **lower integer indices** at mesh \(1/R\), using \(y\) for Y. All earlier odd tests use upper endpoints. With \(Q=10^{13}\), aggregate descending cells as in A with each new factor \(2/(2i+1)\) and downward rounding. There is no earlier even test in this recurrence. For the final mark only, keep \(a<x_{m-1}<2a\) in index units by a difference of suffix sums (upper endpoint \(2a\) allowed). Use \(2a\ge R-S,\ (6m-5)a\ge2R\). The optional cutoff \(S+2a\le R+R/12\) is harmless.

For \(y\ge2v+2\), put
\[
 d'=2R-2S-2m-7,\quad L=3y+2v+5,\quad
 l_a=\max(L,7a-d'),\quad t_a=\min(R/2,3a+2v).
\]
Then \(2R L_0\le l_a,\ 2R U_0\ge t_a\). To have \(t_a>l_a\), test \(L<R/2\) and retain
\[
 a\ge y+2,\quad 7a<R/2+d',\quad 4a<d'+2v .
\]
These are exact strict tests, with nonpositive upper numerators discarded. For \(p_a\) the Q-scaled prefix weight and \(M=\sum p_a\), form
\[
 q=\left\lfloor\frac{\sum p_a(t_a-l_a)}{2R-L}\right\rfloor,\qquad
 z=q+\lfloor q\lfloor512q/M\rfloor/1024\rfloor\quad(M>0).
\]
Indeed \(2R-l_a\le 2R-L\); the same logarithm inequality and Cauchy as in A apply. The two extrema are evaluated separately by suffix sums of \(p_a,a p_a\), split at \((R/2-2v)/3,(L+d')/7\). With \(x=R-S+v+1-y\), use A's upper7 bracket at ceiling \(256 x/y\) through ratio 7 and cost \(\lfloor4R\,c_i10^{10}/(10^5x^2(y+1))\rfloor\). This includes both integration widths. The integer accumulator uses checked operations and carries as in A.

## 3. Receipts

[late95.py](late95.py) uses A's prior ledger (no regeneration of earlier layers), hashes, and the independently selectable sums below. **--short** regenerates meshes through 2400; **--replay** regenerates all six. Each replaces coarser values here.

|R|additional numerator, denominator \(10^{13}\)|
|---:|---:|
|600|168505216|
|1200|475135247|
|2400|754797541|
|4200|911465613|
|6000|982718973|
|8400|1032276739|

Hence \(\liminf T_{.265}/H>.92571983546658\). The previous upper prices give
\[
 \liminf N_{.305061}/H>.00000657\quad(h_0=\pm2\text{ separately}),\qquad
 \liminf N_{.305114}/H>.00001295\quad(h_0=-2).
\]
Only the latter uses the one-sided .15 theorem. These are rough prime-or-semiprime statements and give no positive twin-prime lower bound. Not formalized.
