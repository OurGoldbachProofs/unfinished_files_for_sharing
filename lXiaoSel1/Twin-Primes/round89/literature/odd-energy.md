# R89a · Exact ordinary second moment of the odd half-threshold layers

**Conclusion.** The factorially small signed prices of [LD11 §4](../long-divisors/odd.md) conceal ordinary positive and negative prices that both tend to **infinity**. We compute the second moment, and use an antichain to get an explicit lower bound for each part. This rules out summing the existing positive and negative upper caps separately as a tail estimate. It is **not** divergence on a true shifted prime axis, nor a disproof of cancellation between layers. The singularity concerns the discontinuous half-threshold in the limiting coordinates, not arbitrary smooth sieve weights.

## 1. Precise size and first consequence

For a fixed odd \(k\ge3\) let \(x_i>0,\sum_{i=1}^k x_i=1\), \(x_S=\sum_{i\in S}x_i\), and
\[
 A_k(x)=\sum_{S\subset[k]}(-1)^{|S|}1_{\{x_S<1/2\}},\qquad
 d\nu_k=\frac{dx_1\cdots dx_{k-1}}{k!\prod_i x_i}.
\]
Then
\[
 \boxed{\quad J_k=\int A_k^2\,d\nu_k
   =\frac{2^{k+2}}{\pi^2}\sum_{m\ge1,\ m\ {\rm odd}}m^{-k-1}
   =\frac{2^{k+2}}{\pi^2}(1-2^{-k-1})\zeta(k+1).\quad}                   \tag{1}
\]
For \(C_k^*=\binom{k-1}{(k-1)/2}\), the pointwise bound \(|A_k|\le C_k^*\) is sharp. Indeed choose a smallest coordinate x and pair subsets by its inclusion. A subset of the other indices contributes exactly when its weight lies in \([1/2-x,1/2)\). Such subsets form an antichain as strict inclusion adds at least x. A uniformly random maximal chain of subsets of those \(k-1\) indices hits a fixed subset of size j with probability \(1/\binom{k-1}j\), and hits at most one member. This proves the bound. Equal coordinates give equality in absolute value. In particular
\[
 \begin{split}
 I_k&=\int A_k\,d\nu_k=(-1)^{(k-1)/2}\pi^{k-1}/k! \quad\text{by LD11 (7)},\\
 \int(\pm A_k)_+\,d\nu_k
  &\ge\tfrac12\left(J_k/C_k^*\ \pm I_k\right)
     \ge\left(\frac{4}{\pi^2}\sqrt{\frac\pi2}-o(1)\right)\sqrt{k}.
 \end{split}                                                           \tag{2}
\]
The last inequality uses Stirling along odd k. For any fixed k, LD11's ordinary limit proof in §3 also applies to the positive part, negative part and square of \(U_k\), in units \(X/L\): the tiny-factor estimate there bounds the absolute tail, and \(|U_k|\le2^k\) on its layer. Thus the **ordinary** positive and negative portions of \(U_k\) have limits \(\int(\mp A_k)_+d\nu_k\); its square has limit \(J_k\). By nonnegativity and considering any fixed finite list of k first,
\[
 \liminf_{X\to\infty}\frac L X
 \sum_{n\in I}\sum_{k>K,\ k\ {\rm odd}}(\pm U_k(n))_+=+\infty
 \qquad\text{for each fixed }K.
\]
This does not exchange two limits or rely on estimates uniform in k. The ordinary signed series alone tends to 1 after the signs of \(U_k=-A_k\) are used. A proof using a one-sided true-vs-ordinary cap such as 3.243310 in LD11 (5), without any new information, has a divergent **right-hand side** on either separate sign. It cannot certify an \(o(H)\) true-prime tail by that procedure. No lower bound on the true-prime tail follows.

## 2. Removing the radial divergence before taking a square

For \(z_i>0\), put \(R=\sum z_i,\ x=z/R,\ D_S=R-2\sum_{i\in S}z_i\). Ties form a null set. For \(\epsilon>0\) set
\[
 F_\epsilon(z)=\sum_S(-1)^{|S|}
   \left(\tfrac12+\frac1\pi\arctan(D_S/\epsilon)\right).
\]
Then \(F_\epsilon(z)\to A_k(x)\) almost everywhere. Use the radial measure
\[
 d\omega=(e^{-R}-e^{-2R})\prod_i dz_i/z_i .
\]
The subtraction here is essential, as each unregularized radial measure has infinite mass near 0. We claim
\[
 \lim_{\epsilon\downarrow0}\int F_\epsilon^2\,d\omega
      =(\log2)\,k!\,J_k.                                                \tag{3}
\]
Here is an integrable majorant, including the simplex faces. Pair by a smallest normalized coordinate \(x=x_1\) as above, write \(u=1-2\sum_{j\in S}x_j,\ 1\notin S\). A paired difference has absolute value bounded by \(C\min(1,x/|u|)\), independently of \(\epsilon/R\): for \(|u|\le4x\) use boundedness, otherwise the arctangent derivative at any intervening point is \(O(1/|u|)\) uniformly in that scale. Square and sum finitely many such terms with a constant depending on k. If \(x\ge1/16\) the domain is compact. For \(x<1/16,\ |u|\ge1/4\) the paired square is \(O(x^2)\); eliminating a largest coordinate costs only \(O_k(1)\) in its reciprocal, and all other unassigned coordinates cost at most \(O_k((1+|\log x|)^{k-2})\). If \(|u|<1/4\), there is a coordinate \(\gg_k1\) in S and one outside S other than the smallest. Eliminate the latter; use the former to integrate \(\min(1,x^2/u^2)\), at cost \(O_k(x)\). The remaining \(k-3\) coordinates cost at most a power of \(1+|\log x|\). Both bounds are integrable against \(dx/x\); the choices of large or smallest coordinates are finite. The radial integral \(\int_0^\infty(e^{-R}-e^{-2R})\,dR/R=\log2\) now proves (3) by dominated convergence.

## 3. Two frequencies, one telescoping logarithm

By the Abel integral for the arctangent and the alternating product over S,
\[
 F_\epsilon(z)=\frac{(-1)^{(k-1)/2}2^k}{\pi}
      \int_0^\infty e^{-\epsilon t}\prod_i\sin(tz_i)\frac{dt}t .
\]
At fixed \(\epsilon>0\) one may square and integrate either exponential \(e^{-bR}\), \(b=1,2\), separately: the bound \(|\sin(tz)\sin(sz)|\le ts z^2\) gives absolute convergence at all endpoints with these dampings. For \(t,s>0\),
\[
 \int_0^\infty e^{-bz}\sin(tz)\sin(sz)\frac{dz}z
  =\frac14 Q_b(t,s),\qquad
 Q_b(t,s)=\log\frac{b^2+(t+s)^2}{b^2+(t-s)^2}.
\]
This follows by product-to-sum and an elementary Laplace integral, or by differentiating with respect to the two frequencies. Hence
\[
 \int F_\epsilon^2\,d\omega
  =\frac1{\pi^2}\int_0^\infty\!\!\int_0^\infty
     e^{-\epsilon(t+s)}\left(Q_1(t,s)^k-Q_2(t,s)^k\right)
           \frac{dt}t\frac{ds}s .
\]
The difference is nonnegative. Remove the damping by monotone convergence and restrict to \(s=ty,\ 0<y<1\), multiplying by two. For fixed y let \(G(t)=Q_1(t,ty)^k\). Then \(Q_2(t,ty)^k=G(t/2)\), \(G(0)=0\), and \(G(\infty)=(2\log((1+y)/(1-y)))^k\). Integrating \(G(t)-G(t/2)\) over a finite interval against \(dt/t\) leaves just the two end intervals of log length \(\log2\); sending them out gives \((\log2)G(\infty)\). By (3)
\[
 J_k=\frac{2^{k+1}}{\pi^2 k!}
      \int_0^1\!\log^k\frac{1+y}{1-y}\,\frac{dy}y .
\]
Finally \(v=\log((1+y)/(1-y))\) gives \(dy/y=dv/\sinh v\); expanding \(1/\sinh v=2\sum_{m\ge1,\;m\ {\rm odd}}e^{-mv}\) proves (1) with no further limiting assumption.

## 4. Five-prime layer and numerical checks

Write \(P_5=\int(-A_5)_+d\nu_5,\ N_5=\int(A_5)_+d\nu_5\). The star classification in [LD11 §2](../long-divisors/odd.md) gives \(-A_5\in\{-6,-4,-2,0,2\}\) off the null boundaries. Thus
\[
 P_5-N_5=-I_5,\qquad J_5\le2P_5+6N_5,\quad
 P_5\ge(J_5-6I_5)/8>1.01467,\qquad N_5>1.82642 .
\]
The ordinary signed sum is only \(-.8117424\ldots\); both parts are substantial. This test is on the ordinary price, not the shifted-prime mass of the star region.

Run **py -3 -B odd_energy_check.py**. Machin's formula with an alternating remainder and an integral tail for the odd zeta sum verifies \(12.98787880452<J_5<12.98787880454\) and the displayed bounds. The script also checks 9884 sorted toy shapes at odd k from 3 to 11 and the sharp half-threshold on true \(n+h\) prime rows at \(X=2^{18}\) (no taper, no extra roughness; not an asymptotic experiment). Among the five-prime rows, signs \((-6,-4,-2,0,2)\) occur with counts \((5,43,108,57,37)\) for \(h=-2\), and \((4,44,111,62,35)\) for \(h=2\).

**Related method, not an identity taken on trust.** Granville–Koukoulopoulos–Maynard, [Sieve weights and their smoothings, Thm 1.3](https://ora.ox.ac.uk/objects/uuid%3Ae98d42bb-2cb1-47b9-9809-14fb82499ab5/download_file?safe_filename=sieveweights-single-abstract-version.pdf&type_of_work=Journal+article#page=9), study moments of truncated Möbius divisor sums. We use no asymptotic from that paper to evaluate the fixed-\(\Omega\), moving half-threshold simplex; (1) is proved above. No assertion of novelty or unavailability of earlier forms is made.
