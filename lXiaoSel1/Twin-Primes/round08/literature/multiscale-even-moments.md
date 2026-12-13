# R8 / All fixed even moments after bounded multiscale coordinate changes

**Paper lemma for independent checking.** This is a different family of transforms than the single curved Mellin coordinate. The shift remains exactly \(+2\). With the same scalar targets as [the averaged window](../lead/averaged-window.md), one can erase a proportion \(L^{-1-\eta}\) on **each** dyad for any fixed \(\eta>0\), even with data-dependent deletion sets. This does not estimate the rest of the signed double spectrum. The moment proof uses no conjectural or marked distribution statement.

## 1. Fresh coordinates and theorem

As in [R7](../../round07/lead/curved-window.md), let \(X\) be a large integer, \(I=(X,2X]\), \(L=\log X\), \(S=2\prod_{p>2}(1-(p-1)^{-2})\). Take g from the P or E tests there, fixed as a function of the data before the auxiliary coordinate is chosen. The only support property we use is
\[
 |g(m)|\ll 1_{P^-(m)>X^{.01}}.
\]
Write \(\Theta(m)=\theta(m+2)-W_w(m+2)\), where \(\theta(n)=(\log n)1_{\mathbb P}(n)\), \(w=\log L\), and \(W_z(n)=1_{P^-(n)>z}\prod_{p\le z}p/(p-1)\). The latter term is **not** supported on fixed-power rough numbers.

Fix an integer \(k\ge2\), \(\gamma=1/(4k)\). Partition \([1,2]\) into the dyadic cells of length \(2^{-j}\) for each \(0\le j\le J=\lceil\log_2 X\rceil+5\); write \(\mathcal D\) for these cells at all levels. Use independent real parameters \(z_D\) with a common fixed smooth probability density compactly supported on \((-1,1)\). Put
\[
 \phi(x)=x+c_\gamma\sum_{D\in\mathcal D}
    |D|^\gamma z_D\int_1^x1_D(t)\,dt,\qquad c_\gamma=(1-2^{-\gamma})/40.
\]
At almost every point, one cell per level contributes to the derivative; thus \(3/4\le\phi'\le5/4\), and the same two-sided bounds hold for difference quotients. Define
\[
 F_f(\tau)=\frac1X\sum_{m\in I}f(m)e^{i\tau\phi(m/X)},\quad
 T=X^{13/15-\delta_0},\qquad 0<\delta_0<1/30.
\]
For \(T\le U\le XL\) the following bounds are uniform in **deterministic**, possibly data-dependent inputs:
\[
 \begin{split}
 \mathbf E\!\int_{U\le|\tau|\le2U}|F_g|^{2k}\,d\tau
  &\ll_k U^{1-k}\big(L^{-2}+U/(XL)\big)^k,\\
 \mathbf E\!\int_{U\le|\tau|\le2U}|F_\Theta|^{2k}\,d\tau
  &\ll_k U^{1-k}\big(1+UL/X\big)^k .                              \tag{1}
 \end{split}
\]
Expectation is over the coordinates, not over primes. The constants are not claimed uniform in k.

Use an even real \(\psi\in C_c^\infty(-1/5,1/5)\) with \(\psi(0)=1\), \(\widehat\psi(s)=\int\psi(x)e^{-isx}\,dx\). For each \(U=2^j T\le XL\) take \(I_U=\{\tau:U<|\tau|\le\min(2U,XL)\}\) and any measurable set of deletions \(\mathcal B_U\), which may depend on the coordinates and spectra, satisfying \(\mathbf E|\mathcal B_U|\le \epsilon_X U\) in that dyad. Then
\[
 \frac1{SX/L}\sum_{m\in I}g(m)\Theta(m)
  =\frac L{2\pi S}\operatorname{Re}
     \sum_U\mathbf E\!\int_{I_U\setminus\mathcal B_U}
        \widehat\psi(\tau/X)F_g(\tau)\overline{F_\Theta(\tau)}\,d\tau
      +O_k(L\epsilon_X^{1-1/k})+o(1).                              \tag{2}
\]
For fixed \(\eta>0\) take \(\epsilon_X=L^{-1-\eta}\), and fix \(k>1+1/\eta\). Both errors tend to zero. There is no change of selector after the randomization and no change of k with X.

## 2. Two-point support bound used in the count

Let \(\mathcal A\) consist of integers i in I with \(P^-(i+b)>z\), for \(b=0\) or 2 and \(z=X^{.01}\) or \(w\). Write \(\ell_z=\log z\). In any interval of length \(V\ge X^{.2}\), the number of i with both \(i,i+d\) in \(\mathcal A\) is
\[
 \ll V\begin{cases}
  1/\ell_z,& d=0,\\
  R(d)/\ell_z^2,&d\ne0,
 \end{cases}
 \qquad R(d)=\prod_{p>2,\ p\mid d}\frac{p-1}{p-2},\qquad
 \sum_{1\le d\le Y}R(d)\ll Y.                                      \tag{3}
\]
For completeness, use the [elementary Selberg argument](../../round05/literature/row-psd-radius.md) with depth \(X^{.01}\), supported only on odd primes \(\le z\), and one forbidden residue if \(p\mid d\), two otherwise (one throughout for \(d=0\)). With these local counts \(\nu(p)\), the main coefficient is the reciprocal of the truncated product sum with factors \(\nu(p)/(p-\nu(p))\). It is at most a constant times \(\prod_{2<p\le z}(1-\nu(p)/p)\): truncate the Euler product first at \(\min(z,X^{.01/8})\), use Markov on the log of the sampled divisor as in [R6 §2](../../round06/literature/third-integer-normalization.md), and compare the omitted product by Mertens. The rounding error \(O(X^{.04})\) is negligible. Each exceptional prime for \(d\ne0\) contributes the ratio \((p-1)/(p-2)\). The harmonic-free average follows by expanding \(R(d)=\prod_{p>2,\ p\mid d}(1+1/(p-2))\) and bounding the mean by \(\prod_{p>2}(1+1/(p(p-2)))<\infty\). This avoids taking a worst-case logarithmic loss on each pair.

## 3. A multiscale collision count

Consider two k-tuples of integer indices in \(\mathcal A\), with normalized positions \(x_i=m_i/X\in[1,2]\) and signs \(+1\) for one tuple, \(-1\) for the other. Order the \(2k\) signed positions nondecreasingly, breaking ties deterministically. Define the step function
\[
 H(t)=\sum_{i=1}^{2k}\epsilon_i1_{t\le x_i},\qquad
 \Delta=\max_{D\in\mathcal D}|D|^\gamma\left|\int_D H\right|.
\]
Thus \(\sum_i\epsilon_i\phi(x_i)\) has coefficient \(c_\gamma|D|^\gamma\int_D H\) at \(z_D\). We prove, for \(0\le r\le X^{-1/2}\),
\[
 \#\{\text{tuple pairs in }\mathcal A:\Delta\le r\}
   \ll_k X^k\big(1/\ell_z+Xr/\ell_z^2\big)^k.                       \tag{4}
\]
The following argument is a count, not a claim of independent prime events.

**Geometry of an excursion.** Fix the order of the signs and cut the word at every return of its partial sum to zero. There are \(1\le n\le k\) blocks, called excursions, of lengths \(2m_j\), \(\sum m_j=k\). On every positive gap between successive positions of an excursion the step function is of one sign with absolute value at least 1. Between excursions it vanishes. A gap of length h contains a dyadic cell of length at least \(h/4\); the finite grid suffices since nonzero gaps are \(\ge1/X\). Therefore the total width \(d_j\) of any excursion is \(O_k(r^{1/(1+\gamma)})\), including zero-width ties.

Let \(A_j\) be the **integer** first position of excursion j. The successive anchor distances have dyadic sizes
\(V_j\le\max(1,A_{j+1}-A_j)<2V_j\) for \(j<n\); write \(v_j=V_j/X,\ v_0=v_n=1,\ u_j=\min(v_{j-1},v_j)\). We claim
\[
 d_j\ll_k r\,u_j^{-\gamma}.                                       \tag{5}
\]
If \(u_j\le C_k r^{1/(1+\gamma)}\) this follows from the preceding width bound. If \(u_j=1/X\) and the current width is nonzero, the same follows since some gap is at least \(1/X\), forcing \(r\gg X^{-1-\gamma}\). Otherwise take \(C_k\) sufficiently large. Each adjacent anchor lies at distance at least \(u_j\) in normalized units, and every excursion has width below \(u_j/16\). The one or two consecutive dyadic cells of lengths between \(u_j/8\) and \(u_j/4\) meeting the current excursion's interior cover it without meeting another excursion's interior. On those cells H cannot change sign. Its absolute integral covers at least \(d_j\), while \(\Delta\le r\) bounds the sum by \(O(r u_j^{-\gamma})\). Cells meeting only an endpoint can be ignored. This proves (5), valid also at the two edges and for \(n=1\).

**Counting the words.** For a fixed vector of dyadic distances, put \(A=1+Xr\). Without any sieve there are at most
\[
 \ll_k X^n A^{2k-n}
    \prod_{j<n}v_j\prod_{j=1}^n u_j^{-\gamma(2m_j-1)}
 \le C_k X^n A^{2k-n}\prod_{j<n} v_j^{1-2k\gamma}                 \tag{6}
\]
possibilities. Indeed the first anchor has at most X choices, each later one \(O(V_j)\), and its other \(2m_j-1\) integer positions lie within \(O_k(1+Xr u_j^{-\gamma})\) choices of their own anchor. A spacing touches only its two adjacent excursions. The exponent \(1-2k\gamma=1/2\) makes all dyadic sums bounded independently of X. If \(n<k\) the saving \((A/X)^{k-n}\ll_k X^{-1/2}\) over \(X^k A^k\) absorbs \(\ell_z^{2k}\), proving the required contribution. If \(n=k\) but any \(V_j<X^{.2}\), the corresponding dyadic sum gains \(O(X^{-.4})\) and the same conclusion holds.

It remains that \(n=k\), every excursion is an ordered pair and all anchor spacings are long. Fix the integer widths \(0\le h_j\ll_k Xr\,u_j^{-\gamma}\) of these pairs. The first anchor ranges on length X; later anchors, conditional on the preceding one, range on intervals of length \(O(V_{j-1})\) that can be enlarged to length \(3V_{j-1}\). Apply (3) successively with \(d=h_j\). This is a product of uniform upper bounds under the specified preceding anchors, not an assertion of independence. On summing all allowed integer widths, the bound for this vector of spacings is
\[
 \ll_k X^k\prod_{j<k}v_j\prod_{j=1}^k
       \left(\frac1{\ell_z}+\frac{Xr\,u_j^{-\gamma}}{\ell_z^2}\right)
 \ll_k X^k(1/\ell_z+Xr/\ell_z^2)^k\prod_{j<k}v_j^{1-2\gamma}.
\]
The first term in each bracket is exactly the diagonal-width allowance. Again the dyadic products sum geometrically. The bounded number depending on k of orderings, sign words and tie conventions is harmless. This completes (4).


## 4. The even moments

For \(|f(m)|\le D_0 1_{\mathcal A}(m)\), expand \(|F_f|^{2k}\). For a tuple pair, condition on all coordinates but one attaining the maximum defining \(\Delta\). This choice depends only on the integer positions, not the sampled parameters. Fourier decay of the common smooth density gives
\[
  |\mathbf E e^{i\tau\sum_i\epsilon_i\phi(x_i)}|
       \ll_{k,B}(1+U\Delta)^{-B}
       \quad (U\le|\tau|\le 2U)
\]
for each fixed B. Use (4) in the range \(\Delta\le1/U\) and on shells \(2^{v-1}/U<\Delta\le 2^v/U\) up to \(X^{-1/2}\), truncating the final shell there. The count grows by at most a factor \(O_k(2^{kv})\) **relative to the upper bound** at \(1/U\); the decay pays this. Beyond that threshold use even the trivial \(X^{2k}\) count and \(U X^{-1/2}\ge X^{1/3}\), with \(B=12k+50\). Multiplying by \(O(U D_0^{2k}/X^{2k})\) gives
\[
 \mathbf E\int_{U\le|\tau|\le2U}|F_f|^{2k}\,d\tau
   \ll_k D_0^{2k} U^{1-k}
        \left(\ell_z^{-2}+\frac U{X\ell_z}\right)^k .           \tag{7}
\]
For g take \(z=X^{.01},D_0=O(1)\); for \(\theta(m+2)\) take the same z but \(D_0=O(L)\). For \(W_w(m+2)\) take \(z=w,D_0=O(\log w)\) by Mertens; its parenthesis after absorbing the size bound is \(O(1+U\log w/X)\), which suffices. The elementary power inequality for the difference of the two output terms proves (1).

## 5. The exact window and the aggregate cost over all dyads

For any choice of coordinates, integration over all real \(\tau\) on the right of (2) gives exactly its left side. Indeed the resulting kernel is \(\psi(X[\phi(m/X)-\phi(n/X)])\); at distinct integers its argument has absolute value at least \(3/4\). The factor X from inversion cancels one X in the two finite transforms. Moreover
\[
 \int_{|\tau|\le V}|F_f(\tau)|^2d\tau
       \ll (X+V)X^{-2}\sum_{m\in I}|f(m)|^2
\]
uniformly by dominating with a Gaussian at scale V and summing the absolute kernel row using the same separation. This and the rapid decay of \(\widehat\psi\) pay \(|\tau|>XL\) with negligible error.

The entire low portion \(|\tau|\le T\) remains negligible **uniformly** in these coordinates. Here we use the short-interval argument in [R7 §§2–3](../../round07/lead/curved-window.md), not the second-derivative estimate there. In detail, convolution with the length \(1/T\) indicator and Plancherel bound its output squared norm by
\[
 \ll (T/X)^2\int_{\mathbb R}
   \left|\sum_{u<\phi(m/X)\le u+1/T}\Theta(m)\right|^2du.
\]
The two truncated endpoints cost \(O(L^2/T)\). The other intervals start at \(x=X\phi^{-1}(u)+2\) in the output variable, with \(du\ll dx/X\), and have length between \(.7X/T\) and \(1.4X/T\). Given any fixed A, round these starts to integers and cover the lengths by \(O(L^{A+10})\) values of mesh at most \(X/(TL^{A+10})\) up to rounding. [Guth–Maynard, Corollary 1.4](https://arxiv.org/pdf/2405.20552#page=3) with slack \(\delta_0/2\) gives relative error and exceptional proportion smaller than every fixed negative power of L, hence also after the union over lengths. Passing to log weights changes the sum based on the initial log by \(O((X/T)^2/X)\). The model has mean one on each full period \(Q=\prod_{p\le w}p\le L^2\) and error \(O(Q^2)\) at the edges. Rounding and the grid cost \(O(X/(TL^{A+9})+L)\) by the trivial pointwise bound. Thus the displayed squared norm is \(O_A(L^{-A})\), paying the low portion by Cauchy. Only the bi-Lipschitz bounds are required for this step.

Finally use Hölder with exponents \(2k,2k,k/(k-1)\) on the product of the coordinate probability space and frequency measure. By (1) the absolute normalized cost of deletions on \(I_U\) is
\[
 \ll_k L U^{1/k-1}
   \sqrt{(L^{-2}+U/(XL))(1+UL/X)}
   (\epsilon_X U)^{1-1/k}(1+U/X)^{-3}
 = O_k\!\left(\epsilon_X^{1-1/k}
       (1+LU/X)(1+U/X)^{-3}\right).
\]
The first summand of the frequency factor costs \(O(L)\) on the dyads below X by their number and \(O(1)\) above X. The \(LU/X\) summand costs \(O(L)\) in total by two geometric series. This proves (2), including the joint log price rather than a separate factor L for every band. Equivalently, after paying the same order of deletion one may require both transforms to be within \(O_k(\epsilon_X^{-1/(2k)})\) times their respective scales
\[
 \sqrt{L^{-2}/U+1/(XL)},\qquad \sqrt{1/U+L/X},
\]
by Markov. The remaining bulk still needs a **signed**, not absolute, estimate. No claim here transfers that estimate from or to a different family of coordinates.
