# Bettin–Chandee and the marked integer Selberg trace

Fix a smooth nonnegative central window for x/N with integral h and y=N−x. Write P for primality, Q for a prime or skew semiprime at b=.5999, and use the preconditioned integer Selberg trace, mixed-derivative norms, marked-divisor operators D_u and normalization H_* of vector-composite-bonus.md. We prove an extension of the integer CRT range and evaluate its effect. The two prime-family marginals here still use classical distribution at level one half.

## CRT estimate uniform in the even target

Consider squarefree (or more generally divisor-bounded) collapsed coefficients alpha(D), beta(E), supported on D comparable to N^d, E comparable to N^e. The weights factor between D and E; within either side a convolution, fixed-rank mark multiplicity or a signed lcm coefficient is allowed. Assume the collapsed moduli are coprime to WN as in the previous note. For any compact range of exponent pairs with a fixed power margin, the integer congruence trace equals its zero-frequency CRT mean plus O(N^(1−epsilon_0)) whenever d+e<1 or both

    E_1(d,e)=3/20 + (7/10)(d+e) + max(d,e)/4 < 1,
    E_2(d,e)=        (7/8)(d+e) + max(d,e)/8 < 1.

The saving depends on that fixed margin and the window. At d=e, the first inequality gives d<17/33, and the second is strict at that endpoint. In particular the largest possible sum d+e in this union is 34/33, approached in balanced boxes. The equality is only a limiting cap.

To prove this, first take coprime D,E and no preconditioning. The unique progression x=Dm has m congruent to N times inverse(D) modulo E. Poisson summation with a fixed smooth central window psi(x/N) gives zero mode N integral(psi)/(DE); the other signs of k give

    N/(DE) times hat(psi)(k N/(DE)) times exp(2 pi i k N inverse(D)/E)

up to the immaterial sign convention of the Fourier transform. Apply Bettin–Chandee Theorem 1 with frequency parameter theta=±N, dyadic k of size K, and the two dyadic moduli. The theorem allows arbitrary coefficients in each of its three variables, with coprimality of the two moduli. Its explicit factor (1+|theta|K/(DE))^(1/2) pays the growing theta. If K greatly exceeds DE/N its polynomial growth is absorbed by rapid decay of the transform. On the effective range K≤(DE/N)N^epsilon it costs N^{O(epsilon)}. Smooth separation of (DE)^(-1) and the transform across the three dyadic variables costs N^{O(epsilon)}: On normalized dyadic coordinates all fixed logarithmic derivatives of the transform are uniformly bounded, and are rapidly decreasing when K N/(DE) grows. Fourier expansion on the three bounded log intervals with smooth envelopes, or iterated partial summation with the theorem on partial subranges, therefore has bounded projective coefficient norm. Sharp dyadic supports of the original coefficients are allowed in the theorem. An endpoint smoothed on relative scale log^(-C) N costs a fixed power of log N for each fixed derivative order, absorbed in the same margin; fixed smooth central weights already suffice here.

The product of the three L² norms is (DEK)^(1/2) N^o(1). After N/(DE), at K=DE/N this gives N^(1/2+o(1)). Multiplying successively by the two terms in (1.2), namely (KDE)^(7/20+epsilon)(D+E)^(1/4) and (KDE)^(3/8+epsilon)[K(D+E)]^(1/8), gives exactly E_1,E_2 above. Smaller dyadic K only decreases these bounds. If DE is a fixed power below N, use elementary interval CRT with O(1) remainder per coefficient pair; at the seam DE=N^{1+o(1)} use the strict Bettin–Chandee bounds. The number of boxes and dyadic frequencies is polylogarithmic. Divisor-bounded multiplicities enter only as N^o(1). [Bettin and Chandee, Theorem 1, equation (1.2)](https://arxiv.org/pdf/1502.00769#page=2)

Here is one way to retain exactly the W and N normalization. Impose the same single allowed residue x=b_0 mod W and (x,N)=1 as in the previous note. Möbius-expand the latter over t|N_* (prime divisors of N outside W). Before expanding the Selberg root, t>N^epsilon costs at most N^{1−epsilon+o(1)} since each integer weight and each mark multiplicity is N^o(1), there are N^o(1) possible t, and x is a multiple of t. The zero modes of the same large-t tail cost O((N/t)log^C N) per t from the absolute sum of the separate divisor coefficients divided by DE. For t≤N^epsilon substitute x=t x', y=t y', with x'+y'=N'=N/t. All collapsed moduli still detect x',y' because they are coprime to t. Any shared prime factor of D,E must divide N' and hence N, contradicting their support. For fixed W, split D and E into residue classes modulo W. In the transformed problem the simultaneous congruences reduce to a class modulo WE for m=x'/D: its numerator is N'+jE for the j modulo W giving the required x' class. The extra phase exp(2 pi i k j inverse(D)/W) depends only on k on each such pair of fixed residue classes. Apply the theorem to D,WE with theta=±N' and length N'. Replacing N by N' in the frequency bounds costs N^{O(epsilon)}; choose this epsilon smaller than the power margins. Summing t|N_* costs N^o(1). The zero mode reproduces the previous Euler main including phi(N_*)/N_* and 1/W. One can first take w fixed arbitrarily large, and then let w grow in the normalized comparison. This treatment does not require the determinant-form corollary or an estimate for arbitrary coefficients coupled between D and E.

A separable root or finite sum of separable profiles stays in this class on squaring and marking. For example, in V², X² is wholly an x-side coefficient and binom(Y,2)² is wholly y-side. All collapsed coefficients are bounded by a fixed divisor power by assigning their bounded number of divisors and marks. Finite angular cells can be treated separately, with mixed pairs checked as well as self-pairs. The useful convex per-copy BC region for compensated x,y costs (X_0,Y_0) is

    .15+1.4(X_0+Y_0)+.5 max(X_0,Y_0)<1,
         1.75(X_0+Y_0)+.25 max(X_0,Y_0)<1.

If both factors in a mixed trace lie in this convex region, their midpoint does too, proving the required box condition. The union of this polygon with the classical simple triangle need not be convex; individual mixed boxes must then be tested. No additional prime distribution range follows.

## A physical boundary correction beyond interval CRT

Retain g=1_{s<a} (1−t)² 1_{t<a}, a=.2499, and choose the full auxiliary root j=g. Mark x by X primes with exponents in [U/3,U], U=.0074, and y by Y primes in [V/3,V], V=.0037. Let M=X binom(Y,2). The product of the two distinct y marks is a fixed power below N, so M>0 forces x composite and y excluded on the central window. As before its Cauchy bonus is (sum M l_g²)²/(sum M² l_g²), divided by the unmarked norm. Per side the worst witness-square exponents are d=e=2(a+U)=.5146, with a+U=a+2V. Their sum is 1.0292. At the corner E_1=.99909 and E_2=.964875. All smaller dyadic corners, including the numerator mixed with the unmarked rectangle, satisfy the same strict bounds. The original prime and skew-pair marginals use 2a=.4998.

For a band [T/3,T] let H_j(T) be the integral of the least of j marks in product logarithmic measure. Ordering the least coordinate gives

    H_j(T)=j! T [1−(1/3) sum_{i=0}^{j−1} (log 3)^i/i!].

For the x step the single squared difference norm is u; the double norm is 2 min(u,u') since their sum is <a. Hence the x factors of the marked first and second moments are H_1(U) and H_1(U)+2H_2(U). For y put f_A(t)=(1−t)² 1_{t<a}, f_a=(1−a)². If v≤w, the top strip [a−v,a] gives D_vD_w f_A=f_A(t); the bottom strip [a−v−w,a−w] gives 2vw−(1−t−v−w)². Consequently

    ||D_vD_w f_A||² ≥ c_- min(v,w),  c_-=f_a²+[(1−a−V)²−2V²]².

For the upper bound extend f(t)=(1−t)² to a+2V. On t≤a the full double difference is 2vw. Represent the cut-off tail as f_a times a step plus the integral of translated steps with weight f', of total variation at most 4V. Every second difference of a step has squared norm at most 2 min(v,w). Minkowski gives ||D_vD_w f_A||²≤c_+ min(v,w) with c_+=2(f_a+4V+V/16)², since 2vw sqrt(a)/sqrt(2 min(v,w))≤sqrt(2a)V^(3/2)≤V/16. Extra differences have L² operator norm ≤2, and the initial pair can include the smallest mark. The y factors in the two moments are therefore at least c_- H_2(V)/2 and at most c_+[H_2(V)/2+4H_3(V)+4H_4(V)], respectively, using the exact ordered factorial overlap coefficients.

The unmarked norm is I=a[1−(1−a)^5]/5. These inequalities give a normalized **bonus larger than 0.00000176**. The unmarked score is 0.81133302766…; the certified lower score thus exceeds 0.8113347876. A strictly positive fraction of this new lower calculation comes from the two jump strips, with the complete auxiliary allowed on the old long rectangle. It is a lower bound for this tested score, and does not show that the total physical event has precisely this mass.

## Ceiling on the former top mode

Consider the exact old rectangle optimizer g=1_{s<a} f(t)1_{t<a}, a=1/4, normalized by f(0)=1. As established in vector-composite-bonus.md its unmarked score lies in (.8115,.8116). For a common witness M l_j certified by its actual compensated per-copy BC or elementary self-box bounds, the auxiliary support obeys

    s+t+u_max+2v_max ≤17/33 = 1/2+delta,   delta=1/66.

Indeed every self-box has total at most 34/33. This is an optimistic enlargement of the asymmetric region. It applies to the common-root witnesses evaluated by these support inequalities. The previous marked Cauchy upper bound by the integral of ||D_u D_v D_w g||² on that support still applies, using M²≥M. The nonzero x strip starts at a−u. Write x_0=s−(a−u)≥0; necessarily x_0≤u. Wherever t+v+w≥a write z=t+v+w−a. The possible boundary region has x_0+z≤delta. A single balanced bad y mark v>tau still gives no overlap because v>a+delta.

Continue f smoothly to [0,a+delta] by its positive eigenfunction series. For the bulk, |D_vD_w f|≤vw ||f''||_infty and integration gives squared budget at most ||f''||² J_s, where

    J_s=a[1+log(U_*/a)] (a+delta)^5/240,  U_*=17/33.

For a unit jump at a or a later cutoff, the two possible y strips for v≤w are 0≤z≤v or w≤z≤w+v, using z relative to that jump. For a fixed z, after integrating dv dw/(vw) their combined mass is at most (1/2)log²(V_*/z)+1, V_*=17/66. The first term orders z≤v≤w≤V_*. The second strip costs at most integral_{1/2}^1 log(k/(1−k))dk/k=pi²/12<1 by w=zk. Integrating du/u gives at most log(U_*/x_0). Put P=log(U_*/delta), Q=log(V_*/delta). Integrating the upper bound first over the square [0,delta]² and subtracting the constant lower bound on its complementary half gives

    J_jump ≤ delta²{(1+P)[2+Q+Q²/2]−(P/2)[1+Q²/2]}.

Represent f 1_{t≥a} by its initial jump and translated jumps with total variation at most |f(a)|+delta ||f'||_infty. On the limited region in question no continuation beyond a+delta is evaluated. Applying Minkowski once more bounds the normalized correction by

    [ ||f''|| sqrt(J_s) + (|f(a)|+delta||f'||) sqrt(J_jump) ]² / I.

Here .5615<lambda<.5616. The series bounds give f(a)≤1−a/.5616, ||f'||≤1/[.5615(1−a−delta)], and ||f''||≤d(2−d)/[2(1−a−delta)²] for d=1/.5616. The derivative identity and concave series ensure positivity and f≤1 on this short continued interval. The norm I is at least a²(1−k+k²/3), k=a/[.5615(1−a)]. The resulting **upper bound is 0.078276**, below the shortfall 0.1884. This bound concerns the stated common-auxiliary mark on the former optimal vector; it does not exclude combined witnesses or reoptimizing the original marginal vector. Dilation gives the endpoint interpretation for fixed mark bands bounded away from zero.

## Joint numerical test

vector-bettin-chandee-screen.py applies the previous Schur criterion to the whole original rectangle, with both x and y directions free, and short piecewise-constant auxiliary coefficients on selected exponent cells. It tests the asymmetric convex polygon above, which controls every mixed pair. For nine pairs of mark bands, the largest computed Schur ratios were 0.58818 on mesh 128 and 0.59099 on mesh 256; contradiction requires a ratio above one. The corresponding latter classical-support maximum was 0.58790. The active coefficients and quadratures change with the mesh; these are numerical searches. The analytic constants above are checked independently in vector-bettin-chandee-cert.py using rational logarithm intervals and outward square roots. No new unconditional G(1.5999) follows.
