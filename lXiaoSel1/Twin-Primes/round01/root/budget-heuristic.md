# R1: sized-control budget check, not a correlation estimate
If α∈(1/4,1/3), rough composites in [X,2X] have two or three prime factors (eventually). The independent-prime/singular-series heuristic predicts in the twin normalization 2C2 X/log² X:
  G2(α)=log((1−α)/α);
  G3(α)=(1/6) ∫_{t_i≥α, t1+t2+t3=1} dt1 dt2/(t1 t2 t3);
  G=G2+G3.
This is crystallized by choosing the last prime factor in the dyadic interval and using dt/t for the others; the ordered products are divided by 2! / 3!. Repeated factors are sparse on this scale. The extra fixed shift primeness, local singular factor, and resulting asymptotics are **heuristic**, not a bound.
 
Using the standard one-dimensional f(s) for 2<s≤4, the lower coefficient under a genuinely applicable universal sieve level θ is 2/θ log(θ/α−1). Arithmetic probe:
- α=.2501: heuristic C=1.24493, BFI limit 4/7 gives L=.87711, optimistic 5/8 gives L=1.29536, break-even θ=.61740.
- α=.252: C=1.22791, L=.82987 or 1.25488, break-even θ=.62095.
- α=.255: C=1.20151, L=.75542 or 1.19117, break-even θ=.62654 (past 5/8).
- α=.27: C=1.07802, L=.38539 or .87583, break-even θ=.65414.
These numbers say which pure fixed-level thresholds might be worth trying, not which are mathematically possible. Pascadi's weighted variable level is not 5/8 uniformly. Real composite upper bounds are the missing step. Near 1/4, the modest room is likely eaten by weight restrictions or Type II losses unless a new ingredient appears.
 
A simple weighted bypass is to subtract from the rough total one term for each prime factor in (X^α,X^β], β>1/3, giving weight ≤0 for every Ω=3 hit and leaving only near-balanced Ω=2 as potentially positive composites. This is an algebraic weighted sieve target, not a claim. With optimistic fixed θ=.625 and α→.25+, β→1/3+, applying plain upper F at level exponent θ−t to the subtracted prime-factor slices costs approximately ∫_α^β 2/[t(θ−t)]dt = (2/θ)log(β(θ−α)/(α(θ−β))) ≈1.725, greater than the raw optimistic lower ~1.297; the resulting benchmark is negative even before subtracting balanced semiprimes. A more delicate correlated subtraction or sharper weight is needed. The factor slices themselves also require checked distribution for combined moduli; this calculation is merely a best-case budget for this type of naive method.
