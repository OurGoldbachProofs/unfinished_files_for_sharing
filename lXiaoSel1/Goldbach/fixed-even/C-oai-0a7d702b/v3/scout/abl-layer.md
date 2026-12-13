# Two cofactor levels for the prime-modulus transfer

12 December 2026. Conditional paper addendum to [the ABL Type I bound](abl-divisor.md) and [the stopped presieve review](audit-stopped-presieve.md). Use their hypotheses and notation, including $N=2x$, $L=\log x$, $J\subset [x,3x/2)$, independent $|\lambda_e|\le1$ supported on $(e,N)=1$, and [K5 Proposition 7.1](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18) for the bilinear steps. This note checks the exponent and coefficient interfaces. It does not bound the final signed sums.

## 1. Original small box, level $.0498$

For [four-small](../round2/four-small.md) keep the exact $S,M,G$ there with endpoints $.14903$ and $.42490$. Permit $e\le x^{.0498}$. The Type I estimate through $.6051$ and both steps to presieve at $.09$ are in [abl-divisor §6](abl-divisor.md). For the remaining deletions use the following groups and margins in units of $10^{-5}$. Write $r,s,t$ for the three primes in increasing order. The four margins for a tested subproduct of exponent in $[l,u]$ are $l-i,\ 1-2u-j-2k,\ 57/32-u-i-5j-2k,\ 2-2u-i-4j-3k$ with $i,j,k$ the three slot upper exponents.

| subproduct interval | first | second | third | four margins |
|---|---|---|---|---|
| .14903–.199 | $r$ | $t$ | $se$ | 2, 117, 2757, 4872 |
| .199–.249 | $re$ | $t$ | $s$ | 19, 77, 2737, 4832 |
| .249–.25105 | $t$ | $se$ | $r$ | 4779, 7, 3192, 5042 |
| .25105–.274 | $te$ | $s$ | $r$ | 4, 397, 20817, 15392 |
| .301–.349 | $rs$ | $t$ | $e$ | 198, 119, 2758, 4874 |
| .349–.375 | $rse$ | $t$ | $1$ | 18, 4879, 5138, 9634 |
| .375–.4003 | $st$ | $re$ | $1$ | 2378, 59, 3568, 5294 |
| .4003–.42490 | $rte$ | $s$ | $1$ | 28, 19, 20628, 15014 |

The endpoint conventions are those in four-small, with each shared boundary assigned once. The groups containing $e$ have unique labels by size; the K5 loss for $\epsilon=10^{-7}$ fits throughout. No additional factorability of $\lambda_e$ is needed. The same four-pattern reduction follows with the new cutoff.

## 2. Full layer, level $.034$

Let $\mathcal H_+$ be the [full layer](../round2/full-layer-odd.md), with sorted prime exponents $a\le b\le c$, each greater than $.14868$, $s=a+b+c\in(.500001,.505900]$, $\delta=s-.5$. Each modulus is squarefree and coprime to $N$. Allow $e\le x^{.034}$. Then the weighted stopped comparison (A) of [audit 65c](audit-stopped-presieve.md) holds for the full layer at fixed presieve threshold $.07$ and $R\le x^{.604}$, with $W_R$ supported on divisors rough at $.07$. The further K5 slots cover the same open ranges as (2) of full-layer-odd at fixed inward margins.

### Type I

Use the largest prime as $t$, and put both smaller primes and $e$ in $m$. The bounds are
\[
  \tfrac16\le c\le .20854,\qquad
  \log_x m\le 2(.5059)/3+.034<.37127,\qquad
  \log_x(mt)\le .5399 .
\]
The last bound is a product restriction. To separate the two labels, use disjoint bins of ratio $1+x^{-\xi}$ for each of the three primes, with fixed sufficiently small $\xi>0$. Keep ordered, disjoint bins with their entire product interval inside the layer. For tied bins or a product cutoff crossing, the sum of $1/q$ over discarded triples is
\[
            O\left((x^{-\xi}+x^{-.14868}) L^2\right).
\]
For ties fix one of the two primes in that bin and sum the other in the same interval. For product crossings fix two primes and place the third in a relative $O(x^{-\xi})$ interval. These bounds use harmonic sums over all integers with the prime floor. Each discarded $qe$ costs $O(x^{1+o(1)}/(qe))$ in the Type I sum over $d$ by counting its multiples and using the divisor bound on $v=N-n$ for positive $n\asymp x$. The main term also admits this estimate. Summing $1/e$ costs $O(L)$. Hence the discarded portion saves a fixed power.

On each retained cell the labels of $m$ are unique. Run §§2–5 of [abl-divisor](abl-divisor.md) with $u=.6051$, $v=.5399$, $w_0=1/6$, $w=.20854$, and the separate bound $M\ll x^{.37127}$. The proof uses $MT\ll x^v$ on each nonempty block, provided here by the whole cell cutoff. The other scale requirements hold since $1-v>.37127$, $1-u-w>0$ and $.37127<3w_0$. The margins in the same order are at least
\[
        1/6-.145,\quad .01063,\quad .10656,\quad .43626 .
\]
The power saving is uniform in the cell, because the $d,m$ labels are removed by Cauchy and such cuts do not enter the smooth derivative estimates. Choose $\xi$ after this saving so $O(x^{3\xi}L^3)$ cells remain admissible. The local comparison with $1_{(v,qe)=1}/\varphi(qe)$ now proves the required Type I bound, uniformly over the signed array on $d$.

### Bilinear steps

For a chosen grouping of the original labels write $A,B,C$ for the exponents in slots 1, 2, 3. Use only the singleton $B$ choices in [full-layer-odd §1](../round2/full-layer-odd.md). Define $W=B/2-\delta$, so $W\ge.06844$. For tested subproduct exponent $p$, those groups permit $A<p<A+W$ before adjoining $e$. With $y=\log_x e\in[0,.034]$, put $e$ in the third group or the first group. In the enlarged triple, with first exponent $A'$ and total $s'=s+y$, the three upper bounds on $p-A'$ are
\[
    W-y,\qquad 57/32-2s'-3B,\qquad 1-3s'/2-B/2.
\]
The last two exceed the first by $41/32-s'-7B/2$ and $(1-s')/2-B$ respectively, bounded below by $.0114$ and $.0215$. Placing $e$ in group three thus covers $(A,A+W-.034)$ and placing it in group one covers $(A+.034,A+W)$. Their overlap has length at least $.00044$. The choice only depends on the original label exponents and $p$, uniformly for the full range of $e$. With fixed inward buffers a finite subdivision and fixed small K5 parameter cover the required compact ranges. In particular the presieve range $[.00001,.07]$ is included by $A=0,B=c$, because $c/2-\delta\ge .5059/6-.0059>.0784$.

For this use of K5 employ a fresh prime-label partition of ratio $1+L^{-K}$, since only arbitrary logarithmic savings are invoked in this step. The same harmonic bound for tied labels or crossed modulus cutoffs gives $O((L^{-K}+x^{-.14868})L^2)$ before summing $1/e$. For each such $qe$ the actual count is $O(x/(qe))$ for bounded test weights on $v$, and the local main term is $O(x/\varphi(qe))$. The factor $qe/\varphi(qe)\le \tau(e)O(1)$ loses at most a further logarithmic power upon summing over $e$. For product-array multiplicities, the number of pairs yielding $v$ is at most $\tau(v)$. Apply Cauchy to the set of $v$ with a discarded incidence and use the divisor moments as in [audit 65c §4](audit-stopped-presieve.md). For the discarded comparator with a product-array multiplicity use $\sum_{v\ll x}\tau(v)\ll xL$ directly. Thus $K$ can absorb all fixed logarithmic losses in the intended comparison. Each retained cell has independent slot labels with at most one representation, since the bins are disjoint and the small part is unique. K5 permits any fixed required power saving in $L$ and hence absorbs all remaining cell and dyadic counts.

The stopping proof's exact small-divisor split and the weighted exceptional-set bounds use only that $.07$ exceeds $.00001$ and $.034$, that the tested rough divisor polynomial is bounded by a fixed constant, and that tested products have both input estimates. They therefore apply with the changed final threshold. Once the support is $.07$-rough the $e$-indicator equals one. Deleting other good products remains permissible with the same inward margins as in the full-layer proof. This preserves its reductions with the enlarged sieve and the main term $T_+\sum_e\lambda_e/\varphi(e)$.
