# Four rows on an asymmetric layer of three prime moduli

12 December 2026. Batch 37, second assignment. Paper reduction using the same [K5 Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) and [prime-factor ABL input](../scout/abl-divisor.md) as in the previous transfers. No composite version of the peeled ABL factor is needed here. The bound on the residual volume is a separate calculation.

## 1. Region and result

Let $N=2x$, $J=[x,3x/2)$ and $L=\log x$. All exponents below use base $x$. Let $\mathcal H$ consist of squarefree $q=p_a p_b p_c$ coprime to $N$ with ordered prime exponents $a\le b\le c$, $s=a+b+c$, and
\[
 .14868\le a\le .156,\qquad .500001<s\le .520,\qquad
                a+b\le .33330,\qquad c\le .21550.                         \tag{1}
\]
Use a fixed finite grid, for example $\alpha=10^{-5}\lceil10^5 a\rceil$. Work in **each grid cell** separately. Further fixed linear cuts are allowed. All constants below are uniform over this finite list. For an individual cell put
\[
 \sigma=.06760,\quad A=\alpha+.00001,\quad m=.25530,\quad
 B=.33331,\quad g=.5-\alpha/2-.00001,
\]
\[
 S=[\sigma,A],\qquad M=[m,B],\qquad G=[g,\infty).
\]
Thus $A$ and $g$ retain the dependence on the cell. Use independent real coefficients $|\lambda_e|\le1$ supported on $e\le x^{.027}$ with $(e,N)=1$, identical for all labels in the cell. Put
\[
 T=\sum_{q\in\mathcal H_{\rm cell}}\frac1q,\qquad
 A_\lambda(v)=\sum_{q\in\mathcal H_{\rm cell}}\sum_e\lambda_e 1_{qe\mid N-v},
 \qquad M_\lambda=T\sum_e\frac{\lambda_e}{\phi(e)} .
\]
Define $D(U)=\sum_{v\in U}(\log v)(A_\lambda(v)-M_\lambda)$ on subsets of $J$. A squarefree $v$ is admitted if the exponent of every nonempty subproduct of its prime factors lies in $S\cup M\cup G$. Let $D_{ij}$ use precisely $i$ primes of $S$, $j$ of $M$, none of $G$, on this admitted support. Then for every fixed $C>0$,
\[
 D(J\cap\mathbb P)=-6D_{13}+6D_{32}+30D_{51}+90D_{70}
                          +O_C(xL^{-C}).                                 \tag{2}
\]
In particular the coefficients of [the original identity](four-small.md) survive unchanged. The additional low primes allowed by $\sigma<A/2$ and all products with large factors are handled below. The paper input required for (2) is stated in §§2–4. The final triple cover in §6 uses the same Type I exponent and a Selberg radius $x^{.065}$.

## 2. All K5 slots

For exponent $u$ of the test factor on the $v$ side use the first four conditions of K5 (7.1), with residue $N$. For the original three modulus primes let $t$ be the exponent of the first slot and let $w$ be the exponent of a single prime in the second slot. All remaining primes go in the third slot. Set $\delta=s-.5$, $E=.027$ and
\[
 U_w=w/2-\delta,\qquad V_w=57/32-2s-3w,\qquad Z_w=1-3s/2-w/2 .
\]
With the additional factor $e$ in the third slot, the sufficient open interval for $u-t$ is
\[
       (0,\ \min(U_w-E,V_w-2E,Z_w-3E/2)).
\]
Putting $e$ in the first slot instead gives
\[
       (E,\ \min(U_w,V_w-E,Z_w-E/2)).
\]
These are direct substitutions of the **upper** exponent $E$ into the slot inequalities, so each choice works for the full array. Here $Z_w-E/2-U_w=(1-s-E)/2-w\ge .011$. For $w=a,b$ one has $b\le .33330-.14868=.18462$, so $V_w-E\ge .16039>U_w$. Also $U_w\ge .05434>2E$. For $w=c$ put $W=\min(U_c,V_c-E)$. Since $c\ge s-.33330$,
\[
 U_c\ge .5-s/2-.33330/2\ge .07335,\qquad
 V_c-E\ge 1.78125-1.040-3(.21550)-.027=.06775 .
\]
The two intervals therefore overlap in every case. Their union has width $U_a,U_b,W$ respectively, measured from the original start $t$. The first slot may initially be empty, represented by 1. A grouped coefficient containing $e$ is well defined since $E<.14868$.

Use the following starts and second slots in each row. The notation in a pair is $(t,w)$.

| intended good band | consecutive choices |
|---|---|
| $[.00001,\sigma]$ | $(0,c)$ |
| $[A,m]$ | $(a,c),(b,c),(c,b)$ |
| $[B,g]$ | $(a+b,c),(a+c,b),(b+c,a)$ |

The gap $b-a\le .03594$ is shorter than every width. For $c-b$ the two checks are
\[
 U_c-(c-b)=b-c/2-\delta\ge .02093,\qquad
 V_c-E-(c-b)=1.78125-s-a-E-5c\ge .00075.
\]
The end of the second row is $c+U_b=.5-(a+(a+b))/2\ge .25535>m$. The end of the last row is $b+c+U_a=.5-a/2>g$. Starts also have strict room since $a<A$, $a+b<B$. These are covers of the closed bands, so the actual endpoint choices made in defining $S,M,G$ are allowed. Compactness of each closed parameter cell gives a finite subdivision and a fixed positive K5 parameter after taking inward margins. Use rectangular subintervals on the prime axes before calling the estimate, as in §4. No assumption on the factorability of $\lambda_e$ is involved.

## 3. Prime-factor Type I check

Use [the original prime-label ABL argument §§2–5](../scout/abl-divisor.md) with the first prime $p_a$ peeled and $p_b p_c e$ left in the other modulus coordinate. The upper exponents for the divisor, total modulus and remaining coordinate are
\[
           u_0=.5981,\qquad v_0=.547,\qquad m_0=.39832 .
\]
In particular $v_0+m_0=.94532<1$, $u_0+.156<1$, and $m_0<3(.14868)$. The other coordinate is odd by the unit condition. With $h_0=u_0+v_0-1=.1451$, the four margins from that argument are
\[
 \begin{aligned}
 .14868-h_0&=.00358,\\
 25/32-h_0-3(.156)&=.16815,\\
 2-u_0-2v_0-.156&=.1519,\\
 3-3u_0-v_0-.156&=.5027 .
 \end{aligned}
\]
The product bound $v_0$ holds on the entire Cartesian support of each retained modulus box. To separate labels choose disjoint bins of ratio $1+x^{-\xi}$ with small fixed $\xi>0$ and keep ordered boxes entirely inside the desired cell. Tied bins, endpoint strips and crossed linear cuts have total reciprocal mass $O((x^{-\xi}+x^{-.14868})L^2)$ by fixing two labels and summing the third in a short interval, using a coordinate with nonzero coefficient for each boundary. Counting multiples of $qe$ and bounding the divisor multiplicity on $v$ by $x^{o(1)}$ makes the loss in the Type I form at most $x^{1+o(1)}$ times this mass. The harmonic main terms obey the same bound. On retained boxes the labels are independently recoverable, and the common fixed saving from the strict margins absorbs $O(x^{3\xi}L^3)$ boxes by taking $\xi$ small enough, exactly as in [the prime layer transfer §2](../scout/abl-layer.md). In applications where the divisor counts use a moving endpoint, the Type I estimate is uniform on subintervals of $J$.

The unsieved comparator for each $q,e$ is $1_{(v,qe)=1}/\phi(qe)$. Summing it over multiples of a fixed divisor $d$ yields the Type I comparator $|J'|/(dqe)$ on $(d,qe)=1$ with error $O(\tau(qe)/\phi(qe))$. If $(d,qe)>1$ both sums vanish. The total rounding error is $O(x^{u_0} L^{O(1)})$ by uniqueness of $qe$. On the $\sigma$-rough support $(e,v)=1$. Replacing the remaining $q$ factor by $1/q$ costs $O(T x^{1-.14868}L^{O(1)})$ against bounded weights, by counting multiples of each large prime label. This gives exactly $M_\lambda$ on the support where it is used.


## 4. A divisor polynomial removing every composite containing a large prime

Set $Z=x^g$, $Y=v/Z$, $R=\sqrt v$. Write $\mathcal D$ for squarefree products of primes in $S,M$, including 1. For $b\in\mathcal D$ set
\[
 K_R(b)=1_{b=1}+1_{b<R}\sum_{d\mid b}\mu(d)1_{b/d\ge Z},
 \qquad C_R(b)=\sum_{j\mid b}\mu(b/j)K_R(j).
\]
The weight to be tested is
\[
 H(v)=
 \sum_{\substack{b\mid v,\ b\in\mathcal D\\ b\le Y}}C_R(b)
 -
 \sum_{\substack{p\mid v,\ p\ {\rm prime}\\p>R}}
 \sum_{\substack{d\mid v,\ d\in\mathcal D\\pd\le Y}}\mu(d).                 \tag{3}
\]
Temporarily freeze $Y,R$ at a common left endpoint of the interval partition of $J$. Then (3) is a divisor polynomial supported below $x^{.579}$ since $g\ge .42199$. The prime $p$ in a supported divisor $pd$ is uniquely distinguished by $p>R$. The coefficients are bounded by an absolute constant as every involved prime has exponent at least $\sigma$ and all products have boundedly many factors. The stopped presieve thus needs a Type I range through at most $.580$, within §3.

Apply [the stopped presieve](stopped-presieve.md) with [its weighted version](../scout/audit-stopped-presieve.md) at threshold $\sigma$. Its first crossing factor has exponent in $(.0004,.00051)$, and the remaining individual primes up to $\sigma$ use the first row of §2. The threshold change preserves the proof since $\sigma>.00001,E$, all supported divisor primes have exponent at least $\sigma$, and §2 covers the whole intervening range. Restore $R,Y$ and use §2 to remove every product with an offending subset, including individual primes. Exactly as for [the previous grouped argument](audit-five-odd.md), this gives
\[
  \sum_{\substack{v\in J\\v\ {\rm admitted}}}(\log v)
                      H(v)(A_\lambda(v)-M_\lambda)\ll_C xL^{-C}.           \tag{4}
\]

Here are details on the sharp cuts needed for this use. For bilinear calls use independent ratio $1+\omega$ grids on the prime labels of the modulus and on the factors of $v$, with $\omega=L^{-D}$ for a sufficiently large fixed $D$. In the presieve the rectangle variables can instead be products, as detailed in its proof. The same reciprocal strip bound as §3 now gives $O((\omega+x^{-.14868})L^2)$ on lost modulus labels. Their actual incidences have total count at most $xL^{O(1)}$ times this reciprocal mass by summing multiples of $qe$. If a product representation on the other side has divisor multiplicity, take Cauchy over these incidences and use moments of $\tau(v)$ and $\tau(N-v)$ as in [the layer transfer §2](../scout/abl-layer.md). Their comparator is handled by harmonic summation. This makes the loss arbitrary-log small. On the retained rectangles the selected offending subset and weight are constant. Its ordered labels supply a bounded convolution after normalizing by the fixed factorial bound. It is rough, and satisfies the required Siegel–Walfisz condition by fixing all but one prime, with the fixed product either a unit for both auxiliary integers or contributing zero to both terms. The remaining prime interval has logarithmic scale at least $\sigma L+O(1)$. The other product array only needs its bound. Repetitions may be restored for the separated calls at total unweighted cost $O(x^{1-\sigma})$. Ordered lists are divided by their factorial. The number of all modulus and factor boxes is a fixed power of $L$, paid by enlarging the saving requested in K5.

For moving $R$ or the fixed power cuts on subproducts use the global bounds $O(x\omega+\sqrt x)$ for $d^2/v=1+O(\omega)$ and $O(x\omega+x^{1-\theta})$ for $d/x^\theta=1+O(\omega)$, $d\mid v$. For the latter sum multiples over the strip of $d$. The moving cutoff $d\le Y$ uses **the complementary divisor** $v/d\ge Z$, so it costs just the latter bound at $\theta=g$. This also applies when $d$ denotes $pd'$ in the second sum in (3). These bounds justify freezing at endpoints and discarding crossing boxes at the later stage. The total product and arbitrary auxiliary interval endpoints lose $O(x\omega+1)$ each. There is bounded multiplicity on the rough support. Cauchy and $|A_\lambda(v)|\le\tau(N-v)$, $|M_\lambda|\ll L^{O(1)}$ replace any such count $B_0$ by $O((xB_0)^{1/2}L^{O(1)})$. Uniform subinterval estimates then permit partial summation to insert $\log v$. These estimates apply to whole discarded unions, with the moving-cut partition and subsequent product partition done in succession.

We check (3) on the admitted support. Let $b$ be the product of all non-$G$ factors. If there is a $G$ factor, $b\le Y$, so the first sum is $K_R(b)$ by inversion. On a prime this is one and the second sum is empty. On a composite with a single $G$ factor $p$, we have $b>1$, $b<R$ exactly when $p>R$, and $pd\le Y$ exactly when $b/d\ge Z$. The two sums agree. With two $G$ factors, $b<Z$ and the first sum is $1_{b=1}$. If $b=1$ precisely one of the two primes exceeds $R$ by squarefreeness, and it is at most $Y$. If $b>1$ any prime above $R$ leaves the other large factor, so all $d\mid b$ pass $pd\le Y$ and their signs sum to zero. Three $G$ factors are impossible. This proves the claimed cancellation, including products with small additional prime factors.

## 5. Remaining shapes and coefficients

Suppose there is no $G$ factor. Call an $S$ exponent low if it is at most $A-\sigma$. If a low exponent occurs, then every other $S$ paired with it has sum at most $2A-\sigma\le .24442<m$, and therefore the pair remains in $S$. Thus all $S$ exponents are low. At most two can occur since a triple would have sum at least $3\sigma>A$ and at most $3A/2<m$ by the pair bounds. A low exponent plus an $M$ exponent has sum at most
\[
             A-\sigma+B\le .42172<g .
\]
Hence each $M$ exponent is at most $B-t$ if $t$ is the largest low exponent. At most three $M$ occur because $4m>1$. The whole product has exponent at most $2t+3(B-t)<1$. This excludes every low exponent.

Consequently every pair from $S$ falls in $M$, since its sum exceeds $A$ and is below $g$. Every mixed pair $SM$ has sum greater than $B$, using $A-\sigma+m\ge .33639>B$, and so has sum at least $g$. Every triple from $S$ has sum at least $3m/2>B$ and hence at least $g$.

Write $(i,j)$ for the counts of $S,M$. With three $M$ one needs at least one $S$ by $3B<1$, and two $S$ would force at least $4m>1$. With two $M$, two or fewer $S$ give at most $2A+2B<1$, while four $S$ force at least $4g/3+2m>1$. With one $M$, four or fewer $S$ give at most $4A+B<1$ and six would force $2g+m>1$. With no $M$, six or fewer $S$ give at most $6A<1$ and eight force $8g/3>1$. The small $O(1/L)$ corrections to the exponent of $v$ preserve all strict gaps. Only $(1,3),(3,2),(5,1),(7,0)$ remain.

For these rows the second sum of (3) vanishes. Among products of the non-large factors the only types in $[Z,R)$ are $SM$ and $S^3$. Both lie there since $A+B<.5$ and $3A<.5$. The types $M^2,S^2M,S^4$ have exponent at least $2m>.5$ and at most $\log_x Y$ whenever they occur in one of these rows. Indeed their complements are $SM$ or $S^3$. Any larger type contains one of $M^3,SM^2,S^3M,S^5$ with exponent greater than $.579$. In the second case use $SM\ge g$ in exponents, and in the fourth average triples. Thus (3) includes the complete required list without paying Type I up to $2B$.

On divisors in this list $K_R$ is one at $1,SM,S^3$ and zero otherwise, since every proper subproduct of $SM,S^3$ lies below $Z$. Consequently $C_R$ at $1,S,M,S^2,SM,M^2,S^3,S^2M,S^4$ is respectively
\[
                    1,-1,-1,1,2,1,0,-3,-3.
\]
This gives
\[
 H=1-i-j+\binom i2+2ij+\binom j2-3j\binom i2-3\binom i4 .
\]
At the four rows above these values are $6,-6,-30,-90$. Substitution into (4) proves (2).


## 6. Cover of the positive rows

Let the nonnegative cofactor majorant be the one in [the two-weight lemma](two-weights.md), using its level $.020$ or any version with the required main term at a level up to $.027$. Use that lemma's second weight with radius exponent $.065$ in place of $.084$. The proof is unchanged since the first sifting range lies strictly below this radius. Denote the joint bound by
\[
 \sum_{(e,f)=1}\frac{\lambda_e\rho_f}{ef}
             \le (K+o(1))\frac{V_N}{.065L},\qquad f<x^{.130}.
\]
The constant $K$ is the one for the chosen sifting parameters. No arbitrary unit-bounded array is presumed to have this additional property.

Each of the three positive rows contains at least three $S$ primes. Mark any unordered triple, of exponent sum $t_d$ and minimum exponent $m_d$. As in [the three-prime cover §2](three-S-cover.md),
\[
 g\le t_d\le 3A,\quad
 g-2A\le\log_x p\le A\ (p\mid d),\quad
 t_d+2(g-m_d)\le1+\frac{\log(3/2)}L.                                    \tag{5}
\]
Indeed the remaining $S$ primes can be paired, and these pairs together with the single $M$ primes give exactly two blocks. Appending the smallest marked prime to either block gives a triple from $S$ or a mixed pair. The weights $6,30,90$ are at most $6\binom i3$ on the respective rows. The cofactor of the marked triple is automatically $.065$-rough by $\sigma>.065$. Thus the sum of their three weighted actual counts, with those coefficients, is bounded by
\[
  6(L+\log(3/2))
   \sum_{v\in J} A_\lambda(v)
               \sum_{\substack{d\mid v\\ d\ {\rm marked\ by}\ (5)}}
                              \sum_{f\mid v/d}\rho_f .
\]
Here $d$ always denotes a product of three distinct primes. The enlargement uses nonnegativity **before** expanding the two divisor sums.

For the expansion group $df$ and $qe$. Since $3A+.130\le .59803<.5981$, §3 applies with the same prime factor $p_a$ peeled from $qe$. The divisor coefficients on $df$ are $x^{o(1)}$-bounded by the divisor bound, independent of the modulus labels. Every marked prime has exponent at least $g-2A\ge .10997$, and the primes of $f$ are below exponent $.065$. Thus $(d,e)=(f,q)=1$, and the required unit condition is precisely $(d,q)=(f,e)=1$. In the main term the grouped sum over $e,f$ is independent of $d,q$ and nonnegative, either by the probability identity of the two-weight lemma or by its lower bound. Dropping $(d,q)=1$ after grouping costs nothing in the upper direction. The resulting upper bound is
\[
             (6K+o(1))\,\frac{xT V_N}{2(.065)}
                       \sum_{d\ {\rm marked\ by}\ (5)}\frac1d
                   + O(x^{1-\eta})
\]
for some fixed $\eta>0$, decreasing it to pay for the exterior logarithm. This is an absolute power error. The $13$ model volume and the triple integral must be evaluated with the actual cell-dependent $A,g$. No numerical capacity conclusion is assumed.
