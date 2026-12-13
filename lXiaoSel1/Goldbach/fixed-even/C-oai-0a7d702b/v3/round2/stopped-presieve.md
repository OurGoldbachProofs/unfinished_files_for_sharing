# Exact presieving by a stopped squarefree divisor

12 December 2026. nt_scout, batch 32, third assignment. All four pinned inputs matched. This paper deduction uses the [DFI aggregate comparison and its proof](audit-minorant-dfi.md) and [Karalis–Cleveland, Proposition 7.1, p. 18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18), with the frozen statement at lines 1633–1698 and [the earlier factor audit](audit-direct-factor.md). The latter proposition is an external preprint input. The saving below is for every fixed logarithmic power. No estimate on the final signed support is assumed.

## 1. Uniform statement

Let $N=2x$ be a sufficiently large even target, $L=\log x$ and $J$ any subinterval of $[x,3x/2)$, with any endpoint convention. Choose either one of the following lists of prime exponent bands, measured to base $x$:
\[
 \begin{split}
 & [.149,.14901],\quad [.150,.15001],\quad [.20120,.20121],\\
 & [.225,.22501],\quad [.27520,.27521].
 \end{split}
\]
Let $\mathcal H$ be all products of one prime from each band in that list, coprime to $N$. Put
\[
 T=\sum_{q\in\mathcal H}\frac1q,\quad
 A(v)=\sum_{q\in\mathcal H}1_{q\mid N-v},\quad F(v)=A(v)-T.
\]
Both $A$ and $T$ are bounded uniformly. The bands are disjoint, every prime factor of $q$ is at least $x^{.149}$, and $N-v\le x$ on $J$, so there are boundedly many possible labelings in $A(v)$. The bound on $T$ follows from Mertens.

Fix $0<u<1$ and a cutoff $1\le R\le x^u$. Assume the following Type I input at exponent $u+.001$, for all unit-bounded complex arrays $\lambda_h$ depending only on the divisor index after fixing the external parameters:
\[
 \left|\sum_{h\le x^{u+.001}}\lambda_h
             \sum_{\substack{v\in J\\h\mid v}} F(v)\right|
                  \ll_{C,u}xL^{-C}\qquad(C>0).                         \tag{TI}
\]
Uniformity in $J$ and the array is required. Section 2 verifies this for $u=.5001$ by DFI. In particular every fixed $R\in[\sqrt x,\sqrt{3x/2}]$ is covered eventually. With a separate Type I input through $.6051$ this also applies to $u=.604$ since $.604+.001=.605<.6051$. The latter input is not established in this note. No factorability of $\lambda$ is assumed.

Define
\[
 W_R(v)=\sum_{\substack{d\mid v,\ d\le R\\ P^-(d)\ge x^{.09}}} c_d,\qquad |c_d|\le1,\qquad P^-(1)=+\infty .
\]
The coefficients may depend on $x,N,J,R$ and on the chosen list. Each is a function of $d$ alone once these parameters are fixed. In particular this covers $c_d=\mu(d)$ restricted to divisors all of whose prime factors belong to the bands $S,M,G$ of [the direct minorant](direct-minorant.md), and further subsets of that support. No restriction on the signs is used. The number of prime factors with multiplicity above the cutoff in an integer $v\le 3x/2$ is at most eleven eventually, so $|W_R(v)|\le 2^{11}$ on this whole range.

For every fixed $C>0$ I obtain, uniformly in these choices,
\[
 \boxed{\displaystyle
 \sum_{\substack{v\in J\\P^-(v)\ge x^{.09}}} W_R(v)F(v)
                       \ll_{C,u} xL^{-C}.}                                \tag{1}
\]
The same bound holds with the roughness threshold replaced by $x^{.00001}$, or with the final sum restricted to squarefree $v$. This statement keeps $R$ fixed on each interval. It does not assert that the prime part of (1) separately has that saving.

## 2. The two input estimates and their uniformity

For an arbitrary unit-bounded array $u_h$ on $h\le x^{.5011}$ one has
\[
 \sum_{h\le x^{.5011}}u_h\sum_{\substack{v\in J\\h\mid v}}F(v)
                      \ll x^{1-.00005}.                                  \tag{2}
\]
Indeed both families have $q\le x^{.50023}$, the sole upper-modulus size bound used in [the DFI argument §§1–3](audit-minorant-dfi.md). The bilinear exponential-sum input is [Duke, Friedlander and Iwaniec, Theorem 2, printed p. 24](https://www.math.ucla.edu/~wdduke/preprints/bilinear.pdf#page=2). For uniformity in $J$ replace the fixed two transitions of the smoothing by transitions at its two endpoints with width $x^{-.0001}$ on the scaled axis. Equivalently convolve its indicator with a fixed smooth compactly supported probability density at that scale. This works also when the transitions overlap. The derivative $L^1$ bounds remain $O_j(x^{.0001(j-1)})$ for $j\ge1$ by differentiating the endpoint masses. The combined sharp-edge cost is $O(x^{.9999+o(1)})$, since on the enlarged interval both $v,N-v$ have size comparable to $x$ and the pointwise number of divisor choices is at most $\tau(v)\tau(N-v)$. The same Fourier tail cutoff $x^{.002}$ and mixed partial summation bound apply uniformly. This proves the signed aggregate main-term formula over $(h,q)=1$. No incidence occurs for $(h,q)>1$ because $(q,N)=1$. Extending the main term over those pairs costs at most
\[
 x\sum_{q\in\mathcal H}\frac1q\sum_{p\mid q}\sum_{\substack{h\le x^{.5011}\\p\mid h}}\frac1h
 \ll x^{1-.149}L T.
\]
Counting multiples for the constant sequence $T$ costs $O(Tx^{.5011})$. This gives (2). The array is submitted to the bilinear bound as a whole.

The second input concerns rectangles $P<r\le2P$, $M<m\le2M$ with $X=PM\asymp x$ and products restricted to $J$ by **retaining full rectangles only**. Subintervals of either coordinate are permitted. When $\log_X P\in[.00001,.09]+O(1/L)$, let $\alpha_r$ be one-bounded, supported on integers with all prime factors exceeding $X^{1/(\log\log X)^3}$ and satisfying K5's uniform Siegel–Walfisz condition. Take arbitrary $|\beta_m|\le1$. For each such full rectangle we have
\[
 \sum_{r,m}\alpha_r\beta_m F(rm)\ll_C xL^{-C} .                             \tag{3}
\]
Constants in (3) allow fixed uniform Siegel–Walfisz data. To verify it put the first modulus position equal to one on scale $1/2$. Use the largest label and the product of the other two in positions two and three for the three-prime family. Use the smaller then the larger label for the two-prime family. The arrays are independent indicators of products, including coprimality to $N$ and dyadic restrictions. The log exponents of the last two scales are bounded by $(b,c)+O(1/L)$. With $u=.09$, the three exponents in K5 after the first constraint are bounded as follows, up to $O(1/L)$.

| family | $(b,c)$ | $2u+b+2c$ | $7/32+u+5b+2c$ | $2u+4b+3c$ |
|---|---|---:|---:|---:|
| three | $(.20121,.29902)$ | .97925 | 1.91284 | 1.88190 |
| two | $(.22501,.27521)$ | .95543 | 1.98422 | 1.90567 |

For example $\epsilon=10^{-7}$ satisfies the first constraint $1/2\le PX^{-\epsilon}$ and leaves more than the required losses $8\epsilon,15\epsilon,15\epsilon$ in the other three. The moving residue is $N\asymp X$. There are only $O(L^2)$ modulus dyadic pairs. Replacing $1_{(rm,q)=1}/\varphi(q)$ by $1/q$ costs $O(x^{1-.149}T)$ on each full rectangle before any modulus splitting loss. Indeed $q/\varphi(q)=1+O(x^{-.149})$, no $r$ shares a prime with $q$ on this range, and the number of $m$ divisible by a fixed prime of $q$ is at most $2M/p$. An arbitrary fixed power of $L$ in the bound for $\beta$ is permitted by scaling and increasing the requested saving. The form (3) requires $X\asymp x$. This requirement is important when extracting a smooth factor below.

## 3. Exact stopping identity

Put $z=x^{.00001}$, $E=x^{.0005}$ and $P^+(1)=1$. Expand inclusion-exclusion over the distinct prime factors of $v$ below $z$. For each squarefree selected product exceeding $E$, order its factors decreasingly and stop at the first prefix $e$ exceeding $E$. The final prime of the prefix is $p=P^-(e)$, so $e/p\le E$ and $e<Ez$. Every remaining selection is an arbitrary subset of the prime factors of $v$ strictly below $p$. Summing its sign gives $1_{P^-(v/e)\ge p}$. In particular repeated prime factors in $v$ cause no error, since equality to $p$ in the cofactor is allowed. Thus
\[
 1_{P^-(v)\ge z}
  =\sum_{\substack{e\mid v,\ e\le E\\ P^+(e)<z}}\mu(e)
   +\sum_{\substack{e\mid v,\ E<e<Ez,\ P^+(e)<z\\ e/P^-(e)\le E}}
               \mu(e)1_{P^-(v/e)\ge P^-(e)} .                            \tag{4}
\]
For instance, a divisor just equal to $E$ stays in the first term. The products in the second term are prefixes of selected subsets, not necessarily prefixes of all the factors of $v$.

The first term multiplied by $W_R(v)$ is a divisor polynomial on $h=de\le RE\le x^{u+.0005}<x^{u+.001}$. The part of $h$ below $z$ recovers $e$ uniquely and $(d,e)=1$, so the new coefficient has modulus at most one. This term is covered by (TI). For the second term write $v=eb$. All factors of $e$ are below $z$, hence $W_R(eb)=W_R(b)$. It remains to bound
\[
 \sum_{\substack{E<e<Ez,\ P^+(e)<z\\ e/P^-(e)\le E}}
 \mu(e)\sum_{\substack{eb\in J\\P^-(b)\ge P^-(e)}} W_R(b)F(eb).           \tag{5}
\]

## 4. The rough part and its Siegel–Walfisz property

Set $\ell=\log L$ and $Z=x^{2/\ell^3}$. We work at sufficiently large $x$ so $Z<z$ and $Z>X^{1/(\log\log X)^3}$ uniformly for $X\asymp x$. Write each squarefree $e=ar$ uniquely with all primes of $a$ at most $Z$ and all primes of $r$ in $(Z,z)$. The contribution with $a>x^{.0001}$ is negligible to any logarithmic order. To see this, bound the number of $b$ by $3x/(2ar)$ and sum $1/r$ trivially. At $\lambda=1/\log Z$, Rankin's inequality bounds the absolute cost by
\[
 \ll x L\, x^{-.0001\lambda}
       \prod_{p\le Z}(1+p^{-1+\lambda})
 \le xL\exp\{- .00005\ell^3+O(\ell)\}.
\]
Here $p^\lambda\le\exp(1)$ and the reciprocal prime sum is $O(\ell)$. Only boundedness of $F,W_R$ on the actual interval is used. For the remaining terms
\[
       x^{.0004}<r<x^{.00051},\qquad m=ab,\qquad rm=v,\qquad
                 W_R(b)=W_R(m).                                        \tag{6}
\]
Combining $a$ with $b$ is essential. If instead it were held fixed outside a product $rb$, the scale could fall to $x/a$ while the residue is still $N=2x$.

We will use $\alpha_r=\mu(r)$ restricted to squarefree products of primes in $(Z,z)$ in an arbitrary subinterval of $(P,2P]$ within (6). In one case impose also $P^-(r)$ in a prescribed interval and $r/P^-(r)\le E$. These arrays satisfy K5's exact Siegel–Walfisz condition with uniform data.

Indeed, fix all primes of $r$ except the largest by writing $r=hq_*$ with $q_*$ prime, $q_*>P^+(h)$ and $h$ squarefree. The label is unique and $\mu(r)=-\mu(h)$. For $h>1$ the smallest prime is $P^-(h)$. The optional test on this prime therefore depends only on $h$, and the optional stopping condition is $q_*\le E P^-(h)/h$. The remaining constraints on $q_*$ intersect in a single interval inside $(P/h,2P/h]$. The same interval assertion holds for $h=1$ by testing $q_*$ itself, though that case is empty on (6). For auxiliary integers $d_0,q_0\ge1$ and a reduced class $w\bmod q_0$, only $(h,d_0q_0)=1$ contributes on either side. The prime is tested in class $w\bar h\bmod q_0$ and with the same auxiliary coprimality. The uniform prime-interval assertion immediately before K5 Proposition 7.1 thus bounds the discrepancy at this $h$ by
\[
 \ll_B \frac{(P/h)\tau(d_0)^{C_\flat}}{(\log(2P/h))^B}.
\]
On a nonempty interval $2P/h>Z$, hence $\log(2P/h)\ge 2L/\ell^3$. Summing $1/h$ costs $O(L)$ even without restrictions. Taking $B$ larger than the desired exponent by three gives $\ll_A P\tau(d_0)^{C_\flat}/(\log(2P))^A$ for each $A>1$, uniformly over all intervals and all extra tests just listed. The number of prime factors need not be fixed. This use of a single final prime requires no estimate for arbitrary oscillatory weights on the prime array.

## 5. Separation of the stopping and order conditions

For the requested saving $C$, choose $D>C+12$, $\omega=L^{-D}$. Use disjoint geometric bins of ratio $1+\omega$ for $r,m$ and, when needed, for the least prime of $r$, intersected with their ranges. There are $O(L^{D+1})$ bins per variable. Use open-left, closed-right conventions for the product variables. The least-prime bins may use either convention with a consistent endpoint assignment. Products on a bin rectangle vary by a factor at most $(1+\omega)^2$. Keep only rectangles contained in $J$. Any lost genuine term has $v$ within $O(\omega x)$ of an endpoint of $J$, irrespective of its length. For each $e$ the count is $O(\omega x/e+1)$. Summing over $e<Ez$ bounds the cost by $O(\omega xL+Ez)$. This also covers intervals contained entirely inside two boundary strips. The upper cutoffs $r<x^{.00051}$, $m\le3x/2$ and individual bin endpoints can be imposed by zero extension. The common product scale $X$ of every retained rectangle satisfies $X\asymp x$.

### Case $a>1$

Now $p=P^-(e)=P^-(a)$ and $b=m/a$. For each $r$ bin $\mathcal R$ use the array from §4 with no optional tests. On the other side use
\[
 \beta_m=W_R(m)\!
 \sum_{\substack{a\mid m,\ 1<a\le x^{.0001},\ P^+(a)\le Z\\
                 P^-(m/a)\ge P^-(a)}}\!
 \mu(a)\,
 1_{\{a r'>E,\ a r'/P^-(a)\le E\ {\rm for\ all}\ r'\in\mathcal R\}} .
\]
The universal quantifier over the bin uses the endpoints of a fixed interval and does not depend on the tested $r$. It allows a vanishing edge loss. Whenever either crossing test is lost, $e$ or $e/p$ lies in $[E/(1+\omega),E(1+\omega)]$. In the first case summing $x/e$ costs $O(x(\omega+1/E))$. In the second write $e=ph$ and sum $x/(ph)$ over $h$ in the same strip and $p<z$. This costs $O(xL(\omega+1/E))$. These are global bounds on discarded terms, without multiplying by the number of rectangles.

The array $\beta_m$ can have multiplicity from $a\mid m$. Set it to zero when $\tau(m)>L^D$ and bound the removed terms over the entire range by
\[
 \ll \sum_{\substack{rm\le3x/2\\\tau(m)>L^D}}\tau(m)
 \ll xL^{-D}\sum_{m\le3x/2}\frac{\tau(m)^2}{m}
 \ll xL^{4-D},
\]
using $\tau^2\le\tau_4$. On the rest $\beta_m\ll L^D$. Each remaining pair of arrays is separated, so apply (3) with a larger fixed saving to absorb the scaling and the number of rectangles. This handles all $a>1$.

### Case $a=1$

Now $e=r$, $m=b$ and $p=P^-(r)$. Include $r>E$, $r/p\le E$ and the least-prime bin on the $\alpha$ side, as justified in §4. If the upper end of the least-prime bin is $p_1$, take $\beta_m=W_R(m)1_{P^-(m)\ge p_1}$. This is a subset of the required condition. A lost pair has a prime $q'\mid m$ with $p\le q'\le(1+\omega)p$, including possible equality. Summing over such pairs by writing $p\mid r$ and $q'\mid m$ gives the global loss
\[
 \ll xL\sum_{Z<p<z}\frac1p\sum_{p\le q'\le(1+\omega)p}\frac1{q'}
       \ll xL^2(\omega+Z^{-1}).
\]
Indeed the residual product variables have product at most $3x/(2pq')$ and there are $O(xL/(pq'))$ such pairs. Even summing over all integers in the short inner interval gives the last bound. This checks order ties without assuming squarefreeness of $m$. Again (3) applies to each remaining rectangle. Taking its saving exponent, for example, above $C+5D+20$ covers the three bin counts and all rescalings. Since $Z$ grows faster than every power of $L$, all omitted terms are $O_C(xL^{-C})$. This proves (5) with the required saving and establishes (1) at the first threshold $z$.

## 6. Final deletion to exponent $.09$

Put $\mathcal D=\{p:z\le p<x^{.09}\}$ and let $\omega_{\mathcal D}$ count distinct prime divisors from this set. On squarefree $v$ with $P^-(v)\ge z$ the total of
\[
       1_{P^-(b)\ge z}\,\frac{W_R(b)}{1+\omega_{\mathcal D}(b)}
\]
over all $v=pb$ with $p\in\mathcal D$ is precisely $W_R(v)1_{\omega_{\mathcal D}(v)>0}$. Indeed $p$ divides no eligible $d$ in $W_R$, and the denominator is the number of possible choices. The coefficient depends only on $b$ and is absolutely bounded. The number of $z$-rough $v$ in this calculation divisible by a squared prime is $O(x/z)$ by summing over squares. Counting each possible $p$ costs at most a further fixed factor, since $\log(3x/2)/\log z$ is bounded. Thus the full product sum may include repetitions at a negligible cost. Use the geometric subdivision of §5 on $p,b$ alone. The product boundary strips cost $O(\omega xL+x^{.09})$ by summing over $p$. On retained rectangles the prime interval is a permitted $\alpha$ in (3). The stated exponents of both modulus families cover the entire band, including the lower endpoint. Hence the deletion costs $O_C(xL^{-C})$, proving (1). At the final threshold repeated products can also be removed by the same square-divisor estimate.

More generally the same deletion applies to any fixed finite collection of additional prime bands with a corresponding uniform product estimate of the form (3), provided no prime being removed divides a divisor with nonzero $c_d$. Use the count of all removed prime divisors in the denominator and assign every shared endpoint once. For example, for the three-prime family and $c_d$ confined to $S,M,G$, [the earlier factor audit](audit-direct-factor.md) permits the rest of the good prime intervals disjoint from these three bands. This last statement requires the indicated product input on each extra band. The Type I range alone supplies no such extension.
