# Conditional pricing of the Buchstab-priority loss

Fix a symmetric central interval for x+y=N, a smooth window if desired, b=5999/10000, T=b/(1+b), eta=.001, c=.2499, and the separate one-coordinate divisor roots with f(t)=(1−t)² on [0,c]. Use the unit residue and (x,N)=1 preconditioning of vector-composite-bonus.md. The normalized integer-square mass is one. Write

    A(u)=integral_0^min(u,c) f(t)dt,  V=integral_0^c f²,
    p=A(c)²/V,  rho(u)=A(u)²/[V u(1−u)],  m=integral_eta^T rho(u)du.

The marginal prime mass is p=0.24336405350057… and the true marked skew-semiprime mass is m=0.31806569781716…. The ordinary prime and prime-product Bombieri–Vinogradov evaluations apply to the other coordinate's squared root since 2c<1/2. On an actual marked skew its larger prime exceeds the support, and its own squared root is exactly A(u)². The normalized budget for all losses is D=2(p+m)−1=0.12285950263548…. The small factor below eta is simply omitted from the credited skew set.

## Exact losing configurations

Use the terminal tag cutoff z=T. A tag with a single visible prime s of exponent v in [eta,T] has either y=sq or y=sab, where a,b are primes with exponents at least T. Three hidden factors are impossible because 3T>1. In the second case its own squared root remains A(v)². The angular mass for the two hidden primes relative to one hidden prime is

    chi(v)=max(0,log((1−v−T)/T)).

This follows by integrating the smaller hidden factor from T to (1−v)/2. Thus the single-tag probability in the one-integer law is 1/(1+chi(v)). It rises with v and equals one once v≥v_*=1−2T=0.250078129883…. Rank the recognized single tags by larger v, breaking ties symmetrically. The complete loss on the actual pair of integers consists of **every pair of true marked skew semiprimes once**, plus the two orientations in which a true skew of exponent u loses to a false triple tag with v≥u. This decomposition is pointwise. At a tied saturated label both possible winners are true. A potentially ambiguous angular wall can be covered by a shrinking strip in the positive estimates below. The exponents described using log x or log y can be replaced by log N in a fixed central window at cost O(1/log N) and finite positive strip approximations. Square diagonals among the polynomial factors have O(N^{1−eta+o(1)}) cost.

The independent-label model assigns m²=0.1011657881… to the first term and 2 integral_(eta≤u≤v≤v_*) rho(u)rho(v)chi(v)du dv=0.00388714… to the second. Its precise score at T is about 1.01780657. No binary independence is used in the physical bound below.

## A switched physical upper bound for the false tags

Condition on a fixed angular box of actual prime products y. For a false tag these are the triples s a b described above, ordered by a≤b. For a true tag they are the pairs s q. To count x=rq' with r's exponent u in a fixed positive small interval and q' prime, retain the congruence y=N mod r and upper-sieve (N−y)/r by a one-dimensional upper linear sieve. The moduli required of the complete y-product are W r d. Ordinary convolution Bombieri–Vinogradov, as proved in small-factor-physical-angular.md (including imprimitive lifts and exact coprime means), allows r d up to N^(1/2)/log^B N, with power-log accuracy. Attaching r to the modulus costs its exponent u. When r and d are summed, each modulus occurs at most omega(rd) times; a divisor-weighted absolute remainder follows from Cauchy, the arbitrary logarithmic saving and the trivial per-modulus O_k(N/(rd)+1) count. Angular boxes are fixed before N→infinity, so an upper endpoint for u may be used in the residual level before the mesh is sent to zero.

The local density for the fixed prime r is 1/(r−1), which can be replaced by 1/r uniformly in this polynomial range. On a modulus d coprime to WNr the conditional density is 1/phi(d). Omit r from the sieve, which has relative cost 1+o(1). Choose the prime-sifting exponent at half the residual level, so the linear sieve on its initial upper branch has numerator 2e^gamma. The full dimension-one multiplier before dividing by the integer-square normalization is 4 C_N/[log N (1/2−u)] with primes dividing W restored. More explicitly put B_W=product_(l|W)(1−1/l)^(-1), N_*=product_(l|N,l∤W) l, B_{N_*}=N_*/phi(N_*). The additional W correction in this multiplier is C'=product_(l|W,l∤N)(l−1)/(l−2). The typed y-product has mass hN/[phi(W)log N] times its angular measure. The integer mean before the V² factor is hN B_W² B_{N_*}/[W log² N]. Since 2C_N C'/(B_W B_{N_*})=1+O(1/w) for W the product of primes up to w, the angular price *relative to the factorized model* for the lost true mark is

    k(u)=2(1−u)/(1/2−u).

The limit in w follows the fixed-class evaluations. Terms involving a factor of N among the bounded number of original polynomial-size primes are negligible. This argument uses the actual moving residue N and exact congruences between the marked prime and the complete product. Its normalized expression is not a product-independence assumption.

Put R(v)=integral_eta^v rho(u) k(u)du. It follows that the full false-tag loss has the unconditional upper coefficient

    F_BV=2 integral_eta^v_* rho(v) chi(v) R(v)dv < 0.017895.

This pays the nuisance of mistaking a genuine three-prime product for a skew pair. For lower/upper orientations among the unsaturated labels, choosing larger v minimizes even this switched charge: for u<v one has k(u)chi(v)≤k(v)chi(u). Given this physical false-tag bound, an independently established simultaneous-true-skew multiplier **K≤1.0375** relative to m² would suffice. The break-even number (D−F_BV)/m² is in (1.0375505,1.0376274). This remaining hypothesis concerns a true four-prime correlation on the same fixed N.

## Saturated boxes, auxiliary cap, and deleting part of the spectrum

For the true pairs, symmetry allows taking the smaller of the two small-prime exponents as u and switching as above. The resulting full upper coefficient has value about 0.53946. A second legitimate conditional bound for a y box at v replaces the other root's derivative by f 1_[0,min(v,c)]. On every qualifying true x with u≤v its squared value is unchanged. The squared weight on all x conditional on the true y box is evaluable by the same convolution theorem at level 2c<1/2. Its normalized x-coefficient is C(v)=integral_0^min(v,c) f²/V. Take the smaller of the two upper estimates on each fixed v cell, giving

    SS upper coefficient = 2 integral_eta^T rho(v) min(R(v), C(v))dv.

It lies in (0.4297829,0.4298301). These are enclosures of the *accounting coefficient* of this upper bound. They give no positive lower bound on the actual overlap.

Even restricting to both exponents at least v_* leaves an expensive block. Its marginal m_H is about .14290418, geometry m_H² about .02042161. For this restricted block, the constant derivative A(c)/c on [0,c] matches the old root on all qualifying x, as u≥v_*>c, reducing its conditional cap to p/c. The accounting coefficient

    2 integral_v_*^T rho(v) min(R(v)−R(v_*),p/c)dv

lies in (0.1389681,0.1389838), larger than the entire budget D. Deleting the whole high band on even one side already removes more marginal credit than D before any overlap is charged. Deleting the whole low band does likewise, with cost m−m_H≈.17516.

More generally retain arbitrary fixed collections of skew exponents on each side, or use fixed acceptance probabilities in [0,1], with marginal masses m_x,m_y≤m. The pure residual-linear-sieve price k(u) is everywhere at least four, so its true-overlap accounting cost alone is at least 4 m_x m_y. The largest possible 2p+m_x+m_y−4m_xm_y is attained at a corner of [0,m]² and equals 2p+m≈.80479. In this accounting family the best deletion drops one entire orientation. The next obstruction also covers replacements by other majority bounds based solely on conditional divisor sums.

## An exact parity model for the single-conditional divisor input

For each even N construct a synthetic nonnegative sequence on the *conditioned coordinate* x by

    w_N(x)=1_((x,N)=1) product_(l|x, l odd) (l−1)/(l−2),
    a_N(x)=(1+lambda(x)) w_N(x),    lambda(x)=(−1)^Omega(x).

The unrestricted mean density of w_N is

    C_0(N)=product_(l|N)(1−1/l) product_(l∤N)(1+1/[l(l−2)])=1/(2C_N).

The same main holds for a_N. For every d coprime to N, the density ratio on multiples of d is exactly 1/phi(d), including prime powers. Indeed a local prime divisor changes the Euler mean by [(l−1)/(l−2)]/[1+1/(l(l−2))]=l/(l−1), followed by division by d. A nonunit d contributes zero. This is the input for sieving x by divisibility after conditioning on a complete prime-product y.

Here is uniform remainder control. Write x=dn and factor w_N(dn) as w_N(d) times 1 convolved with a squarefree divisor coefficient b_{N,d}, evaluated at n. Its prime entries are −1 on primes dividing N, zero on primes dividing d, and 1/(l−2) otherwise. For delta=1/log log N, its absolute Dirichlet series at 1−delta is (log log N)^{O(1)} uniformly in d: for the factors of N, split primes at (log N)² and use sum_{l|N}log l≤log N on the remaining range; the factors 1/(l−2) are absolutely harmless. For d≤N^theta with any fixed theta<1, the inner length Y is comparable to N/d. Split the convolution at sqrt Y. The large-divisor tail loses a factor Y^(−delta/2) by Rankin; the floors from the small-divisor part likewise give power saving. For the Liouville part use complete multiplicativity and the classical prime number theorem estimate sum_{n≤t}lambda(n)≪_B t/log^B t on the remaining long variable. For the fixed W unit residue the same statement follows by characters modulo W and the fixed-modulus prime number theorem, using L(2s,chi²)/L(s,chi). This proves individual errors O_B(w_N(d)N/[d log^B N]) for any B uniformly for d≤N^theta, with constants depending on theta, W and the window. They are summable to arbitrary log accuracy even against fixed divisor powers. This model thus supplies strictly more divisor distribution than classical half-level BV.

In a single allowed residue modulo W, the mean factor relative to hN/W is C_0^W=product_(l|N,l∤W)(1−1/l) product_(l∤NW)(1+1/[l(l−2)]). A rough true semiprime x has lambda=1 and w_N(x)=1+o(1) except for negligible nonunit configurations. Its mass is consequently twice the nominal PNT angular mass. Relative to the squared x-root conditional mean, the resulting ratio is 2 integral rho over any fixed retained spectrum in the iterated w limit: B_W/[C_0^W B_{WN}]=1+O(1/w). The root conditional mean is fixed by the divisor sums just verified, since 2c<1/2. The model contains no primes at all, so adding the no-prime hypothesis for x when y is a true skew leaves this barrier intact.

Any upper coefficient for this exact semiprime sum deduced solely from these conditional divisor data must therefore be at least twice the factorized geometry. This conclusion persists after splitting the conditioning y-family into arbitrary fixed spectral boxes: testing the normalized conditional input in each box is legitimate for this restricted implication. At cost 2, independently deleting pieces of the x,y spectra cannot improve on full retention, since 1−2m>0 in each variable. The maximal ledger score before false tags are charged is

    2(p+m)−2m² = 0.9205279263… <1.

At the level of marginal label laws there is also no bare no-go contradiction. In the one-variable limiting square-weight law the two Liouville parities each have mass 1/2: the signed divisor-root expectation is o(1) by the same convolution estimate at d≤N^{2c}. Couple like parities on the two coordinates, independently within the even/even block, so the true SS mass is 2m². Within the odd/odd block couple primality anti-correlatively, possible since the conditional prime probability 2p<1/2; draw the remaining label conditionals to preserve the marginals. This coupling has no P/P or P/S pair. It is only a consistency test for these label marginals. Neither it nor the preceding one-coordinate sequence realizes the complete relation x+y=N, the full distribution of y in all nonzero classes, or additional prime-conditioned correlation constraints. Those are possible sources of extra information beyond this restricted price barrier.

The executable priority-conditional-parity-cert.py encloses the angular coefficients by positive rational Riemann bounds, rational log intervals and outward rounding. Joint frequencies under the independent model were used only to define benchmark volumes. The three-prime false-label deduction is physically paid, while the simultaneous true-skew correlation needed for G(1.5999) remains open.
