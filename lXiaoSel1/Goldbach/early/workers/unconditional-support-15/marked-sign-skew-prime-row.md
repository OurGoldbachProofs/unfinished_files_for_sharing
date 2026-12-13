# One marked Liouville sum on the actual reflected prime row

This is an internal conditional reduction. Fix X=N/2, I=(X/2,X], δ=891/5000, b=7733/25000=.30932 and θ=b/(1+b). Write H=S(N)|I|/(log X)², with the full binary singular series. Let A consist of integers n in I such that N−n is prime and the least prime factor of n exceeds X^δ. Delete squareful n at a cost O(X^(1−δ)+sqrt(X))=o(H). Put

    M(n) = number of prime divisors of n no larger than n^θ,
    C(N) = sum over squarefree n in A of λ(n) [1−2M(n)].

A sufficient arithmetic hypothesis is C(N)≤0.00020 H for all sufficiently large even N. The derived conclusion is G(1.30932) for every such N. An upper of zero also suffices. This is a one-sided bound on a single specified signed sum. The hypothesis is open. The existence of a kernel that fits the target supplies no estimate of its correlation with shifted primes.

## Exact detection and unconditional costs

Write R for the squarefree size of A. On a prime n the weight W=1−λ(n)(1−2M(n)) is 2. On a semiprime it is 2 precisely when the smaller prime is at most n^θ, equivalently r≤q^b, and zero otherwise. On an odd composite it is 2−2M(n). Since 6δ>1 and 5θ>1, the only positive odd-composite contribution comes from a triple with all factors greater than n^θ. Its weight is 2. The only possible composite even rank above two is four, where W equals 2M(n). If T0 counts the unmarked triples and Qmark counts marked quartics with their mark multiplicity, then the actual qualifying count D satisfies

    2D ≥ R − C(N) − 2 T0 − 2 Qmark.

This comparison explicitly allows negative values on other odd composites. The cutoff defining M uses the actual n, so the target exponent holds on every counted semiprime. Repeated prime divisors are already removed.

Ordinary Bombieri–Vinogradov for the prime N−n and the dimension-one lower sieve at D0=.499999 give

    liminf R/H ≥ (2/D0) log(D0/δ − 1) > 2.364087176.

Indeed the local reduced-class density on a nonexceptional prime ℓ is 1/(ℓ−1), and the linear-sieve argument s=D0/δ is between 2 and 4. The square and primes dividing N make negligible exceptions. Each complete fixed rough prime-product shape of angular mass B has reflected prime count at most (4B+o(1))H by product Bombieri–Vinogradov on that sequence and the ordinary upper sieve for its prime complement. This applies with fixed-finite multiplicities, including choosing one position in a quartic. A fixed level strictly below 1/2 is first used and then allowed to approach 1/2 in the limsup, independently of N. [Progression estimates and local normalization](small-factor-physical-angular.md)

Let B3(t) be the unlabelled mass of triples with every exponent greater than t, with value zero at t≥1/3. Sorting the smallest factor gives

    B3(t) = integral from t to 1/3 of log[(1−2v)/v] dv/[v(1−v)].

The unmarked-triple angular mass is at most B3(θ). To price Qmark choose its marked factor, of exponent v, and integrate the remaining unlabelled triple. Distinct possible choices correspond exactly to the multiplicity M. The factor 1/(1−v) rescales the remaining unit simplex. Since X^δ≥n^δ, extending to the full angular region gives the upper mass

    B4mark = integral from δ to min(θ,1−3δ) of B3(δ/(1−v)) dv/[v(1−v)].

The directed output gives 8B3(θ)<1.625523125 and 8B4mark<.738266647. The certified lower margin available for C/H is greater than .000297407 before the vanishing arithmetic errors. With the stated uniform hypothesis, this leaves a strictly positive lower coefficient for 2D. The same check at b=.31 has margin above .010590968. Integer calculation · Directed bounds

The integer table uses the positive Buchstab delay recurrence for the mass of exactly j factors and rounds upward at every step. It deliberately samples a larger table abscissa for B3. In the outer integral B3(δ/(1−v)) and 1/[v(1−v)] both decrease over the specified interval, so the left sum is an upper sum. A finite ordinary unweighted fixed-N count may be used to test the statistic; it cannot certify its eventual upper bound.

## Connection to the repository and open estimate

The repository's existing rough-fifth Liouville target asks for an unmarked sign sum in a different central window and cutoff. Its rough-fifth mass and bridge modules have sources at the searched revision. The unmarked Liouville budget has a task specification there. The reflected-moments module permits small progression moduli and square-factor layers with damping, at an error scale too large for this signed marked sum after polynomial rough sifting. Here the marked prime ranges between polynomial powers and sensitivity to its individual value is part of the estimate. The signed lower on an almost-prime source in batch 144 also conditions the other summand differently. [Rough-fifth task](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/93a2a86b9778b4051c6295d51d31f4a38d9705dd/research/problems/goldbach/routes/rough-fifth-parity/tasks/L-goldbach-rough-fifth-liouville.json) · [Verified-module source](https://github.com/CGandGameEngineLearner/goldbach-proofs/blob/93a2a86b9778b4051c6295d51d31f4a38d9705dd/lean/Conjectures/Goldbach/LiouvilleReflectedMoments.lean) · [Precise earlier audit](../../state/reflected-moments-and-december-endpoints.md)

For a benchmark only, using independent binary factor shapes at the same even total gives C/H about −.0141 for this choice of b and δ. The alternating contributions from ranks one through five are approximately −1, +.81817, +.30471, −.13829 and +.00133. This verifies that the one-sided condition has the expected direction under that model. The unsupplied step is an upper bound for the actual prime-weighted signed sum, uniform in N. The different assumptions in earlier conditional exponents have not been compared by implication.
