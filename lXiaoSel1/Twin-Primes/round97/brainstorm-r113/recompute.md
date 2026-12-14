# R113 independent eight-prime ordinary credit

**Disposition:** exact local positive credit on the **same** LD71
nonnegative envelope, conditional on its already-used fixed-box transfer.
No true eight-prime density lower bound, no Lean check, no improvement
of the lower bound for true fixed +2 prime pairs. No R113 lead code read.

Source [LD70](../long-divisors/partners.md) 0E49DA0B,
[L48](../literature/pair-square.md) CA0530E0,
[LD71](../long-divisors/six-credit.md) 8D61B0FF.
[Independent lock](recompute-lock.md) CDDBB912 fixed all five domains
before calculation. The unchanged \(f,G=1-f,R,Q,Z,K\) are the same as
LD71, with \(K=324331/100000\). Preserve the original weighted
\(P(n+h)\) and \(H\), each sign h separately.

## 1. Which ledger term changes

In LD71 the nonnegative even residual after subtracting the existing
second-, fourth- and sixth-order credits is also reduced by \(\xi L_4\)
on the second line, \(\xi=1\). Write \(S_8\) for squarefree rows of
\(\Omega(n)=8\) and \(K_0\) for this note's compact window on all eight
exponents. Within \(S_8\) all earlier credit slots, the LD70 forced
term, \(V_3,V_4\), and \(L_4\) are absent. The even residual still has
the full \(R^2\) there. One may replace it by subtracting

$$
 S_8 1_{K_0}\,b_8,\qquad b_8=\min(R^2,(Q+Z)^2).
$$

This retains the old pointwise inequality because its right side
has \((Q+Z)^2+dY\) in addition to the residual on that layer, and
also leaves the new residual nonnegative and dominated by \(R^2\).
The imported upper box transfer is applied **once** to this modified
residual. The difference in ordinary upper-price integrals is
\(K\int_{K_0}b_8\,d\mu_8^1\). This is not a subtraction of two true
limsup values. One keeps the same square \(Q+Z\), \(m=1\),
the Gram invoice, previous ordinary refunds and all other signed
terms, not a new lower bound on actual \(S_8\) frequency.
Each endpoint boundary lies away from zero and adds no ordinary
measure; shrinking fixed thin boxes makes their transfer cost vanish.
The residual's domination leaves the same order and small-coordinate
tail control. The fixed-box K input is imported, not independently
proved here.

## 2. Independent bounds on the whole continuous window

The domain is the full translated clipped simplex
\(x_i\in[d,b]\) for all eight coordinates and \(\sum_i x_i=1\).
It is seven-dimensional, not an eight-dimensional Cartesian volume.
For the **unordered** \(x_1,\ldots,x_7\) parametrization the measure
is \(dx_1\cdots dx_7/(8!\prod_i x_i)\). It is symmetric; permutation
Jacobian in these coordinates has absolute value one, and equal-coordinate
faces are null. There is no second division after using 8!.

All vertices of the clipped simplex are permutations of a single
tuple: fill as many coordinates at b as possible, one at the remainder
if necessary, then the rest at d. This is because a point with two
strictly interior coordinates can be perturbed with opposite
increments and is not a vertex. The code constructs this tuple
in exact rationals.

**Bounding R.** For the five preselected domains every single argument
and every three-coordinate subset argument lies strictly within an
affine segment of the original \(f\) after its fixed smoothing
(derivative constant before .2057 minus the smoothing width and
between .3048 and .48 minus that width, respectively). Check each
subset range also with the complement bound from sum one. All
subsets of five or more are off support since \(5d\ge .48\).
Consequently

$$
 R=1-\sum_{|S|=1} f(x_S)+\sum_{|S|=2} f(x_S)
      -\sum_{|S|=3} f(x_S)+\sum_{|S|=4}f(x_S)
$$

is symmetric convex on the window. Its minimum is at all \(x_i=1/8\)
by averaging permutations; its maximum is at the single vertex orbit.
For the rational arguments of both points use [the independent R111
profile reconstruction](../brainstorm-r111/recompute.md) with scale
\(10^{-14}\) endpoints and a smoothing pad of \(4\cdot10^{-12}\).
Use opposite signs for adverse bounds of negative subset contributions
and retain \(f(0)=1\) exactly. This certifies an interval for every
real tuple, not a sample of its sign.

**Bounding Q+Z.** Let \(A=.125,D=.25,u=2.245,v=1.728\),
\(C=3973/8000\), \(P_-=\sum_i(A-x_i)_+\) and
\(P_2=\sum_{i<j}(D-x_i-x_j)_+\). Since all \(x_i<D\) and \(3d>D\),
the untagged \(Q\) is \(C-v-(u-v)P_-+v P_2\).
The tagged arm contributes
\(\sum_i a(x_i)(D-x_i)_+\) minus a nonnegative pair sum,
since all \(a\ge0\) and \(x_i+x_j\ge2d>A\).
On this window let \(a_{\max}\) be the largest old single-tag rate
there; \(\sum_i(D-x_i)=1\), so the positive part is at most \(a_{\max}\).
For \(Z\) the old primitive is supported below \(1/16\), while every
coordinate is above \(1/16\), so for each marked pair its only possible
divisor-subset term is \(B_{x,y}(0)\). With old \(0\le b<1\) and
support \(t<A-\max(x,y)\), it is nonnegative and at most
\((A-\max(x,y))_+\). Summing every old legitimate unordered pair at
most once and using \(\min(a,b)\le(a+b)/2\) bounds \(Z\le(7/2)P_-\).
For the smallest window \(d=.123\), \(Z=0\) since the old fine-grid
labels require their largest bin index \(\le122\); drop the negative
\(-(u-v)P_-\) term there. Thus an upper function for \(Q+Z\) is

$$
 C-v+a_{\max}+vP_2+cP_-,
 \qquad c=7/2-(u-v)\quad\text{(or }c=0\text{ if }d=.123).
$$

It is symmetric convex, so evaluate its maximum at the whole-window
vertex. This does not independently optimize Q or retune the old
L48 coefficients, and never counts Z as both an incremental refund
and part of \(Q+Z\).

**Measure.** Put \(E=1-8d\), \(w=b-d\). The mass with density
\(dx_1\cdots dx_7\), before ordering, is
\(\sum_{j=0}^8(-1)^j\binom8j(E-jw)_+^7/7!\) by
translation and inclusion-exclusion. Divide by \(8!\) for the
ordered count and multiply by \(8^8\) for the lower density
\(1/\prod_i x_i\ge 8^8\) via AM–GM. If \(R\in[l,u]\) and the
\(Q+Z\) upper function is \(\le q_0\), a lower bound on the
amplitude is \(\min(\max(0,l,-u),\max(0,-q_0))\). Square it,
multiply the mass lower bound and K; operations before display are
exact fractions.

## 3. Recompute and old rounding

Run **py -3 -B recompute113-simplex.py**, SHA D9DCDFDF.
No floating tolerance. Here are the directed results for all
preselected domains. The windows can overlap; **no sum** of them.

|all eight coordinates in|R upper|Q+Z upper|uniform amplitude lower|K times credit lower|
|:--|--:|--:|--:|--:|
|[.123,.139]|-3.45246242521765|-.988223|.988223|.000000000000070195147464|
|[.120,.160]|-3.43839588501345|-.475090|.475090|.000000000009902138919864|
|[.112,.144]|-3.19630763006663|-.569360|.569360|.000000004855345032188687|
|[.107,.149]|-2.84603011061652|-.420935|.420935|.000000021033060461881145|
|[.102,.149]|-2.49690969776393|-.361275|.361275|.000000042562532427151042|

On the best single window its vertex is the permutation of
(.149,.149,.149,.145,.102,.102,.102,.102); the exact AM–GM-adjusted
ordinary mass lower bound is >.000000100545625355544486.
The exact old LD70 inputs are 4.753045909558 and 4.748594742231.
Subtract the old **downward** L48 price .00108083345946 and
the full exact LD71 directed result
\(5054274412205(324331)/10^{20}=.01639257874384859855\).
The resulting first and second upstream numerical endpoints are
4.73557249735469140145 and 4.73112133002769140145. The public-style
\(10^{-14}\) upper roundings are 4.73557249735470 and 4.73112133002770.
Subtracting only the best single eighth-layer certificate and **rounding
up** after the subtraction gives respectively **4.73557245479216** and
**4.73112128746516**. The second still has its \(-.175[V_4]\) term.
The exact K-credit fraction from the first computation is
\(11690148676890850314411763/274658203125000000000000000000000\);
its decimal is a downward display, not a rounded-up debit.
This is a genuine but small ordinary credit of about \(4.26\cdot10^{-8}\)
on a bound still well above the sufficient \(2.17586184757\).
The calculation is independent of the original \(V_3^T\) projection
or any numerical claim on II×II.


## 4. Cross-check of the disjoint 1+7 window (separate certificate)

The second input is [attack.md](attack.md) SHA-256
3111674AF511F8D012D47A57E6DB0E3549DECCD4A900B0031F0A143D617F5144.
[Cross-check lock](recompute-cross-lock.md) DE3EAB5B. Read only the
paper, not the author's script; run the independent
**py -3 -B recompute113-cross.py**, SHA 67350539. No enlargement
or new optimization on either earlier window. This test separately
certifies the original downward figures in the paper.

Write \(a=x_{\min}\in(.026,.100)\),
\(x_i>b=.1251\) for the other seven, \(w=1-7b=.1243\) and use the
ordinary sum-one slice. On true rows and on ordinary shapes there is
only one coordinate below .125, so every original L48 double mark
is disallowed and \(Z=0\) exactly. For sum one, each of the seven
satisfies \(x_i+a\le1-6b=.2494\), and two distinct large coordinates
sum to \(>.25\). The short-subset expansion gives
\(L_A=a,\ L_D=-6a,\ L_{D-x_i}(n/p_i)=a\) for each large label.
Thus \(Q=a(-9.851+\sum \alpha(x_i))\). Checking all five left
endpoints of the increasing linear majorant for the old piecewise
rate gives \(\alpha(x)\le .098+10.46(x-.125)\) on its used range.
Summing, \(Q<0\) and
\((7.8575+10.46a)a\le |Q|\le 9.851a\).
There is no small-tag refund and no second \(Z\) invoice.

For the smoothing check, directly reconstruct G0's enclosing linear
ordinates at the four rational points .2500, .2501, .4799, .4800
with scale \(10^{37}\) using the R111 independent weights and
recurrence. Chords give the right slopes on the two specified
intervals. The fixed smoothing translation is <.0001, so the
chords give lower bounds on \(-f'(t)\) for all \(t\le.25\) and
\(t\le.4799\), respectively. Normalizing the initial slope with the
opposite denominator endpoint gives the upper slope.
Independent outward enclosures are

$$
 \sup(-f')\le2.2454249026915696,\quad
 \inf_{[0,.25]}(-f')\ge2.1700417683657159,\quad
 \inf_{[0,.4799]}(-f')\ge1.8731528177989451 .
$$

With \(F_a(s)=f(s)-f(s+a)\), the unique small coordinate pairs
the Möbius terms. The contribution of four large coordinates alone
is already zero, so \(R\) is the signed alternating sum of
\(F_a\) on zero, one, two and three large coordinates.
The 22 positive terms cost at most \(22(2.246)a\); the seven
negative singleton terms save at least \(7(2.170)a\), since their
arguments through \(s+a\) are \(\le.2494\).
For triples set \(x_i=b+e_i\), \(s=3b+z\).
Here \(z\in[0,w-a]\), \(s\le.4736\) and
\(F_a(s)\ge1.873\{a-(s+a-.4799)_+\}\).
The hinge is zero at \(z=0\), equals .0197 at \(z=w-a\), and is
below its chord. Summing across the 35 triples each \(e_i\) is
used 15 times, paying a total hinge at most .2955.
Thus \(R\le-31.333a+.5534715<-9.851a\), with a uniform
strict gap at least .0050605. The amplitude there is exactly
\(|Q|\) in \(\min(R^2,(Q+Z)^2)\).

The simplex of the seven large excesses has slice volume
\((w-a)^6/6!\). On this window there is exactly one small label,
so symmetry divides this remaining volume by \(7!\), not \(8!\) again.
AM–GM bounds the denominator by
\(a((1-a)/7)^7\). The certified lower integral is therefore bounded
below by the integral of

$$
 \frac{7^7}{6!\,7!}\frac{a(7.8575+10.46a)^2(w-a)^6}{(1-a)^7}
$$

against \(da\) over the fixed endpoints. For an independent
recalculation of the author's weaker six-term-degree truncation,
multiply the powers by exact convolution with \(t=w-a\), then
use exact polynomial antiderivatives. Its value is in
[.000000010248997839121148,.000000010248997839121149].
Round down to \(1024899/10^{14}\) for J, and multiply the
**unrounded** result by K before rounding the credit down to
\(3324067/10^{14}\). For an independent denominator check use
\(z=1-a\); the closed-form integral is powers of z and one log
\(\log(487/450)\). Its directed enclosure is
[.000000010249016480571478,.000000010249016480571479].
This verifies the under-rounding direction separately. The combined
price below uses only the weaker published paper credit, not a
retuned or tightened second window.

**No overlap and combined result.** The first single window chosen
in §3 has \(x_{\min}\ge.102\); this second has \(x_{\min}<.100\).
There is a fixed .002 gap even before taking the shape limit.
Neither overlaps \(S_2,S_4,S_6,L_4\); both use \(\min(R^2,(Q+Z)^2)\)
at most once on any row. The two ordinary credits can now be **added**
and only applied once inside the single old nonnegative fixed-box
transfer. Rounded downward their total is at least
**.000000075803202427151042**. The same old exact numerical endpoints
minus the exact first-window fraction and \(3324067/10^{14}\),
rounded **up** to \(10^{-14}\), are:

|same existing left-hand side|combined upper from exact old arithmetic|if starting at displayed old upper|
|:--|--:|--:|
|\(M+1.36067B+.175[V_3]\)|4.73557242155149|4.73557242155150|
|\(M+1.36067B+.175([V_3]-[V_4])\)|4.73112125422449|4.73112125422450|

The second line retains the negative \(V_4\) term. The difference
from 4.73557 is a small ordinary upper-envelope credit, not a
decrease of the true \(M\), a new signed composite-line bound, or a
new lower bound on any original prime count.

