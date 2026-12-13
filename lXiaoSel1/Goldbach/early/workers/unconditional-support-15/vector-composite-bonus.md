# A physical composite/composite bonus for the two-coordinate sieve

Let x+y=N on a fixed central interval of relative length h, b=5999/10000, and tau=b/(1+b). P means an ordinary prime and Q a prime or an ordered prime pair r≤q^b. Under absence of a target, P(x)+Q(y)≤1. Let A and B be fixed positive exponent intervals. Count distinct p|x with log_N p in A by X, and distinct primes in B dividing y by Y. With max A<1 and 2 max B<1 strictly, the integer M=X binom(Y,2) can only be positive if x is composite and y has at least three prime factors with multiplicity, eventually since y is comparable to N. Thus 1_{M>0} can be added to the no-target inequality. Another valid mark takes one prime on each side, the y mark in a fixed compact subinterval of (tau,1−tau). A central y divisible by such a prime cannot be an admissible pair; the fixed margin pays log y/log N−1. In both constructions exclude primes dividing WN below. Two polynomially large marks on the same side refer to distinct primes. Occurrences across opposite sides cannot coincide when (x,N)=1.

## Integer mixed traces, CRT and normalization

Write l_g for the double Möbius divisor root with coefficient F(s,t)=integral_{s'>s,t'>t}g(s',t') ds'dt', variables log_N d and log_N e. In the following limits bounded piecewise smooth rectangular test functions are obtained by smooth approximations from within strict support reserves. The prime/square weight is l_g². If g has support s+t≤R, the root uses de≤N^R. For an auxiliary root l_j of radius R_0 let V=M l_j, vanishing outside the permitted new event. Cauchy's inequality gives the bonus

    sum l_g² 1_{M>0} ≥ (sum l_g V)² / sum V².

Normalized angular units for a forced exponent u are du/u. On a forced prime on one side the mixed derivative is replaced by D_u g(z)=g(z)−g(z+u) in that coordinate. For several forced primes use the product of these commuting differences. The mixed square or product trace on a marked sector is the usual L² inner product of the two resulting derivatives times the product of the du/u's. For the numerator one needs R+R_0+T<1 and for the denominator 2(R_0+T)<1, where T=max A+2 max B (or max A+max B for a single y mark). These conditions count all marks in each copy before summing. For the unmarked integer norm one needs 2R<1. Limiting endpoint statements mean dilation from below. In particular the original radius may remain at its former limit while the auxiliary root absorbs the mark cost.

Here are normalization details. For fixed w, let W be the product of primes ≤w, choose a single class x mod W with x and N−x units there, and impose (x,N)=1 and (de,WN)=1. Such a class exists for each even N. Put N_*=product_{q|N,q∤W}q and B_*=product_{q|WN}(1−1/q)^(-1). All inner products use the same positive factor

    H_* = (hN/W)(phi(N_*)/N_*)(B_*/log N)².

The exact integer CRT for D|x and E|y imposes (D,E)|N. Since the root divisors are coprime to WN this reduces to (D,E)=1, including among specified marks on the opposite sides. Inclusion-exclusion of the divisors of N_* gives the density phi(N_*)/N_*, costing at most tau(N) in the interval rounding error. Forced primes have density 1/p apiece before deleting them from the unmarked Euler products. Splitting each Möbius factor according to occurrence of that prime produces exactly D_u even if p² divides the integer. Removing the finitely many polynomial-size marks from the remaining Euler products changes them by 1+o(1). Requiring distinct primes in an integrated factorial moment removes diagonals of negligible prime-harmonic mass for fixed positive lower endpoints.

For clarity, the unmarked mixed divisor trace is the ordinary multidimensional Selberg identity. In its Fourier/Laplace proof each independent coordinate supplies the ratio zeta(1+z+z')/[zeta(1+z)zeta(1+z')], z,z' of order 1/log N. On removing primes of WN this ratio acquires factor B_*; uniformly its variation tends to zero on bounded transform parameters since sum_{q|N}log q/q=O(log log N). At a prime q>w coprime to N the forbidden simultaneous divisors in opposite coordinates change the product of the two independent local factors by 1+O(1/q²), uniformly in the Fourier phases of smooth test functions. This gives 1+O(1/w) in the Euler comparison. Fourier tails are truncated by their arbitrary smooth decay; the normalized incomplete zeta ratios grow at most polynomially in the frequencies (use |1−q^(−z)|≤min(2,|z|log q) and the absolutely convergent residual product). One may first take w fixed large and then let w tend to infinity; constants from smooth approximation and positive mark minima are fixed beforehand. The unaveraged integer CRT remainder is O(N^{2R+o(1)}) or its displayed marked/mixed analogues, by counting divisor tuples subject to their root-product supports and all raw marked primes. For prime x or y the central unit-class prime density is hN/(phi(W)log N), and one remaining divisor coordinate contributes B_*/log N; their ratio to H_* is one. The same ratio applies to a central y=rq with both factors in fixed polynomial ranges, since products with a factor dividing N are O(N^{1−epsilon+o(1)}) there. The rough product BV calculation with induced-character coprimalities is given in small-factor-physical-angular.md. The modulus in a rectangular marginal is at most W N^{2a} or W N^{2c} with strict 2a,2c<1/2. Divisor-bounded coefficients in the aggregated remainder are paid by Cauchy, using arbitrary logarithmic BV accuracy and the trivial per-modulus O_k(N/d+1) bound against a fixed divisor-function square. For the lower semiprime marginal one can keep a fixed positive minimum exponent and then let it decrease. These calculations are the classical divisor trace on the restricted integer or prime family, separately for each term. [Polymath, Sections 3–4](https://arxiv.org/abs/1407.4897)

For j'≥1 write K_j'(B)=integral_{B^{j'}} product(dv_i/v_i) (D_{v_1}…D_{v_j'})* (D_{v_1}…D_{v_j'}), with lower index j' on K. The cross inner product, divided by H_*, is

    <g, [K_1(A) tensor (K_2(B)/2)] j>.

The norm of the witness V uses [K_1(A)+K_2(A)] tensor [K_2(B)/2+K_3(B)+K_4(B)/4]. These coefficients follow by expanding the ordinary integer squares X² and binom(Y,2)² into falling factorials. Neither independence of primality nor an uncharged disjointness assumption is involved.

## A positive correction at the near-optimal scale

Take a=0.2499 and g=1_{0<s<a}f(t)1_{0<t<a}, f(t)=(1−t)². Write F_1(z)=integral_0^z f(t)dt and I=a integral_0^a f². The old normalized marginal sum is

    a + [F_1(a)²+integral_0^tau F_1(min(v,a))² dv/[v(1−v)]] / integral_0^a f²
       = 0.81133302766….

Use A=[.08,.10], B=[.04,.05], and j=1_[.18,.20] (s)1_[0,.03] (t). Then R=.4998, R_0=.23, T=.20, so the two marked costs are .9298 and .86. The positive x part of D_u j is wholly in (a−u,a); its negative translated part is outside that strip. On the support of the y witness every positive shift of it vanishes, whereas D_vD_w f=2vw before reaching cutoff a. Put J=log(5/4), d_x=.02,d_y=.03. This gives

    (sum l_g V)/H_* → d_x d_y (.01)² J.

On the x interval ||D_u j_x||²=2d_x and ||D_uD_{u'} j_x||²≤8d_x. All y differences of j_y equal j_y. Thus the witness squared norm in H_* units is at most d_x d_y (2J+8J²)(J²/2+J³+J⁴/4). Dividing the square of the mixed term by this bound and by I gives a normalized positive correction >2.5339×10^−10 in the limiting ledger. Fixed smooth approximations can retain >2.5×10^−10. This evaluated bonus leaves the existence score far below one.

## Where the nominal optimizer loses its marked trace

At the limiting min-mark-zero support used in two-coordinate-selection.py let a=1/4. The domain is s<a, s+t≤1/2, with zero s-column mean when t>a. Its leading vector actually equals g=1_{s<a}f(t)1_{t<a}. The subspace of such rectangle vectors is invariant: on high t the projected output is constant in s and its high-column mean is removed. Its orthogonal complement has zero s-column integral for every t, so its ordinary prime-x trace is zero. Its remaining y-operator is bounded by the Brownian operator on the unrestricted interval [0,1/2].

More precisely, this Brownian kernel is 1+max(0, log(b(1−max(t,t'))/max(t,t'))). For a length l≤1/2 write q=min(l,tau). On [0,q] the positive eigenfunction satisfies

    f'(t)=− integral_0^t f(v)dv/[lambda t(1−t)],  f(0)=1.

Past tau it is constant. Write f(t)=sum c_n t^n; c_0=1 and c_{n+1}/c_n=[n(n+1)−1/lambda]/(n+1)². The residual of the eigen-equation is constant on the entire interval. At q it equals m integral_0^q f+(l−q−lambda)f(q), with m=1+max(0,log(b(1−q)/q)). A positive test function with residual of fixed sign bounds the top eigenvalue by the positive-kernel comparison. All tested functions remain positive because the coefficients after c_0 are negative and their sum at the right endpoint is checked positive by the same convergent series. The accompanying rational calculation uses the first 25 terms and a geometric remainder. It gives .5615<lambda<.5616 for l=a and an upper bound .74 when l=1/2. Hence the nominal optimal marginal trace lies in (.8115,.8116).

For this exact leading vector consider any single witness M l_j from the common-auxiliary-root family above. The inequality M²≥M bounds its Cauchy correction by

    (1/I) integral_{u in A,v,w in B} ||1_{s+t≤R_0} D_u^(s)D_v^(t)D_w^(t) g||²
                        du dv dw/(2uvw).

Indeed use Cauchy with counting measure on marked tuples and the common auxiliary-root norm on those tuples, at most the true M²-weighted norm. The support of the differenced auxiliary mixed derivative is still s+t≤R_0. Wherever the marked g is nonzero one has s>a−u. Since R_0≤1/2−max A−2 max B, this implies t+v+w≤a. The y difference therefore sees only f'' in the interior, with size ≤vw ||f''||_infty. This is the lost cutoff contribution. Integrating even over all u≤1/2, v,w>0 gives an upper bound

    [||f''||_infty²/I] a(1+log 2) a^5/240.

Here the x length is at most min(a,u); the unordered y integral of v w (a−v−w) on v+w≤a is a^5/240. For d=1/lambda, |f''(0)|=d(2−d)/2 and |c_n|≤2|c_2|/n for n≥2. Thus ||f''||_infty≤|f''(0)|/(1−a)². Also f(t)≥1−t/[lambda(1−a)] by the first derivative identity, giving I≥a²(1−k+k²/3) for k=a/[lambda(1−a)]. The certified upper budget is **0.000006343**, versus an original gap >.1884. This bound is uniform over the three-mark bands for the exact limiting vector and this common witness form. Dilation is legitimate for fixed positive band minima. For the version with one balanced bad y-prime at v>tau>a the support intersection is empty, since s>a−u and R_0≤1/2−u−v. Its mixed correction is zero on the same limiting optimizer.

## A macroscopic correction with a shorter root

For flat rectangular g=1_[0,a]×[0,c] and identical auxiliary j=g, put both mark bands above their respective root supports. Write x_+,y_+ for the upper exponent endpoints; assume a+c+x_++2y_+<1/2. All forced differences equal g. If L_x,L_y are the logarithms of the two ratios of endpoints, the certified normalized Cauchy bonus becomes

    A_0 B_0 = [L_x/(1+L_x)] [L_y²/(2+4L_y+L_y²)].

For a=c=.02, marks [.021,.16] and [.021,.14], the budget is .48 per copy, and the bonus exceeds .1828626. The old marginal is .11775193, giving about .300615 in total.

In this scalar family the supremum of the combined score is exactly one and is unattained. The unmarked score is a+Q(c), where

    Q(c)=c+[−c−log(1−c)]/c+c log(b(1−c)/c).

The support condition gives x_+<1/2, c<1/6, y_+<1/4. Since a[1+log(x_+/a)]≤x_+, one has a<(1−A_0)/2. Also 1/(1−B_0)≤1+L_y/4≤1+log((1/4)/c)/4. The Taylor series for −log(1−c) and log(1−c)≤−c give Q(c)≤c[1.5+log(b/c)−.6c]. The product of this upper bound with 1+log((1/4)/c)/4 increases for 0<c≤1/6: its derivative is ≥.75[1.5+log(b/c)−.6c]−1−.6c>0. At 1/6 it is below .493. Thus Q(c)<(1−B_0)/2 and a+Q(c)+A_0 B_0<1, since A_0+B_0≥2A_0 B_0. Conversely take a,c→0, mark lower bounds twice these radii and sufficiently small fixed upper bounds. The roots and both marginals shrink, while A_0 B_0→1.

## Numerical scope

vector-composite-bonus-cert.py verifies the displayed constants with rational arithmetic. vector-composite-bonus.py separately screens finite-cell difference kernels. In joint mode, write O for the old projected marginal operator, C for the mixed map and G for the witness-square Gram matrix. The exact finite-dimensional condition for a score above one is lambda_max(C* (Id−O)^(-1) C,G)>1. This optimizes both the original vector and the auxiliary witness in the sampled space. It avoids interpreting a tiny overlap against the old optimizer as a global bound. At mesh 32 the largest of the tested ratios was below .85, and at mesh 48 the 30 admissible selected two-mark bands had ratios below .78; see the saved joint and jointfine JSON. The earlier conjugate-gradient fixed-vector explorations are lower searches and include explicit nonconvergence codes. No grid supplies a continuum exclusion. The positive physical correction, the quantified near-optimizer ceiling, and the exact short-flat-family bound do not establish G(1.5999). A combination of differing mark-dependent auxiliary roots or larger-modulus distribution is outside these ceilings.
