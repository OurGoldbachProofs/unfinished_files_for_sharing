# The centered hinge at b = 5999/10000

Fix an even target N, write n=N-p, and use t_i=log(q_i)/log n. The conventional comparison unit is H=C_N N/log²N, with the interval length included on a central interval. For F defined on the left half, write T_F(n)=sum_{d|n,d≤sqrt n} mu(d) F(log d/log n). Both kernels below have F(1/2)=0, so ties cause no ambiguity. A proposed lower bound for a good representation subtracts the positive part of T_F on every unwanted configuration. A common tariff K multiplying the full ordinary angular mass is a comparison model. Its failure is a statement about that accounting rule. The archived complete-product upper estimates have additional support restrictions.

## Unsmooth hinge and certified positive spill

For F(t)=1/2-t on the left half, a prime gives 1/2. Two distinct primes give min(t_1,t_2). On squarefree odd rank k≥3, complement pairing expresses twice the short sum as the full kth difference of the affine polynomial 1/2-t, hence zero. For four distinct factors ordered a≤b'≤c≤d with sum 1, the short sum is zero if d≥1/2, by the full third difference in the first three factors. If d<1/2, choose one divisor from each complementary pair. The six pair terms sum to |1/2-a-b'|+|1/2-a-c|+|1/2-a-d|. Subtracting 1/2 and using a+b'≤a+c≤1/2 gives −2 min(a,1/2−d). Rank four has no positive spill.

Put tau=b/(1+b). The bad-pair angular mass is B=integral_tau^(1/2) t dt/[t(1-t)]=log(2/(1+b))=0.2232060532674…. At rank six define P6=(1/6!) integral_(sum t_i=1) (T_F(t))_+ dt_1…dt_5/product(t_i). There is the rigorous lower bound

    P6 ≥ 924470569344 / 10000000000000 = 0.0924470569344.

The full half-level BV benchmark, when available, is 2H because −2F'(0)=2. Even granting it to the hinge and ignoring all other unwanted contributions, the common angular tariff must satisfy K<2/(B+P6)≤6.33606936020 for positivity. Assigning the bad band its separate price 6.633776680679 leaves the design ceiling K6<(2−6.633776680679 B)/0.0924470569344<5.617279 for the normalized rank-six coefficient. This is a necessary condition for the displayed tariff model with the literal hinge. It is not a lower bound for the physical number of shifted six-prime products.

### Integer quadrature and reproduction

In the ordered chamber write x_i=t_i/t_6 for the five smaller coordinates, S=1+sum x_i. The ordered measure is product dx_i/x_i: the Jacobian for t_i=x_i/S is S^−6, canceled by product 1/t_i. The 6! ordered chambers cancel the 1/6!. Complement pairing gives

    2 S T_F = sum_{E ⊆ {1,…,5}} (−1)^|E| |S−2 sum_{i∈E} x_i|.

Use only ratios in [0.0025,1], partitioned at integer grid points of denominator 10^6 with next point floor(.93 times preceding point), truncated at the lower limit. On an interval [l,h] of width w and midpoint a use the density (2a−x)/a²≤1/x. Its mass is w/a, its normalized mean is a−w²/(12a), and its variance is at most w²/12. For a centered absolute linear form Z retain |EZ| as a lower bound on positive faces. On negative faces, if the sign is fixed then E|Z|=|EZ|. Otherwise use E|Z|≤|EZ|+min(sqrt(V), V/(2|EZ|)), omitting the second argument at zero, with V the sum of coordinate variance bounds. Compute a lower bound L on the expected signed numerator. The mean positive part is at least max(0,L)/(2S_max) since the positive part of the numerator bounds its signed mean and 2S≤2S_max. Repeated bin multiplicities divide the symmetric product integral by their factorials. Other boxes are discarded by positivity.

The self-contained program hinge-rank-six.cs rounds each coordinate mean downward (error <5 coordinate units per linear form), the lower mass downward throughout, the variance and sqrt upward, and the final contribution downward on a 10^13 grid. Compile with the .NET C# compiler using /checked+ /optimize+, then run with arguments 93 100 2500. Output: 83 bins, 36949857 boxes, 2156144 credited, numerator 924470569344, denominator 10000000000000. A coarser independent mesh with arguments 90 100 4000 gives 839873399373/10000000000000.

## Smooth centered odd polynomials

For m≥2 integer set y=1−2t and F_m=(y/2)[1−(1−y²)^m] on t≤1/2. It has a cubic endpoint zero and F_m(0)=1/2, F_m'(0)=−1. The short-divisor argument of reflected-mangoldt-bv.md therefore applies to the exact half-root for each fixed m and gives 2hH on each central interval of fixed relative length h. That argument for the simple-zero limiting hinge has an unresolved endpoint discrepancy. Absolute loss in the BV annulus by the elementary Brun–Titchmarsh argument is too large there. All model barriers above already grant the stronger hinge benchmark.

Write d_m(t)=(1−2t)[4t(1−t)]^m/2. On the bad-pair sector the smooth weight is t+d_m(t). Substituting z=4t(1−t) yields exactly

    B_m = B + [1−(4u)^m]/(2m), u=b/(1+b)².

On the squarefree balanced triple chamber max(t_i)<1/2 the weight is sum_i d_m(t_i)>0. Its unordered angular integral alone is H_m/(4m), where H_m=sum_{j=1}^m 1/j. Indeed the inner integral over t_2 is −2 log(1−2t_1)/(1−t_1). With y=1−2t_1 the remaining integral is integral_0^1 y(1−y²)^(m−1)(−log y)dy=H_m/(4m). The two additions to B decrease with m. At m=14 the difference 2/6.633834718896−B_m−H_m/(4m) is below −0.00103. Thus this common price already fails for all integers 2≤m≤14 before charging any even rank.

Uniformly, sup|d_m|≤1/(2 sqrt(2 e m)). There are at most 32 nonzero short faces on the rank-six simplex; consequently P6,m on the compact domain of the strong certificate is at least 0.0924470569344−16(log 400)^5/(5! sqrt(2 e m)). Since 2/6.633834718896−B<0.07832, the certificate and B alone exclude m≥10^9 by the common-tariff test. This compact calculation has no issue at the divergent faces of the full logarithmic angular measure.

## Directed positive-part bounds for every smoothing parameter

In fact every integer m≥2 fails the common-price comparison. Across the family the certified sum of bad-pair, balanced-triple, and positive rank-six angular costs exceeds 0.3025233477605. Thus even 6.612 as a common tariff fails. This is a uniform family threshold established by the following finite calculations.

In the rank-six numerator, replace |Z| by S h_m(Z/S), where h_m(q)=|q|[1−(1−q²)^m]. For each parameter interval [a,b'] the term h_m is monotone in m, so positive faces use a and negative faces use b'. The table uses two bounds on each cell. E uses expectation under the same product tangent law as the hinge. Let z=(EZ)/(ES), and size-bias the law by S/(ES), so that its mean of Z/S is exactly z. For sign sigma=±1 use a bound C on the adverse curvature max(0,−sigma h_m'') over the attained ratios. Taylor's formula gives

    E sigma S h_m(Z/S) ≥ sigma ES h_m(z) − (C/2) E[(Z−zS)²/S]
                              ≥ sigma ES h_m(z) − C (1+max|Z/S|)² V/(2 S_min).

The second inequality follows from independence of the original coordinate laws. Here V is the sum of their variance bounds. On positive q one has h_m''(q)=2m q(1−q²)^(m−2)[3−(2m+1)q²], and it is even. The fractional linear ratio takes its extreme values on the box when the coordinates of the subset E are all at their upper endpoints and complementary coordinates at their lower endpoints, or vice versa. The code outward-rounds this interval, bounds the adverse curvature on each bin of width 1/256 and takes the maximum. For h_m(z) it uses a separate 1/65536 mesh and the monotone factor 1−(1−z²)^m. All powers are bounded by integer repeated squaring with directed error. Changing ES and EZ by up to 5 coordinate units each loses at most 35 coordinate units per face since |h_m'|≤3, |h_m−q h_m'|≤4. All denominator and final mass rounding is directed as in the hinge computation. Only boxes previously earning a positive hinge credit are processed. This restriction preserves the lower bound by positivity.

D instead retains the hinge expectation estimate and bounds the correction |Z|(1−(Z/S)²)^m on each box. At unlimited upper b' discard the favorable corrections and bound the adverse corrections at a. Compile hinge-rank-six-expectation.cs for E, hinge-rank-six-smooth.cs for D as standalone with /checked+ /optimize+. For an E93 row use numerical arguments 93 100 2500 a b'; E95 and D95 use 95 in the first position. For infinity supply 0 as the last D argument. P is the integral lower numerator on scale 10^13.

    a    b'        P              calculation
    2 14 0 analytic
    15 18 242614108901 E93
    18 22 277562686848 E93
    22 27 325461053483 E93
    27 33 384055087323 E93
    33 40 445676717444 E93
    40 48 503874936313 E93
    48 58 541111200690 E93
    58 70 583464122183 E93
    70 85 618285317325 E93
    85 100 680955202501 E93
    100 120 696084726860 E93
    120 145 723052166872 E93
    145 175 752582569133 E93
    175 210 781081164131 E93
    210 250 806136716937 E93
    250 300 818423441995 E93
    300 360 832967632630 E93
    360 430 846621634687 E93
    430 500 863812117037 E93
    500 800 778015023785 E93
    800 1200 810116168188 E93
    1200 1800 808045588029 E93
    1800 3000 879213373985 E95
    3000 5000 872666699353 E95
    5000 infinity 822149760778 D95

For each row the bad and triple costs both decrease with m; add their values at b' to P/10^13. For the last row use B alone. One entirely rational verification uses the lower bound B ≥ 2 sum_(j=0)^8 (4001/35999)^(2j+1)/(2j+1). At integer n=b', bound the numerator 1−(4u)^n below by 1−(4u)^min(n,200), and H_n below by 10^−12 sum_(i≤n) floor(10^12/i). The smallest lower bound comes from n=14 and exceeds 0.3025233477605. The uniform necessary ceiling for such a common-tariff proof is consequently K<6.6110600. The actual physical tariffs can vary by rank and location.

## Squareful shifted integers of bounded rank

A separate unconditional estimate removes squareful shifted n of bounded distinct-prime rank k for any fixed Lipschitz kernel F on the left with F(1/2)=0. Extend F by zero past 1/2. For a repeated prime ell²|n, pair every squarefree divisor avoiding ell with its product by ell. The absolute weight is at most 2^(k−1) Lip(F) log ell/log n. On a central interval, for A<ell≤N^(1/4) with ell not dividing N, Brun–Titchmarsh for p≡N modulo ell² bounds the total by O_k((N/log²N) sum_(ell>A) log ell/phi(ell²)). Primes ell dividing N force p=ell and supply O_k(log N) total. For ell>N^(1/4) the trivial multiple count O(N^(3/4)) and the bounded rank suffice.

For each fixed ell≤A, the count of primes p with omega(N−p)≤k is o(N/log N), uniformly in the even N. In the prime sample on the central interval, count the prime divisors q≤N^(1/10), q∤N of N−p. Ordinary Bombieri–Vinogradov applied to q and to the products of two distinct q's gives first moment M+o(1) and variance O(M)+o(1), with M=sum 1/(q−1) over those q. The BV error may be taken below any fixed reciprocal log power after normalizing; each squarefree two-prime modulus occurs twice. M grows like log log N, since omitting divisors of N removes O(log log log N) by splitting at (log N)². Chebyshev bounds the fraction with at most k such divisors by O(1/M). The divisor pairing contributes the further 1/log N for fixed ell, hence o(H). Letting A increase proves the claimed o(H) estimate. If n is a prime power ell^a with a≥2 the root is simply F(0)−F(1/a); its total is also o(H) by the O(sqrt N log N) count.

The all-integers BV mean of the smooth roots contains squareful n of unbounded rank as well. The bounded-rank argument makes no claim on that tail. The failed accounting comparison uses only squarefree sectors. Favorable signed arithmetic correlations, cheaper rank-dependent pricing, or different short kernels remain independent questions. No unconditional improvement to the exponent follows.
