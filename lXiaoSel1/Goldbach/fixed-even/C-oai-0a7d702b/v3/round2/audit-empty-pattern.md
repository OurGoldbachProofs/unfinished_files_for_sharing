RIGOROUS_PARTIAL_RESULT

# Audit 70a. Fixed-target discrepancy after the composite terms vanish

12 December 2026, independent paper review by synthesis_audit. All five SHA-256 values in audit 70 matched. Its digest is `ba7e04c6b4bf84af03cac2e43949fa5047f59c1dff3c74a142ca3c1fa9d0e495`. The first assignment concerns [empty-pattern.md](empty-pattern.md), digest `7a26ca17f368fc9ef7169cc75b2744ce3ad27f38fd2ace128ff4e69e7ebf284f`.

**PASS for (1) at paper level with [Karalis–Cleveland, Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) as an external preprint input.** No GRH assumption enters. The elementary completion route for Type I suffices. The composite marked-factor ABL extension in the second assignment is unnecessary for this conclusion. The vanishing concerns the weighted residual composite terms. The admissibility tests alone can still permit composites.

## 1. Quantifiers and the unsifted comparison

Let $N=2x$, $L=\log x$, and take the three prime labels $a,b,c$ in the exponent bands $[.14,.14010],[.154,.15410],[.20610,.20620]$. Take $1\le e\le x^{.033}$, with all four indices coprime to $N$. For $Q=abce$ put $w_Q=\alpha_a\beta_b\gamma_c\lambda_e$, zero elsewhere. Prime ranges recover $a,b,c$ uniquely, and division recovers $e$, even for $e=1$ or nonsquarefree $e$. In particular $|w_Q|\le1$ and
\[
 x^{.50010}\le Q\le x^{.53340}.
\]
The arrays may be chosen afresh for each $N$. For a common interval $I\subset[x,3x/2)$ write
\[
 F_*(v)=\sum_Q w_Q\left(1_{Q\mid N-v}-\frac{1_{(v,Q)=1}}{\varphi(Q)}\right).
\]
The weight on $Q$ is independent of the running $v$. On this range $0<N-v\le x$, so $|F_*|\le\tau(N-v)+O(L^2)$ by $\sum_{Q\le x}1/\varphi(Q)\le\sum_{Q\le x}\tau(Q)/Q$. This also works in a fixed small enlargement of the interval. Keeping the unit indicator throughout avoids a replacement of $\varphi(e)$ by $e$ or a loss from shared prime factors.

## 2. A common-interval Type I bound with room

I checked [the general divisor derivation, (1)–(5)](../scout/divisor-with-factor.md) with $u=.592$, $v_{\rm mod}=.5334$ and $w_0=.14,w_1=.14010$. The marked factor $t=a$ is prime. The two margins are
\[
 d_1=1+.14-.592-.5334=.0146,\qquad
 d_2=2-.592-2.5(.5334)-.14010/2=.00445.
\]
The displayed general statement there names the full interval. Here is why subintervals satisfy the needed estimate with these exponents, including intervals shorter than the smoothing width.

Convolve $1_{I/x}$ with a fixed smooth probability kernel at scale $x^{-\eta}$, $\eta=.00025$. The integral stays $|I|/x$. The endpoint strips cost at most $x^{1-\eta+o(1)}$ by the pointwise bound $\tau(v)\tau(N-v)$ on the number of divisor and modulus choices. These estimates are independent of the interval's length, including overlapping strips or a point interval. The smoothed function has $j$th derivative of $L^1$ norm $O_j(x^{(j-1)\eta})$ for $j\ge1$ by differentiating the endpoint masses.

On dyads $h\asymp D$, $Q=mt$ with $m\asymp M,t\asymp T$, write $Y=DMT$. Use the bounded-variation discrepancy per pair when $Y\le x^{1-\eta}$. Otherwise Poisson on $v/h\equiv N\bar h\bmod mt$ removes the length term and leaves frequencies $0<|\ell|\le H_0=\lceil x^{2\eta}Y/x\rceil$ up to a negligible tail. This follows by summing the $j$th derivative bound for sufficiently large fixed $j$. Partial summation at a common endpoint in $h$ costs $(x/Y)x^{2\eta}$ and leaves the frequency coefficients independent of $h$. Here $H_0\ll x^{.1259}$, so $2H_0<t$ eventually.

After Cauchy in $(h,m)$ the equal marked-prime and frequency terms contribute $O(H_0/T)$ to the normalized square, up to subpower factors. For equal primes and unequal frequencies take $C=mt,\Delta=\ell-\ell'$. For distinct primes take $C=mtt',\Delta=t'\ell-t\ell'$. In each off-diagonal case $\Delta\ne0$ and $(N\Delta,C)=(\Delta,m)$ because the marked primes exceed $2H_0$ and all modulus factors are units against $N$. The remaining sum over $h$ has phase $e_C(N\Delta\bar h)$ on units. The [complete Weil bound and completion](https://arxiv.org/pdf/1502.00769v1#page=28) give
\[
 x^{o(1)}\left(\sqrt C+D(N\Delta,C)/C\right).
\]
Indeed the zero frequency is a Ramanujan sum. At the other frequencies $k$ the geometric coefficient is $O(1/|k|)$ in centered representatives, and the complete sum costs $C^{1/2+o(1)}(k,C)^{1/2}$. Divisor expansion absorbs their sum. For fixed nonzero $\Delta$ the sum of $(\Delta,m)/m$ costs $x^{o(1)}$ by the same divisor argument, before summing over the primes and frequencies. Thus the normalized square costs
\[
 x^{o(1)}\left(H_0/T+H_0^2/(MT^2)+H_0^2\sqrt{MT^2}/D\right).
\]
Taking square roots and paying for partial summation leaves savings of at least $d_1/2-3\eta=.00655$ and $d_2/2-4\eta=.001225$ for the first and last terms. The middle term is bounded by $(H_0/T)^2$. Together with smoothing this gives $O(x^{.9998})$ for the aggregate coprime comparison on all common intervals.

For $(h,Q)>1$ both terms in the actual discrepancy vanish on $h\mid v$ since $(Q,N)=1$. For compatible pairs inclusion-exclusion gives
\[
 \sum_{v\in I,\ h\mid v}\frac{1_{(v,Q)=1}}{\varphi(Q)}
 =\frac{|I|}{hQ}+O\left(\frac{\tau(Q)}{\varphi(Q)}\right).
\]
The total error is $O(x^{.592}L^4)$ by $\tau(Q)/\varphi(Q)\le \tau_4(Q)/Q$. This proves Type I for $\sum_{h\le x^{.592}}c_h\sum_{v\in I,h\mid v}F_*(v)$ uniformly for any unit-bounded $c_h$. A divisor polynomial through $.591$ multiplied by an unstopped small prefix through $.0005$ has exponent at most $.5915$. Its factors are recovered by their disjoint prime ranges. Thus the Type I saving persists in the presieve.

## 3. Repartitioning and the bilinear hypotheses

I checked the K5 statement against the retrieved p. 18 PDF with SHA-256 `c4c9d7d25e9a7af9dda4399cdb4d043853a1e1954848bb485d623aa358f66d55` and its local extraction, SHA-256 `cd2a94615bd8ed1779b2bbb10b208291aaae93fc66cc0641f1f3881cec2bded4`. The separate [§7 review](audit-k5-section7.md) addresses the preprint proof. Here the result is taken as given. For a full product rectangle $PM=X\asymp x$ the single shift is $N=2x\le X\log^2 X$ eventually. The moving-shift cost is $7/32$ in the third exponent constraint. For a first factor of exponent in $[l,u]$ and upper slot exponents $i,j,k$ the margins are
\[
 l-i,\quad 1-2u-j-2k,\quad 57/32-u-i-5j-2k,\quad 2-2u-i-4j-3k .
\]
I obtained the following using integer arithmetic in units $10^{-5}$.

| Factor interval | Slots | Upper slot exponents | Margins |
|---|---|---|---|
| $[1,4000]$ | $1,c,abe$ | $0,20620,32720$ | $1,5940,5585,11360$ |
| $[4000,9000]$ | $e,c,ab$ | $3300,20620,29420$ | $700,2540,3885,7960$ |
| $[14030,20700]$ | $a,c,be$ | $14010,20620,18710$ | $20,560,2895,5980$ |
| $[20700,24800]$ | $c,b,ae$ | $20620,15410,17310$ | $80,370,21035,16210$ |
| $[24800,28200]$ | $ce,b,a$ | $23920,15410,14010$ | $880,170,20935,16010$ |
| $[29500,36100]$ | $ab,c,e$ | $29420,20620,3300$ | $80,580,2905,6000$ |
| $[36100,39500]$ | $bc,a,e$ | $36030,14010,3300$ | $70,390,25945,19030$ |
| $[39500,42900]$ | $bce,a,1$ | $39330,14010,0$ | $170,190,25845,18830$ |

Every row absorbs the required losses $(1,8,15,15)10^{-7}$ and uniform $O(1/L)$ perturbations of scales for sufficiently large $x$. The singleton 1 uses dyadic parameter $1/2$. Internal endpoints can be assigned once to either adjacent row. The outer good-band endpoints in the last six rows belong to the surviving closed bands. Every slot is a product of a disjoint sublist of labels, uniquely decoded. Thus the weights and coprimalities stay separate under **every** regrouping. The extra dyads cost only $O(L^3)$. K5's Siegel–Walfisz assumption belongs to the selected factor of $v$, with no such demand on the arbitrary prime-label weights of $Q$.

## 4. Roughness, Siegel–Walfisz and deletion

I traced the two [stopped-presieve](stopped-presieve.md) steps through [the extension](../scout/audit-stopped-presieve.md). Write $z=x^{.00001}$, $E=x^{.0005}$, $Z=x^{2/(\log L)^3}$. Every selected subset of small primes with product above $E$ has a unique shortest descending prefix $f>E$. Then $f<Ez$ and $f/P^-(f)\le E$. Summing signs of the possible extensions gives $1_{P^-(v/f)\ge P^-(f)}$. This includes the case of repeated prime divisors of $v$. Factor $f=ur$ into primes at most $Z$ and primes above $Z$, respectively. The part $u>x^{.0001}$ costs an unweighted count
\[
 \ll xL\exp\{- .00005(\log L)^3+O(\log L)\}
\]
by Rankin with exponent $1/\log Z$. On the remainder $x^{.0004}<r<x^{.00051}$ and $v=rm$ with $m=u(v/f)$. Folding $u$ into $m$ keeps the product scale comparable to $x$, essential for the shift. The rough-divisor polynomial depends only on $m$ here.

The first array is $\mu(r)$ on the indicated rough intervals, possibly with a bin for the least prime and the stopping inequality on $r$ when $u=1$. For $u>1$, the least prime is in $u$, and testing the stopping inequalities throughout the fixed bin for $r$ leaves the remaining weight on $m$ alone. For $u=1$ testing $P^-(m)$ against the upper edge of the least-prime bin does the same. To prove Siegel–Walfisz, fix all but the largest prime $p$ of $r=hp$, with $p>P^+(h)$. Then $\mu(r)=-\mu(h)$ and the conditions cut $p$ to one interval in $(P/h,2P/h]$. For auxiliary exclusion integer $d_0$ and test modulus $q_0$, both sides vanish when $(h,d_0q_0)>1$. Otherwise the class is multiplied by $\bar h$ and the same exclusion applies to $p$. The uniform prime-interval assertion preceding K5 Proposition 7.1 gives error
\[
 \ll_B (P/h)\tau(d_0)^{C_\flat}(\log(2P/h))^{-B}.
\]
A nonempty interval has $2P/h>Z$. Summing $1/h\ll L$ and increasing $B$ gives every fixed log saving, uniformly in bins, $d_0,q_0$ and the reduced class. Also $Z>X^{1/(\log\log X)^3}$ eventually. This verifies both hypotheses even though the number of prime factors of $r$ need not be fixed.

With relative mesh $\omega=L^{-D_0}$ the lost endpoint and stopped-prefix strips, the close-prime ordering pairs and truncation at $\tau(m)>L^{D_0}$ have unweighted counts bounded respectively by
\[
 O(\omega xL+Ez),\quad O(xL(\omega+1/E)),\quad
 O(xL^2(\omega+1/Z)),\quad O(xL^{4-D_0}).
\]
These are union bounds. None depends on the new label exponents. At each $v$ the multiplicity is $O(\tau(v)^2)$, so on any exceptional set $\mathcal E$ Cauchy twice and the divisor moments give
\[
 \sum_{v\in\mathcal E}\tau(v)^2 |F_*(v)|
       \ll |\mathcal E|^{1/2} x^{1/2}L^{68}.
\]
The retained coefficient on $m$ is $O(L^{D_0})$ after truncation. Choose $D_0$ above $2A+210$ for a desired saving $A$ and then raise the K5 saving to absorb this normalization and the polynomially many boxes in $L$. For the deletion from $z$ to $x^{.09}$, on squarefree rows normalize a marked prime by $1/(1+\omega_{\mathcal D}(m))$ for $\mathcal D=[z,x^{.09})\cap\mathbb P$. It enters no rough divisor. Each row with a removed prime then counts once, the selected prime has the required uniform interval estimates, and repeated primes cost $O(x/z)$ rows before weighting. This proves the transfer through $x^{.09}$ for the new independent coefficients.

At this point there are at most eleven prime axes. For later subproducts, use ordered prime tuples with the corresponding factorial divisor and choose a first offending subset on each retained box. Its membership is constant there, as are the bands and the weight $H$. Allowing repetitions inside or across the two groups temporarily costs $O(x^{1-.09})$ rows by summing over squares. Both convolution arrays have bounded multiplicity. After fixing all but one prime of the selected group, the same reduced-class argument applies, now with free log scale $\gg L$ and bounded total harmonic mass of the other fixed-floor primes. The first group is rough, and the second is otherwise unrestricted. Thus every retained box is a full rectangle with the needed independent arrays, including when the selected subproduct is composite.

Subproduct cuts at exponent $\theta\ge.09$ lose $O(x(\omega+x^{-\theta}))$ possible integers per cut by harmonic summation over divisors in the strip. Total-product endpoints cost $O(\omega x+1)$. For the moving cutoff in $H$ first freeze the threshold at the square roots of left endpoints on a short partition, and then restore it before the tuple deletion. A change, or a box crossing a square-root comparison, gives $v=pm$ with $|m-p|\ll\omega\sqrt x+1$, at most $O(\omega x+\sqrt x)$ pairs globally. The domain allows bounded tuple multiplicities. The second-moment bound of §1 absorbs these errors by choosing the mesh sufficiently fine. Increase the input saving again for the finite powers of $L$ from the partition. This works for every extra common interval cut, so partial summation costs at most one further power of $L$ for $\log v$.

## 5. Exhaustion of the residual cases

Use $S=[.09,.14030]$, $M=[.282,.295]$, $G=[.429,\infty)$ and $i,j,k$ for their prime counts. For fixed lower threshold in the moving term, the divisor polynomial
\[
 H=1-i-j-h+2ij+\binom j2,\qquad h=\#\{p\mid v:\sqrt v<p\le x^{.573}\}
\]
uses coefficients of size at most 2, roughness at least $x^{.09}$ and maximum support exponent $.590$ from the middle pair. Division by 2 if needed makes it a permitted polynomial. The cross term really counts each mixed pair twice. There is no term requiring the product of the moving prime and another divisor.

Two small primes are impossible because $[.18,.28060]\subset(.14030,.282)$. A small and a middle prime sum to at least $.372>.295$, so admission forces their sum to be at least $.429$. With $k=0$, even three middle primes without a small prime or two with one small prime sum to less than 1. Four middle primes exceed 1 by fixed slack. For the remaining $i=1,j=3$ the lower bound is $3(.429)-2(.14030)=1.00640$, also impossible. For $k\ge3$ the lower bound is $1.287$. For $k=2$ a middle prime would give at least $1.14$. With $k=1$, three middle primes or two middle primes and one small prime also exceed 1 with fixed slack.

Here is the full surviving composite table, with large-prime ranges allowing $O(1/L)$ perturbations in their endpoints. It agrees with a separate integer enumeration for $0\le i\le11,0\le j\le3,0\le k\le2$ using the preceding cuts.

| $(i,j,k)$ | Range for a large prime | $h$ | $H$ |
|---|---|---:|---:|
| $(0,0,2)$ | $[.429,.571]$ | 1 | 0 |
| $(1,0,2)$ | $[.429,.481]$ | 0 | 0 |
| $(1,0,1)$ | $[.85970,.91]$ | 0 | 0 |
| $(0,1,1)$ | $[.705,.718]$ | 0 | 0 |
| $(0,2,1)$ | $[.429,.436]$ | 0 | 0 |
| $(1,1,1)$ | $[.56470,.571]$ | 1 | 0 |

The first row uses squarefreeness, which puts exactly one prime above $\sqrt v$. Its exponent is below $.573$ eventually. In all other cases the displayed ranges are separated by fixed gaps from $.5$ and $.573$. For instance the last upper endpoint uses the mixed-pair lower bound and is essential to the sign cancellation. A prime itself has $i=j=h=0$ and $H=1$. This leaves precisely $\sum_{p\in I}(\log p) F_*(p)$ in the transferred expression. There is no assertion that the raw surviving composites form an empty set.

## 6. What can be taken in absolute value

Every $p\in I$ exceeds $Q$, so $1_{(p,Q)=1}=1$. PNT at both endpoints gives $\sum_{p\in I}\log p=|I|+O_B(xL^{-B})$ uniformly in the common interval with arbitrary fixed $B$. The total $\sum_Q|w_Q|/\varphi(Q)\ll L^2$ allows this replacement. The estimate is for the specified single even target with constants uniform as $N$ grows. No mean over shifts, almost-all qualification or modulus-dependent endpoints were used.

For fixed $\alpha,\beta,\gamma,N,I$, let $Z_e$ be the summed discrepancy over $a,b,c$. Choosing $\lambda_e=\overline{Z_e}/|Z_e|$ where nonzero and zero otherwise proves $\sum_e|Z_e|\ll_A xL^{-A}$. These choices still form one separated array. Arbitrary phases for the joint tuple, or three arrays chosen differently for each $e$, need a different argument. The shared small prime $a\le x^{.14010}<x^{.14868}$ makes every tested multiple invisible to the modifications in [the fixed rough comparison](switched-wall.md). This calculation controls a rectangular family through exponent $.5334$. No parent representation theorem follows.

~~~json
{
  "verdict": "PASS",
  "critical_errors": [],
  "gaps": [],
  "repair_hints": "",
  "covered_scope": "Audit 70 first assignment. Four independent label arrays, a single even shift, all common subintervals, Type I, rough Siegel-Walfisz, all K5 slots, composite annihilation, log center and phases.",
  "residual_risk": "K5 Proposition 7.1 treated as a preprint input. No audit of the second assignment, arbitrary tuple signs, proof of Goldbach, priority assessment or formal verification."
}
~~~
