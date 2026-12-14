# R95r-A · An interior slice of the derivative, not a terminal slope

Paper refinement in the original [R75](../../round75/lead/rolling.md) expansion using [R94r-E](../../round94/repository/tilt.md). No new distribution principle. Both signs below denote separate results. For \(X<n\le2X\), \(n+h_0\) prime, \(h_0=+2,-2\), write \(T_\beta\) for the count with \(P^-(n)>X^\beta\), \(N_\beta\) for that count with the added restriction \(\Omega(n)\le2\), and \(H=2\prod_{p>2}(1-(p-1)^{-2})X/\log^2 X\). We **replace**, rather than supplement, all twelve R75 entries for positions 7–18. In particular our two-sided conclusion at .305 requires neither an extension to the other sign of the community three-prime theorem nor that theorem in its original orientation. There is no prime-prime lower bound.

## 1. Which children can be changed?

Use the old accepted pair, the [R16 §1](../../round16/repository/third-mark.md) survivor identity, and the same limiting order as R75. We change only the rule at the end of the following prefix:
\[
 .2<u<.25,\quad b=(1+u)/2,\quad A=b-u,\quad e=(.25-u)/A,\quad 0<e<1/8,
\]
\[
 u>Ax_1>\cdots>Ax_m>AY>0,\quad 5\le m\le16,\quad S_i=\sum_{j\le i}x_j,\quad S=S_m,\quad a=x_m .
\]
The \(x_i\)'s encode selected descending prime labels in the sieve, **not** actual large factors of a final rough hit. Use only
\[
 S_i+2x_i<1\quad (i\text{ odd}).                                      \tag{1}
\]
As in R75, this reaches the prefix before Y using even just b, including \(3x_1<1\). Every intermediate positive child along the path passes the old cubic test; every negative one is present. Any intermediate change has kept its total level at least b. No R36b rejection is used.

Offer exactly \(D=\theta(u+AY)=b+A d\), with \(d=\min(Y/2,2e-3Y/2)\), \(\theta(t)=\min((1+t)/2,1-3t/2)\). An upper envelope for the parents is \(B=b+A d_0\), \(d_0=(2e-3a/2)_+\), when \(d>d_0\). Indeed this implies \(e<a\) and \(u+Aa>1/4\). Groups using u with another earlier mark are then on the decreasing branch; those not using u must pay the \(2u\) test, so cannot beat b, as in R75 §1. Any actual earlier upgraded D in this construction is also covered by B. The choice of level D is made only once at this prefix.

Take the following **integration variable**, not a second choice of level:
\[
 d_0<v<d,\quad W=Y-v,\quad
 S_i+x_i+W<1\ (i\text{ even}),\qquad
 S+2Y+W<1\quad(m\text{ even}).                                      \tag{2}
\]
If there is such a v, the old two-bin and HB construction of R75 with t equal to \(u+AY\) works:
* \(D>b>.6\) puts t in \((1/7,2/7)\). For every unmarked prefix the square requirement is \(S_i+x_i+Y<1+d\). For odd i this follows already from (1), and for even i from (2).
* For odd m, the position \(m+2\) is negative with an upper tail, and \(1-S-Y>Y\) by (1). For even m it is positive with a lower tail; \(1-S-Y+v>2Y\) by (2) suffices for the first square test of the new tail. Later square tests follow in either case from the ordinary cubic support. The small presieve multiplier, ordering costs and switch remain those of R75.

In the even case it is legitimate to use the new child when the old cubic test would not select it. The negative parent originally uses an upper polynomial: the exact upper-bounded survivor equals one minus the sum of the actual smaller survivors at **all** its eligible prime divisors, with the indicator of each divisor understood. Where the upper polynomial omits a term, the lower estimate on that survivor is zero. Replacing zero by a valid lower tail is allowed, independently of the signs of its values. This is the same reason one can insert a missing positive fourth child in [R71c](../../round71/correlation/fifth.md). If the actual old level does select this child, subtract its actual mean, bounded above by the lower profile at B. Otherwise subtracting that nonnegative profile is conservative. The profile is extended by zero up to ratio 2. In particular one does **not** assume that the upper envelope is realized. For the more restrictive verification below one may simply require \(S+3Y<1\) for even m as well, so every old term used is present even at b.

As in R75, initially keep fixed margins and exponents bounded away from zero, and evaluate the old restricted polynomial by its old grouping before making the new one. Old siblings are unchanged. Refine along exact comparisons; the projection of (2) onto the original coordinates only requires the lower endpoint for v to be below its upper endpoint. These are finitely many piecewise smooth cuts of zero boundary mass, and the derivative integrals on the fixed meshes are bounded. Only after refining and taking the large-X limits are the slack and presieve errors removed. As in R75 all changes are changes of means of valid polynomials; no ordering of pointwise values of different polynomials is needed.


## 2. Swap the two integrations

Denote by \(c\) the **unscaled** decreasing nonnegative derivative bracket from [R93r-C](../../round93/repository/cusp.md) and [R93r-D](../../round93/repository/early.md), for the upper profile with reversed sign when m is odd and lower profile when m is even. In the latter case we use it only above ratio 2. We may use just the part of the integral of the derivative over the v in (2). The point of the change of order is that at this very v the residual is \(A(1-S-Y+v)\); the lower estimate uses the slope **there**, not everywhere the terminal slope at the new level. Thus the increment, before the prime densities, is at least
\[
 \int_{\text{(2)}}\frac{2}{A}\frac{c((1-S-W)/Y)}{(1-S-W)^2}\,dv .
\]
In particular, disjoint v intervals do not entail counting the same replacement more than once.

In the measure \(|du|/u\prod dx_i/x_i\,dY/Y\) one has \(|du|/(uA)=4\,de/(1-2e)\). Put \(Y=W+v\), with unit Jacobian for the pair \(Y,v\). The condition \(d_0<v<d\) is exactly \(0<v<W\) and
\[
 \tfrac32 W+\tfrac52 v < 2e < \min(1/4,\ v+\tfrac32a).
\]
Always require \(a>Y\). Integrating first over e, the credit is bounded below by the integral over (1), the remaining conditions of (2), \(a>W+v,\ 0<v<W\) of
\[
 \frac{4c((1-S-W)/(W+v))}{(1-S-W)^2(W+v)}
 \left(\log \frac{1-\tfrac32W-\tfrac52v}{\max(3/4,\,1-v-\tfrac32a)}\right)_+
 \,dW\,dv\prod_{i=1}^m\frac{dx_i}{x_i}.                             \tag{3}
\]
Use only positive numerator and logarithm. This integrates legal weights, not the envelope alone.

## 3. Lower sums in integers

[Slice95.cs](Slice95.cs) uses mesh step \(1/R\). In the following \(w,j,i_1,\ldots,i_m\) are **integer lower indices** for \(W,v,x_1,\ldots,x_m\), respectively. Write \(S=\sum i_j,\ a=i_m,\ y=w+j,\ x=R-S-w\) in these integer units. Restrict \(L\le w<J\) to one block, \(0\le j<w\), and \(i_1>\cdots>i_m>L\). At each new index i, with previous sum s, impose
\[
 s+m+3i+2<R\quad(m\text{ odd}),\qquad
 s+m+2i+1+J<R\quad(m\text{ even}),
\]
where m here is the **new length**, starting at 1. These are the upper-index tests of (1) and (2) that involve the \(x_i\)'s only. For fixed length, sum and last index, keep a lower bound for the harmonic volume, scaled by \(Q=10^{13}\). From previous sum s count exactly the larger last indices by a descending suffix sum, multiply by \(2/(2i+1)\) and floor; at length 1 start with Q. Jensen gives this lower factor for each one-cell integral of \(dx/x\). For even m also require \(S+m+w+1+2(y+2)<R\) at pricing time. [Slice95Safe.cs](Slice95Safe.cs) instead requires \(S+m+3(y+2)<R\), a stronger condition since \(y=w+j\). The code also drops cells with \(x\le y\). All extra cutoffs can only discard positive contributions.

For the log in (3) evaluate W and v at the **upper** edges, a at its lower edge. This is conservative: the numerator decreases in W, and when the ratio exceeds one, the logarithm is decreasing in v even on the nonconstant denominator branch since \(5/2>1/(3/4)\). Put
\[
 d=R/2-3w-5j-8,\qquad
 \tau_a=\frac{\min(3(a-y-2),d)}{3R/2+d}\qquad(a>y+2,\ d>0).
\]
Then the resulting log is \(-\log(1-\tau_a)\). Let the retained prefix weights be \(p_a\) (integers), \(M_0=\sum_{a>y+2}p_a\). Compute \(q=\lfloor\sum p_a\tau_a\rfloor\) exactly by two suffix sums of \(p_a,a p_a\), splitting at \(a=y+2+\lfloor d/3\rfloor\). For \(M_0>0\) take
\[
 z=q+\lfloor q\lfloor512q/M_0\rfloor/1024\rfloor
       \le \sum p_a(\tau_a+\tfrac12\tau_a^2)
       \le \sum p_a[-\log(1-\tau_a)]
\]
by Cauchy. In this formula all a sums are over \(a>y+2\).


At \(K=256\), take \(i=\lceil Kx/y\rceil\); the lower price \(c_i/M,\ M=10^5\), uses upper7 through ratio 7 if odd (index \(\max(0,i-3K)\)), lower6 through ratio 6 if even (index \(\max(0,i-2K-1)\)); later values are zero. Since the argument of c is at most \(x/y\), take the lower integer price
\[
 \left\lfloor\frac{4R\,c_i\,10^{10}}{M x^2(y+2)}\right\rfloor .
\]
This includes the area \(1/R^2\) in W and v, and the bounds \(x/R,(y+2)/R\) on the two denominators. Multiply by z and accumulate per depth, dividing down by \(10^{10}\); carrying partial sums does not discard a remainder. All integer recurrences and totals use checked arithmetic. A depth with no retained cell contributes zero.

## 4. Receipts

Run **py -3 -B slice95.py --replay** (all nine meshes), **--middle** (through 4200), or **--short** (through 1200). No flag uses the stored receipts with SHA checks. [slice95.py](slice95.py) binds both files and uses the exact earlier accounting; that accounting does not rebuild its own historical grids. The present replacements cost no extra prime inputs. Here are the **sums of the 12 depth numerators** on the scale \(10^{13}\). Each chosen entry stands alone.

|R|block width|stricter even criterion|full|
|---:|---:|---:|---:|
|600|4|13932205999|15274994184|
|1200|6| |25563864051|
|2400|8|30645564010|33708827686|
|4200|10|34670577346|38161685725|
|6000|10| |40216131481|
|8400|12| |41610877855|

The last row **minus** the old .0025161052566 increases the lower ledger after E by .0016449825289. The earlier estimates for upper costs retain their original bins (including .3045 clipping on the extra credits). Therefore
\[
 \liminf T_{.265}/H>.92561660779268,
\]
\[
 \liminf N_{.305}/H>.00083336,\qquad
 \boxed{\liminf N_{.305054}/H>.00001006}\qquad(h_0=\pm2\text{ separately}),
\]
\[
 \liminf N_{.305}/H>.00164770,\qquad
 \liminf N_{.305108}/H>.00000118\qquad(h_0=-2\text{ with the source theorem}).
\]
The latter direction \(h_0=-2\) corresponds to p prime, \(p+2\) prime or semiprime with every factor above the given power of X. As in [R94r-B](../../round94/repository/rows.md), one can also use its width \(1/346\) at .3045 with coefficient still exceeding .0000058 in that direction. The latter optional removal keeps B's separate hypotheses.

Two separate sensitivity checks at .305 in **both directions**:
1. Use E with just the **stricter** 4200 variant, no insertions at previously missing children: the surviving lower coefficient exceeds .00013933.
2. Omit the entire E adjustment to positions three through six; starting from D with the **full** 4200 mesh here, the coefficient is still above .00000118.

Neither calculation proves any positive lower bound for genuine twins. These are internal paper estimates, not a Lean build or an assertion of global priority.
