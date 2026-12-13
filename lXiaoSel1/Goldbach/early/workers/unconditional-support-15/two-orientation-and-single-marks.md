# Two-orientation overlap and the directly countable single marks

Let x+y=N run over a fixed central interval and write S for the admissible exact semiprimes (smaller prime r with r≤q^b), P for primes and Q=P+S. In the absence of a target representation,

    Q(x)+Q(y)−S(x)S(y) ≤ 1.

The only case with two Q-events is S(x)=S(y)=1. This gives two separate arithmetic demands: the one-coordinate prime/semiprime marginal means and an upper bound for simultaneous skew semiprimes with the same test. Either orientation of an actual prime plus a permitted semiprime is a successful representation.

## Price that the joint estimate would have to reach

Use the rectangular mixed derivative g(s,t)=f(s)f(t), with f(s)=(1−s)² on [0,c], c=2499/10000. Put A(u)=∫₀ᵘf for u≤c, extended constantly after c, and V=∫₀ᶜ f². Restrict the smaller prime on a counted semiprime to log-prime proportion at least η=1/1000, and write T=b/(1+b). Define

    p₀=A(c)²/V,    m₀=∫ from η to T of A(u)² du/[V u(1−u)].

The divisor sum on two such semiprimes has square A(u)²A(v)²; this uses that their larger factors lie above the tested coordinate cutoff. Suppose on each sufficiently large even target the normalized prime and marked-semiprime marginal means are p₀+o(1) and m₀+o(1) in each orientation, and the simultaneous weighted semiprime mass is at most K m₀²+o(1), in units of the same integer mean. Then 2(p₀+m₀)−K m₀²>1 suffices. Physical normalization, weight approximation at the boundary, local factors, and uniformity are part of the arithmetic hypotheses. Interior smooth approximations preserve any strict functional margin. The positivity comparisons below concern the stated limiting main terms.

| b | Hypothesized cofactor multiplier K | Rationally enclosed positive margin |
|---|---|---|
| 0.5999 | 6/5 | (0.001460556880, 0.001460556883) |
| 9/16 | 1 | (0.000082215519, 0.000082215522) |

Exact rational logarithm bounds and verification. These figures do not prove an unconditional exponent. With a general Galerkin root at c=1/4 the critical full-band cofactor multiplier is approximately 1.22657 at b=.5999. Replacing its cofactor denominators (1−u)(1−v) by the progression-length denominator (1−u−v)² lowers the affordable multiplier to about .54542. Even unit cost with this latter normalization falls below the target. The best score in the scanned window set at the elementary length multiplier 8 was .81155, with only one semiprime orientation retained. Optimization · Numerical output

The joint upper bound is not supplied by Evans' asymptotic for almost all additive shifts. Her input can be used to compare which error average is missing. The updated November v3 bilinear estimate of Dong, Robles and Zeindler assumes a numerator at most X^{1/10}, whereas the integer-pair CRT tail has a typical phase numerator kN/g. Lichtman's small tariff for actual twins uses a fixed additive shift. [Evans, Theorems 1.1 and 1.3](https://doi.org/10.1017/S0305004122000251) · [Dong–Robles–Zeindler v3](https://arxiv.org/abs/2601.00292v3) · [Lichtman, Theorems 1.1 and 1.2](https://msp.org/ant/2025/19-1/ant-v19-n1-p.pdf#page=5)

## Limitation of the integer square with all single marks inside its ordinary CRT level

On each central coordinate n put cost 1 on prime factors with log(p)/log(n)≤T and cost 2 on factors in (T,1/2], counting multiplicity. Its additive total H is zero on primes, one on qualifying exact semiprimes, and at least two on every other composite. This is exact, including square roots counted with multiplicity. Thus H(x)+H(y)<2 is a sufficient event. With two eligible small factors costing at least two, all higher ranks are covered.

For a smooth squared divisor root, the ordinary integer mark at exponent u in one coordinate has the comparison form ∥g−Sᵤg∥²du/u, where Sᵤg(s,t)=g(s+u,t); the transpose handles the other coordinate. The following is a functional obstruction even if these main terms are all granted. It applies when both supports are individually at most c=1/4. That includes every root on the triangle of total radius 1/4 admitting all single marks by the elementary CRT condition 2R+1/2≤1. It makes no assertion about larger radii reached by additional analytic estimates.

Extend g by zero outside the coordinate ranges. For each u∈[c,1/2], the shift vanishes and the squared norm ratio is one. For u∈[c/2,c], split each line at residues modulo u. The strings have at most two entries: the matrix of I−Sᵤ has least squared singular value at least (3−√5)/2, the smaller eigenvalue for [[1,−1],[0,1]]ᵀ[[1,−1],[0,1]]. For u∈[c/3,c/2], Sᵤ³=0, so (I−Sᵤ)⁻¹=I+Sᵤ+Sᵤ² has norm at most three. These disjoint intervals give a normalized expected cost in each coordinate of at least

    log 2 + ((3−√5)/2)log 2 + (log(3/2))/9 > 1.0028.

This lower bound already discards all marks below 1/12 and uses cost one throughout, including on the balanced band. On the stated support the two marginal costs therefore exceed two even with all displayed marked main terms. For b=.5999 the extra balanced-band cost (where a shift is zero) increases the lower bound further by log((1+b)/(2b)) per coordinate. A different mark minorant, a different joint functional or supported non-elementary estimates could change the conclusion.
