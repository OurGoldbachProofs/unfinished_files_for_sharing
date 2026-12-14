# LD39 · Signed transfers on detached subproducts of an actual quotient

Paper derivation for each \(h=\pm2\) separately. The distribution inputs are those of [R27 §3](../../round27/correlation/axis-lower.md), [B32](../../community/batch32/descent.md), [L5](../literature/directional.md) and [LD38](conditional.md). **M** uses the original Maynard route, not Li. I and II additionally require the respective distinct preprint inputs of [L4](../literature/right-min.md). We improve an upper bound for genuine composite inputs, not a lower bound for twins.

## 1. Result

Use \(X<n\le2X,\ H=\mathfrak S_2X/\log^2X,\ \mathfrak S_2=2\prod_{q>2\ {\rm prime}}(1-(q-1)^{-2})\), the ordinary prime indicator on \(n+h\) and
\[
  F(m)=\sum_{d\mid m}\mu(d)(1-2\log_m d)_+^2,\quad
  [f]_p=H^{-1}\sum_{X<pm\le2X}1_{\mathbb P}(pm+h)f(m),\quad
  x=\log_Xp,\quad \sigma_p=1/((p-1)(1-x)).
\]
The index p is a genuine prime. In cell \(i=\lfloor1000x\rfloor\) the table from [labels39.py](labels39.py) option --prices gives \(10^6 C_i\) for
\[
   \sum_{.013\le x<.120}
    \left([1_{P^-(m)>p}F_+(m)]_p-C_i\sigma_p\right)_+=o(1).
   \tag{1}
\]
Here \(F_+=\max(F,0)\). This is a **summable** error, not an asymptotic for any one prescribed p. Inserting (1) in B32 (5)–(6) gives the following upper bounds on \(\limsup (U_{1/V_0}+E_X+Q_X)\), using its nonnegative refunds on \(1/V_0<x\le1/7\). In particular these are upper bounds on \(U_{1/V_0}\) itself: the normalized sum of \(F(n)\) over **squarefree two- and three-prime n together** with least exponent in that interval, \(n+h\) prime. The three left columns show B32 with the previously available L5 prices. No savings can be added by charging these rows again. Units \(10^{-10}\):

| \(V_0\) | L5 M | L5 I | L5 II | LD39 M | LD39 I | LD39 II |
|---:|---:|---:|---:|---:|---:|---:|
|75|20137650492|20111624316|19973424561|19800215856|19784145253|19658618766|
|60|19615372148|19589683717|19451896506|19277937513|19262204654|19137090711|
|55|19381018999|19355604189|19218234805|19043584364|19028125126|18903429010|
|50|19094928450|19069925985|18933321211|18757493814|18742446922|18618515416|
|45|18749801301|18725403285|18590053569|18412366665|18397924222|18275247774|
|40|18315876448|18292372280|18158937711|17978441812|17964893217|17844131916|

The marked alternative actually reduces the B32 price somewhere in the last millistrip 101 (M and I), 109 (II). In particular no extrapolation of the old simple multiplier bound to that range was used.

## 2. A simultaneous choice of sides

Only \(30\le i<120\) need new options. Take
\[
 V=\max(14,\lceil1000/i\rceil-1),\quad
 W=X/p,\quad a=1/V,\quad U=V/2,\quad Y=W^a=X^c.
\]
Here \(14\le V\le33\) and \(c\le x\). First enlarge \(P^-(m)>p\) to \(P^-(m)>Y\) on the **positive part**. There pay \(F_-=(-F)_+\) by the LD38 ceiling \(N(V)\) in \(\sigma_p\) units. LD38 (1) was stated only through \(x=.084\). Its proof in §1 also applies through .120: the least free prime of a charged \(m\) has X-exponent at most \((1-x)/5+o(1)<1/3\) and at least \((1-.120)/33\); p and its selector stay on the other axis, with \(x\ge .030\), bounded multiplicity and the same \(1/(1-x)\) Jacobian. Equivalently this is a direct application of its compact-product argument on the larger p rectangle. In the signed F expansion write \(m=dk\) and sort the primes of squarefree d in decreasing order. Their exponents to base Y are \(u_1\ge\cdots\ge u_j>1\). Set \(u=\sum u_h,\ t=U-u\). As in L5 §2 restrict to \(t\ge0\) and use weight \(4a^2t^2\). End strips, collisions, \(p\mid d\) and ties can be discarded at vanishing cost after refinement: the integer cover in L4 §2 requires only \(.249>a\) and \(k\gg\sqrt W\). Upper and lower estimates below refer to k rough through Y, with \(pdk+h\) **still prime**, in units \(\sigma_p/(a\phi(d))\) after summing each fixed d-box against any \(0\le b_p\le1\). As in L4–5, shrink cuts from the side appropriate for the sign. No uniform claim on a prescribed d is needed.

Let \(X_i=(i+1)/1000\). The original v-price in L5 §3 uses
\[
   v=\min(2t,t+D),\quad D=\frac{\delta-X_i/2}{a(1-X_i)}.
\]
Use precisely L4's \(\delta\) with that \(X_i\), taking instead \(\delta=0\) for \(i\ge99\) in M and I. The extension beyond the old endpoints follows by the **same inequalities**, checked in level(): \(D>-1,\ U+D>6\); with \(w_0=\max(X_i,2\delta)\), if \(\delta>0\) then \(7\delta+5w_0<.5,\ k_0\delta+w_0<.5\) with \(k_0=19,17\) respectively, or \(16\delta+91w_0<12.5,\ \delta<1/30\) in II. No earlier p cap is needed for these placements: \(p\) is above the sieve factors, \(x\le.120\), and even the exceptional integer cover below the plateau needs no explicit price for discarded strips. If \(\delta=0\), use ordinary BV: the positive remaining level is strictly below \(1/2-x-\log_X d\). Each total modulus recovers its Y-smooth sieve part and has boundedly many choices of p, at most \(O(1/c)\); the remainder is d. At \(v\le0\) there is only the L5 plateau/zero price for non-unit d. At \(d=1\) the L5 unit treatment is unchanged. We may therefore start with L5 (4), for exactly this V and D, including its usual rounding allowances.

The following alternative can be selected on **any fixed subbox** with \(1\le j\le5\), separately for each p strip, for each sign of \(\mu(d)\). The list of labels in base X consists of \(x,c u_1,\ldots,c u_j\). Choose a nonempty subset of sum z. List the remaining labels as \(w_1\ge\cdots\ge w_l\). Put
\[
 B(z)=\min((1-z)/2,1-5z/2),\qquad
 0<z<2/7,\qquad \sum_{m<h}w_m+2w_h<B(z)\quad(1\le h\le l).
 \tag{2}
\]
Then the sieve on k can reach ratio
\[
 s=(B(z)-\textstyle\sum w_m)/c
\]
for even j when \(s>1/.912\) (upper) or odd j when \(s>2\) (lower). These are limiting ratios, used only through 3 and 4 respectively.

Indeed, put the chosen labels together as a single product on the modulus side. All unused labels precede the decreasing sieve labels since \(w_m\ge c\). They pay the first square prefixes by (2). The upper Rosser list has all square prefixes by the odd cubics and descent; the lower list has the first by \(s>2\), and all others by the even cubics and descent. This is the placement of [B32 proof of (3)](../../community/batch32/descent.md), now with an arbitrary subset and an initial residual list. Specifically, put \(r=B(z)\). For a medium HB3 variable of exponent \(2\epsilon\le l'\le1/3+\epsilon\), if \(l'\le r-50\epsilon\), put the group in slot 2 and split the residual list into slots 1,3 with capacities \(l'-\epsilon,r-l'-49\epsilon\). The square prefixes at the reduced level guarantee a slot fits at each step; the tests use \(2r+z\le1,\ 2r+5z\le2\). This case does not require \(z>1/7\). Otherwise \(z>1/4\) and \(r>z\) on compact cells for small \(\epsilon\); put the group in slot 1 and split the residual list with capacities \(l'-\epsilon-z,r+z-l'-49\epsilon\), slots 1 and 2. Now \(l'+r+z<.97\), \(5(r+z)-3l'\le2r+5z+150\epsilon\), with the last loss absorbed by \(245\epsilon\). As in R27, take strict interior boxes before choosing \(\epsilon\), reduce the sieve levels to leave these reserves and append the small presieve in slot 1. The no-medium proof uses \(z+r\le5/8\) as in [CI §3](../../round20/sieve/CI-folded.md). Grouping does not assert a distribution bound for arbitrary large moduli. HB3 acts on the original prime \(pdk+h\), never on a variable with the arbitrary p coefficient. The latter stays on the slot containing p; p need not be detached. Every non-sieve label has a fixed positive exponent lower bound. Multiplicities are bounded at all fixed cuts and order comparisons separate just as in R27. Fix a common Y on a fine p box for each side, discarding or sandwiching crossing faces by L4. Take \(X\to\infty\) first, then remove the small-presieve error, margin and mesh losses. The c and x endpoints meeting exactly do not carry mass. This proves the alternative on the same boxes, not after conditioning on prime outputs.

## 3. Refund against the committed sign price

For non-unit d set
\[
 H_+(v)=2-\min(1.824,2/\min(3,\max(v,1))),\qquad
 H_-(v)=2\log(y-1)/y,\quad y=\min(4,\max(v,2)).
\]
Both are nondecreasing. Up to the final plateau they encode exactly the **chosen** old L5 prices \(2-H_+\) (upper when j even) and \(H_-\) (lower when j odd). With s from (2) the linear sieve gives the same formulas through 3 or 4; one need not raise the level beyond that. Thus subtract from L5 (4) the lower sum for
\[
 \frac4V\sum_{j=1}^5\int_{\substack{u_1\ge\cdots\ge u_j\ge1\\ \sum u_m\le U}}
 t^2\max_{(2)}\big(H_{(-1)^j}(s)-H_{(-1)^j}(v)\big)_+
 \prod_m\frac{du_m}{u_m}.
 \tag{3}
\]
No detached choice means zero. Beyond an old plateau the clipped difference is zero, hence (3) never replaces the actual old beyond-plateau price by a worse one. Formula (3) is applied to the **underlying sign-by-sign estimates** before integrating the common L5 bound (3); it is not the difference of two upper bounds on signed sums. The harmonic measures follow by Mertens on sorted lists; the \(4/V\) includes \(1/a\) from the density normalization. All resulting estimates are uniform in the original p test. For the p-dependent scaling of d-cells, the floors below are chosen uniformly for an entire millistrip; after subdivision the ordinary prime measures in \(\log_Y\) coordinates have the same limit on each p row. Taking the positive excess selector, and taking a minimum with valid former options on original cells, proves (1).

## 4. Directed calculation

Run python -B labels39.py to read [labels39.txt](labels39.txt) or append --replay to regenerate and compare it using [Labels39.cs](Labels39.cs) with the Windows x64 csc compiler. The latter uses integer arithmetic (decimal only for exact bounded integer sums). It processes 63,025,974 sorted cells before positive-price tests, of which 26,444,718 earn strictly positive floored M credit.

* In dimension j use denominators \(R=2000,180,30,11,7\) respectively. A cell in each coordinate has endpoints \(b/R,(b+1)/R\) with \(b\ge R\). Require \(k=\sum b\le VR/2-j\), order b nonincreasingly, and divide by each tie factorial. In units \(1/M,\ M=1000VR\), upper endpoints are \((i+1)VR\) and \((1000-i)(b+1)\), with \(c\le C/M,\ C=(1000-i)R\). Sort these upper endpoints once and use every nonempty subset mask. They dominate the true sorted unused endpoints even if the order changes. For detached upper sum Z take \(d_2=\min(M-Z,2M-5Z)\). Use strict (2) with \(7Z<2M\) and twice the square prefixes below \(d_2\); take \(s\ge(d_2-2\sum w_m M)/(2C)\) with the unused upper endpoints. The odd default s=2 and even default s=1.096 cannot earn anything.
* Take s down and v up on the 4000 grid, using \(t_{\max}=U-k/R\) for the latter and first rounding D upwards there as well. Use \(t_{\min}=U-(k+j)/R\) in (3). The positive difference uses lower H for s and upper H for v, with scale \(A=10^{12}\). For \(H_-\) use \(\log(y-1)=2\operatorname{atanh}((y-2)/y)\); the argument is at most \(1/2\). The 36 retained terms for atanh, evaluated down at scale \(10^{18}\), cost under 100 units including the geometric tail: each power's error is at most \(4/3\) by contraction, plus one unit per term for the quotient. For \(H_+\) use exact rational rounding.
* Multiply the gain integer by \(2^j\); divide down by \(\prod(2b+1)\) times the tie factorials by Jensen on each reciprocal. In recursive enumeration omit a branch with partial denominator \(>2A2^j\), since further factors only increase it. Accumulate by k, then multiply by \((VR-2k-2j)^2\), finally divide the total by \(A V R^2\). All slot arithmetic fits signed Int32 (\(M\le66\cdot10^6\), total upper labels \(<M\)), with the 4000 numerator promoted to Int64. The partial denominator before pruning is at most \(64 A(66001)\), even using all extrema together. The gain sum at fixed j is bounded by \(2A(\log 17)^j/j!\) by the harmonic volume, so Int64 is sufficient. The last square-weighted sum is below \(2A e^{\log17}\cdot66000^2\), below \(10^{24}\).
* base() is L5 (4) including the LD38 negative table. Bills in (1) round up at \(10^{-6}\). For the final integral use exactly the 42000 grid and four options of B32 (5), adding the coefficient \(\lambda C_i\) before minimizing. Since 42000 is divisible by 1000, cells never straddle a price change. Outside a table only \(\lambda=0\) is used. No integral estimate from a different x range or from the old simple multiplier is substituted.
