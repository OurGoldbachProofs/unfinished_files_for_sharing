# Audit 65b — five odd shapes, moving cuts and an extra modulus

12 December 2026. I checked [the reduction](five-odd.md) and [its certificate](five-odd.py) against the four digests in audit 65. **The identity and certificate pass on paper**, conditional on (P) and the stated bilinear theorem. I wrote [the separate proof of (P)](stopped-presieve.md). Its independent review belongs to another reviewer. I do not count this report as approval of that input, the [factored divisor bound](../scout/divisor-with-factor.md), or the spectral proof of the bilinear theorem. There was no Lean run.

## 1. Independent count

Use the notation of the reduction. The squarefree divisor sum below the square root vanishes when a prime exceeds the square root and there is at least one other prime. It also vanishes for any even number of prime factors, by pairing complements. A prime alone has weight one. With all factors in $S,M,G$ there are at most ten factors for large $x$. The upper end of $G$ in a surviving composite is $1/2+O(1/L)$. Two $S$ labels have sum in $[.196,.302]$ and must therefore have sum in $M$ after deletion. Three $S$ labels have sum at least $3(.274)/2=.411$ by averaging the pairs and consequently at least $.424$. Neither two nor three $S$ labels can exhaust the integer. With $i$ such labels their total is at least $.137i$ for $i\ge2$ and at least $.424i/3$ for $i\ge3$.

Here is a direct exhaustion. Values below are limiting exponents. Every exclusion uses a fixed gap, so the $O(1/L)$ deviations do not affect it.

* Two $G$ labels leave at most $.152$, forcing precisely one $S$ by parity. Three $G$ already exceed one.
* One $G$ leaves $.576$. Two $M$ leave only $.028$, so $i=0$. With one $M$ at most two $S$ fit and parity forces $i=1$, giving total at most $.952$. With no $M$ at most four $S$ fit, and at most two would give total at most $.802$. Only $i=4$ remains.
* With no $G$, three $M$ allow at most one $S$ and parity allows only zero, too little. Two $M$ allow at most three $S$ and one would give at most $.753$, so $i=3$. One $M$ allows at most five $S$, hence at most four by parity, too little. Without $M$ at most seven $S$ fit, and five cannot reach one.

For three labels all pairs exceed the half cutoff by complements. For $S^4G$, the four mixed pairs have sum at least $.522$. The six remaining pairs lie below the cutoff. For $S^3M^2$, the $MM$ sum is at least $.548$ and every other pair has sum at most $.452$. The retained triples correspond to the rejected pairs by taking complements. For $S^7$, every triple lies below the cutoff as $.453<.5$. Squarefreeness precludes equality with the square root. Thus in order $SGG,MMG,S^4G,S^3M^2,S^7$ the values of $H$ are
\[
  1-3,\quad 1-3,\quad 1-5+6-4,\quad 1-5+9-1,\quad 1-7+21-35 .
\]
Moving these to the opposite side gives $2,2,2,-4,20$. The exact rational script ran successfully and returned these five histograms, in lexicographic order of the multiplicities. Its ranges of $i,j,k'$ include every feasible tuple. The example checks in the script alone would not prove constancy of the histogram. The inequalities above do. Choosing distinct primes close to each witness is legitimate by the PNT in fixed-ratio intervals around $c_i x^{a_i}$ with the product of constants strictly between 1 and $3/2$. All proper-subset comparisons at the witnesses have strict room.

The consumer is consistent with [the separation audit §4](audit-direct-separation.md). Since $T$ tends to a positive constant and $\mathfrak S(N)\ge1$, any fixed $A_0>1$ makes the residual error negligible relative to $\mathfrak S(N)\Pi T$. The criterion $.95$ yields the upper coefficient $1.90+o(1)$, below both stated increments. This checks the implication only. The criterion remains open.

## 2. Admissible use of K5

I used [Karalis–Cleveland, Proposition 7.1, pp. 17–18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18), text lines 1615–1698. The calculations below use its first four hypotheses (7.1), with the full shift $a=N$. For $X=PM\asymp x$ one has $N\le X(\log X)^2$ eventually.

At fixed $R$, extracting a good prime preserves the truncated divisor polynomial on its cofactor since that prime cannot occur in a supported divisor. On squarefree integers the denominator in §2 counts precisely the possible choices, including the extracted prime. The total mass of repeated factors before weighting is $O(x^{1-.09})$. Restoring these in the rectangles avoids a joint coprimality restriction. The square root can then be unfrozen by one global count of $v=dh$, $d\asymp\sqrt x$ and $|h-d|\ll\sqrt x L^{-K}$. It is important that (P) holds for arbitrary short subintervals and arbitrary log savings. Without that quantifier the $O(L^K)$ calls have no justification.

After this step use ordered prime lists of fixed length divided by the factorial of the length. Take disjoint ratio $1+\omega$ intervals on each coordinate, with $\omega=L^{-C}$. Discard all crossing boxes for the total interval ends, all nonempty proper subproduct band boundaries, and the half-divisor comparisons. There are constantly many tests per list. The subproduct edge for $x^\theta$ costs at most
\[
 \sum_{d=x^\theta(1+O(\omega))}O(x/d)
 \ll x\omega+x^{1-\theta}.
\]
The half comparison costs $O(x\omega+\sqrt x)$ globally by the same $d,h$ count. The total-interval strips cost $O(x\omega+1)$ and apply to any extra subinterval ends. Multiplicities are bounded by a constant even after permitting repetitions. All fixed nontrivial subproduct edges here have $\theta\ge.09$. No loss gets multiplied by the number of boxes.

The chosen first good subset and $H$ are constant on each retained box. The grouped products $u,b$ lie in separate dyadic intervals, since each coordinate ratio tends to one and there are at most ten factors. Their coefficient arrays count ordered tuples independently and are bounded by $10!$. The first is rough. For the Siegel–Walfisz test with auxiliary integers $d_0,q_0$ and a reduced class, fix all its labels but one, with fixed product $h$. If $(h,d_0q_0)>1$ both terms vanish. Otherwise the free prime meets a single interval, the transformed reduced class and the exclusion by $d_0$. The prime assertion on p. 18 gives discrepancy $\ll_B (P/h)\tau(d_0)^{C_\flat}L^{-B}$, since the prime scale is at least a constant times $x^{.09}$. The sum of $1/h$ over these fixed tuples is bounded by multiplying at most nine interval harmonic sums. Thus the convolution has uniform data. The second array needs only its bound. The polylogarithmic number of rectangles and modulus dyads is absorbed by increasing the log saving requested in K5. A partial summation on a uniformly movable upper endpoint costs $O(L)$.

For the original family use the slots of [the factor audit](audit-direct-factor.md), or take $e=1$ in §3. The principal replacement below then specializes to $O(x^{1-.149}T)$ with bounded multiplicity. There is no surviving selection depending jointly on $u,b$ inside any call.


## 3. Uniform extension to $q=rste$ through $e\le x^{.0498}$

Take $q_0=rst$ as in the original three-prime box, $Y=x^{.0498}$ and a **single** array $|\lambda_e|\le1$ supported on $e\le Y$, $(e,N)=1$. There is no requirement of squarefreeness. Its values may depend on $x,N$ and must be independent of the other three labels and the test integer $v$. Put
\[
 F_\lambda(v)=
 \sum_{q_0\in\mathcal H}\sum_{e\le Y}\lambda_e 1_{q_0e\mid N-v}
 -T\sum_{e\le Y}\lambda_e\frac{1_{(e,v)=1}}{\phi(e)} .
\]
Then subject to the factored divisor estimate and the stopped presieve as detailed below, the five-shape formula holds with $F_\lambda$ in place of $W$, uniformly in this array. For every surviving $v$, including primes, $(e,v)=1$ automatically. The prime main term is consequently $(xT/2)\sum_e\lambda_e/\phi(e)$ with the usual arbitrary-log PNT error.

The four slacks in (7.1) on a band $[l,u]$ with respective upper slot exponents $a,b,c$ are, up to $O(1/L)$,
\[
 l-a,\qquad 1-2u-b-2c,\qquad
 57/32-u-a-5b-2c,\qquad 2-2u-a-4b-3c .
\]
Here is an exact integer check with all numbers in units of $10^{-6}$ except the labels. Use $(149010,150010,201210,49800)$ for $(r,s,t,e)$.

| $l$ | $u$ | slots | first | second | third | fourth |
|---:|---:|---|---:|---:|---:|---:|
|10|50000|$1,t,rse$|10|1150|27560|48700|
|50000|98000|$e,t,rs$|200|4750|29360|52300|
|151000|200000|$s,t,re$|990|1170|27570|48720|
|200000|250000|$se,t,r$|190|770|27370|48320|
|250000|251050|$t,se,r$|48790|70|31920|50420|
|251050|274000|$te,s,r$|40|3970|208170|153920|
|301000|349000|$rs,t,e$|1980|1190|27580|48740|
|349000|375000|$rse,t,1$|180|48790|51380|96340|
|375000|400300|$st,re,1$|23780|590|35680|52940|
|400300|424000|$rte,s,1$|280|1990|207180|151940|

Choose $\epsilon=10^{-7}$ in K5. All slacks absorb the respective $\epsilon,8\epsilon,15\epsilon,15\epsilon$ and eventual base conversion. Use the original conventions at closed bad bands and split new interior endpoints once. The first two rows also cover all presieve calls. The label $e$ is smaller than every prime in the other labels, so every grouped slot factors uniquely, and its array remains 1-bounded. The array in the slot carrying $e$ incorporates $\lambda_e$, and the others use indicators. The coprimality conditions with $N$ split. No joint cutoff such as a freely chosen mask on $q_0e$ is covered by these K5 calls.

For each $q_0,e$, coprimality between them gives exactly
\[
 \frac{1_{(v,e)=1}}{\phi(e)}
 \left(\frac{1_{(v,q_0)=1}}{\phi(q_0)}-\frac1{q_0}\right)
\]
as the difference between the K5 principal term and the one in $F_\lambda$ before summing. The parenthesis is $O((x^{-.149}+1_{(v,q_0)>1})/q_0)$. There are $O(x^{1-.149})$ nonunit integers per $q_0$ in the relevant range. Also $\sum_{e\le Y}1/\phi(e)\ll L$, by expanding $e/\phi(e)=\sum_{a\mid e}\mu^2(a)/\phi(a)$ and using convergence of $\prod_p(1+1/(p(p-1)))$. Thus the total replacement costs $O(Tx^{1-.149}L)$ for bounded multiplicities. On one presieve rectangle the same estimate follows by counting pairs directly, since its first variable is smaller than any prime in $q_0$ and the second has $O(M/p)$ multiples of $p$ for each such prime. Additional fixed powers of $L$ are harmless.

The factor $1_{(v,e)=1}/\phi(e)$ is essential. For $3\nmid N$ and $\lambda_3=1$ alone it equals $1/2$ throughout the final rough support. Using $1/3$ there changes the prime main term by order $xT$. Before roughness, on the $h$-multiple sum the correct comparison uses
\[
 \sum_{\substack{v\in J'\\h\mid v}}1_{(v,e)=1}
 =1_{(h,e)=1}
   \left(\frac{|J'|\phi(e)}{he}+O(\tau(e))\right)
\]
by inclusion-exclusion. This makes the main term $|J'|/(hq_0e)$ exactly on $(h,e)=1$. Reinstating the missing restriction $(h,q_0)=1$ in that comparison costs $O(x^{1-.149}TL^2)$ over all $h$ by harmonic summation. The total rounding error is $\ll Tx^{.5011}\sum_{e\le Y}\tau(e)/\phi(e)\ll Tx^{.5011} L^4$, using $\tau^2\le\tau_4$. Nonunit actual incidences vanish since $(N,q_0e)=1$.

For the Type I call the parameters of [the general divisor estimate](../scout/divisor-with-factor.md) can be taken as $(u,v,w_0,w_1)=(.5011,.55003,.149,.14901)$. The two slacks are $.09787$ and $.04932$. Arbitrary $J'\subset J$ are needed. In the proof convolve its indicator in the scaled variable with a smooth compactly supported unit-mass kernel of width $x^{-\epsilon}$. Endpoint costs stay $O(x^{1-\epsilon+o(1)})$ even for overlapping transitions. The derivative bounds follow by convolving the two endpoint masses, uniformly in their separation. The remaining argument uses only these bounds and support in a fixed compact subset of the positive axis. These parameters suffice for the half cutoff. They do not supply Type I through $.6051$ at the enlarged modulus size.

## 4. Weighted errors at all boundaries

For $v,N-v\asymp x$ one has
\[
 |F_\lambda(v)|\ll \tau(N-v)+L,\qquad
 \sum_{v\in J^+}|F_\lambda(v)|^2\tau(v)^j\ll_j x L^{C_j},
\]
where $J^+$ is a fixed small enlargement of $J$. Indeed $N-v$ has only boundedly many possible $q_0$ factors, and for each, $e$ divides $N-v$. Use Cauchy and the usual divisor moments, which follow from $\tau^a\le\tau_{2^a}$ for integer $a\ge1$ by the prime-power inequalities and then harmonic summation. One may take $C_0=3$. For any family of omitted occurrences of size at most $B$ and multiplicity at most $C\tau(v)^j$, Cauchy over its occurrences bounds their total $|F_\lambda|$ by
\[
               O_j\big((xB)^{1/2}L^{C_j/2}\big).
\]
This is a global bound. For the moving square root it gives $O(xL^{3/2}(L^{-K}+x^{-1/2})^{1/2})$ before the log weight. For all the subset strips together take $B\ll xL^{-C}+x^{1-.09}+\sqrt x$ and bounded multiplicity. For square errors take $B\ll x^{1-.09}$. One can choose $K,C>2A_0+10$ and then enlarge all requested savings for the number of rectangles and for partial summation.

For use of [the stopped presieve](stopped-presieve.md) with this weight, the discarded occurrences in its §§4–6 have multiplicity bounded by a fixed divisor power. Each factor choice comes from a divisor of $v$, and the disjoint bins add no multiplicity. The Rankin bound remains smaller than any log power after the square root. The stopping, order and product strips have counts $O(xL^2(L^{-D}+Z^{-1}+E^{-1})+Ez)$ in its notation. The truncated coefficient tail has count $O(xL^{4-D})$ when counted with its possible divisor choices. Take $D$ sufficiently large in terms of $A_0$ and the fixed moment exponent **before** requesting the rectangular savings. This pays all these errors by the displayed inequality. The separated arrays on retained rectangles are unchanged. In particular there is no need to factor the coprimality indicator away from the principal term inside an array.

These checks establish the claimed transfer at the stated input level. They give no sign control on the residual five sums and no estimate for arbitrary coupled modulus coefficients.
