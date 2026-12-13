# Seven paper interfaces for fixed shift two

Local draft; each statement is self-contained. “A” denotes a proposed proof-bearing mathematical target, **not** a publication decision, an independent check or Lean verification. The B cards are different, unproved research questions. There are no logical edges from a B conjecture into an A proof. All logarithms are natural.

## ZA · Primitive grouping under a restricted modulus list

Take an integer Y≥3, any subset K of odd squarefree integers at most Y, and real 1≤F≤Y. Every index below is positive, odd and squarefree. Give each k in K a complex weight wₖ and put A_f=Σ_{k∈K:f∣k}wₖ and C=max_{f≤F} f|A_f|. Suppose complex data satisfy
V_d=Σ_{f∣d} U_f=−φ(d)E_d+R_d
for d≤Y. Prove both the exact projection and the low-group bound
\[
 \sum_{k\in K} w_k V_k=\sum_{f\le Y} A_f U_f,\qquad
 \sum_{f\le F}|A_f U_f|
 \le C(1+\log F)\sum_{d\le F}\bigl(|E_d|+|R_d|/d\bigr).
\]
The inequality holds even when V is supplied only up to F, provided one drops the projection from the conclusion.

**Proof.** Interchange the two finite sums for the projection. Since the index set is closed under divisors, the coefficient of U_g in Σ_{d∣f} μ(f/d)V_d is Σ_{e∣f/g} μ(e), which is one when g=f and zero otherwise. Thus U_f=Σ_{d∣f}μ(f/d)(−φ(d)E_d+R_d). Apply the triangle inequality after inversion, not to a primitive zero sum before inversion. Each d costs at most C Σ_{f≤F:d∣f}1/f ≤ C(1+log F)/d by comparison of the harmonic series with its integral. Use φ(d)≤d. This includes F=1 and empty K. **Use**: the arithmetic progression error is aggregated by actual conductor, preserving all lifts and arbitrary restrictions on k. If wₖ=μ(k)log(Y/k)/φ(k), the bound φ(k)≥k/(1+log Y) up to an absolute constant, or the elementary Euler product, gives C≪(1+log Y)³. No high-conductor cancellation follows. **Trap**: Y=21 and f=3 include k=15, not just 3; k=21 has logarithm zero.

## HA · Odd determinant rows with an asymmetric square truncation

Let B,Q be positive coprime odd integers. Let d₀ be the unique odd integer in [1,2Q) satisfying Bd₀≡−2 mod Q, and e₀=(Bd₀+2)/Q. For Q=1 take d₀=1. Prove that all positive odd solutions of Qe−Bd=2 are
\(d_j=d_0+2Qj,\ e_j=e_0+2Bj\) for j≥0, with determinant 4. For any nonempty interval J of N consecutive nonnegative integer j, any weights |v_j|≤1 and integer R≥1, set D=max_J d_j, E=max_J e_j, \(s_u(n)=\sum_{r\le u:r^2\mid n}\mu(r)\). Prove
\[
 \left|\sum_{j\in J}v_j\{\mu(d_j)\mu(e_j)-
 \lambda(d_j)\lambda(e_j)s_R(d_j)s_{R^2}(e_j)\}\right|
 \le 2N/R+\sqrt D+R\sqrt E.
\]
Here μ is Möbius and λ(n)=(−1)^Ω(n), counting factors with multiplicity. After expansion, determine when two square constraints are jointly compatible, and give their modulus when they are.

**Proof.** Invert B mod Q and choose the odd representative mod 2Q. Division gives a positive odd e₀ and forces the parametrization. Its determinant (2Q)e₀−(2B)d₀ is 4. A common divisor of d_j and Q divides 2 and is odd; similarly (e_j,B)=1 and (d_j,e_j)=1. Thus r²∣d_j selects at most one class mod r², and is impossible unless (r,2Q)=1. The analogous statement holds for s²∣e_j. Their simultaneous occurrence requires (r,s)=1, hence selects exactly one class mod r²s² under these three coprimalities. The signs μ vanish on nonsquarefree integers and otherwise equal λ. The identity μ²(n)=Σ_{r²∣n}μ(r) follows by multiplying 1−1 over primes whose squares divide n. Replace the first squarefree test alone by s_R. Its error is at most Σ_{R<r≤√D}(N/r²+1)≤N/R+√D. Now keep |s_R|≤R, replacing the second test by s_{R²} at cost ≤R(N/R²+√E). This proves the inequality. Equal truncations with this crude estimate lose an entire N. This is not uniform cancellation on all growing rows. **Use**: a finite residue-class reduction and a quantitative error for fixed B,Q or controlled ranges. If D,E≤3X^.6 and N≥cX^.2, the displayed square-root term alone need not be small; the open moving-row estimate needs a different averaged truncation.

## PA · Optimal three-prime routing as an exact positive rebate

Let a=53/200. On the two-dimensional simplex x,y,z≥a, x+y+z=1, use the symmetric measure dx dy/(6xyz). Write R(t)=min(1−t,(2+3t)/5), r=max(R(x),R(y),R(z)), and let the pointwise cost be min(10/3,2/r). Prove that the integrated saving relative to the constant 10/3 is
\[
 G=\int_{1/3}^{2/5} \frac{10/3-2/R(t)}{t(1-t)}
 \left[\log\frac{1-t-a}{a}-
 \left(\log\frac{J(t)(1-t-A(t))}{A(t)(1-t-J(t))}\right)_+\right]\,dt>0.005011,
\]
where A(t)=max(a,R(t)−t), J(t)=1−t−(5R(t)−2)/3 and x₊=max(x,0). The sign in front of the deleted interval is negative. This is a deterministic integral theorem. It does not postulate or prove the sieve estimate that motivates the cost.

**Proof.** A positive saving occurs only at a winning factor t with 1/3<t<2/5. All permutation ties are contained in finitely many lines of measure zero. Choose its position (three ways) and order the other two factors (two ways), exactly canceling 6. Write u for the lesser, so a≤u≤(1−t)/2 and u<1/3. The greater factor 1−t−u beats t iff R(t)−t<u<J(t), by solving both linear inequalities. J=1−2t on the first branch, 2t/3 on the second, hence J≤(1−t)/2. Integrate 1/[u(1−t−u)] over the full interval less the removed subinterval. The primitive is log(u/(1−t−u))/(1−t). This gives the formula. To certify the strict numerical sign, partition each of [1/3,3/8], [3/8,2/5] into 512 equal cells [s,t]. Lower-bound the gain by its smaller endpoint and replace t(1−t) by its larger endpoint. Lower-bound the full log at t; for the removed log use the enlarged interval [A(t),max(J(s),J(t))] at t (the derivative of 1/u+1/(1−t−u) in t is positive). Truncate both log estimates using
\(2\sum_{i=0}^{n-1}v^{2i+1}/(2i+1)\le\log x\le 2\sum_{i=0}^{n-1}v^{2i+1}/(2i+1)+2v^{2n+1}/((2n+1)(1-v^2))\)
for x≥1 and v=(x−1)/(x+1); empty loss has zero cost. Clip a negative lower estimate of the retained bracket to 0. The integer/rational replay in checks.py implements this comparison, with n=12. **Use**: the integrated assignment, not an extra discount on top of another winning-axis assignment. The upper cost on each box and its aggregation are separate analytic inputs.

## MA · Conditioning a Selberg square on two distinct labels

Let D be a finite nonempty divisor-closed family of positive squarefree integers. Give each prime occurring in D an independent Bernoulli variable X_p with mean 1/p. Put X_d=∏_{p∣d}X_p, Y_d=∏_{p∣d}(X_p−1/p), G=Σ_{d∈D}1/φ(d) and
\[
 c_d={\mu(d)d\over \varphi(d)G}\sum_{h:dh\in D}\frac1{\varphi(h)},\quad
 f=\sum_{d\in D}c_d X_d .
\]
For any subset T of the occurring primes, t=∏_{p∈T}p, prove
\[
 {\bf E}[X_t f^2]=\frac1{tG^2}\sum_{\substack{k\in D\\(k,t)=1}}
 \frac{1}{\varphi(k)}
 \left(\sum_{r\mid t:kr\in D}\mu(r)\right)^2 .
\]
In particular for two distinct labels p,q the square equals one exactly when **neither** single extension is admissible, or **both** are but the double extension is not. Otherwise it is zero. For the empty set the result is 1/G. The notation X_t also allows t outside D.

**Proof.** Expand \(G^{-1}\sum_{k\in D}\mu(k)kY_k/\varphi(k)\) in the X_d. For k=dh, collecting X_d introduces μ(h)/h; since k is squarefree this gives c_d. On setting X_p=1 for p in T, write the index uniquely as kr with (k,t)=1, r∣t. Each forced prime contributes the signed factor −p(1−1/p)/(p−1)=−1. Hence the coefficient of Y_k is μ(k)k/(φ(k)G) times the inner alternating sum. Distinct Y_k are orthogonal because a prime in their symmetric difference appears only once and is centered. Their squared norms are φ(k)/k². The conditioning event has probability 1/t. Multiplication proves the formula. For two primes the alternating sum is 1−1_{kp∈D}−1_{kq∈D}+1_{kpq∈D}; divisor closure gives the stated two cases. **Use**: a second-label main term including the case that both extensions fit separately but not jointly. Primality of m+2 is not an independent Bernoulli experiment. Transport to that measure, including the growing least-prime constraint, is a separate task.

## FA · A uniform integer near-product count

For integer X≥2 and real r≥0, count all ordered quadruples i,j,k,l in (X,2X] such that
\[
 |i+j-k-l|\le Xr,\qquad |ij-kl|\le X^2 r .
\]
Prove the count is at most \(106 X^2(1+\log X)(1+Xr)^2\), and is \(2X^2-X\) at r=0. Deduce that if a transform F on a dyad U≥1 has an expansion bounded in fourth mean by
\(C D^4 U X^{-4}\sum (1+U\Delta)^{-5}\)
where C,D≥0 and \(\Delta=|i+j-k-l|/X+|ij-kl|/X^2\), then the fourth mean is ≪ C D⁴(1+log X)(1/U+U/X²). This last part is an explicit conditional transfer, not an assumption about primes.

**Proof.** The two inequalities give |(k−i)(k−j)|≤3X²r by expanding and using k≤2X. For i=j there are at most X² triples i,j,k. When t=|i−j|≥1, one of the two factors has magnitude ≥t/2 and the other ≤6X²r/t. Thus for each i,j there are at most 2+24X²r/t integer k. There are at most 2X ordered i,j at each t. Each triple allows at most 1+2Xr possibilities for l. Multiplication and Σ_{1≤t<X}1/t≤1+log X give at most
\((5X^2+48X^3r(1+\log X))(1+2Xr)\),
which implies the claimed bound. At zero, equality of both coefficients of a monic quadratic gives the permutation diagonal, with the X double roots counted once. Split Δ≤1/U and 2^{j−1}/U<Δ≤2^j/U, j≥1. The count grows at most as 2^{2j} times the initial upper bound, while the weight loses 2^{5(j−1)}. Sum the geometric series and use 2/X≤1/U+U/X² to finish. **Use**: this localizes a phase calculation away from sparse exceptional sets without controlling the sign on its complement.

## RA · A two-block bound for the true raw row moment

Let finitely many rows q have positive integer size m_q, nonnegative entries a_{qh}, and weights m_q. In each of two disjoint nonempty groups i=1,2 set
\[
 W_i=\sum m_q,\quad T_i=\sum_{q,h}a_{qh},\quad
 P_i=\sum_q m_q^{-1}\sum_{h\ne h'}a_{qh}a_{qh'},\quad
 D_i=\sum_q m_q^{-1}\sum_h a_{qh}^2 .
\]
The inner sum is ordered. For any real c₁,c₂ prove
\[
 T_1+T_2\le \sum_i\sqrt{W_i(P_i+D_i)},\quad
 \sum_i(P_i+D_i-2c_i T_i+c_i^2W_i)=
 \sum_i\sum_{q\in i}m_q\left(\frac{\sum_h a_{qh}}{m_q}-c_i\right)^2 .
\]
Moreover the square-root bound improves strictly on pooling the groups unless the ratios (P_i+D_i)/W_i agree, and equality in the first inequality occurs exactly when row means are constant within each group.

**Proof.** Reinsert the diagonal, expand the squares, and choose c_i=T_i/W_i. Nonnegativity gives the first bound and the equality test, including zero entries. Comparing the squares of the pooled and split right-hand sides gives precisely \((\sqrt{W_1(P_2+D_2)}-\sqrt{W_2(P_1+D_1)})^2\). The condition concerns the groups, not equality within each row. **Use**: one can spend a lower moment estimate on a high-factor band without pretending the remaining rows have the same distribution. The diagonal is essential; rows of size one can have P=0 with T>0.

## CA · Exact convex minorant with leave-one-out cost

For fixed K>0 and nonnegative entries a_h, h=1,…,m, m≥1, put x=Σa_h/m and \(C=\sum_h a_h\min(K,x-a_h/m)\). Let \(f_K(x)=x\min(K,x)\) on x≥0. Prove its greatest convex minorant on the unbounded half-line is
\[
 g_K(x)=\begin{cases}x^2&x\le K/2,\\Kx-K^2/4&x>K/2.\end{cases}
\]
Show \(C+m^{-1}\sum_h a_h^2\ge m g_K(x)\), and that no smaller constant than 1 multiplying the diagonal works uniformly, even if m is required to be ≥2.

**Proof.** For every y∈[0,K/2], the line 2yx−y² is below f_K on [0,K] by a square and for x≥K as well by 2y≤K. The supremum over y equals g_K, hence is convex. If g≤f_K is convex, then for x>K/2 bound g(x) by linear interpolation from K/2 to any R>max(K,x). Use endpoint bounds K²/4 and KR, and let R→∞. This gives g≤g_K for x>K/2; below that f_K=g_K. The minimum is 1-Lipschitz, so \(m f_K(x)-C\le m^{-1}\sum a_h^2\). A row with just one positive entry of size mK/2 has x=K/2 and C=0, forcing coefficient 1. **Use**: no argument using only that clipped mass, unrestricted nonnegative row entries, and a universal affine tangent can beat this lower convex envelope. This does not assert optimality under additional arithmetic constraints.
