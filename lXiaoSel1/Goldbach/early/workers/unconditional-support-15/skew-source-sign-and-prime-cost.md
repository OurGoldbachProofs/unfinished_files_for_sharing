# Liouville signs on a skew source and the cost of the odd composite partner

Fix a central interval of length Y comparable to X on which m and n=N−m are comparable to X. Put L=log X and H=S(N)Y/L², where S(N) is the full binary singular series including the factor 2. Fix u=451/64, β=1/u and b=.5999, and put T=b/(1+b). The source E contains primes m and squarefree m=rq with primes r≤q, r>X^β and r≤q^b. This last inequality is imposed on the actual pair. Its boundary log r/log m=T has zero angular measure. On a fixed macroscopic interval the coordinates using log X differ by O(1/L). The fixed positive interior approximation and an outer approximation give the same integral. Every source element is admissible for G(1.5999).

## What follows from the preprint's small-cutoff theorem

The shape mass is B=1+log(b(u−1)). This comes from integrating dv/[v(1−v)] over β<v<T, plus the unit prime mass. For 4<u≤8 the signed comparison coefficient in Aquila's equation (2) is

    g = 1+log(b(u−1)) − uω(u) + 2 log(u/2−1).

The factor 2 in the logarithm term includes the density one half of each Liouville sign. For any sufficiently small fixed tolerance, and then sufficiently small fixed δ>0, apply that equation with the divisibility-decreasing weight 1_{n_z=1}, z=X^δ, and either constant sign. The count on each chosen sign is at least (g−ε)(Y/L) E_loc[F]. Mertens' theorem and the reduced residue law give E_loc[F]=(1+o(1)) e^(−γ) S(N)/(δ L), uniformly in even N. The omitted factors of N above X^δ have product correction 1+o(1), since there are O(1/δ) of them. Large repeated prime factors cost o(H) at each fixed δ. The signed comparison also permits any predictor of the observed small part, though it is constant on the atom used here. [Aquila, sections 1 and 5](https://hexagonmath.org/pdf/2611.01153v1) · Pinned primary PDF

The integer recurrence for U(v)=vω(v) uses M=65536 mesh steps per unit, scaling by 10¹⁵ and rounding each positive increment upwards. The differential equation U′(v)=U(v−1)/(v−1) and monotonicity of U justify using the right numerator and left denominator. Positive rational series with explicit tails bound the logarithms. The result is g>.183237018 at b=.5999. Even b=.49951 gives g>.000101661 for the same u. These are skew exponents of the prime-or-semiprime source paired with a rough number of designated Liouville sign. No lower bound here asks its partner to be prime. Exact calculation · Integer enclosures

## The odd high-rank mass at small cutoff

For a fixed angular union of genuine central j-prime products n of one-integer mass A, complete prime-product Bombieri–Vinogradov followed by an upper linear sieve for N−n bounds events with m prime by (4A+o(1))H. For m=rq, v=log r/L in (β,T), enforce n=N modulo r and apply the upper sieve to q. The remaining distribution level is 1/2−v. Relative to an independent prime at its scale the multiplier is 2(1−v)/(1/2−v). The additional angular factor is dv/[v(1−v)]. Hence counting every m in E costs at most (K A+o(1))H, with

    K = 4 + 4 log( T(1/2−β) / [β(1/2−T)] ) < 12.095271.

This upper uses the true shifted congruence. The lower dimension-one normalization gives 2/(1/2−v) on prime density 1/L, before converting to 1/[(1−v)L]. Primes dividing N can be omitted in the congruence stage and produce exactly the usual local factor in H. At fixed δ,K_rank the factors are separated from exponent zero, dyadic box and rank multiplicities are bounded, and endpoint strips can be removed. The level holds strictly below one half with slack absorbed before the angular limit. For j=1 this is ordinary prime distribution. [Proof and imprimitive moduli](small-factor-physical-angular.md) · [Switched upper and local normalization](priority-conditional-parity.md)

The one-integer mass A_j of δ-rough integers of rank j is at most j log(1/δ)^(j−1)/(j−1)!. In the symmetric simplex choose one of the largest factors, eliminate it and use that its exponent is at least 1/j. Each remaining integral is bounded by log(1/δ). Therefore for every fixed positive integer J the signed count at ranks at most J has upper coefficient O_J((1+log(1/δ))^(J−1)), uniformly in the leading bound as δ decreases. The large-N threshold may depend on δ and J. The signed lower coefficient is proportional to 1/δ. For each J choose δ sufficiently small and fixed first, then N sufficiently large. Both signs are represented in full-order counts even with Ω(n)>J. This makes explicit that high-rank partners genuinely populate the same skew-source sample. A prime lower remains compatible with this estimate and requires more information.

## A moderate cutoff with a provably affordable loss

At δ=3/10 the only nonprime squarefree odd-rank partner is a triple. Its one-integer angular mass, sorting its three factors, is

    J3(δ)= integral from δ to 1/3 of log((1−2s)/s) ds / [s(1−s)].

The cost K times J3 is less than .275017 H. A left-endpoint positive rational quadrature gives an upper bound because the integrand is nonnegative and decreasing. The sufficient **open one-sided condition** is that the E-restricted negative-sign regular rough count at this same cutoff exceeds .275017 H by a fixed positive margin for every large even N. Subtraction then leaves a prime partner and proves G(1.5999). For comparison, a .1830 coefficient in the earlier local-law units at this cutoff would give at least (427/1250)H asymptotically, leaving more than .06658 H. Aquila only guarantees its coefficient at sufficiently small δ. Only this one lower, not the full extrapolation of its unsigned independence law, is required. Stated constants allow the indicated fixed slack before the all-N limit.

Two other primary manuscripts price true triple partners on a prime-only source under their respective weight and window hypotheses. Ratliff obtains 3.43902749 times J3, and a second manuscript obtains 2/.55616 times J3 on its stated central interval. The mixed-source calculation above uses the classical coefficient 4 for that part and a separate actual small-factor congruence for the skew part. At the published Guo et al. excluded-pair price 6.633776680679 in half-singular-series units, the corresponding coefficient in full units is 3.3168883403395. The other two displayed prime-only constants are larger and cannot improve it by direct substitution even before checking factor shape. [Ratliff, Buchstab-refined Type-III proposition](https://zenodo.org/records/20377091) · [Daniel, Propositions 4.2–4.4](https://zenodo.org/records/24457310) · [Guo et al., section 3.4](https://arxiv.org/html/2612.04463v1#S3.SS4)
