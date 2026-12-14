# R96-L4b · Pay the least-prime prefix once (M column)

Fix either \(h=+2\) or \(h=-2\) **throughout**. With \(H=2\prod_{\ell>2,\ \ell\text{ prime}}(1-1/(\ell-1)^2) X/\log^2X\), write \([f]=H^{-1}\sum_{X<n\le2X}1_{\mathbb P}(n+h)f(n)\) and \(B=[1_{\mathbb P}]\). Set
\[
 U(I)=[1_{\mu^2(n)=1,\ \Omega(n)\in\{2,3\},\ \log_XP^-(n)\in I}F(n)],
 \qquad F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2 .
\]
For ordered \(\log_n\) exponents \(u\le v\le w\), the weights are \(4u(1-u)\) for \(pq\) and \(8uv-2(1-2w)_+^2\) for \(pqr\), by direct expansion. Both are nonnegative. The cut always uses \(\log_X\). Write \(e=.182,\ R=B+U((e,1])\). This is **not a lower bound for B**.

## Same-interval comparison

Use M in [L4](right-min.md), [L3](staircase.md) and [L3b](staircase-low.md) throughout. This choice avoids the additional two Li preprint inputs. It does not reprove the common upper sieve or the other upstream inputs of L4, including the R95-L1 continuation. The L4 M price is \(P=2.86824473\) through e. For \(0<c<.074\), put
\[
 L(c)=4\sum_{i=0}^{73}|[0,c]\cap [.001i,.001(i+1)]|(.55 C_i+.028357322)
       +3.6\left(c+.4\log\frac3{3-5c}\right).
\]
The last term integrates \(3.6(1-x)/(.6-x)\). Apply L4 §4 to c through .074 **before** summing, and apply precisely the same continuation from .074 to e as in L4. The total upper integral is the full upper integral minus L(c); L4's outward rounding of the full integral leaves
\[
 \limsup U((c,e])\le P-L(c).
\]
This is not subtraction of two upper bounds on the counts. No lower estimate on \(U((0,c])\) was used.

* No deletion: [LD31](../../round95/long-divisors/phase.md) gives \(A=3.85059995\) for the lower budget of \(B+U((0,1])\), hence \(\liminf R\ge A-P=.98235522\).
* Delete \(c=1/V\): L3 and [LD36](../long-divisors/curve.md) or alternatively [LD37](../long-divisors/slice.md) give \(4-8c-E_V-T_V\) for \(B+U((c,1])\); only the upper integral **after** c is chargeable. Thus
\[
 \liminf R\ge 4-8c-E_V-T_V-P+L(c).
\]
Here \(T_V\) is the high odd **true** price, not the ordinary shape integral. No extra positive D7 saving on top of LD37 or DM deduction is included.

With the same E, cut and end point, the deleted version gives the larger certified floor just when \(T_V<T_*(V)=4-8c-E_V-A+L(c)\); equality is a tie. This also specifies which tested bound to use if T is supplied separately. It asserts no optimality among different estimators.

## Arithmetic

[split_price.py](split_price.py) imports the M costs from [right_min.py](right_min.py). For a lower bound on L it sums 80 nonnegative terms of the atanh series and discards the rest. It floors all lower bounds, ceilings P−L; direct rational values are retained before printing. The 40/45 LD36 slots are unused. Representative entries (LD37 as a **separate** input):

|V|L down|P−L up|T* down|R floor with LD36|R floor with LD37|
|--:|--:|--:|--:|--:|--:|
|40|.3956909379|2.4725537921|.2831092004| — |1.2278377923|
|45|.3522907908|2.5159539392|.2778992941| — |1.2178914937|
|50|.3175719131|2.5506728169|.2724179914|1.2034271644|1.2082149183|
|75|.2131054670|2.6551392630|.2465712162|1.1594608902|1.1666886964|
|100|.1605635084|2.7076812216|.2269234664|1.1277753334|1.1367637813|

Among the tabulated choices, V50 gives the largest of the LD36 floors; V40 gives the largest LD37 floor. The target R is the same in every row. The prior costs involving \(V_2-J_2+V_3((c,1/7])\) have a **different** target. They must not be added to this table.
