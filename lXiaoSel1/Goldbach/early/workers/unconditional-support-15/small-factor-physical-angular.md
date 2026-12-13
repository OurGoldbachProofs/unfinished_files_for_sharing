# Small-factor removal and a classical physical angular price

Fix 0<c<e<1 and I=[cN,eN], h=e−c, L=log N and H_N=C_N N/L², where C_N is the twin-prime constant times the product of (q−1)/(q−2) over odd prime divisors of the even N. Let F on [0,1] vanish on [1/2,1] and belong to W^{3,infinity}([0,1]); use its C^{2,1} representative. For n=N−p in I put T_F(n)=sum_{d|n} mu(d)F(log d/log n). Constants below allow this fixed central interval and the indicated fixed norm. All limiting estimates are for every sufficiently large even target, with uniform errors for that target.

## Small factors, without a rank bound

For 0<eta<gamma=1/1000 one has

    limsup_N H_N^(-1) sum_(n=N−p in I, P^-(n)<N^eta) |T_F(n)|
        ≪ ||F||_{W^{3,infinity}} eta [1+log(gamma/eta)].

Except for the O(log N) prime divisors p of N we have (n,N)=1. The divisor bound gives n^{o(1)} as an upper bound for the unweighted absolute root, so these exceptions are negligible. Write q_1<…<q_j for the first three distinct prime factors of n below N^gamma, taking all if there are fewer; j≥1 and q_1<N^eta. Remove their complete powers by putting n=A m with A=product q_i^{a_i} and (A,m)=1. If an exponent a≥2 gives q^a>N^gamma, the number of such n is O(N^{1−gamma/2}). Indeed for Y=N^gamma the sum of 1/q^a over q≤sqrt Y and powers q^a>Y is O(1/sqrt Y) by summing the geometric tail; for q>sqrt Y the sum over a≥2 is O(1/sqrt Y) as well. Multiplying by the divisor bound leaves o(H_N). Thus A≤N^{3gamma}.

Set y=N^gamma for j<3 and y=q_3 for j=3. Then P^-(m)≥y, with P^-(1)=infinity. The exact j finite differences over the divisors of A yield

    |T_F(n)| ≤ ||F^(j)||_infty 2^omega(m) product_i (log q_i/log n).

Indeed mu only detects the squarefree divisors, and multiplying a divisor by q_i translates its logarithmic argument by precisely log q_i/log n. The fundamental theorem of calculus in each of the j increments gives the bound. This includes arbitrary repeated small primes.

For the factor 2^omega(m), use 2^omega(m)≤tau(m)≤2 sum_{d|m,d≤sqrt m}1. Write m=ds, X=N/(Ad)≥sqrt(N/A)≥N^.4985. Both d and s are y-rough, and N−Ads is prime of order N. Sieve s by the forbidden root s=0 below y and by the forbidden root N−Ads=0 below z=N^gamma, subject to (Ad,N)=1. The following uniform bound holds on the corresponding interval of length at most X:

    count ≤ O( C_N (A/phi(A))(d/phi(d)) X/[log(2y) log z] ).

Here are details of the asymmetric sieve. If nu_l residue classes modulo l<z are forbidden, the elementary large sieve for an interval gives count ≤(X+O(1)+Q²)/G(Q), where Q=floor(sqrt X) and G(Q)=sum_{k≤Q} mu²(k) product_{l|k} nu_l/(l−nu_l), formed from l<z. The normalized unrestricted Euler product is the law of independently selecting l with probability nu_l/l. The expectation of log k is ≤2 sum_{l<z}log(l)/l ≤2 log z+O(1). Thus Markov shows that a fixed positive fraction of the total Euler weight occurs in G(Q), uniformly here. A local obstruction nu_l=l instead gives an empty sifted set. For l<y the usual two roots are distinct unless l|NAd; deleting one root costs at most (1−1/l)^(-1) against the baseline (1−1/l)^2. For y≤l<z the baseline is 1−1/l, with a possible loss only at a divisor of Ad. The prime 2 satisfies the same bounded-factor comparison. By Mertens, product_{l|N}(1−1/l)^(-1)≪C_N, and A/phi(A)≤8. Every central prime complement survives this sieve. This proves the asserted bound. The classical sieve inequalities and multiplicative large sieve may be found in [Kedlaya's notes, Chapters 15–17](https://kskedlaya.org/ant/book-1.html).

Summing over d now uses the elementary Euler-product inequality

    sum_{d≤D,P^-(d)≥y} 1/phi(d) ≤ product_{y≤q≤D} (1+q/(q−1)²)
        ≪ log(2D)/log(2y), for D≥y.

Here D=sqrt(N/A) is larger than y. Consequently the contribution for fixed A before the difference factors is O(C_N N/[A log²(2y)]). This second denominator is essential when q_3 is small.

Sum all eligible exponents using sum_{a≥1}q^(−a)≤2/q. For j<3 the fixed y=N^gamma and sum_{q≤x}log q/q≪log(2x) give O_F(eta H_N) in the limit. For j=3, after dividing by H_N use the bound

    (1/L) sum_{q_3≤N^gamma} [log q_3/(q_3 log²(2q_3))]
        sum_{q_2<q_3} (log q_2/q_2)
        sum_{q_1<min(q_2,N^eta)} (log q_1/q_1).

The part q_3≤N^eta is O(eta+1/L). In the rest the inner two sums are O((eta L+1)log(2q_3)), and sum_{N^eta<q≤N^gamma}1/q≤log(gamma/eta)+O(1) as N grows for fixed eta. This proves the estimate. Choosing eta before N is sufficient.

**Squareful corollary.** All squareful shifted n in I together carry o(H_N) absolute weight. For P^-(n)≥N^eta, there are O(N^{1−eta}) such integers by the square-divisor sum and each has at most 1/eta prime factors. Then apply the preceding small-factor estimate and send eta to zero. This argument covers unbounded-rank squareful integers.

## The infinite angular positive part

On the labelled simplex sum t_i=1 let T_k(t)=sum_{E⊆[k]} (−1)^|E| F(sum_{i in E}t_i). The unordered measure dmu_k is dt_1…dt_{k−1}/(k! product t_i). The k=1 simplex has mass one. The sum across all ranks of integral |T_k| over min t_i<eta is O_F(eta(1+log(gamma/eta))). To see the uniform summability, let S(v,y) be the density at total v of the sum over all nonempty ranks r, with weights 2^r/r! and product dt_i/t_i restricted to t_i≥y. Multiplication by v=sum t_i and marking one coordinate give

    v S(v,y) = 2 [1+integral_0^(v−y) S(w,y)dw]   (v≥y),   S=0 for v<y.

Induction on successive intervals of length y gives S(v,y)≤2v/y², since 1+(v−y)²/y²≤v²/y² for v≥y. Order the j=1,2,3 smallest coordinates below gamma as in the physical calculation, then integrate the rest with the S-density at v=1−sum_{i≤j}t_i. The empty residual is impossible because 3gamma<1. Labellings of the ordered smallest coordinates leave exactly the residual factorial. Each finite difference cancels its dt_i/t_i denominator. The j<3 terms are O_F(eta); the j=3 contribution is bounded by a constant times integral_{0<t_1<t_2<t_3<gamma,t_1<eta} dt_1 dt_2 dt_3/t_3², of order eta[1+log(gamma/eta)]. The full angular absolute mass is thus finite.

## Fixed rough sectors at price 8

For fixed eta>0, fixed k and a bounded nonnegative symmetric, Riemann-integrable angular weight w on min t_i≥eta, one has

    limsup_N (hH_N)^(-1) sum_(n=N−p in I, squarefree, omega(n)=k) w(t(n))
        ≤ 8 integral w dmu_k,

where the weight vanishes outside the stated rough sector. The same assertion can be expressed on the ordered simplex by symmetrization. A countable dense set of angular points is not a Riemann-integrable sector indicator; the intended sectors here have boundary of measure zero.

For completeness, subdivide the original prime variables into multiplicative intervals of ratio 1+1/L. There are O_k(L^{2k}) product boxes. For boxes meeting the target interval, the product of upper endpoints is comparable to N; individual endpoints are ≥N^{eta/2} eventually. Weight boxes by the supremum of w there (with symmetry factor 1/k!), enlarging the interval at either endpoint by 1+O_k(1/L). Successive ordinary PNT with arbitrary logarithmic accuracy replaces the product tuple count X_w by the integral of product dx_i/log x_i, with o(N/L) error. With n=product x_i,t_i=log x_i/log n this integral has density dn/log n times dmu_k; upper Riemann sums converge by boundedness on the compact rough simplex. Thus X_w≤(h integral w dmu_k+o(1))N/L. Using labelled tuples preserves an upper bound for the distinct-prime part.

Sieve N−n by odd primes l<N^(1/5) not dividing N. Take D=sqrt N/L^B, with B large depending on eta,k and the desired error. For squarefree d≤D from those primes, orthogonality in the reduced residue N modulo d gives principal term X_w^(d)/phi(d), where X_w^(d) retains only products coprime to d. The replacement by X_w/phi(d) costs o(N/L^A) when summed over d for any fixed A: each tuple contributes at most sum_{q|n}O(log N)/(q−1) because sum_{d≤D,q|d}1/phi(d)≪log N/(q−1). Here all q≥N^{eta/2}, and X_w≪_k N since multiplicities of an integer product at fixed rank are bounded. The prime values dividing N are already included in the resulting upper bound.

For k=1 use ordinary Bombieri–Vinogradov on each prime interval. For k≥2 group one prime into a sequence alpha of length U and the remaining factors into beta of length V, with UV asymptotic in order to N and U,V≤O(N^{1−eta/2}); both coefficient sup norms are bounded in terms of k by unique factorization. For a primitive character of conductor f>1 inducing a character modulo d=fj, the two sums are exactly sums with primitive character and separate coprimality filters (m,j)=1 and (v,j)=1. Hold j fixed. These filters never increase either L² norm. Since 1/phi(fj)≤1/[phi(f)phi(j)], the primitive multiplicative large sieve and Cauchy on f of size R bound the inner double sum weighted by 1/phi(f) by

    O_k( N/R + sqrt(N)(sqrt U+sqrt V) + R sqrt N ).

This follows by multiplying the square roots of (R²+U)U and (R²+V)V and dividing by R. For R≥L^J and R≤D/j the first and last terms give any required log saving after choosing J,B, and the middle term has power saving. Sum over dyadic R and j with weight 1/phi(j), of total O(log²N). For f≤L^J, Siegel–Walfisz with arbitrary log saving applies to the original prime slot; removing the primes dividing j from that interval costs O(log N), uniformly for j≤D. Its polynomial scale absorbs that error. The remaining factor is estimated trivially. Summing conductors, characters, j, and the polylogarithmically many boxes still gives an arbitrary prescribed log saving. This proves the summed nonprincipal error O_A(N/L^A). It directly treats input primes dividing the induced modulus, even when the upper sieve cutoff exceeds the smallest factor.

The dimension-one upper sieve now has local density 1/(l−1) on admitted odd primes, and zero elsewhere. The usual uniform dimension-one product condition follows by domination by all odd primes. With z=N^(1/5), s=log D/log z→5/2, the elementary range has F_upper(s)=2 exp(EulerGamma)/s. Moreover the product of the local survivor probabilities is at most (1+o(1))2 exp(−EulerGamma) C_N/log z, uniformly by Mertens after reinstating the omitted primes dividing N. Thus the sieve multiplier is at most (4+o(1))C_N/log D=(8+o(1))C_N/L. This proves the price claimed above. [Upper linear sieve](https://terrytao.wordpress.com/2015/01/29/254a-supplement-5-the-linear-sieve-and-chens-theorem-optional/)

## Positive-margin consumer

The unconditional central short-root mean is (−2F'(0))hH_N+o(H_N). The BV proof in reflected-mangoldt-bv.md applies to this regularity class. In brief, truncate at D=sqrt N/L^B. The zero extension has zero value and first two traces at 1/2, hence |F|≪_F(log L/L)^3 on the missing divisor annulus. Brun–Titchmarsh bounds the sum of progression counts there by O(N log L/L); the cost is o(H_N). In the BV principal term for coprime d, sum mu(d)F(log d/log n)/phi(d). The uniform zero-mode moment is zero and the first logarithmic moment is −2C_N, as follows by factoring its Dirichlet series as G_N(s)/zeta(1+s) with G_N(0)=2C_N. For F beyond polynomials, split d at T=exp(L^(1/5)). Below T the Taylor remainder is O_F((log d/L)²), of total absolute size O_F((log T)^3/L²)=o(1/L). Above T partial summation uses the uniform Mertens bound O_A(L^(-A)) for the cumulative coprime mu/phi coefficient throughout [T,D]; F has bounded variation and its linear part does also. For this cumulative bound convolve the zero-free-region estimate for partial sums of mu(m)/m with the coefficients of G_N, splitting at sqrt(T). Their absolute Dirichlet series at −1/log log N is bounded by (log log N)^{O(1)} by separating prime divisors of N at L². Rankin bounds the discarded tail even after any fixed logarithmic moment. The linear principal term integrates against dn/log(N−n), giving the stated central mean. These arguments do not give this assertion for the simple-zero hinge.

For 0<b<1 let tau=b/(1+b) and define M_b(F) as the sum of integral (T_k)_+ dmu_k over the bad region: all k≥3 together with k=2 and min(t_1,t_2)>tau. Define C_good=max(0,F(0),sup_{0≤t≤tau}[F(0)−F(t)]). On good squarefree pairs the true short-root value is F(0)−F(t) for t the smaller exponent; on primes it is F(0). The exact ratio r≤q^b is t≤tau. For fixed eta, charge the rough bad squarefree configurations by the finite-rank upper sieve. The complementary small-factor weight is O_F(H_N eta[1+log(gamma/eta)]) in limsup. All squareful terms together are o(H_N). Send N→infinity at fixed eta, then eta↓0; the angular tail bound above justifies finite integrability. If C_good>0 this proves

    liminf_N D_b(N;I)/H_N ≥ h [−2F'(0)−8 M_b(F)]/C_good.

D_b(N;I) counts good prime summands with N−p in I. Thus a strict positive full-range angular score is an unconditional sufficient criterion. Alternatively a fixed cutoff works if its cost margin exceeds the physical small-factor error at the chosen cutoff; the implicit constant must then be covered. No screened kernel in this batch certifies a positive score at b=.5999.

**Sharper source statements.** Chan's Theorem 2.1 explicitly asserts a single positive coefficient at K=6.7617368 for any fixed positive minimum prime exponent, bounded rank and fixed smooth geometric weights. Assuming the stated theorem, take fixed smooth majorants and then arbitrarily accurate angular approximations for every fixed eta. The exact-coprime-mean replacement above, multiplied by the theorem's bounded coefficient norm, suffices; positivity pays angular majorization. The limiting consumer then holds with that K. The workspace audit still lists unpaid moving-residue spectral inputs for this release, so this is an implication of the attributed theorem. Guo et al. 2612.04463v1 Lemma 3.4 bounds two explicit parameter columns with prescribed modulus coefficient support, prime exponent floors and rank limits; the deep column uses exponent at least 10^−320 and rank at most 20900. Section 3.4 applies 6.633834718896 on the paper's specified finite positive-part families. These statements alone do not discharge arbitrary eta↓0 and unbounded finite ranks for the present weight. The entirely classical price 8 above has no such dependence on those spectral inputs. [Chan, Theorem 2.1 and Appendix D](https://aixiv.science/pdf/aixiv.261111.000001v1.0.pdf#page=4) · [Guo et al., Lemma 3.4](https://arxiv.org/html/2612.04463v1#S3.SS2) · [Local source audit](../../tasks/chan-unpaid-interfaces-06.md)
