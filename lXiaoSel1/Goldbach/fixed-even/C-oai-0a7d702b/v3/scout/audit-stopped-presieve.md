# Audit 65c — stopped presieving including a second sieve

12 December 2026. I checked the four file hashes in audit 65. The subject is [the stopped presieve](../round2/stopped-presieve.md), SHA-256 51c7647017e763805ff6f3bfd1b51999af93b55f11f5f2f2043f650879cb48d4. This is a paper review conditional on the indicated Type I and bilinear inputs. The [factored-divisor comparison](divisor-with-factor.md) is my own prior input, under separate review. [K5 Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) is used in the form of [the section 7 review](../round2/audit-k5-section7.md).

**Conclusion.** The original deduction from (TI) and (3) works for both stated prime families. For the three-prime family it extends through $R\le x^{.604}$ with an extra independently weighted modulus $e\le x^{.020}$, $(e,N)=1$, retaining arbitrary logarithmic accuracy. Three changes are needed. Keep the local coprimality main term, repartition the three modulus slots according to $P$, and bound the aggregate weight on sparse exceptional sets by moments. The argument does not cover arbitrary joint weights of $e$ and the three primes in the bilinear step.

## 1. Precise extension

Take $N=2x$, $L=\log x$, any interval $J\subset[x,3x/2)$, and $q=abc$ in the original three-prime family $\mathcal H$, with disjoint prime exponent bands
\[
 [.149,.14901],\quad [.150,.15001],\quad [.20120,.20121],\qquad (q,N)=1.
\]
Let $|\lambda_e|\le1$ depend on $e$ alone once the external parameters are fixed, supported on $e\le x^{.020}$ and $(e,N)=1$. Define
\[
 F_*(v)=\sum_{q\in\mathcal H,e}\lambda_e
       \left(1_{qe\mid N-v}-\frac{1_{(v,qe)=1}}{\varphi(qe)}\right),
 \qquad T=\sum_{q\in\mathcal H}\frac1q .
\]
Here $(q,e)=1$ by size, including when $e$ has repeated factors. For $W_R$ of §1 of the reviewed note, $R\le x^{.604}$, and every fixed $C>0$, the following estimates hold uniformly:
\[
 \sum_{\substack{v\in J\\P^-(v)\ge x^\rho}}W_R(v)F_*(v)
         \ll_C xL^{-C},\qquad \rho=.00001\ \text{or}\ .09.              \tag{A}
\]
The same holds on adding squarefreeness of $v$. One may replace the main term inside $F_*$, already summed over $q,e$, by
\[
             T\sum_e\lambda_e\frac{1_{(v,e)=1}}{\varphi(e)}.           \tag{B}
\]
For $\rho=.09$ this becomes $T\sum_e\lambda_e/\varphi(e)$ identically on the support. No replacement by $T\sum_e\lambda_e/e$ is justified at the final threshold.

To verify (B), use $q/\varphi(q)=1+O(x^{-.149})$, $\sum_e1/\varphi(e)\ll L^2$ by $e/\varphi(e)\le\tau(e)$, and $\#\{v\in J:p\mid v\}\le 2x/p$ for each $p\mid q$. The total absolute loss against any bounded multiplier is $O(x^{1-.149}L^2T)$. The same comparison suffices before the final threshold if the multiplier is bounded, but keeping the full $F_*$ simplifies the proof.

## 2. Both inputs

For the Type I sum take $h\le x^{.6051}$ and any unit-bounded coefficients. In the general statement of [the factored-divisor comparison](divisor-with-factor.md) set $u=.6051,\ v_{\rm mod}=.52023,\ w_0=.149,\ w_1=.14901$. The margins are $.02367,.01982$. Each $qe$ has the indicated factor and unique labels from the disjoint bands and the size of $e$. The proof is uniform for the present intervals $J$. For an interval shorter than twice the smoothing width bound the whole count by the divisor bound and its main term by harmonic summation. For all others place the same transitions inside the two endpoints. Both $v,N-v$ stay comparable to $x$ and the Fourier derivative bounds are unchanged. This establishes the aggregate comparison with main term $|J|/(hqe)$ on $(h,qe)=1$. There is no incidence for incompatible pairs since $(qe,N)=1$.

On the comparator side, writing $v=hj$ and expanding coprimality of $j$ gives exactly
\[
 \sum_{\substack{v\in J\\h\mid v}}\frac{1_{(v,qe)=1}}{\varphi(qe)}
  =1_{(h,qe)=1}
   \left(\frac{|J|}{hqe}+O\left(\frac{\tau(qe)}{\varphi(qe)}\right)\right).
\]
The total of the errors is $O(x^{.6051}L^4)$ by uniqueness and $\tau(d)^2\le\tau_4(d)$. Hence (TI) follows with room for the stopping factor. For the original two-prime family without $e$, the reviewed note's smaller cutoff follows from its DFI comparison: both families have the same upper exponent bound $.50023$, prime factors of exponent at least $.149$, and the interval smoothing is uniform by the argument just given.

For the bilinear step let $PM=X\asymp x$, with full rectangles and the two arrays of (3) of the reviewed note. Use $F_*$ exactly. The shift $N=2x$ satisfies $N\le X\log^2 X$ eventually. Let $p=\log_x P$ with $O(1/L)$ endpoint latitude and split at $.03$. The following table gives the upper exponents of the last three left sides in K5 (7.1), including $7/32$ from the shift in the middle column of exponents.
 
| $p$ | group 1 | group 2 | group 3 | $2p+j+2k$ | $7/32+p+i+5j+2k$ | $2p+i+4j+3k$ |
|---|---|---|---|---:|---:|---:|
| $.00001$ to $.03$ | $1$ | $c$ | $abe$ | .89925 | 1.89284 | 1.82190 |
| $.03$ to $.09$ | $e$ | $c$ | $ab$ | .97925 | 1.93284 | 1.90190 |

Here $i,j,k$ are the three group exponents. The first constraint has margins $.00001$ and $.01$ before $O(1/L)$, respectively. Thus $\epsilon=10^{-7}$ is permitted in the four inequalities for all large $x$. Group $1$ equal to the integer one uses scale $1/2$. Every coefficient is bounded by one, including the coefficient $\lambda_e$ recovered from $abe$ uniquely after extracting $a,b$. In the second row $\lambda_e$ is an independent first-slot weight. Splitting the groups into dyadic scales costs $O(L^3)$, absorbed by increasing the saving. This proves (3) for $F_*$. In the original two-prime family without $e$, the corresponding grouping $1$, smaller label, larger label has the reviewed exponents $.95543,1.98422,1.90567$, which suffice. No enlarged two-prime conclusion is needed here.

## 3. Independent check of the stopping argument

In this section write $f$ for the stopped divisor called $e$ in the reviewed note, to keep it distinct from the added modulus. The three fixed cutoffs are $z=x^{.00001}$, $E=x^{.0005}$ and $Z=x^{2/(\log L)^3}$. In descending order of the selected small primes, every subset with product above $E$ has exactly one shortest prefix $f$ with product above $E$. It satisfies $E<f<Ez$, $f/P^-(f)\le E$. The remaining small primes eligible to extend that prefix are exactly those below $P^-(f)$ dividing $v/f$. Summing their signs yields the ordering indicator in (4) of the note, including repeated prime factors of $v$. The unstopped part has a unique product $h=df$ because the primes allowed in $d$ are disjoint from the small primes. Here $h\le x^{.6045}$, so §2 applies.

For the stopped part write $f=ar$ with $a$ composed of primes $\le Z$ and $r$ of primes in $(Z,z)$. These are new local letters unrelated to the labels of $q$. The count with $a>x^{.0001}$, counted with multiplicity and without $F_*$, is
\[
 \ll xL\exp(-.00005(\log L)^3+O(\log L))
\]
by Rankin with parameter $1/\log Z$. Indeed $\sum_{p\le Z}p^{-1+1/\log Z}\ll\log L$ and the reciprocal sum over $r$ costs at most $O(L)$. For the rest $x^{.0004}<r<x^{.00051}$. Writing $v=f b=rm$ with $m=ab$ preserves $W_R(v)=W_R(m)=W_R(b)$ as well as the full scale $X\asymp x$. It preserves $F_*(rm)$ without altering the local indicators.

For clarity, the Siegel–Walfisz assertion for the restricted $\mu(r)$ follows directly from the prime-interval assertion at K5 lines 1633–1654. Fix all but its largest prime by $r=hq_*$, $q_*>P^+(h)$, with $h$ squarefree. The bin of $P^-(r)$ and the test $r/P^-(r)\le E$ when imposed cut $q_*$ by a single interval, since $P^-(r)=P^-(h)$ for $h>1$. The case $h=1$ is empty on this range. For auxiliary $d_0,q_0$ and a reduced residue only $h$ coprime to $d_0q_0$ contributes, and the class of $q_*$ is the original class times $\bar h$. Its interval is inside $(P/h,2P/h]$, with $2P/h>Z$ if nonempty. The resulting error is bounded by a constant times $(P/h)\tau(d_0)^{C_\flat}(\log(2P/h))^{-B}$. The loss from $\log(2P/h)\ge2L/(\log L)^3$ and $\sum 1/h\ll L$ is absorbed by $B>A+2$ for any requested $A$. The lower bound $Z>X^{1/(\log\log X)^3}$ is uniform. Thus the needed roughness and uniform data hold simultaneously.

When $a>1$, the ordering test $P^-(m/a)\ge P^-(a)$ uses only $m,a$. The tests $ar>E,\ ar/P^-(a)\le E$ may be imposed on the entire $r$ bin with a strip loss. When $a=1$ the bin of $P^-(r)$ is needed, with the upper edge of this bin used on the $m$ side. This retains a subset of the admissible pairs. Equality cases in the discarded portion are included in the close-prime estimate of §4. The resulting rectangles have independent coefficients for (3). On the passage from $z$ to $x^{.09}$, a squarefree product with a prime $p\in[z,x^{.09})$ is counted exactly once after dividing by $1+\omega_{\mathcal D}(v/p)$ on the cofactor, since $p$ divides no admitted divisor $d$. No property of the added modulus is used in this division.

## 4. Uniform control of the exceptional terms

In the original unweighted proof $F$ is bounded. Here use
\[
 |F_*(v)|\ll \tau(N-v)+L^2.
\]
For each exceptional support $\mathcal E$ of integers $v$ encountered above, the unweighted multiplicity for each $v$ is at most a fixed constant times $\tau(v)^2$. Indeed each stopped divisor gives one factorization $a,r,b$ and one set of assigned bins, while $W_R$ is bounded. The final prime deletion has bounded multiplicity. For any such set in the working interval, Cauchy twice yields
\[
 \sum_{v\in\mathcal E}\tau(v)^2(\tau(N-v)+L^2)
     \ll |\mathcal E|^{1/2}x^{1/2} L^{68}.
\]
For instance $\sum_v\tau(v)^4\tau(N-v)^2$ is bounded by the geometric mean of the eighth and fourth moment sums, hence $\ll xL^{135}$ using $\tau(n)^k\le\tau_{2^k}(n)$. The added $L^2$ term is smaller. All moment sums here range over positive integers $\ll x$.

With $\omega=L^{-D}$ the following are upper bounds for the unweighted cardinalities, allowing multiplicity whenever convenient.

* Rectangles crossing either boundary of $J$ have $v$ in strips of length $O(\omega x)$, at most $O(\omega xL+Ez)$ incidences by summing over $f$. Final deletion over primes costs $O(\omega xL+x^{.09})$.
* A lost stopping threshold requires $f$ or $f/P^-(f)$ in $[E/(1+\omega),E(1+\omega)]$. The two counts are together $O(xL(\omega+1/E))$ by summing $x/f$ and in the second case also $1/P^-(f)$.
* For the ordering test with $a=1$ count $p\mid r,\ p'\mid m$, $Z<p<z$ and $p\le p'\le(1+\omega)p$. This costs $O(x L^2(\omega+1/Z))$, since the reciprocal sum in the inner short interval is $O(\omega+1/p)$ even over all integers. Equal primes are included.
* Removing $m$ with $\tau(m)>L^D$ costs $O(xL^{4-D})$ by $xL^{-D}\sum_{m\ll x}\tau(m)^2/m$. The retained cofactor coefficients are $O(L^D)$.
* Repeated factors on the $z$-rough support cost $O(x/z)$ before weighting. The large smooth part was counted in §3.

Taking $D>2C+200$ makes the weighted errors $O_C(xL^{-C})$ together. The finitely many bin sums have at most $O(L^{3(D+1)})$ rectangles per case and at most $O(L^3)$ modulus dyads before K5. Asking for saving above $C+5D+30$ handles all scaling and partitions. For the original proof without $e$, one can instead use the bounded $F$ and the smaller $D$ indicated there. These checks establish (A). They leave any extension of the downstream good-factor intervals to enlarged moduli as a separate calculation.
