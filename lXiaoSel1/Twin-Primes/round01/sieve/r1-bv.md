# R1-BV: a same-ensemble unconditional sieve gap
RIGOROUS_PARTIAL_RESULT — author derivation; independent desk review requested. No claim that the residual separation estimate or twin primes is proved.

## Contract
For an integer X going to infinity put I=(X,2X]∩ℕ, R(h)={m∈I:P⁻(m)>X^h}, A(m)=1 when m+2 is prime, and N(S)=∑_{m∈S} A(m). Write p(S)=N(S)/|S| for nonempty S. Fix
a=α₁=α_mid=1/8, b=α₀=1/32,
D₁=R(a), P={primes in I}, C₁=D₁\P, D₀=R(b)\R(a).
All primes in I belong to R(a), so D₁=P⊔C₁ and D₀ is a composite-only annulus. No independence, residue conditioning or hidden weighting is used. Define
S₂=2∏_{q>2 prime}(1−(q−1)^{−2}), M₀=X/log X, t=S₂/log X, H=tM₀.
These particular cutoffs and this interval are our choice for the B1 finite-ensemble implication; they are NOT asserted to be the manuscript's numerical optimizer.

**Claim.** For all sufficiently large X, C₁,D₀ are nonempty and
N(D₁)>4.392H=:L,   N(D₀)<14.088H=:U,   |C₁|<3.62M₀,   |D₀|>12.948M₀.
Thus L/|C₁|>1.21t, U/|D₀|<1.09t and g=L/|C₁|−U/|D₀|>0.12t. Decimal constants in these strict inequalities are exact terminating rationals.

## 1. Linear sieve input and exact s=4 constants
Use Y. Motohashi, [Lectures on Sieve Methods and Prime Number Theory](https://www.math.utoledo.edu/~codenth/Spring_13/3200/NT-books/Lectures_on_Sieve_Methods_and_Prime_Number_Theory-Motohashi.pdf#page=90), Ch. 3, Thm. 9 (printed p. 78; see also (2.2.1), (3.1.1)-(3.1.2), (3.2.10)). In notation adapted to this note: for A_d={m∈A:d|m}, |A_d|=Y g(d)+r_d with g nonnegative multiplicative, g(q)≤1−1/A₁, ∑_{u≤q<v}g(q)log q=log(v/u)+O(1) uniformly for primes q, and V(z)=∏_{q<z}(1−g(q)), one has for bounded s=(log y)/(log z)≥2
Y V(z)(f(s)+o(1))−∑_{d<y}|r_d| ≤ S(A,z) ≤ Y V(z)(F(s)+o(1))+∑_{d<y}|r_d|,
where S(A,z) sieves all q<z. The bounded O(1) discrepancy meets the theorem's lower-discrepancy hypothesis. The o(1) follows from its O((log log y)^{−3/10}) term. The sign convention is f=φ₀ and F=φ₁.

For 1≤s≤3, sF(s)=2e^γ; f(s)=0 for s≤2 and (sf)'=F(s−1), (sF)'=f(s−1) thereafter. Integrating gives sf(s)=2e^γ log(s−1) for 2≤s≤4. In particular
e^{−γ}f(4)=(log 3)/2>0.549,
e^{−γ}F(4)=(1/2)[1+∫₂³ log(v−1) dv/v] ≤ (3−log 2)/4 <0.5775.
Indeed 2log u ≤ u−1/u for u≥1 (differentiate); at u=v−1 the integrand is at most (v−2)/(2(v−1)), whose integral is (1−log 2)/2. The factor 1/2 in front of the bracket is 2/4, from sF(s) at s=4. For elementary rational checks log x=2∑_{j≥0}[(x−1)/(x+1)]^{2j+1}/(2j+1): j=0,…,3 gives log 3>1.098; j=0,1 gives log 2>0.69.

## 2. Two physical sequences, the same cutoffs
Use z_h=⌊X^h⌋+1 for h=a,b; sieving q<z_h means exactly P⁻(m)>X^h, including integer or prime endpoints. Set y_h=X^{4h}/(log X)^B for a fixed sufficiently large B. Then s_h=log y_h/log z_h→4 and is ≥2 for X sufficiently large. By continuity the strict slack above survives. Using this deliberately truncated level for both sequences avoids any appeal to monotonicity or to additional levels of distribution.

* All integers A=I: Y=X, g(d)=1/d, r_d=O(1), hence ∑_{d<y_h}|r_d|=O(X^{1/2})=o(M₀). By Mertens, V(z_h)∼e^{−γ}/(h log X).
* Shifted primes A={p−2:p prime, X+2<p≤2X+2}: Y=π(2X+2)−π(X+2)∼M₀ by PNT. For d odd put g(d)=1/φ(d) and for d even g(d)=0. This is multiplicative on all positive d, not just squarefree d. Even d have r_d=0. For odd d, the error is the difference of π(w;d,2)−π(w)/φ(d) at w=2X+2 and X+2. Use Bombieri–Vinogradov in [Pascadi v2, eq. (1.1)](https://arxiv.org/html/2505.00653v2#S1.E1) with fixed residue 2 at each endpoint and A=4, choosing B>B(4)+1 so y_h misses neither admissible range. Triangle inequality gives ∑_{d<y_h}|r_d|≪X/(log X)^4=o(H). The sieve product divided by the integer product is exactly 2∏_{2<q<z_h}(1−(q−1)^{−2}), since q=2 is absent from the shifted prime sieve. It tends to S₂, so YV(z_h)∼e^{−γ}H/h.
* Both g(q) lie in [0,1/2]. Mertens' sum ∑_{q≤w} log q/q=log w+O(1) gives the required dimension for integers; the modification at 2 and the convergent ∑_{q>2} log q/(q(q−1)) change this by O(1). No prime-pair distribution theorem is used.

Consequently, simultaneously for h=a,b and sufficiently large X,
0.549/h < |R(h)|/M₀ < 0.5775/h,   0.549/h < N(R(h))/H < 0.5775/h.
PNT gives |P|/M₀=1+o(1). Strictly, to subtract 1 in the bound for C₁, use limsup |R(a)|/M₀≤8(3−log 2)/4<4.62, hence limsup |C₁|/M₀<3.62. Also liminf |C₁|/M₀>3.392 and |D₀|/M₀>32·0.549−8·0.5775=12.948. Finally, by nesting, N(D₀)=N(R(b))−N(R(a)) < (32·0.5775−8·0.549)H. This subtracts a LOWER bound for N(R(a)), not an upper bound. It proves the claim.

## 3. What remains
If p(C₁)−p(D₀)≤0.12t held for an unbounded sequence of X, then N(P)=N(D₁)−|C₁|p(C₁) > (4.392−3.62·1.21)H=0.0118H along it. This would imply infinitely many twin primes; the rate estimate is stronger than mere positivity at those X and is NOT proved here. The argument does not recast this missing estimate as an independence axiom.

## 4. Literature and audit trail
* [Manuscript README, B1](https://github.com/OurGoldbachProofs/anon-manuscript/tree/main/11-rci-hardness-implies-goldbach-and-hl): the rational table assumes both analytic bounds; interval/optimizer not fixed by the README. [Pascadi v2, §5.2, Thm. 5.4](https://arxiv.org/html/2505.00653v2#S5.SS2) controls remainder sums of both signs for its specified linear-sieve weights, prime-factor ranges and a variable exponent with ε-loss, not arbitrary BV sums at 5/8. Thm. 1.3(i) is triply-well-factorable; Cor. 1.4 is an upper bound for prime pairs. None alone certifies the B1 numbers 1.34453 and 1.00001 for our ensemble. This proof uses only eq. (1.1) and the classical unweighted linear sieve; no reliance on a rounded bound, RCI, EH or an unverified implementation.
* Local scope: paper-only R1-BV branch; no formal verification, no research repository transaction. Choice of cutoffs and constants is derived in this note, not a priority claim. Author's edge checks: odd/even moduli, cutoff endpoints, 2-factor, upper minus lower signs, prime subtraction and strict o(1) slack. Review should independently reconstruct the constants and check each hypothesis.
