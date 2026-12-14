# R86b · The same signed ledger, using an actual fixed input axis

Supplement to [R86](shoulder.md), with the same paper inputs, limiting order, and separate orientations. This uses **other** rows of the same [R84c §1](../../round84/lead/joint.md) identity. It estimates none of the Fourier blocks by sign.

## 1. No reverse sliver on an eligible medium input

On a genuine three- or four-prime box with all prime exponents \(>.206\), take the true smallest exponent \(u\in[.206,1/3]\) in the limit. The true input is a nonnegative product, with \(p_u\) a SW axis as in R84c. We seek a lower subtraction from its upper price through .2, counting instances with the **opposed least prime** of exponent \(v\in(.2,.206]\). We estimate relative to unit ordinary input mass throughout. The common nonunit correction of R84c is negligible also if the opposing mark can meet an input factor.

Keep \(d=(1-v)/2,\ w=.101\), and the marked least-divisor identity of R86 §1, but **use the upper suffix over the full range** \(w<y<v\). This is possible because \(y\le v<u\), so with v in slot 2 we may put y in slot 1 even if \(2y>d\). Use upper cutoff \(\tilde y=\min(y,(d-y)/2)\); the smaller cutoff is legitimate by monotonicity applied to the true indicator. Then \(2\le(d-y)/\tilde y<3\), giving cost \(2/(d-y)\). Expanding that upper polynomial below \(\tilde y\), the third-position changes of R86 §2 are allowed only for \(z<\tilde y\), checked below. In particular the debit (4) in R86 is **not** used. The starting price per \(dv/v\) is now
\[
                       B(v)=\frac2d\log\frac{d-v}{v}\le0.               \tag{1}
\]
Thus the computed position-three gains have to beat an actual cost. Only the sum over a whole v slab can be clipped at zero.

## 2. More offers on this input

Use \(D>\theta(v)\), \(a=D-v-y-z>2z\), \(a\le4z\) as in (3) of R86. These tests will be imposed on every used box. With \(t\) the total in a specified closed slot, offer the following total levels:

| slot | level | possible t |
|---|---|---|
|2| \(\theta(t)\) | \(v+z,\ y+z\) |
|3| \(C(u+t)=\min(1-u-t,.4+.6(u+t))\) | \(y,\ z,\ y+z\) |
|1| \(E(t)=5/8-u+t,\ t<u\) | \(v,\ v+y,\ v+z,\ y+z\) |

For slot 2 use \((u,t,\theta(t)-t-u)\); each omitted single mark fits slot 1. The remaining two cases, with \(D_0\) the actual offered level before reducing it, are as follows.

* Slot 3 has capacities \((u,D_0-u-t,t)\). The two tests are exactly \(D_0\le C(u+t)\). Slot 2 has room for v since \(D_0-u-t\ge 2D_0-1>v\). Put the remaining one prime if present in slot 1.
* Slot 1 has capacities \((t,.25,.375-u)\). These meet both tests. If only one mark remains put it in slot 2. For \(t=v\) put y in slot 2 and z in 3: \(D_0>\theta(v)\) implies \(u<.125+v/2\le .228\), hence slot 3 exceeds .147 except possibly endpoints, whereas \(z<.106\).

All open slots together still fit a suffix of level a by the two-bin argument. The first actual level D may be lowered below the offered level by reducing the suffix alone, keeping the original assignment. Reserve the small presieve in slot 1, using the strict gap \(t<u\) if it is closed. Reduce the open capacities and the suffix by small fixed multiples of the slack as in R86, use strict compact interiors, then take limits. The choice of polynomial can depend on a fixed **genuine input box**, not on an individual element of a signed HB3 expansion. In particular u here is not an arbitrary interchangeable medium factor of a triple: the reprice below takes only the designated first one for this new subtraction.

## 3. Balanced two-prime check

On the input \(F_{(.48,.5]}\) use only \(.2<v\le.202\). We claim the full-y comparison (1) and just the **original** offers A, B of R86. The latter hold for any medium exponent, as does the opening lower suffix. For the upper suffix with y put v in slot 2, using \(d\ge .399\). Every SW axis of exponent \(s\in[2\sigma,1/3+\sigma]\) outside \([.196,.203]\) works: either \(s>.203\) leaving room for y in slot 1, or \(d-s>.203\) leaving room for it in slot 3. This assignment can be chosen independently for this modulus bound; the actual upper sieve polynomial is fixed.

In the double HB3 expansion of [R27 §3](../../round27/correlation/axis-lower.md), both initial true primes have exponents between .48 and \(.52+o(1)\). If all medium axes are in that forbidden interval, **none occur**. Indeed each initial prime has at most six HB factors, and if it contains a forbidden medium factor together with a long one its exponent exceeds \(.196+1/3>.52\). Without a long factor, at most two medium factors and all short ones give at most \(.406+12\sigma+o(1)<.48\), while three give at least .588. Thus only the two-long-free-axes case remains, covered through \(5/8\) by R27; we never needed a uniform placement for an isolated forbidden exponent. This argument is only for that sublist of V, not every two-prime list.

Consequently the **same** fine position-three cell prices from R86 apply to this balanced input, with (1) now replacing (2)−(4) of R86. The cells really have \(z<\tilde y\): in R86 \(y\le .191,\ d\ge .399,\ z<y\) and \(3z<D-v-y\le .625-v-y<1.5(d-y)\) as \(d-y\ge .208\). No new upper price is applied to an already expanded divisor polynomial.

## 4. Directed replay and common ledger

In [Fixed86.cs](Fixed86.cs) use integer R and the g tables and lower/upper endpoint conventions of [R86 §4](shoulder.md). The u cell has endpoints \(l/1000,(l+\mathrm{stride})/1000\), fine stride 1, even though the exponent scale for v,y,z is R. Bound each offer from below using both endpoints: for E require the upper t no larger than lower u, and use the lower t, upper u. Units for levels are \(1/(40R)\). Cap the best D at \(40(k+i+5j)\) to keep \(a\le4z\); require \(D>20(R+K),\ D-40(K+I+J)>80J\). The strict test \(4J<R-K-2I\) ensures \(z<(d-y)/2\). The old \(b=d-y-z\) has upper endpoint \(20(R-k)-40(i+j)\). The remaining g-table floors, ceilings, harmonic products and positive gain units are unchanged. For (1) use upper v, lower d to bound its **absolute cost** upwards. At \(10^{15}\) units round the positive whole score times \(1/K\) down for each v slab. [fixed86.py](fixed86.py) and [joint86.py](joint86.py) use only paper price arrays and our local verification scripts.

| R,stride | positive u,v,y,z boxes | sum of third-position scores before v integration in \(10^{-10}\) units | minimum full price over u in \(10^{-15}\) units |
|---|---:|---:|---:|
|2000,4|5092643|859571213191|1042778885734|
|5000,2|175496611|5406887090027|1862978351114|
|10000,1|2887314389|23344498908011|2235818034492|

Use only the fine prices. For V the uniform price on the stated sublist is at least \(441442780539/10^{15}\); its mass is \(\log(13/12)\), so deduct \(>.00003533427543\) from the previous cap. For three factors take the **maximum**, not the sum, of the old band discount and the new u price. Use the better of that discount plus the R74 improvement, or the unchanged R28 alternative (only for least exponent above .21), precisely as in [R85e](../../round85/lead/second-bridge.md). For four factors use the smaller of those maxima over the .206 to .21 strip, and the global minimum of the new price on the remaining mass. None of these discounts is applied to the R28 alternative.

At scale \(10^{15}\) the two triple discounts are \(1893983329762,1163768472703\). The caps on V, D and Z are now \(.51957937355,.90156732958,.31483064771\), retaining the R85e S price, the R86 upper charge for \(Y_{.206}\) and the R84a **lower** charge for it. Thus for the same R84c combination \(W=R_{f',h}+1.5B+Z/2\), either sign separately,
\[
 \boxed{.87254150808<\liminf W\le\limsup W<2.19774984948,\qquad
        \liminf(R_{f',h}+1.5B)>.71512618423.}
\]
The **unproved** condition \(\liminf R_{f',h}\le.71512\) would give \(\limsup B>.00000412\). No such upper bound on the residual is claimed. In particular the change .71468 to .71512 is a relaxation of a sufficient condition.

Replay *py -3 -B round86/lead/fixed86.py --replay* (omit switch for the two coarser checks) and *py -3 -B round86/lead/joint86.py*. The latter uses the stored fine rows, recomputes the R86 third-position entries for the balanced sublist, and rebuilds the common triple comparisons.
