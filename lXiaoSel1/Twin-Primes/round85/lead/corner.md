# R85c · Rerouting a missed third mark without changing the sieve weight by input axis

Keep all notation and paper inputs of [R85b](upper.md). The point here is a different **assignment of modulus factors**, not another refinement of its integration grids. At a fixed node we will use exactly the same child on every term of the input expansion, including terms bearing either sign. Only the proof of its distribution depends on the detected medium axis.

## 1. A gap in the square-prefix sufficient condition

Let \(p>q>r>0,\ p<.2\) denote the first three selected prime exponents, \(t=q+r\), and suppose
\[
 .2<t<4/15,\qquad 2p+t>\theta(t),\quad \theta(t)=\min((1+t)/2,1-3t/2),
 \qquad p+t+2r>\max(.6,1-1.5(p+r)).
 \tag{1}
\]
The second-position level is at most \(\max(.6,\theta(p+q))\).
The old third-position proposals containing p are at most \(1-1.5(p+r)\). The remaining proposal \(t=q+r\) fails the old square test \(2p+t<\theta(t)\). Thus every old third lower child is **absent** by the cubic criterion. No fourth or fifth gains have been charged here: both require \(p+q+3r<.6\). The same guard is built into R85b (2) at \(i=2\) for positions six and seven. The first negative position and second positive position remain untouched; the latter can be expanded to obtain this absent negative child.

Take a common total level
\[
                 p+t+2r<D\le \min(\theta(t),1-2p),\qquad d=D-p-t .
 \tag{2}
\]
Use a lower sieve of level d on the surviving factors below r. The new term is subtracted, by the exact first-failure identity in [R76c §2](../../round76/correlation/cap.md). A single comparison with **zero**, not the old upper tail as a whole, gives its credit. The resulting upper weight can still use all R85b gains in the other cells. On the present cells use no further substitution below this child.

## 2. Why all medium exponents are covered

Write \(u\in[2\sigma,1/3+\sigma]\) for the SW input exponent in R84c, not one of p,q,r. In the limiting capacities use the tests
\[
  x_1\le u,\qquad 2u+x_2+2x_3\le1,\qquad 2u+5x_2+2x_3\le2.
\]
We have \(x=D-t=(p+d)\), \(d<p\) by (1), \(d>2r\) by (2). Here \(D-t\) is **not** assumed to exceed \(1/3\) merely from \(D>.6\): it does exceed \(1/3\) because \(t<4/15\). After placing p,q,r leave two slots with combined residual d. The first lower-tail prime is less than \(d/2\), and the successive square tests follow from the even cubic tests; hence all remaining labels can be assigned by the same greedy argument as R76c.

* If \(u\le d\) or \(u\ge p\), take \((x_1,x_2,x_3)=(u,t,D-t-u)\). Put q,r together in slot 2. In the first case p fits into slot 3; in the second it fits into slot 1. The tests reduce to \(2D-t\le1,\ 2D+3t\le2\), both following from (2).
* In the uncovered interval \(d<u<p\), instead take **\((u,D-p-u,p)\)** and fix p alone in slot 3. Put r in slot 1 and q in slot 2: \(u>d>2r\) and \(D-p-u>D-2p>.2>q\). The two tests become
\[
       D+u+p\le D+2p\le1,\qquad
       5D-3(u+p)\le5D-3(d+p)=2D+3t\le2 .
\]
This is the missing assignment. Both slots still free after fixing p have, after charging q and r, combined residual \(D-p-q-r=d\).

For strict versions work on compact interior cells in (1)–(2), including \(d-2r>0\), allowing equality only in the two upper bounds in (2). In the first case use \(u\le d-100\sigma\) or \(u\ge p+100\sigma\); lower slot 1 by \(\sigma\) and slot 3 by \(49\sigma\). In the enlarged bridge \(d-100\sigma<u<p+100\sigma\) lower slot 1 by \(\sigma\) and slot 2 by \(500\sigma\): the largest excesses before reduction in its two tests are \(100\sigma,300\sigma\). Use the **same** actual suffix level \(d-600\sigma\) for both assignments, allowing the small presieve in slot 1. The compact margins cover all forced placements, including \(D-t-u>0\) in the outer case. In particular the switched branch permits preassigned labels in the two slots subsequently used by the sieve. At fixed cutoff, the number of labelled divisors of each slot product is bounded in terms of the cutoff alone; separate order, membership and size comparisons on fixed refined tuples just as in the original two-bin proof. The \(p\) in slot 3 is a prime modulus factor, not a congruence class of the input.

The one- or two-long-free-axes case uses the R84c HB3 rectangle proof through \(5/8\), since \(D\le\theta(t)\le5/8\); it does not require an axis choice. Coincidences on S, presieve replacement, ordering costs, orientation and the limiting order are unchanged from R84c/R85b. The upper improvement consequently works on P, S, V and on the same G,E cells. This reasoning would not justify picking a different numerical level on individual signed HB3 terms.

## 3. Directed lower integration

The price per unit genuine mass contributed by these new negative terms is the integral of
\(2\log(d/r-1)/d\) against \(dp\,dt\,dr/[p(t-r)r]\);
indeed \(q=t-r\) has Jacobian 1, and \(2<d/r<3\) on the used cells. Use a square mesh with integer R divisible by 30. Write \(p_0=i/R,\ t_0=j/R,\ P_1=(i+1)/R,\ T=(j+1)/R\). Take only \(1/6<p<1/5,\ 1/5<t<4/15\) and boxes passing
\[
 2p_0+t_0>\min((1+T)/2,1-1.5t_0).
\]
Choose the fixed within-cell numbers
\[
 \begin{split}
 d&=\min((1+t_0)/2,1-1.5T,1-2P_1)-P_1-T,\\
 l&=\max(.6-p_0-t_0,\,2(T-p_0),\,(4-10p_0-4t_0)/7).
 \end{split}
\]
Use \(l/2<r<d/2\) when \(0<l<d<P_1<T,\ 2d<3l\). Then (1)–(2) hold with \(D=p+t+d\). In particular \(d<p\) follows also directly from the strict test on \(2p_0+t_0\); hence \(2r<d<t\) and \(r<q<p\). The last entry in l is exactly the conservative test \(p+t+2r>1-1.5(p+r)\). A finite further partition lets the small slack tend to zero on these boxes.

Put \(b=d-l,\ U=d(2T-d),\ c=2(T-d),\ z=d-2r\in(0,b)\).
Then \(4r(t-r)\le U-cz-z^2\) and
\(\log(d/r-1)=2\operatorname{atanh}(z/d)\).
Use the first two positive terms of atanh and three geometric terms of \(1/(1-(cz+z^2)/U)\), omitting the positive cross correction from the second atanh term. Since \(|dr|=dz/2\), the cell gain is at least
\[
 \frac8{R^2P_1d^2U}\left\{
 \frac{b^2}2+\frac{b^4}{12d^2}
 +\frac{cb^3/3+b^4/4}{U}
 +\frac{c^2b^4/4+2cb^5/5+b^6/6}{U^2}\right\}.
\]
[corner.py](corner.py) takes units \(1/(14R)\), multiplies the bracket by \(60U^2d^2/b^2\) to make the polynomial integral, and rounds each final price down at scale \(10^{18}\). The scale conversion on the other factors is \((14R)^3\); all operations are on integers.

| R | positive cells | numerator in \(10^{-18}\) |
|---:|---:|---:|
|3000|4700|635266059577316|
|60000|2138122|785483832409169|

## 4. Same signed residual

Use only the second grid, rounded down once more to \(\Delta=.000785483832409\). Thus the single upper test through .2 now costs \(K''=K'-\Delta<3.240878231449\). Repeat the per-cell alternatives of R85b; do **not** simply subtract the new price from every triple. [jointcorner.py](jointcorner.py) gives new triple-discount integers \(1348230955662,\ 883853275542\) in \(10^{-15}\) units, caps \(.21067702990,.51965100421,.90219295881,.31513263590\) on S,V,D (as in R84c),Z respectively. The same identity as in R85b §3 gives
\[
  \boxed{.87222869347<\liminf W\le\limsup W<2.19823862264,\qquad
         \liminf(R_{f'}+1.5B)>.71466237552.}
\]
In particular \(\limsup R_{f'}<2.19823862264\). If the **unproved** upper condition \(\liminf R_{f'}\le .71466\) held, then \(\limsup B>.00000158\). At .71457 it would be \(>.00006158\). These are not lower bounds on B without that condition.

Replay *py -3 -B round85/lead/corner.py* and *py -3 -B round85/lead/jointcorner.py*. Both reuse only paper inputs from R85b, not new empirical assumptions.
