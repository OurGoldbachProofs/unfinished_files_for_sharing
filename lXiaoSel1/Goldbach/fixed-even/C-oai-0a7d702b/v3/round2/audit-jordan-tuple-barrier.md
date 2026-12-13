# Audit 97, item 4. A weighted subset and the damped tuple deficit

Non-author paper review by route_design, 12 December 2026. **PASS with the inherited hypotheses and the original scope.** The [reviewed note](jordan-tuple-barrier.md) has SHA-256 27f9cee26eb685587924906ffb461acdbafe70ba9cb7ddcb4d14ed94f64ddd3e. I matched the eight bindings of audit 97, the eight bindings of batch 52, and the six local evidence digests listed at the end of the note. The two minor scope clarifications for old tasks in §6 below leave the proof unchanged. This is a local review, without a proof build or a new audit of the external inputs.

For fixed $K$ and a finite prescribed set of moduli, §5 constructs one multiplier on actual primes. Its support misses the selected sums even paired with the whole ordinary prime set. The factor 2 is allowed on some surviving primes. Estimate (7) compares the change with respect to the ordinary sequence at the selected shifts. U3 and the two reflected estimates are inherited if supplied for the ordinary primes with the stated precision. The argument gives neither a miss for all primes nor an unconditional proof of any input on the ordinary sequence.

## 1. Weight and integer law

Use $N=2x$, $I=(x/2,x]$, $\Pi=x/(2\log x)$ and the original $S(N)$. For $k\ge3$ a squarefree integer with $k$ prime factors has at most two exponents at least $.44$, so the coefficient $m_b-1$ is nonnegative. For a fixed exponent floor $\eta>0$, fix the first $k-1$ primes, with product $r$. The last interval has length $x/(2r)$ and its prime count uses $\log(x/r)$, giving the factor $1/v_k$ after division by $\Pi$. The other prime sums are harmonic, the order count is $k!$, and repeated prime factors above $x^\eta$ contribute $O_k(x^{1-\eta})$ before normalization. Thin strips at fixed cutoffs have vanishing simplex mass. This checks the normalization and both endpoint conventions.

On squarefree inputs, selecting one factor with weight $\log p/\log(x/2)$ gives an upper bound for 1 after summation. Its prime-log sum costs $O(x/r)$ and the unselected factors give $H_x^{k-1}/(k-1)!$, with $H_x\ll_s1$. Thus the integer domination still works with an extra factor $k$. For a fixed layer with a small factor, select the largest instead and sum one of the other factors with the damping $s\log p/\log x$. The cost is $O_{k,s}(\eta+1/\log x)$ in normalized units, including the constant-factor enlargement of the interval used in §5.1.

The reflected small-factor estimate needs a genuine sieve input. [Jordan explicit §2](jordan-explicit.md) uses [Ford compact §2](ford-compact.md) with the positive product majorant. In this application take $B=400$, use $1-e^{-Bt}\le\min(2,Bt)$, and pay $K$ for the count. Only primes below $x^{.01}$ need enter that estimate, since the remaining factors cost at most $2^{100}$. In its small-prime sieve, once $\eta$ is fixed below $1/(100B)$ insert a forced prime $p<x^\eta$, whose harmonic contribution is $O(B\eta)$ after restoring its factor. The other selected divisor has size at most $x^{.30}$, so the rounding error there stays negligible. The same estimate applies to the rough model and to either true weight multiplied by at most 2. The constants may depend on $s,K$. This verifies the removal of the exponent floor after the scale limit.

In the ordered rectangle $(.05,.10)\times(.15,.23)$ the remaining exponent lies between $.67$ and $.80$. There are exactly two below $.44$ and the order cancels the factorial. The damped integral exceeds $.29628$ by the rational check below. In §2's first construction the prime side contains only products with least factor at most $x^\eta$ after trimming. Use $2\eta$ instead of $\eta$ in the small-factor bound to include equality. Choose it so the normalized upper limit, even with compensation, is below $.01$. The lower limit is therefore greater than $.28$. The first construction is for each fixed $K$ and can choose $\eta$ depending on $K$.

## 2. Parity and an independent tail certificate

At a fixed exponent floor, the ordinary rough-model simplex law in [the fourfold argument](../scout/mu-window.md) extends to this floor as detailed in [Jordan explicit](jordan-explicit.md). Hence the model's signed deficit on layer $k$ is $(-1)^{k+1}I_k$. The bound in §1 permits removing that floor. For $h(t)=(1-e^{-st})/t$ let $A=\sum_{k\ge0}(-1)^kh^{*k}/k!$. Its transform is $p/(p+s)$, so $A=\delta_0-se^{-st}\,dt$. Marking one factor produces $-h_{<b}*A$ and subtracting the unmarked part yields the full alternating $I_k$ sum at 1. The resulting positive value is
\[
 se^{-s}\left(1+\int_0^b(e^{st}-1)\,dt/t\right).
\]
Subtracting it in the deficit and removing layers one and two gives exactly (5). Indeed $I_1=-(1-e^{-s})$ and $I_2$ is minus the half-integral over $[b,1-b]$. The semiprime term decreases the lower bound. The integral cost is at most $\log(14/11)$ and the last alternating term at most $400e^{-224}$. The convolution series are absolutely locally convergent and the marked discontinuity is away from 1. The quick geometric estimate in §3 is below $.151649$.

For an independent calculation of (6), the inverse transform of $(1-s/(p+s))^{-z}$ away from zero has the $j$-term $P_j(z)s^j e^{-st}t^{j-1}/(j-1)!$. At $t=1$ this has the required factor $j$. Write $C(j,k)=[z^k]\prod_{r=0}^{j-1}(z+r)$. These unsigned Stirling numbers satisfy $C(j,k)=(j-1)C(j-1,k)+C(j-1,k-1)$. Instead of rounding each coefficient, use the exact total and alternating sums
\[
 \sum_k(k-1)C(j,k)=j!(H_j-1),\qquad
 \sum_k(-1)^k(k-1)C(j,k)=(j-2)!\quad(j\ge2).
\]
Here $H_j$ is the harmonic number. Apply $z\,d/dz-1$ at $1,-1$ to the rising factorial. The alternating sum for $j=1$ vanishes. Thus the even and odd sums are determined by the first 21 coefficients and two integers. For $J=1000$, the normalizing lower bound is the exponential series truncated at $J$ multiplied by $(J!)^2$. The omitted numerator uses $j(k-1)\le j(j-1)$ and successive ratio at most $s/J$ after the first omitted term. Its normalized cost is below $4\cdot10^{-134}$.

I ran both the original local certificate and the following independent integer recurrence. Their three columns agreed entry by entry in all seven rows. The output includes the strict upper bound $.541751$ for the integer tail at 16 and lower bounds $.33720,.72701,.75701$ for the model at depths 15, 17, 19 respectively. For larger $K$ subtracting only the omitted odd terms remains valid. For any nonnegative true or modified sequence, $(1-a_n)W(n)\le W(n)$ on the omitted layers, so the all-integer bound applies to a lower bound after truncation. It does not bound the absolute value of the omitted signed mass.

~~~python
from math import factorial
from fractions import Fraction as Q
s,J=400,1000
F=factorial(J); scale=F; power=1
partial=F*F; C=[1]+[0]*21; total=0
tails={K:[0,0] for K in range(15,22)}
for j in range(1,J+1):
 scale//=j; power*=s
 partial+=F*scale*power
 total=j*total+factorial(j-1)-(1 if j==1 else 0)
 # total_j = j! (H_j - 1), with total_1 = 0
 altsum=factorial(j-2) if j>=2 else 0
 for k in range(21,0,-1):
  C[k]=(j-1)*C[k]+C[k-1]
 C[0]=0
 for K in tails:
  for parity,z in enumerate([(total+altsum)//2,(total-altsum)//2]):
   z-=sum((k-1)*C[k] for k in range(2+parity,K+1,2))
   assert z>=0
   tails[K][parity]+=j*scale*scale*power*z
rest=Q(s*J*J*power*F,(J-s)*partial)
print('omitted',float(rest))
upper=[]
for K,(ev,od) in tails.items():
 bound=[Q(u,partial)+rest for u in [od,ev,ev+od]]
 print(K,[1+(b*10**6).__floor__() for b in bound],[float(b) for b in bound])
 upper.append(bound)
def series(r,n=10):return 2*sum(r**(2*i+1)/(2*i+1) for i in range(n))
r=Q(3,25)
logup=series(r)+2*r**21/(21*(1-r*r))
assert logup<Q(2412,10000)
lower=1-logup-Q(1,2**400)-Q(400,2**224)
assert lower>Q(75879,10**5)
print('lower',float(lower))
print('K 15/17/19',[float(lower-u[0]) for u in upper[::2]])
triple=(1-Q(1,2**20))**3*series(Q(1,3))*series(Q(4,19))
print('triple',float(triple))
sub=55*Q(462,100)**18/factorial(17)/(1-Q(462,100)**2/(18*19))
print('rough bound',float(sub))
assert sub<Q(152,1000) and triple>Q(29,100)
~~~

The series in the last lines is the positive expansion of $2\operatorname{atanh}(r)$ with its geometric remainder bound. The arguments $3/25,1/3,4/19$ give the logarithms of $14/11,2,23/15$.

## 3. Selection on a positive fraction of the candidate shifts

On the progression $12\mid N$, expanding $S$ gives a constant $4C_2$ and multiplicative coefficients $1/(\ell-2)$ for primes $\ell>3$. A squarefree divisor $d$ of this support divides a proportion $1/d+O(1/T)$ of the candidates, dominated by $O(1/d)$ even for $d\asymp T$. The corresponding Euler product converges, and the squared local factors change the nonconstant coefficient to $2/(\ell-2)+1/(\ell-2)^2$, also summable after division by $\ell$. The mean is $4C_2\prod_{\ell>3}(1+1/(\ell(\ell-2)))=3$, since the missing local factor of $C_2$ at 3 is $3/4$. The slowly varying positive weights $\Pi_N$ give the same mean by partial summation.

In (8), multiplication by $S(N)\Pi_N$ cancels both denominators on the prime side. At fixed $\eta$, every surviving $n$ is coprime to 12 and the parity factor is $(-1)^k$ for large $T$. For fixed $n$ the membership and lower-floor restrictions on $N$ are intervals. The marked count changes at most $K$ times and the positive factors of $J_s$ decrease as $N$ increases. Hence total variation of the product is $O_{s,K}(1)$. The fixed-progression prime log mass per unit length is $1/4$ for $p\equiv-n\bmod12$, while the shift grid has density $1/12$. Their ratio 3 matches the mean singular series. Partial summation gives error $O_A(T(\log T)^{-A})$ per fixed $n$, or $o(T^2/\log T)$ in total for large $A$. The small-factor region costs $O_{s,K}((\eta+1/\log T)T^2/\log T)$ by the enlarged integer bound in §1 above and the ordinary $O(T)$ log mass per fixed $n$. Sending $T$ to infinity before $\eta$ to zero proves (8).

For a threshold $t<D_K^*$, write $M$ for a common upper bound for the normalized integer mass. The weighted fraction above $t$ has lower limit at least $(D_K^*-t)/(M-t)>0$, without any lower bound for individual deficits. The bounded second moment removes large $S$ at an arbitrarily small weighted cost. Since $\Pi_N\asymp T/\log T$ on the candidates, this leaves a positive fraction in ordinary counting measure. This permits intersection with the negligible exceptional sets below. The construction does not presume that any of these candidates were already misses.

## 4. What the moving divisor estimate controls

Take $F_T(1)=1$. The rough Liouville factor is completely multiplicative, so a multiple $dm$ costs $F_T(d)F_T(m)$, regardless of common factors. For $U=2T/d\ge(2T)^\epsilon$ (the range with $\epsilon>1$ is vacuous), dropping rough squares costs $O(U/B_T)$. The identity $\mu\,1_{P^->B_T}=\mu*1_{P^+\le B_T}$ holds on prime powers. Through $\sqrt U$ one applies the uniform Davenport input in [the rough comparison audit §2.2](../scout/audit-unconditional-rough-parity.md) and pays the harmonic sum $O(\log B_T)$. Above $\sqrt U$ the Rankin factor is at most $\exp(-c_\epsilon(\log T)^{1/4})$ times a polynomial in $\log T$. The additive twist can be any real frequency throughout. This proves the saving in (9) with the crucial $T/d$ factor.

For the convolution with the prime log sequence $\theta$ cut off at $3T$, one has $\|\theta\|_2^2\ll T\log T$. Plancherel gives the claimed $\ell^2_N$ bound at every fixed twist. The interval transform is bounded pointwise by $\min(2T,\|\alpha\|^{-1})$, uniformly over endpoints. Take this majorant before the $N$ norm, then apply Minkowski and Cauchy. The $L^1$ cost is $O(\log T)$, and dividing the $\ell^2_N$ norm by $\sqrt{\#\mathcal N_T}$ leaves
\[
 \frac{T}{d}(\log T)^{-H+3/2}
\]
up to a uniform constant. The sum of $\tau(d)^C/d$ grows at most polynomially in $\log T$ by an Euler-product majorant. Increase $H$ before Markov to get $o(T)$ exceptional candidates at each fixed precision. Division by $S(N)$ is harmless. For the finitely many residue classes modulo $Q$, Fourier inversion uses the same bound at $d=1$ and the frequencies $h/Q$, with sign reversed when changing $p=N-n$. No large family of simultaneous maxima over unrelated frequencies has been taken.

For each stage $j$ choose $T$ sufficiently large with the exponents $1/j,j,j$ already fixed. Every fixed triple $\epsilon,A,C>0$ is eventually dominated by these choices since $x\asymp T$ and $x^{1-\epsilon}\le(2T)^{1-1/j}$ for large $j$. A predetermined finite set of small prime endpoints excludes $O_{N_{j-1}}(T/\log T)$ shifts. The positive fraction from §3 thus survives all restrictions and arbitrary growth of the next dyadic scale. This diagonalization gives (7) for the *change* along the selected sequence. It does not yield distribution of the ordinary prime sequence through level $1-\epsilon$.

## 5. The same support in all windows

The reflection of $(N_j/4,N_j/2]$ is exactly $[N_j/2,3N_j/4)$. Inside this block each prime endpoint of a representation has its other prime above $B_T$ and therefore gets multiplier zero. Outside it both ordinary endpoints are included in the deletion prescription. All changes of the exceptional kind for stage $j$ lie in $(10N_{j-1},N_j)$ by the finite exclusions and spacing. Later stages cannot reassign an earlier prospective position. The block is contained strictly inside its dyad with exterior gaps at least $.1T$ and $.275T$. Exterior compensation is performed after the supports are fixed, never on a prospective block. Hence it cannot change (7), (8) at the selected shifts, or the absence of a representation in $\mathcal A+\mathbb P$.

For the first construction, at a test interval of length $h$ the chosen sieve radius is well below $x_j^\eta$ whenever the extra deletion intersects the interval. For the strong construction, use prime roots up to $z^{1/12}$, and the second root only up to $V=\min(z^{1/12},B_T)$ with $z=h^{.01}$. The independent Euler weights have expected log divisor at most $(1/6+o(1))\log z$, so truncating at $z$ keeps a fixed fraction. At a coincidence $\ell\mid N_j$ the loss is at most $(\ell-1)/(\ell-2)$ relative to the two-root product. The bounded $S(N_j)$ pays these factors. The rounding and small-endpoint costs $O(z^6+z)$ are negligible, using [the half-gap square, §3](../../../C-half-gap.zh.md). Since $h\ll T$ inside a prospective block, $\log V\gg(\log h)^{3/4}$ for $h\ge3$. Outside, the ordinary two-prime endpoint bound is $O(h/\log^2h)$ even if the target is much larger than the test interval. Spacing ensures at most one stage in any $[U,4U]$. These arguments give (3) and (10), with the small exterior compensations kept separate.

For fixed $Q$, every exterior cell has length $\asymp Y/\log^4Y$. Its reduced-class log mass is asymptotic to its length divided by $\varphi(Q)$, by taking a sufficiently large log saving in the fixed-modulus prime number theorem. Ordinary endpoint loss in the full cell is $O(Y/\log^5Y)$, so the survivor ratio lies in $[1,1+O_Q(1/\log Y)]$. Partial cells have the same absolute discrepancy bound by positivity on the entire cell. Inside the prospective block use the finite-frequency maximal control from §4. Choose the first stage sufficiently far out to leave the primes dividing $Q$ unchanged and keep the ratios below 2. Summing over dyads gives the stated prefix discrepancy also for divisors of $Q$. The first construction uses the [ordinary compensation](../../../C-same-set.zh.md) throughout, allowing its constant to depend on $\eta$.

For U3, an exceptional prime among $d,m-d,m+d$ has $O(H/\log^{1+\beta}X)$ choices in the corresponding interval. Once fixed, the two remaining prime forms cost $O(H/\log^2 X)$ by the two-root upper sieve, since only the fixed prime can cause an odd collision. The $\ell^1$ row change is $O(H^2/\log^\beta X)$ after the three log weights. The original row supremum is $O(H(\log\log X)^C)$ and the weighted version is at most eight times this. Multiplying yields $o(H^3)$ for the squared change, uniformly in the window. Small compensation gives the same conclusion via the pointwise relative bound. Thus the ordinary U3 premise transfers with the original local product, despite missing every chosen center.

For the reflected tests, the dyadic sum of absolute multiplier changes is $\ll N/\log^{1+\beta}N$. Absolute kernels bounded by one inherit this bound for every interval, residue and square-divisor restriction. Against $\Omega(m)^h$, Hölder with exponents $4/3,4$ gives (12) since $m\mid N-p$ and the prime-power expansion of the $4h$-th moment costs $O_h(N(1+\log\log N)^{4h})$. At $\beta=3/4$ the saving over prime counting is $3(1+\beta)/4-1=5/16$ before iterated logarithms. These are absolute perturbation bounds. Transferring the exact terminal constant uses the extra slack of [the Blue review](../../../C-blue-slack-review.zh.md) with its original dependencies, including the cited GRH input. A terminal inequality alone would give at most the $1+o(1)$ comparison described in the manuscript.

## 6. What distinguishes the two sequences

The product on the three-factor rectangle automatically has third exponent in $(.665,.81)$ for large $x$. Its three factors exceed $B_T$ and its parity is odd, so the strong model has zero reflected weight. The rough model has the integer simplex mass on this rectangle, including all permutations. Its undamped mass is at least the damped lower bound in §1. The two remaining prime ranges are disjoint, so their product has at most one factorization with that assigned order. The resulting two coefficients are bounded by one. The exponent interval $(.05,.10)$ lies inside $(\epsilon,.1515-\epsilon)$ for the small fixed $\epsilon$ of [the Möbius criterion (3)](../scout/mu-window.md). The discrepancy is negative and has magnitude at least $(.29+o(1))\Pi$. This is a concrete direction that (7) leaves uncontrolled.

I compared the pertinent statements in the 80-item local inventory. Items 35 and 57 give the multiplicative factor identity and the stopped expansion. For item 35 take ordinary prime divisors and Möbius weights, defining the power function at zero by zero for complete multiplicativity. Item 36 requires separate positive sieve inputs. Item 41 controls a squared divisor weight under its own support conditions. The simpler example in §7 of the note follows directly from (7), by grouping each pair $p,d$ under $[p,d]$ with multiplicity at most $\tau([p,d])^2$. The modulus support is $x^{b+\delta}$, with $b+\delta<1$ fixed. Filtering afterward by the number of prime factors or a prime cofactor would need another estimate. The [two-slope theorem](pair-dispersion-weight.md) explicitly uses an opened product and one centered divisor test. It cannot take two arbitrary prime indicators. Neither items 12, 16, 42, 69, 70 nor the Hecke-dependent tools 79–80 contain the missing prime distribution statement.

Two wording clarifications are helpful.

* Item 56 uses an invariant $H$ and a divided extraction weight. With empty forbidden set, $G$ the small primes and $H=1$, the **raw** extraction count is $m_b$, whereas the sum of the divided weights on a squarefree input with $m_b>0$ is 1. Put $J_s$ in the external weight. To recover the raw count with the normalized formula, put $m_b$ there too.
* Item 73 specifically requires the upper estimates on all positive superlevel subsets of $y=(H-G)_+$ within each row. Control on arbitrary subsets suffices but is stronger. Item 61 gives the convolution grouping for one separated box. The improvement from factorial multiplicity to 1 here uses disjoint prime ranges in addition. Neither observation gives a lower mass at the missing rectangle.

The distinction survives even though the modified weights are fixed once on ordinary primes. Arithmetic functions of the complementary factors still use the ordinary primes. Estimates whose force depends on all ordinary prime weights, on a chosen cofactor set or on targets away from the selected sequence require their own justification. The demonstrated obstruction applies precisely to transfers stable under these changes.
