# Angular moments of a half-divisor sieve weight

For fixed rank k integrate the squarefree finite difference of a kernel F against unordered log-prime simplex measure. Write

    I_k(F) = (1/k!) ∫_{Σt=1} Σ_{S⊂[k]} (−1)^|S| F(Σ_{i∈S} t_i) ∏ 1/t_i dt_1…dt_{k−1}.

F is supported on [0,1/2] for the half-root. For smooth F the following identity computes the signed mass for every rank:

    I_k(F) = −∫_0^1 F′(s) Im((log((1−s)/s)+iπ)^k)/(π k!) ds.

For a derivation, set the total angular length equal to y, Laplace transform in y with parameter w, and test on F(s)=exp(λs). The subset sum factors into ∏(1−exp(λt_i)). Summing the Laplace transforms of z^k I_k over k≥1 gives ((w−λ)/w)^z−1. Expanding in λ and inverting at y=1 gives Σ_{j≥1}(−1)^j binom(z,j) λ^j/(j−1)!. For 0<z<1 the beta integral expresses this as −(sin πz/π)∫₀¹((1−s)/s)^z λ exp(λs) ds. Coefficient comparison proves the formula for polynomials. For fixed k the finite difference is bounded by 2^(k−1) Lip(F) min_i t_i. This majorant is integrable on the angular simplex: discard the denominator of the largest coordinate at cost k, sort the remaining k−1 coordinates, and integrate the smallest one against at most a constant times (log(1/t))^(k−2) dt. Smooth approximation of a hinge with uniformly bounded Lipschitz constant therefore permits dominated convergence. On the one-dimensional side F′ converges almost everywhere and the fixed polynomial in log odds is integrable at both ends. C¹ polynomial approximation of the smooth kernels completes the passage to the exact hinge.

For the hinge F(s)=(1/2−s)_+, the resulting even generating series is (sin πz/π)Σ_{j≥0}η(2j+1)z^(2j+1), where η(1)=log 2 and η is Dirichlet's eta function. This follows by setting x=log((1−s)/s) and expanding the derivative of the logistic function, or by Abel regularization at its endpoint. The odd series equals z/2. The signed coefficients for ranks 2,4,6,8,10 are .693147180560, −.238638733273, .051798481150, −.006877757194 and .000607165496. They do not give upper bounds on positive-part liabilities.

Two direct importance-sampling runs gave positive mass near .11 at rank six and .062 at rank eight. The first used a symmetric Dirichlet coordinate parameter of .55, the second .35 and independent seeds. The pointwise evaluator first takes the two smallest finite differences as a nonnegative tent before summing the other coordinates. Only the checked integer lower enclosure from the [reasoning note](hinge-bad-pair-spill.md) is used to reject a certificate. Screen script · First run · Second run
