# R78 | A genuine signed correlation and its reflected phase

**Paper result on the original displacement, under the same sieve inputs as [transfer](transfer.md) and R34.** These use \(a=.170\) throughout. We bound one signed correlation itself, not just an expression containing a twin count. The matching estimate after reflection is open.

Use \(Y=1_{P^->X^a}\), \(P,F,G,D,E\) its five successive layers by \(\Omega\), including multiplicities. There are no others for sufficiently large X since \(6a>1\). D here is the four-factor layer, not the reference set of [transfer](transfer.md). As in [R76](../../round76/lead/signed.md), write \([A,C]\) for the symmetric average of the sums of \(A(n)C(n+2)\) and \(C(n)A(n+2)\) on \(X<n\le2X\), divided by \(H=\mathfrak S_2X/\log^2X\). Use no conjugates. Put
\[
 f_z(n)=Y(n)z^{\Omega(n)},\quad Q(z)=[f_z,f_z],\quad
 z_\pm=(\pm1+i)/2,\quad I_\pm=\Im Q(z_\pm),\quad B=[P,P].
\]
In particular these are single completely multiplicative weights of modulus at most one (depending on X through the rough gate), paired with themselves. The claim is
\[
 \boxed{\liminf I_+>.26025728,\qquad\liminf(I_-+B)>.26124608,\qquad
       \limsup(I_+-I_--B)<.000123599.}                            \tag{1}
\]
Thus a bound \(\liminf I_-\le .2612\) **or** \(\limsup(I_+-I_-)\ge.000124\) would suffice for a positive lower bound on \(\limsup B\). Neither one follows from the first inequality. In particular an absolute little-oh estimate generalised to every phase would be false at this cutoff.

## 1. The three costs, with the same denominator

Let \(T=[P,Y]\), \(U=[G,Y]\), \(V=[D,Y]\), \(W=[E,Y]\). Both orientations of [transfer §2](transfer.md) give \(\liminf T>3.126757419\). For \(j=3,4,5\) write \(m_j\) for the ordinary unshifted one-end mass in units \(X/\log X\). Use [R34c (1)–(2)](../../round34/correlation/rough-prices.md), with *both* arguments cut at a, retaining upper improvements only through the \(1/6\) row. Each input of order at least three has the required smallest prime of exponent in \([a,1/3+o(1)]\); the rest is a bounded-multiplicity product. The smallest-prime partition, comparison endpoints and local densities are exactly those of that argument. Both sides are genuine rough numbers; the cutoff in the upper trial is **not** .2. Smooth upper envelopes on the dyad give the asserted unsmoothed limsup after sending their excess width to zero; weights are nonnegative here. This yields componentwise
\[
 \limsup(U,V,W)\ \le C\,(m_3,m_4,m_5),\qquad
 C=\frac{10}3\left(1+\int_1^{26/17}\frac{\log v}{1+v}\,dv\right)-.030438709633953
   <3.474449068 .
\]
The mass upper bounds from [transfer §2](transfer.md) are respectively .651038998, .065482733 and .000569180. For the integral put \(x=1-1/v\); expand \(-\log(1-x)/((1-x)(2-x))\). Its coefficients \(b_k=(H_k+b_{k-1})/2,\ b_0=0\), with \(H_k=\sum_{j\le k}1/j\), satisfy \(b_k\le k\). After integration through index 99 at \(x=9/26\) bound the rest by \(x^{101}/(1-x)\). [mirrors.py](mirrors.py) uses the exact unrounded upper rationals for all decisions, then checks the following comparisons on the fifteen basis tables.

## 2. Exact signed comparison

For \(s=j+k\) ranging from 2 to 10 the prices \(\Im(z_+^s)\) are
\[
 (1/2,\,1/4,\,0,\,-1/8,\,-1/8,\,-1/16,\,0,\,1/32,\,1/32).
\]
Reflection preserves each odd s and negates each even s. Bounding each bad entry by the indicated **row** weights gives
\[
 \begin{split}
 2 I_+ &\ge T-U-\tfrac32(V+W),\\
 2 I_- &\ge T-2B-U-\tfrac32V-\tfrac12W,\\
 I_+-I_-&=B-\tfrac12([P,E]+[F,D])-\tfrac14[G,G]+\tfrac1{16}[E,E].
 \end{split}
\]
For example the global entrywise bound in the first line is \(2\Im(z_+^{j+k})\ge (d_j+d_k)/2\), \(d=(1,0,-1,-3/2,-3/2)\); in the second change the last entry to \(-1/2\) and compensate the \(1,1\) entry separately. The last line and \([E,E]\le W\) now prove (1). In the first line one counts a signed sum on *all* actual double-rough pairs, with price zero at total order 4 or 8, not a lower bound for any one positive atom.

There is also a simple family of unconditional one-sided bounds. For \(z=r e^{i\theta},\,0<r\le1,\,0<\theta<\pi\), the rotation
\[
 \frac{\Im(e^{-4i\theta}Q(z))}{2r^3\sin\theta}
 \le (1-\cos\theta/r)B-T+U+2V+3W
 < (1-\cos\theta/r)B-.40378999
\]
holds for all sufficiently large X, uniformly. Indeed the total-order s multiplier is \(-\cos\theta/r\) at 2, \(-1/2\) at 3, and at most \((s-4)/2\) thereafter by the sine addition formula. This excludes nonreal zeros throughout \(\Re z\ge|z|^2\), by symmetry. At the real right endpoint \(Q(1)>0\); at 0 there is always a forced factor \(z^2\). For any **fixed** nonreal point of the unit disk, if \(B=o(1)\) the rotated statistic must stay strictly negative. This necessary condition is not an existence claim about a zero or a sign change.
