# R86 · A positive least-prime-factor band just above the .2 cutoff

Paper calculation on the existing distribution inputs. It is **not** a twin-prime result. Keep the notation and orientations of [R84c](../../round84/lead/joint.md). In particular
\(L=\log X,\ H=\mathfrak S_2X/L^2,\ \mathfrak S_2=2\prod_{\ell>2}(1-(\ell-1)^{-2})\)
(product over primes), \(P=1_{\mathbb P}\), and \(Y_a=1_{P^->X^a}\).
For each fixed \(h=2,-2\) we obtain
\[
 \liminf_{X\to\infty} H^{-1}
 \#\{X<n\le2X:n\text{ prime},\ X^{.2}<P^-(n+h)\le X^{.202}\}
 \ \ge\ .00066479366252.                                      \tag{1}
\]
The right endpoint is not asserted optimal. In particular the input is prime, **not** merely a long integer axis. The other endpoint is certainly composite and may have more than two prime factors.

## 1. Separate the hard outer sliver before expanding a third mark

Use base-X exponents \(v,y,z\) for actual primes selected in the shifted integer. First mark \(p_v\), with \(.2<v\le .202\). Conditional on this divisibility, let \(I(s)\) signify that there is no smaller-prime obstruction of exponent below s. Up to null endpoint conventions, for \(w=.101,\ c=.191\) the exact requirement is
\[
 I(v)=I(w)-\sum_{w\le y<v,\ p_y\mid n+h} I(y).
\]
Use half-open intervals consistently; the sum removes precisely the least obstructing prime. Summing the left side over \(p_v\) counts each successful input once. On the right, multiplicities of v are intentional. Powers of any marked prime can also be discarded at \(o(H)\) in the true counts, by summing \(O(X/p^2+1)\) over possible primes up to \(\sqrt{3X}\); all multiplicities on these compact bands are bounded.

Write
\[
 \theta(t)=\min((1+t)/2,1-3t/2),\qquad d=\theta(v)-v=(1-v)/2,\qquad
 G(b,z)=\begin{cases}2\log(b/z-1)/b&2z<b\le4z,\\0&b\le2z.\end{cases}
\]
Use a lower suffix at limiting level d on \(I(w)\); for \(w\le y\le c\) use the upper suffix at \(d-y\). In the three-slot transfer for the genuine prime input (see §2) detach v in slot 2. The other two slots have total capacity d, and \(2y<d\) throughout. Subsequent square-prefix tests follow as in [R76c §2](../../round76/correlation/cap.md). The harmonic element for each fixed mark is \(dv/v\), etc., from \(1/(p_v-1)\). At \(2<d/w<4\), \(1<(d-y)/y<3\), the ordinary limiting prices for lower and upper are \(G(d,w)\) and \(2/(d-y)\). Thus before improving any third position the computable part per unit \(dv/v\) is
\[
 G(d,w)-\int_w^c \frac{2\,dy}{y(d-y)}
           =\frac2d\log\frac{d-c}c .                           \tag{2}
\]
The outer sliver \(c<y<v\) is **not** included in (2); it must still be subtracted.

## 2. Improve the negative part of the upper suffix

At \(w<y<c\), unfold the upper suffix by its first-failure identity. The third selected mark of exponent \(0<z<y\) has a negative lower child at old residual \(b=d-y-z\) if \(b>2z\), and zero otherwise. We replace this child by one at \(a=D-v-y-z>2z\), requiring \(D>\theta(v)\) and \(a\le4z\). The lower bound for (1) increases in its limiting price by
\[
                      (G(a,z)-G(b,z))\,\frac{dy\,dz}{yz}         \tag{3}
\]
per \(dv/v\). This is not a pointwise comparison of two lower sieves. Each choice is used as a valid lower bound on the **same true** negative child, hence makes an upper bound for its parent. The improvement also works when that child was previously absent. We use no other replacements in this expansion.

Here are two sufficient offers for D. Use either, nowhere both.
* A: \(D\le\theta(v+z)\) and \(v+z+2y<D\).
* B: \(D\le\min\{\theta(y+z),1-v-y,(5-3(v-y))/8\}\) and \(2v+y<D\).

For details of the input transfer, follow the true P row in [R84c §1](../../round84/lead/joint.md), with its HB3, exact small-prime factor and [R27 §3](../../round27/correlation/axis-lower.md) treatment of one or two long free axes up to \(5/8\). For a medium SW axis of exponent \(u\in[2\sigma,1/3+\sigma]\), use the three tests
\[
               x_1\le u,\quad 2u+x_2+2x_3\le1,\quad
               2u+5x_2+2x_3\le2 .
\]
For \(t=v\) in (2), or \(t=v+z\) in A, use \((u,t,D-u-t)\) with total level \(D=\theta(v)\) in (2). In A the omitted y fits in one of the other two slots. In all cases here \(D-t>1/3\): on an improvement \(D>.6,\ .2<t<4/15\) by the offer. After charging the fixed marks, a lower list fits greedily in the two open slots by \(2z<a\) and the subsequent even cubic tests. In the base case for \(I(w)\), use \(2w<d\); for the upper list on \(I(y)\) use the odd cubic tests.

For B put \(t=y+z\); then \(a=D-t-v<v\), since \(D-t\le(1-t)/2<.4\). Follow the [second bridge](../../round85/lead/second-bridge.md), with a separate check since now \(v>.2\).
* For \(u\le a\) or \(u\ge v\), detach t in slot 2 with capacities \((u,t,D-t-u)\), putting v in slot 3 or 1, respectively.
* For \(a<u<v,\ u\le1-D-v\), use \((u,D-v-u,v)\), placing \(z,y,v\) in order. Here \(u>2z\) and \(D-v-u>D-2v>y\). The tests follow from \(D+u+v\le1\) and \(5D-3(u+v)\le 2D+3t\le2\).
* For \(a<u<v,\ u>1-D-v\), use \((u,D-y-u,y)\), placing \(z,v,y\) in order. Now \(D-y-u>D-y-v>v\). The tests follow from \(D+u+y<D+v+y\le1\) and \(5D-3(u+y)<8D-3+3(v-y)\le2\).

In each case the two open slots have combined residual a. Use compact interiors first, taking the same slack as in [R85c §2](../../round85/lead/corner.md): the outer conditions become \(u\le a-100\sigma\) or \(u\ge v+100\sigma\), reducing slots 1 and 3 by \(\sigma,49\sigma\); in the enlarged bridge reduce slots 1 and 2 by \(\sigma,500\sigma\), covering the at most \(100\sigma,300\sigma\) excesses in the two tests. Use common actual suffix level \(a-600\sigma\); use corresponding common reductions on the old levels. The admissible modulus assignment, **not** the actual sieve weight on a given child, can vary by input axis. In the no-medium case the same signed weight works by the free-axis estimate since all D are at most \(5/8\). All true prime input classes are reduced at the odd marked moduli. The exact presieve, separating cutoffs and order comparisons on refined dyadic labels, and the limit order are those of R84c/R85c: fixed compact cells and slacks first, X to infinity, then presieve accuracy, then remove slacks and null boundaries. Only finitely many labels above a fixed presieve occur, and the three exterior marks lie in fixed compact ranges. The residual main-term integrals are the ordered harmonic prices, without a growing multiplicity loss.

## 3. Pay the sliver by reversing the direction on a true product

For \(c<y<v\), write \(n+h=p_vp_y m\), with every prime factor of m of exponent at least y. **This is the true product, not a majorant on the unexpanded m.** Its exponent \(b_0=1-v-y\) up to \(o(1)\) satisfies \(2y<b_0<4y\). At fixed v,y, per \(dv\,dy/(vy)\), its ordinary density in \(X/L\) units is at most
\[
 T(v,y)=\frac{1+\log((b_0-y)/y)}{b_0}+
                         \frac{(b_0-3y)_+^2}{12y^3}.
\]
Indeed one prime contributes \(1/b_0\); two give
\(\int_y^{b_0/2} ds/[s(b_0-s)]\); three give at most \(1/(6y^3)\) times the triangle of area \((b_0-3y)_+^2/2\). This is ordinary PNT and partial summation with the two exterior marks distinguished, not an assumption on the neighboring prime. For three primes the \(1/6\) divides orderings of m alone; it does **not** erase a distinct choice of \(p_v\).

Use the [R85e upper test](../../round85/lead/second-bridge.md) against that input, bounding primality of the opposite endpoint by its .2 rough condition. This is the reverse orientation, moving at most \(O(1)\) endpoints and keeping X unchanged. The true \(p_y\) axis at \(.191<y<.202\) supplies the required medium SW factor, and the complementary product has at most four ordered prime factors with bounded multiplicity. Fixed prime boxes separate the restrictions. A tested modulus prime can be larger than \(p_y\); as for S in R84c, actual reduced classes are unchanged, and removing principal coprimality costs at most
\(\sum_{d\le X,\,(d,n+h)>1}\tau(d)^C/\phi(d)\ll L^{C'}X^{-.191}\)
per genuine product. The placement uses the same .2 upper polynomial on the **tested** side; no new three-mark gains from §2 are used in this upper valuation. Thus the debit per unit \(dv/v\) is at most
\[
                     3.241\int_c^v T(v,y)\,\frac{dy}y .           \tag{4}
\]
Combining (2)+(3)−(4) estimates disjoint v slabs of the least-factor count, not an assertion pointwise at a specific prime modulus.

## 4. Integer verification and same-sample consequence

Run **py -3 -B round86/lead/band86.py** with PowerShell 7. Only [Band86.cs](Band86.cs) and [band86.py](band86.py) are needed. Write \(v\in[k,K]/R,\ y\in[i,I]/R,\ z\in[j,J]/R\), capitals one larger. Retain whole y,z cells in \((w,c)\times(.035,.106)\) with \(J\le i\). The two offers use the lower ends of their upper tests in units \(1/(8R)\), subject to strict lower guards evaluated at the upper ends. Use the larger eligible constant D **on the entire box**. Guard \(D>4(R+K)\) in these integer units, and \(a_1=D-8(K+I+J)>16J,\ a_2=D-8(k+i+j)\le32j\). The upper end of old b is \(b_2=4(R-k)-8(i+j)\). For \(g(s)=2\log(s-1)/s\) on \([2,4]\), \(G(a,z)=g(a/z)/z\); g is increasing since \(s/(s-1)-\log(s-1)>0\). Take the new ratio down to \(10^{-4}\) and old ratio up, clipping the old value at zero when \(b_2\le16j\). The lower and upper g tables use units \(10^{-7}\). Thus the cell contribution is at least
\(R(j\,g_{\rm lo}-J\,g_{\rm hi})/(jJIJ)\)
using real table values and \(dy\,dz/(yz)\ge1/(IJ)\) when the gain is positive. Use zero instead of a negative lower estimate. Round each positive cell down to units \(10^{-10}\).

For (2) take the lower d inside the log, upper d outside. For (4) integrate \(c\le y\le K/R\), taking upper \(b_0\) in the numerator, lower in the denominator, lower y elsewhere; round every charge up at \(10^{-14}\). The logs use \(2\operatorname{atanh}(x)\), \(0\le 2x\le1\), with thirty terms, a geometric remainder and explicit truncation allowance. For each positive v-cell score multiply by \(1/K\), rounding down to \(10^{-14}\); any negative **entire v-cell** can be discarded by nonnegativity.

| R | positive y,z cells (with v index) | sum of per-v (3) in \(10^{-10}\) units before v integration | lower in \(10^{-14}\) units |
|---:|---:|---:|---:|
| 2000 | 23433 | 2747667755 | 24278926265 |
| 20000 | 30116158 | 41947224542 | 66479366252 |

Use only the fine mesh. The first term on the right of R84c (2) is \([Y_{.206},P]_h\). By translation (1) holds with the input and tested side reversed and h replaced by \(-h\). The nested rough conditions imply
\[
  [Y_{.206},P]_h \le [Y_{.2},P]_h-[Y_{.2}-Y_{.202},P]_h .
\]
Thus the upper bound on W decreases by half the certified lower in (1), without changing any other term of that identity:
\[
   \boxed{\limsup W< 2.19809991345-.00066479366252/2
                     < 2.19776751662 .}
\]
Here \(W=R_{f',h}+1.5B+[G_{.265},P]_h/2\) is exactly the R84c combination, and the bound holds in both orientations separately. The sufficient condition \(\liminf R_{f',h}\le.71468\) for \(\limsup B>0\) remains unproved. No cost on S,V or D is changed, and there is no claim that a corresponding high-conductor block has this sign.
