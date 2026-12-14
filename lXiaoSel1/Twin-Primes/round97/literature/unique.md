# R97-L22 · No second macroscopic split in the leading central sharp square

**Scope.** The actual square is \(A^2\), not the square of the unsigned incidence count \(A^\#\). Interchanging these at the start can spoil the saving. We use the sign at the lower end of \(v=\log(1/t)\) and an extra division at the upper end. This gives exponential concentration at the scale of [L19](angular.md); it does **not** make the unnormalized signed sum small.

## 1. Statement

Use [L21 §1](incidence.md) throughout: a positive list x of sum 1, unique smallest \(t\), valid oriented divisions S of the remaining labels when \(1/2-t<x_S<1/2\), and
\[
 A=\sum_{S\ {\rm valid}}(-1)^{|S|},\quad
 A^\#=\sum_{S\ {\rm valid}}1,\qquad
 d(S,R)=\min\{x_{S\triangle R},1-t-x_{S\triangle R}\}.
\]
On the ordinary simplex these are defined almost everywhere; on a squarefree n, \(x_i=\log_n p_i\), \(A(n)=\sum_{d\mid n,\ d<\sqrt n}\mu(d)\) exactly. Let \(E_l(\epsilon)\) mean the existence of two valid divisions at distance \(\ge\epsilon\). The distance is up to exchanging the two sides. Put \(I(c)=c-1-\log c\) and fix
\[
 0\le b<1-\log2,\qquad 0<\epsilon_0\le1/4,\qquad
 \epsilon=\epsilon_0 e^{-bl},\qquad c=2e^{b-1}<1 .
\]
We claim, as \(l\to\infty\),
\[
 \boxed{\quad 2^{-l}\bigg(\int 1_{E_l(\epsilon)}A^2\,d\mu_l^1
          +\limsup_X [I_l1_{E_l(\epsilon)}A^2]\bigg)
 \ll_{b,\epsilon_0} (1+l^4)e^{-I(c)l} .\quad}                         \tag{1}
\]
Here \(d\mu_l^1=\prod_{i<l}dx_i/(l!\prod_{i\le l}x_i)\);
\(I_l=1_{\mu^2(n)=1,\Omega(n)=l}\), and \([f]\) uses the true \(P(n+h)\) separately for \(h=\pm2\), divided by \(H=\mathfrak S_2X/\log^2X\) on \(X<n\le2X\), as in L21. At \(b=0\), \(I(c)=2/e-\log2>.04261\). The claim is empty for even l, but is relative to a nonvanishing ordinary squared mass at odd l. For \(b>0\) the admissible distance itself tends to zero exponentially.

As always this is fixed l first: apply [L19 (7)](angular.md) with the additional nonnegative piecewise planar tests in (1), and exhaust at the smallest coordinate as there. It suffices to bound the ordinary integral. We first prove two estimates that apply to a wider range of c and \(\epsilon\).

## 2. When the minimum is too large, keep the sign before squaring

For every fixed \(0<c<1\) we have
\[
         2^{-l}\int_{v\le cl}A^2\,d\mu_l^1\ll_c e^{-I(c)l}.             \tag{2}
\]
Set \(j=l-1,\ \tau=e^{-cl}\). Eliminate one reciprocal by symmetry on \(\min x_i\ge\tau\) as in L19 §4. With \(u=\sum_{i=1}^j y_i\), \(d\nu_j=\prod dy_i/(j!\prod_i y_i)\), and \(D_y(a)=\sum_{S}(-1)^{|S|}1_{y_S<a}\), the remaining integrand is at most \(4D_y(1/2)^2\), by reflection. Extend \(u<1\) to all u with a factor e and weight \(e^{-u}\). For each \(a\in[1/4,1/2]\) dilate \(y\mapsto 2a y\); the reciprocal measure is invariant, \(D_{2ay}(a)=D_y(1/2)\), the exponential weight can only increase and the new coordinates are \(\ge\tau/2\). Averaging over a and extending it to the real line bounds the left side before normalization by an absolute constant times
\[
 \int_{\min y_i\ge\tau/2} e^{-u}\int_{\mathbb R} D_y(a)^2\,da\,d\nu_j
 =\frac1{\pi j!}\int_0^\infty \Lambda(\xi)^j\,\frac{d\xi}{\xi^2},
 \qquad
 \Lambda(\xi)=2\int_{\tau/2}^\infty (1-\cos(\xi y))e^{-y}\frac{dy}{y}.
\]
This is ordinary Plancherel of a compactly supported step difference and nonnegative Tonelli. For \(\xi\le1\), \(\Lambda\le \xi^2\); for \(\xi\ge1\),
\[
           0\le\Lambda(\xi)\le2\min\{\log\xi,cl\}+C .
\]
Indeed removing the lower restriction gives \(\log(1+\xi^2)\); if \(\xi\ge1/\tau\), integration by parts on the cosine integral at \(\tau/2\) costs \(O(1/(\xi\tau))\) and the nonoscillatory part is \(2cl+O(1)\).

With \(w=\log \xi\ge0\), after normalization it suffices to bound
\[
  \frac1{j!}\int_0^\infty e^{-w}\left(\min(w,cl)+C\right)^j\,dw.
\]
Up to \(cl\), translate by C and apply the Gamma lower-tail bound at \(cl+C\), shape \(j+1=l\) and rate 1. Past \(cl\), the price is \(e^{-cl}(cl+C)^j/j!\ll_c l^{-1/2}e^{-I(c)l}\) by Stirling. This proves (2). In particular one must not pay a pointwise \(2^l\) factor when passing from \(A^\#\) to this part of \(A^2\).

## 3. When the minimum is small, use the third division

Now let \(c>\log 2+b\), so for all sufficiently large l, \(v\ge cl\) implies \(t<\epsilon/1000\). We prove
\[
    \int_{v\ge cl}1_{E_l(\epsilon)}(A^\#)^2d\mu_l^1
                   \ll (1+l^4)\epsilon^{-1}4^l e^{-cl}.               \tag{3}
\]
The square counts ordered valid pairs S,T. If \(d(S,T)\ge\epsilon/100\), the four-box estimate of L21 §3 bounds their integral by
\(\ll\epsilon^{-1}\int_{cl}^\infty e^{-2v}(4v)^{l-5}dv/(l-5)!
\le\epsilon^{-1}4^l e^{-cl}\).
If \(d=0\), each S has at most two such T. In the exceptional event every S has a valid R at distance \(\ge\epsilon/2\), so the same four-box estimate suffices.

Otherwise orient T so that \(\Delta=x_{S\triangle T}=d(S,T)\in(0,\epsilon/100)\). This costs at most two choices and flipping preserves validity. In the exceptional event choose a valid R at distance \(\ge\epsilon/2\) from S, as above. Orient R so that \(x_{S\triangle R}\le(1-t)/2\); overcount by summing over all such R. This gives a third independent window **if the flipped mass \(\Delta\) is charged on its own scale**. Write \(m=\lceil\log(1/\Delta)\rceil\), so
\[
          \eta=e^{-m}\le\Delta< e\eta,\qquad 1\le m\le v+1 .
\]
An unflipped label agrees in S and T. The two boxes of labels outside \(S\cup R\) and in \(S\cap R\) each have mass \(\ge(1-t)/4-t/2\), since their difference is at most t. The box \(R\setminus S\) has mass \(\ge\epsilon/4-t/2\). Even after removing all flips, we can therefore choose three unflipped labels, one from each of these boxes, with masses respectively
\[
                       \gg 1/l,\qquad \gg 1/l,\qquad \gg \epsilon/l .
\]
Choose one flipped label of size \(\ge\eta/l\). The four labels are distinct. In the constraints
\[
    \sum_{i\ne\min}x_i=1-t,\qquad x_S,\qquad x_R,\qquad x_T-x_S
\]
the last row is zero on the first three and \(\pm1\) on the fourth; the first three columns of the first three rows have determinant of absolute value 1. Thus after fixing all other variables, the four reciprocal factors cost \(O(l^4/(\epsilon\eta))\), and the three free widths cost \(O(t^3)\). Indeed \(x_S,x_R\) range in intervals of length t and \(|x_T-x_S|<t\); integration on the total simplex uses one coordinate eliminated with coefficient 1.

There are a bounded number of membership choices for the last pivot. The choices for the minimum and the four ordered pivots exactly replace \(1/l!\) by \(1/(l-5)!\) when upper bounding by all choices. Each other label has four choices of S and R, and T is then determined unless this label flips, which requires \(x_i<e\eta\). The reciprocal integral with multiplicities over \(t\le x_i\le1\) is thus at most
\[
                  4\{v+(v-m+1)_+\}=4(2v-m+1).
\]
This restriction is essential; a uniform eight choices would not offset the reciprocal cost of a small pivot.

Put \(j=l-5\). The remaining upper bound, with the minimum included, is
\[
 \ll\frac{l^4}{\epsilon}\int_{cl}^\infty
  \sum_{1\le m\le v+1}e^{m-3v}\frac{[4(2v-m+1)]^j}{j!}\,dv
 \ll\frac{l^4}{\epsilon}4^j e^{-cl}.
\]
For the last step set \(w=2v-m+1\); \(e^{m-3v}=e^{1-v-w}\) and the sum of \(e^{-w}w^j/j!\) over any translate of the nonnegative unit lattice is bounded absolutely by unimodality, its integral 1 and its maximum at most 1. This proves (3).

## 4. Balance and what is not implied

For the c of (1), \(c-\log2-b=I(c)>0\). Apply (2) and (3) to the two pieces of the true square using \(|A|\le A^\#\) only on the second one. This gives (1). On the retained set all valid divisions agree up to exchanging sides and moving labels of total mass \(<\epsilon\) between them. For example, any labels of size at least \(\epsilon\) must have identical allocations after choosing the appropriate global orientation relative to the first valid division.

Even this strong agreement allows many divisions in the light tail and does not determine their common contribution's sign. The normalized saving does not suffice to sum the original unscaled sharp low-order terms in the twin-prime criterion. It is also not an additive saving over L21; the same inputs are tested at different powers.

Check: unique97.py verifies the coarea determinant, pivot placement, lattice and balance bounds and the distance reductions on exact finite inputs, separately from the limiting proof.
