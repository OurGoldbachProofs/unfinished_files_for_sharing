# A rectangular fixed-even prime distribution estimate through exponent 0.5334

12 December 2026. Batch 38, assignment 1. Paper deduction from [Karalis–Cleveland, Proposition 7.1, p. 18](https://zenodo.org/records/24956994/files/A-prime-plus-a-product-of-two-or-three-large-primes.pdf#page=18), a preprint input, [the factored Type I estimate](../scout/divisor-with-factor.md) and the [stopped presieve](../scout/audit-stopped-presieve.md). The calculations below change the exponent table and eliminate every surviving composite. No GRH input is needed. No assertion of novelty.

## 1. Claim

Write $N=2x$ for an even integer and $L=\log x$. Use primes $a,b,c$ in the disjoint intervals with the following exponents to base $x$,
\[
 [.14000,.14010],\qquad [.15400,.15410],\qquad [.20610,.20620].
\]
Use integers $1\le e\le x^{.033}$. Restrict all four variables to units modulo $N$. For each $N$ take any four separate complex arrays $\alpha_a,\beta_b,\gamma_c,\lambda_e$ of modulus at most one. Then, uniformly over every **common** subinterval $I\subset[x,3x/2)$, for every fixed $A>0$,
\[
 \left|\sum_{a,b,c,e}\alpha_a\beta_b\gamma_c\lambda_e
  \left(\sum_{\substack{p\in I,\ p\ \mathrm{prime}\\p\equiv N\bmod abce}}\log p
                   -\frac{|I|}{\varphi(abce)}\right)\right|\ll_A xL^{-A}. \tag{1}
\]
In particular the sum over $e$ can be taken in absolute value **after** summing over the three prime labels with fixed separated weights, by choosing phases. One cannot take absolute values over the full product label by this argument. The moduli all exceed $x^{.50009}$ and their maximum exponent is $.5334$. They occupy a restricted factored family. Nothing in the statement controls primes in arbitrary individual progressions or gives that $N-p$ is prime.

## 2. Input inequalities

Keep the unsifted comparison $F_*(v)$ of [the review §1](../scout/audit-stopped-presieve.md) with the additional product of the three label weights. In particular retain $1_{(v,abce)=1}/\varphi(abce)$ in every discrepancy. Use the [general divisor estimate (1)–(2)](../scout/divisor-with-factor.md) with
\[
 u=.592,\quad v_{\rm mod}=.5334,\quad (w_0,w_1)=(.14,.14010).
\]
The margins $1+w_0-u-v_{\rm mod}$ and $2-u-5v_{\rm mod}/2-w_1/2$ are $.0146$ and $.00445$. The marked factor is $a$. Any $abce$ determines all four labels by size. When the auxiliary divisor $h$ shares a prime with $abce$ both the incidence and the local model vanish. Otherwise inclusion-exclusion for coprimality in the model gives $|I|/(habce)$ with endpoint error $O(\tau(abce)/\varphi(abce))$. Summed over $h\le x^{.592}$ this costs $x^{.592}L^{O(1)}$. This proves (TI) through $.592$ and leaves $.591$ for the rough divisor weights after the stopping step.

For a selected factor of exponent $p_0$ on the $v$ side, the table gives the three modulus slots in Proposition 7.1. For slot exponent bounds $i,j,k$ and a row $[l,h]$, the margin vector in units $10^{-5}$ is
\[
 10^5(l-i,\,1-2h-j-2k,\,57/32-h-i-5j-2k,\,2-2h-i-4j-3k).
\]

| interval | first | second | third | margins |
|---|---|---|---|---|
| .00001 to .04 | 1 | c | abe | 1,5940,5585,11360 |
| .04 to .09 | e | c | ab | 700,2540,3885,7960 |
| .14030 to .207 | a | c | be | 20,560,2895,5980 |
| .207 to .248 | c | b | ae | 80,370,21035,16210 |
| .248 to .282 | ce | b | a | 880,170,20935,16010 |
| .295 to .361 | ab | c | e | 80,580,2905,6000 |
| .361 to .395 | bc | a | e | 70,390,25945,19030 |
| .395 to .429 | bce | a | 1 | 170,190,25845,18830 |

All slot coefficients remain unit-bounded, by uniqueness and separation. Each row accommodates the four losses at $\epsilon=10^{-7}$ and conversion to dyadic scales $X\asymp x$ for sufficiently large $x$. The rough Siegel–Walfisz array for the first two rows is the stopped product or the extracted prime from [the stopped proof](stopped-presieve.md). For the later rows it is a product of primes in prescribed bins, as in [the grouped-factor argument](five-odd.md). The modulus weights do not affect that input. The elementary bounds $|F_*|\le\tau(N-v)+L^{O(1)}$ and $\sum_{v\in I}|F_*(v)|^2\ll xL^{O(1)}$ are unchanged. The two-stage proof therefore gives arbitrary logarithmic saving against each rough-divisor polynomial through $.591$ on squarefree $v$ with $P^-(v)\ge x^{.09}$. As in [the four-pattern proof §2](four-small.md), remove rows with a subproduct in the open bands $(.14030,.282)$ or $(.295,.429)$, using the last six lines. Prime rectangles of relative mesh $L^{-B}$ and the near-square strip bound from that proof permit the moving cutoff used below. The log weight follows by partial summation.

## 3. Vanishing on every remaining composite

On the surviving support let $i,j$ be the numbers of factors in $S=[.09,.14030]$ and $M=[.282,.295]$. All remaining factors are in $G=[.429,\infty)$. Every nonempty subproduct has exponent in this same union. Write $h$ for the count of primes in $(\sqrt v,x^{.573}]$ dividing $v$. Use
\[
                 H=1-i-j-h+2ij+\binom j2 .
\]
It is a sum of allowed polynomials since $2(.295)=.590<.591$ and $.14030+.295<.591$. For the moving indicator freeze the left endpoint at the square root of the left endpoint of each successive short interval before the transfer. The union of discrepant rows is contained in $v=pm$ with $|p-m|\ll L^{-B}\sqrt x+1$, and the second moment just given absorbs their cost for large $B$.

Two small factors cannot occur. Their exponent sum would be in $[.18,.28060]$, inside the first open band. Each small plus middle pair has exponent at least $.429$. If there is no large factor, the only possible count by total size is one small and three middle factors. Their sum would be at least $3(.429)-2(.14030)=1.00640$, a contradiction. Here and below $\log_x v=1+O(1/L)$.

If there are two large factors, there is no middle factor. With no small factor squarefreeness gives $h=1$ since the larger prime is at most $x^{.571+o(1)}$. With one small factor both large factors are below the square root since $1-.429-.09=.481$. More than two large factors are impossible.

With exactly one large factor, the only composite possibilities are as follows.

| $(i,j)$ | large exponent up to $O(1/L)$ | $h$ |
|---|---|---|
| (1,0) | [.85970,.91] | 0 |
| (0,1) | [.705,.718] | 0 |
| (0,2) | [.410,.436] intersect G | 0 |
| (1,1) | [.56470,.571] | 1 |

In particular one small, two middle and one large already cost at least $.09+2(.282)+.429>1$. In every composite case substitution gives $H=0$. On primes $H=1$. The sifted discrepancy weighted by $H\log v$ is consequently the prime discrepancy. For a prime $v\in I$ the local coprimality condition is automatic. Replacing $\sum_{p\in I}\log p$ by $|I|$ costs an arbitrary logarithmic saving by the ordinary PNT, even after summing $1/\varphi(abce)$. This proves (1).

## 4. Actual scope

This gives a zero-cost family for fixed-even divisor sums with independent prime and short cofactor coefficients. Every such modulus has a factor below $x^{.14868}$. The comparison that changes only rough products above that threshold already matches the baseline on every such multiple. Thus (1) is relevant to controlling a portion of the small-factor boundary in [the paired test](paired-boxes.md), not to rejecting that particular comparison directly. Applying it to the full boundary would require further coverage of the divisor shapes and cancellation for the rest.
