# A second prime mark below .169: one bridge and a row-wise refund

Local paper estimate; no post, problem ID, priority, or formal-verification claim. All inputs keep their own status. The object estimated is on actual integers at a fixed shift. The **remaining** test in §5 is open.

## 1. A band not confined to least factors

Fix one of \(h=+2,-2\) throughout. Use
\[
 H=2\prod_{\ell>2\ {\rm prime}}(1-(\ell-1)^{-2})\,X/\log^2 X,\qquad
 [f]=H^{-1}\sum_{X<n\le 2X} f(n)1_{\mathbb P}(n+h),\qquad B=[1_{\mathbb P}].
\]
Set \(F(n)=\sum_{d\mid n}\mu(d)(1-2\log_n d)_+^2\) and
\(V_k(J)=[F\,1_{\mu^2(n)=1,\,\Omega(n)=k,\,\log_X P^-(n)\in J}]\).
Write
\[
 a=.169,\quad b=.206,\quad I=(a,b],\quad \delta=.003,\quad
 d=(1-t)/2,\quad w=w(t)=d/3,\quad z_0=d/5,\quad U=V_2(I)+V_3(I).
\]
For actual prime divisors \(p,q\) use \(t=\log_Xp\in I,\ u=\log_Xq\le a\). The extra term \(J\) counts **distinct-prime triples** \(n=qpm\) in the same bracket, with weight F, where
\[
                  w(t)-\delta<u\le a,\qquad m\ {\rm prime}.           \tag{1}
\]
Here q is least, p second, and \(m>X^{.624}\); each triple occurs once. In particular J is outside U. The claim is
\[
 \boxed{\limsup_X \{U+J+R_{\rm comp}+\mathcal A\}<.56709459.}          \tag{2}
\]
One may omit either nonnegative term after J. The first is the bracket of incidences (1) with **composite** m, \(P^-(m)>q\), weight \(8tu\) per pair, summed before applying the bracket; p need not be second there. The second, defined in §3, permits choosing a different interval for **every p** using actual counts with q below w. Neither term needs an estimate for twin primes.

Use [least-band §§1–3](../batch30/least-band.md), [fractional §2](../batch30/fractional.md) and [R95-L1 §3](../../round95/literature/strong-quotient.md). For ordered exponents \(t,y,z\) where t is least, write \(r=\log(z/y)\). Put
\[
 K=3.243310,\quad d\xi=dt/(t(1-t)),\quad D_2=4t(1-t),\quad
 D_3=8ty-2(1-2z)_+^2,\quad r_0=4/K-1,\quad \lambda(t)=D_3(t,r_0).
\]
Here \(y=(1-t)/(1+e^r),z=1-t-y\). These are the ordered F weights (for pairs or triples as applicable), up to \(O(1/\log X)\) on using exponents to base X. In (1) use \(8tu\), since the largest factor has exponent above \(1/2\). On these compact sets the unweighted product-box caps are \(K\,d\xi\), \(K\,d\xi\,dr\). They apply also on the low cells below, by the same true least axis in [LD12 §3](../../round89/long-divisors/riesz.md): its exponent is bounded below by .079, the shared-prime correction is negligible and the number of factors is bounded. In particular fixed thin boundaries have vanishing cost in the limit, ties and repetitions cost \(o(1)\), and changes between the exponent conventions cost \(o(1)\). There is no factorial on ordered triples.

The base common price on U alone, not using any refunds, is
\[
 \begin{split}
 J_0&=\int_I\left(4\lambda+K(D_2-\lambda)+K\int_0^{r_0}(D_3-\lambda)\,dr\right)d\xi\\
 &=16(b-a)-2(4-K)\left(\log\frac{1-a}{1-b}-(b-a)\right)
 -2K(r_0-2\tanh(r_0/2))(\log(b/a)-(b-a))<.577967060 .         \tag{3}
 \end{split}
\]
This is exactly the joint shadow in least-band (5); \(r_0\) is in the interior and \(z(t,r_0)<1/2\) on I. \(D_3\) is nonincreasing in r, and \(\lambda>.83D_2\) since
\(1-b/(2(1-b))-(1-a)r_0^2/(8a)>.83\).
Only the positive excess over \(\lambda\) uses the two K terms in (3). We will replace the **first** term. This is not an addition to any earlier upper-sieve discount.

## 2. Lower estimates for the actual first failure

Put \(\sigma_l=1/(l-1)\) for primes l (without the factor \(1/(1-t)\) used in R95c). Define
\[
 N_p=[1_{\{p\mid n,\ P^-(n/p)>X^{z_0}\}}],\qquad
 T_{pq}=[1_{\{pq\mid n,\ P^-(n/(pq))>q\}}],\quad z_0<u\le a .
\]
At fixed \((n,p)\) there is at most one q counted. A q in this range identifies a row of \(N_p\) not demanded by U with p least. With \(c_5=4(1+\int_3^5\log(s-2)/(s-1)\,ds)\),
\[
 \sum_p\lambda(t)N_p\le\int_I c_5\lambda\,d\xi+o(1).
\]
Use [R95c §2](../../round95/lead/primewise.md) at \(s=5\), now on I. Indeed \(d>1/3,\ 2d+t=1,\ 2d+5t=1+4t<2,\ d+t<5/8,\ z_0<t\). The modulus mark p goes in slot 2 and the two remaining slots take the square-prefix upper list. No marked prime is being used as a SW input.

For \(z_0<u\le w\) define, **only for \(s\le4j\)**,
\[
 g(s,j)=\begin{cases}0&s\le2j,\\(2/s)\log(s/j-1)&s>2j,\end{cases}
 \qquad \theta(y)=\min((1+y)/2,1-3y/2).
\]
An offer on a group of total exponent y, leaving exponents \(e\ge f\ge0\) (pad by zero when a single one remains), has value \(\theta(y)\) if
\[
       s=\theta(y)-y>1/3,\qquad s>2e,\qquad s>e+2f;                 \tag{4}
\]
otherwise its value is zero.

Define the following three successive amounts per \(dt\,du/(tu)\). Integrals below omit increments below .025 for v and j; this restriction is only on **improvements**.
* First let \(b_0=d-u\), \(\ell=\max(b_0,\min(4u,\theta(t+u)-t-u))\), and \(G_1=g(\ell,u)-g(b_0,u)\). Here \(2u\le b_0\le4u\). Whenever \(\ell>b_0\), the two marks p,q are packed **together**, with no other external labels. Denote this region by \(\mathcal D\); there \(4t+3u<1\) and \(t+u<.277<2/7\).
* For \(.025\le v<u\) let \(P_2\) be the best offer (4) from either \(t+v\) or \(u+v\), leaving the unused label. Set
\[
        b_1=\ell-v,\qquad \beta=\max(b_1,\min(3v,P_2-t-u-v)),
        \qquad G_2=\int_{.025}^{u}(2/b_1-2/\beta)\,dv/v .
\]
* For \(.025\le j<v<u\), let \(P_3\) be the best offer from a group containing j and **one or two** of \(t,u,v\); use the unused labels in decreasing order. Put \(E=\min(4j,P_3-t-u-v-j)\). For \(\beta-j<4j,\ E>2j,\ E>\beta-j\), integrate the improvement \(g(E,j)-g(\beta-j,j)\), zero otherwise:
\[
      G_3=\int_{.025}^{u}\int_{.025}^{v}
             1_{\rm improvement}\{g(E,j)-g(\beta-j,j)\}\,dj/j\,dv/v .
\]
In particular \(G_3\) uses the **new** \(\beta\) even where a subsequent numerical grid underprices \(G_2\). Write \(G=g(b_0,u)+G_1+G_2+G_3\).

Here is the lower-sieve justification. It uses the paper distribution and first-failure inputs of [R15 §§2–3](../../round15/lead/two-mark-gate.md), [R16](../../round16/lead/folded-upper.md), [R27 §3](../../round27/correlation/axis-lower.md), [CI §3](../../round20/sieve/CI-folded.md) and [witness-credit §2](../batch30/witness-credit.md). Start with \(n+h\) prime, congruent to h modulo the odd labels. In the cofactor of pq, the unaltered lower sieve to u at level \(b_0\) has price \(g(b_0,u)\). Indeed p occupies slot 2, q the first free item (\(2u<d\)), and the remaining square tests at \(b_0\) follow from the first bound \(2u\le b_0\) and subsequent even cubic tests and descent. Replace this level by \(\ell\) in \(\mathcal D\). On a lossless use of this step alone we get the stronger variation statement
\[
          \sum_{\mathcal D}
               \big(\sigma_p\sigma_q g(\ell,u)-T_{pq}\big)_+=o(1).     \tag{5}
\]
For this statement one can put arbitrary \([0,1]\) coefficients on the actual pairs, since their product identifies them uniquely and is kept in one slot. One cannot use the same reasoning with arbitrary pair coefficients on the split offers below.

At the first negative label v below u in the new lower list, the old upper child has level \(b_1>v\). For the large eligible divisors one has the exact expansion \(1_{\rm none}=1-\sum_v1_{\rm none\ below\ v}\), with the sum over **all** distinct eligible divisors. Replace that upper child by the upper sieve at \(\beta\). Whenever changed, both levels are between v and \(3v\), so the actual means are \(2/b_1,2/\beta\). This gives \(G_2\), with the sign reversed. In that upper child expand once more at j. The lower child contributes with **positive** sign to the outer lower bound. It was absent (zero) if \(3j\ge\beta\), otherwise it had level \(\beta-j\), cutoff j. A new permitted lower child at E can replace either on the selected cells. This gives \(G_3\). The claims use equalities for old and new polynomial means, not monotonicity of sieve bounds at particular integers. At the small cut the lower expression is \(U_0 A^-+L_0-U_0\) as in witness-credit, comparing the new large bracket \(A^-\) to the large survivor before multiplying by \(U_0\ge0\). Ties of the selected factor with a cofactor factor can be discarded by removing the repeated large prime; their contribution after recombination under the divisor bounds is power-small.

For clarity about the placements, at fixed interior margins let the medium HB3 exponent be \(2\epsilon\le\rho\le1/3+\epsilon\). If (4) applies, put the grouped product in slot 2 and leave \(\rho-\epsilon,s-\rho-49\epsilon\) in slots 1 and 3. The tests \(2s+y\le1,\ 2s+5y\le2\) and (4) give the two reserve inequalities and the first two square tests. The upper suffix has square tests even if its cutoff exceeds half its level: the first **included** item passes its cubic. On a new lower suffix with exponent j use \(2j<E\) and the even cubics. The suffix starts below every unused label; the first bare square tests on those labels are (4). With no unused labels, on \(\mathcal D\) put \(y=t+u,\ s=\theta(y)-y>y\). If \(\rho\le s-50\epsilon\) use the same slot-2 choice. Otherwise \(y>1/4\) for small \(\epsilon\); put y in slot 1 and leave \(\rho-\epsilon-y,\ \theta(y)-\rho-49\epsilon\) in slots 1 and 2 with third empty. Both capacities are positive and
\(\rho+\theta(y)-49\epsilon<1,\ 5\theta(y)-3\rho-245\epsilon\le2-95\epsilon\).
Trimming a tail level leaves the available capacities unchanged. Greedy filling of the residual square list is therefore legal. Distribute each **new** and **old** polynomial term on its own legal placement. With no medium axis the one-/two-long-axis errors of R27 apply at total exponent at most \(5/8\) before shrinkage. These are the same slot hypotheses as [double-mark §2](../batch30/double-mark.md) and R27, with the small modulus of exponent at most \(\epsilon/10\) on slot 1.

At fixed tiny cutoff the lengths are bounded; separate ordering and threshold comparisons on compact inner cells as in CI, working with the same shrinking levels for old parents and their children. The discontinuity faces of these finitely many offers are null for the marked-prime main terms. First take X large with the mesh and margins fixed, then remove the small-presieve error, level slack and boundary losses. The actual cofactor cut at q can equivalently be bracketed on fixed u cells: for lower bounds use the larger endpoint, omitting q from eligible divisors and discarding the repeated case. Restore the limiting price by continuity. Any fixed thin-face costs in nonnegative true counts are covered by the compact product bounds of §1. Every marked prime contributes \(1/(p_i-1)\), so the integrals for v,j have densities \(dv/v,dj/j\). In (5) keep the bounded coefficient on pq intact in the modulus slot, evaluate the tail at each fixed cell without averaging that coefficient, and choose the coefficient of each positive deficit. The bounded harmonic total absorbs the final cell errors. This proves (5).

## 3. A free adaptive term and the cost of crossing w

Write
\[
 \gamma(t,u)=\lambda(t)-8tu\,1_{\{w-\delta<u\le a\}} .
\]
It is nonnegative for \(z_0<u\le a\), since \(3.32(1-b)>8a\). For any interval Q in \([0,a]\) (empty allowed) put
\[
 C_p(Q)=
 \sum_{\substack{z_0<u\le w\\u\in Q}}\gamma(t,u)T_{pq}
 -\sigma_p\int_{(z_0,w]\cap Q}\gamma(t,u)G(t,u)\,\frac{du}{u},
 \qquad
 \mathcal A=\sum_{t\in I}\sup_Q C_p(Q).                              \tag{6}
\]
The exterior sum runs over primes p. This is not an assertion that the sifting function G is an asymptotic for individual pairs.

In §2, on **all** placements, an arbitrary bounded nonnegative coefficient of p alone can stay with p in its slot. The ordinary masses of q,v,j then give, for each fixed Q,
\[
                    \sum_{t\in I}(-C_p(Q))_+=o(1).                  \tag{7}
\]
Indeed choose coefficients selecting the deficits, not the SW input. Approximate the functions of the exponents by fixed rectangles with comparison faces removed first; bound the faces using coefficients one and restore the main terms as in §2. The p harmonic factor is retained, not replaced by an equidistribution assertion for selected primes. Equivalently for the deterministic density term use the uniform Mertens approximation on compact q cells; all integrands are bounded with only finitely many comparison surfaces. The moment one allows split placements, (7) is a statement on the **p** rows, unlike (5).

It follows that \(\sum_p C_p([0,a])\ge\mathcal A-o(1)\). In fact for any chosen interval, its complement in \([0,a]\) is a union of at most two intervals. Fit a fixed fine mesh inside the complement, applying (7) on each mesh cell. Each of at most four omitted partial cells costs at most a constant times its length times \(\sigma_p\) on the negative side, since the true counts are nonnegative and \(u>.079\). The bound is uniform in the choice, including choices depending on all the counts. Refine after taking the limit, using \(\sum_p\sigma_p=O(1)\). Hence the positive excess in (6) is available in addition to the deterministic **lower** bill. As a diagnostic, even on \(\mathcal D\) alone the improvement after the pair price in (5) is not zero:
\[
 \liminf_X\sum_{\mathcal D}\gamma(t,u)
           (T_{pq}-\sigma_p\sigma_q g(\ell,u))>.00037241 .          \tag{8}
\]
Use the same proof for the fixed comparison \(4t+3u<1\) (equivalent to \(\mathcal D\) off the endpoints here), and integrate \(G_2+G_3\) there. This diagnostic is already included, not a second refund.

For (2), pay the positive excess over \(\lambda\) in §1, and bound all remaining charges by
\[
             \sum_p\left(\lambda N_p-
                   \sum_{z_0<u\le a}\gamma(t,u)T_{pq}\right)+o(1).   \tag{9}
\]
This follows **per marked row**: a demanded least p has no smaller exponent up to a, while (1) and its composite version retain exactly \(8tu\) on their incidence. No two counted q's can remove the same p slot. Other slots keep nonnegative amounts. Thus (9) holds before averaging; the \(o(1)\) only concerns the compact weight conventions.

For \(z_0<u\le w\), the unaltered integral satisfies
\[
 \int_{d/5}^{d/3}g(d-u,u)\frac{du}{u}=\frac{c_5-4}{1-t}.
\]
Substitute \(s=d/u\). This exactly cancels the move from the base 4 in (3) to \(c_5\). On \(w-\delta<u\le w\) the missing baseline coefficient \(8tu\) costs
\[
 8\int_a^b\int_{w-\delta}^{w}g(d-u,u)\,du\,dt
 \le \frac{12\delta^2(b-a)}{(w(b)-\delta)^2}<.000238894,             \tag{10}
\]
by \(g(d-u,u)\le3(w-u)/u^2\). Apply (6)–(7) to the whole lower bill there, including all three improvements at weight \(\gamma\).

For \(w<u\le a\), use **only** the proven true witness on \(t>.182,\ w<u<1/7\) in [the frozen receipt](../batch30/SUPPLEMENT.zh.md), with p,q relabelled. It returns \(>.00022187\) in lower limit at weight \(.83D_2\) on t. Here \(\gamma>.56\cdot .83D_2\) on that support since \(1-2/(7\cdot .83(1-b))>.56\). The quantity discounted from (9) is the amount left **after** retaining \(8tu\), not the earlier whole witness.

Consequently the upper price for (2) is
\[
 J_0+\frac{12\delta^2(b-a)}{(w(b)-\delta)^2}
 -\sum_{k=1}^3\int_I\int_{z_0}^w\gamma G_k\,\frac{du\,dt}{ut}
 -.56\cdot .00022187 .                                             \tag{11}
\]

## 4. Directed computation

Run **py -3 -B bridge_check.py** with NumPy. Each displayed integral below is bounded **from below** on its own fixed mesh; all three use the same continuous choices \(\ell,\beta\). No grid truncation is fed back into an earlier level. The quoted analytical inputs, including the old witness payment, are not verified by the program.

|increment|mesh N|positive cells|lower payment in (11)|included part on \(\mathcal D\) |
|---|---:|---:|---:|---:|
|\(G_1\)|4000|2,961|.0003340469304|.0003340469304|
|\(G_2\)|3000|1,088,735|.0072286247321|.0001413443249|
|\(G_3\)|1000|1,234,996|.0034244469567|.0002310751946|

Use lower integer coordinates \(i,u,v,j\) in units \(1/N\) for \(t,u,v,j\), with upper edges \(T,U,V,J'\) one larger. Require \(10u>N-i,\ 6U<N-T,\ u>v>j\) where applicable. All internal variables start at .025, u at .079, upper bound .14. Values of levels before the calls to gain are in units \(1/(2N)\).

* \(B=N-i-2u\) bounds \(b_0\) above. \(A=\max(B,\min(8U,\min(N+i+u,2N-3(i+u))-2(i+u)))\) bounds \(\ell\) above since \(\theta(y)-y\) decreases. Lower \(\ell\) for the first gain uses \(8u\) and \(i+u+2\) in this last decreasing expression, omitting the outer maximum if the gain is zero.
* Each offered total is bounded below by \(\min(N+y_-,2N-3y_+)\), with group edges \(y_-,y_+\); subtract \(2y_+\) and test (4) against upper remaining coordinates. Subtract **all** upper labels from the best lower total to get the new tail. For \(G_2\), cap this at \(6v\) and raise to \(B'=A-2v\) when smaller, obtaining \(E'\). Price \(4N(E'-B')/(E'B')\), rounded down at scale \(10^6\).
* For \(G_3\) first upper-bound **all** second offers even when ineligible, by \(\min(N+y_+,2N-3y_-)\). Subtract the lower total of all three labels, cap at \(6V\) and raise to at least \(B'\). Subtract \(2j\) from this upper bound for \(\beta\) to upper-bound the old tail level. Use the six possible lower offers for the new one.
* For both logarithmic gains round the lower level down and the upper level up to units \(1/N\). With last coordinate k (u or j), cap the new level at \(4k\), require it above \(2(k+1)\), and the old level below \(4k\); clip the old from below at \(2k\). Use the new value at \(k+1\) and the old at k, taking only positive differences. This works since g increases in its first and decreases in its second variable through ratio four; the derivative sign uses \(s/(s-k)-\log(s/k-1)>0\). The same interval check is made before evaluating the two separate terms. For each logarithm use \(2\sum_{i=1,3,\ldots,17} z^i/i\) with \(z=1-2k/s\in[0,1/2]\) at scale \(10^6\), flooring each power recursively and each summand. Each power error stays below \(4/3\) units, the tail below one unit. Add 100 units on the upper side, and round the final old g upwards.
* Divide the scaled gain by the product of all **inner** upper coordinates (U, or UV, or \(UVJ'\)), flooring at another \(10^8\). For the outer factor \((\gamma/t)dt\) multiply by \((332(N-T)-800U1_{\{6U>N-T-6\delta N\}})/(100N^2)\); if the cell might touch the fee strip, charge the whole cell. For the last column retain \(4T+3U<N\), which puts u strictly below \(w-\delta\), since \((1-4a)/3<w(b)-\delta\).

The integer inner sums are safe: g and the reciprocal differences are below 50 on accepted cells (old \(b_1>u\) there). The powered-log numerator is below \(10^6N^2\); even the second price numerator is below \(16\cdot10^6 N^2\). The summed inner integers per row are below \(50\cdot10^{14}( .14/.025)^3<9\cdot10^{17}\). Multiply by the outer coordinate **after** conversion to Python integers, grouping the strip by u. The final operations use fractions. In (3) take the atanh log series through degree 79 without its positive tail, and majorize \(e^{r_0}\) by Taylor through degree 23 with geometric tail. The calculation gives (11) below .56709459. The ordinary product integral of J alone exceeds
\(8(b-a)(a-w(a)+\delta)/(1-a-w(b)+\delta)>.01413206\);
this is a scale comparison, **not** an estimate from below for prime-conditioned J.

## 5. What is left

Define, for \(a_0=0\) or \(1/75\),
\[
 W_{a_0}=V_2((a_0,a])+V_2((b,1])+V_3((a_0,a])-J-R_{\rm comp}-\mathcal A .
\]
Keep the **high** decision \(D(S),\nu_S,L(\nu_S)\) exactly as in [R96a §§1–5](../../round96/lead/quantile.md), including the choice \(S=\varnothing\). Let
\[
 Z=\max_S\{ D(S)+(L(\nu_S)-.000086478849492)_+\}.
\]
One can alternatively put \(Z=0\) in the following test. On \(x>b\), R96a gives \(\limsup(V_3((b,1])+Z)<.669130224\) or, only with the extra [R93r-A](../../round93/repository/lean-triangle.md) source for minus, \(<.668858424\). This uses no part of R96a's old low payment. Its arbitrary prime marks have \(v>b\), and its charged triples have least exponent above b. An extra row in (6) need not be excluded from a different marked **observation** on that same n: the two bounds are added with the complete observed quantities on their left sides. They are not two charges of that n's F weight. In particular the definition of the high \(C_p(S)\) is unchanged.

Use [LD31](../../round95/long-divisors/phase.md) for \(a_0=0\), or [LD34](../../round95/long-divisors/clip-phase.md) for \(a_0=1/75\), never the sum of these two lower bounds. No observed low-row count here reaches the removed \(1/75\) cut. Subtracting (2) and the stated high upper bound gives:

|total bound used| \(\liminf(B+W_{a_0}-Z)>\), either h separately|only \(h=-2\), additional source|
|---|---:|---:|
|3.85059995|2.61437513|2.61464693|
|3.80391223|2.56768741|2.56795921|

Thus it suffices to show \(\liminf(W_{a_0}-Z)\) at most the matching number. **This is not proved.** In particular (5) does not give primality on the cofactor, and (8) is already priced in (2). Both the test function and the threshold have changed. Neither the ordinary reference for J nor the size of the remaining threshold measures progress on the same function as the earlier W. No independent saving from the frozen batch30 upper test, R95-L1, or another high bill is added.
