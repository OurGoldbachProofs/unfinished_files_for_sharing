# Independent review of the progression estimate for a narrow convolution

12 December 2026. Non-author reviewer Astra (lean_check) for audit 36. All three frozen hashes matched. The reviewed [progression calculation](c23-progression.md) has SHA-256 1883e2a7ab153712310c07e1adf0b1ceed851f594a430d6e00d42f339bd8a3e4. I use [C2 §§2–4](c2.md) and [the strip transfer](c3-strip.md) as inputs under global primitive Dirichlet GRH including RH.

**Verdict.** Equations (1)–(6) survive the checks below. In (4) the scalar error is the truncated main multiplier **minus** the full one. A short interior test in §5 requires a fixed relative margin $\delta>0$ from the edges, and the constants for recovering the central count from that test can depend on $\delta$. The separate direct exception bound (2) admits absolute window and count constants. Neither bound propagates a single exceptional even number. The convolution acts on the section with its original $N$-dependent phase.

## 1. Operator norms and the translated error

Use the full index progression when making blocks and only then restrict the outputs to even $N$. A block of $n$ terms has step $D'=kD$, modulus variable $M=kN$, $X=4kY$ and $D'n\le X/4$. Thus the C2 bound on the residual against a dual polynomial applies with this same $X$ throughout. Constants need to be uniform over $k\ge1$ because §4 sums the results. I kept $L_k=\log(8kY)$ and $\kappa_k$ explicit.

For $C(t)=\sum_{|j|\le T}c_j e(jt)$ with $1\le T\le J_n$, Parseval for the sum of $F_j$ has the weight $\Lambda(m)^2 e^{-2m/X}|C(m/X)|^2$. In one period of length $X$ use $O(T)$ pieces of length $U\asymp X/T\gg X^{3/4}$. The one-root Selberg square gives $O(U/\log U)$ primes in each such piece, uniformly in the starting point. Indeed its denominator dominates the squarefree harmonic sum up to $U^{1/12}$, and even the coarse rounding bound $O(U^{1/2})$ plus the small primes fits. Before $XL_k^2$, the total proper-power weight is $O(\sqrt X L_k^4)\ll U L_k$. This proves the local squared-weight bound $O(U L_k)$. The sum of squared suprema of $C$ in a period is at most a constant times $T\|C\|_2^2+\|C\|_2\|C'\|_2\ll T\|c\|_2^2$. Geometric decay over periods and the trivial supremum after truncation give $O(XL_k\|c\|_2^2)$.

Write $P=P_{\rm arc}$ and $R=R_{\rm arc}$ in this section. The shifted unions for distinct rational centers remain disjoint since
\[
 \frac{D'}X(2J_n\sqrt n+2J_n^3)=O(n^{-1/4}) .
\]
At each center $|j|/X\le w_q/16$. Inside $|\beta|\le w_q/2$ the simultaneous translated profiles are unrestricted. Plancherel for the one-sided exponential gives the bound $X\int_0^\infty e^{-2t}|C(t)|^2dt\ll X\|c\|_2^2$ on this part. Outside it each active translated profile has modulus $O(1/|\beta|)$, so the cost is $O(T\|c\|_2^2/w_q)\ll X\|c\|_2^2$ since $Tq\le J_n^2$. The squared rational coefficients sum to at most $\sum_{d\le D'J_n}1/\varphi(d)\ll L_k$. This verifies (3) without a factor equal to the number of modes.

For either translated family in (3), Cauchy against $R(\alpha)e(-M_{\rm start}\alpha)V(D'\alpha)$ and C2 (4) give operator norm
\[
 \ll (\kappa_{D'}X\sqrt n\,L_k^2)^{1/2}(XL_k)^{1/2}
 =\sqrt{\kappa_{D'}}X n^{1/4}L_k^{3/2}.
\]
The second translation requires changing variables $\beta=\alpha+j/X$ in the Fourier coefficient. In full,
\[
 \widehat{FF_j-PP_j}(M)=\widehat{RF_j}(M)+
 e(jM/X)\widehat{RP_{-j}}(M).
\]
Both the plus sign and the dependence of this phase on the output are essential. For a block operator $A$ at the norm just proved, with $A_b$ its row, the vector of $A_b c_b$ is $Ac_1+\sum_{r<n}1_{b>r}A(c_{r+1}-c_r)$. Output restrictions are contractions. This proves the variation cost without assuming a general estimate for arbitrary varying rows.

Let $\mathcal M_{J_n}(M)$ be the two-factor Ramanujan multiplier in C2 §4 before completion, with its complete factor at primes dividing $D'$. The sign convention required by (4) is
\[
 T_M^{\rm err}=\mathcal M_{J_n}(M)-\mathfrak S(M).
\]
C2 (7) gives block norm $\ll\kappa_{D'}n^{1/4}L_k^{3/2}$ for this scalar. The overlap extension in C2 (6) is performed after grouping all numerators at a denominator and costs $O(X\log(2L_k)/J_n)$. Removing the nonunit powers costs $O(L_k^4)$ before dividing by $Me^{-M/X}\asymp X$. Only the scalar error multiplies the common interval transform $\int_0^1e(jwr)dr$. The other two errors in (4) require absolute summation.

## 2. Window estimates and block count

The [moving window](c3-moving.md) obeys the asserted derivative bounds. In the defining Fourier integral a spatial logarithmic derivative inserts a power of the Fourier variable, and a $B_N$ derivative adds $e^{-B_N}\cosh(2t)$. At height $\pm .77$ the real decay factor still has positive coefficient $\cos(1.54)$. The derivative of the exponential weight, including the version with the parameter insertion, has bounded absolute integral with any fixed factor $(1+|t|/B)^m$ by the substitution $e^{2|t|-B_N}$. One integration by parts therefore costs $O_m(B^m)$ with a $t^m$ insertion, compared with $O_m(B^{m+1})$ before integration by parts. Squaring and dividing by the normalizer $\asymp B$ gives the centered inverse-square envelope. Away from the center one gains the powers $x^{1.04},x^{-2.04}$ from $x^{-1/2}x^{\pm 1.54}$, with the sign chosen for the corresponding tail.

For $1/4\le v\le2$ this gives $\|\partial_r^m\psi_{N,v}\|_1\ll B^m R_B(v)$ for $m=0,1,2$. The middle parts use the convolution of two inverse-square profiles. Near zero the second derivative of a window costs $O(Bx^{-.96})$, integrable even after bounding the other window by $O(B)$. This explains why the extra one in $R_B$ suffices. The same zeroth and first estimates hold with one $B_N$ derivative. The function and its first derivative vanish at both endpoints, allowing two integrations by parts after the zero extension.

The periodic test has Fourier coefficients $c_j=w\int_0^1\psi_{N,v}(r)e(-jwr)dr$, where $w=N/(4Y)\in[1/4,1/2]$. Testing at $wr$ produces the required positive phase. Since $dB_N/dw=1/(w\log N)$, the derivative estimate from one integration by parts gives
\[
 |c_j|\ll R_B(v)\min(1,B^2/(1+|j|)^2),\qquad
 |c_j'|+|(e(jw)c_j)'|\ll R_B(v)\min(1+|j|,B).
\]
In a group of scale $T$, the $P_T=\lceil1+TDH/Y\rceil$ blocks have $n\asymp H/P_T$. Through the first group reaching $B^2$, one has $T\ll B^2$ and $n\gg L^5/B^2$, hence $T\le J_n$ for large $Y$. The variation in $w$ per block is $O(1/T)$. Combining the initial vector norm with the integral of its derivative costs $O(\sqrt T R_B(v)\min(1,B/T))$ for either family, including the modulated one.

Adding the **squares** of the block norms replaces $n^{1/4}$ by $H^{1/4}P_T^{1/4}$ in the norm estimate. In this paragraph $P=1+BDH/Y$ again. Since $P_T\ll P\max(1,T/B)$, the group factors for $T\ge B$ are bounded by $C P^{1/4}\sqrt B(T/B)^{-1/4}$. They are summable on the dyadic scales. For the common scalar the first group costs only $O(R_B(v))$. Indeed its coefficient is $w^{-1}$ times the interval integral of the Fourier partial sum over $[0,w]$. Interval integrals of the Dirichlet kernel are uniformly bounded by splitting $\sum_{j\le T}\sin(2\pi jt)/j$ at $1/\|t\|$ and applying summation by parts beyond. The later groups cost $O(R_B(v)B/T)$ or less by the individual interval transforms. Thus their total is $O(\kappa_{kD}H^{1/4}P^{1/4}L_k^{3/2}R_B(v))$ before normalizing by $\kappa_N$.

The absolute errors in (4), even with a factor $B^2$ per group, cost
\[
 \ll B^2R_B(v)\left(H^{1/4}P_T^{1/4}\log(2L_k)+\sqrt H\, L_k^4/X\right).
\]
The $O(\log B)$ groups and $P_T^{1/4}\ll B^{1/2}$ fit within the available $L_k^{3/2}$ since $L_k\ge L$ and $H\le Y$. For all the main costs use $\kappa_{kD}\le\kappa_k\kappa_D$, $\kappa_N\ge\kappa_{g_0}$ and $\kappa_D\ll B$. In particular the scalar cost with $\kappa_{kD}$ is absorbed by the stated $\kappa_k\sqrt{\kappa_D B}$.

## 3. High frequencies and uniform summability in the multiple

In the middle range the sum of the coefficient envelopes above the last low group is $O(R_B(v))$. Up to $J_H$ use C2 (8) on each mode of the full progression. Beyond $J_H$ the envelope sum is $O(B^2R_B(v)/J_H)$. The normalized total variation is $O(\kappa_k)$ by [the direct local sieve](c3-direct.md), and $\sqrt H/J_H\ll H^{1/4}$. The additive mass from changing the unit condition from modulo $kN$ to modulo $N$ is $O(L_k^4/(kN))$. Each extra supported atom has a coordinate equal to a prime power of a prime dividing $kN$. Multiplication by the $O(B^2)$ supremum is harmless. Here $1/(kN\kappa_N)=\varphi(N)/(kN^2)$ is the exact scaling between the measures.

For $v<1/4$ both arguments are small. Differentiating through order two gives integrable endpoint powers and $L^1$ norms $O(B^{m-2}v^{3.08})$ for $m=0,1,2$. This supplies $O(v^3)$ for the coefficient sum and $O(v^3/J_H)$ for its tail.

For $v>2$ split according to the argument at least $v/2$. In $\partial_r^m\psi$, if $i$ derivatives hit that argument the remaining $m-i$ derivatives have window $L^1$ norm $O(B^{m-i})$. Changing variable to $x=vr$ gives an upper bound $O(B^{m-1}v^{m-i-2.04})$. This yields the three stated norms. Splitting the minimum of the zeroth and second Fourier estimates at $Bv$ gives coefficient sum $O(v^{-1.04})$. Direct use of the second derivative for the tail would lose a power of $v$.

For the repair, the square of the Fejér kernel of order $\lfloor J_H/2\rfloor$ divided by its integral has degree at most $J_H$, multipliers of modulus at most one and first absolute moment $O(1/J_H)$. The last claim follows by integrating the bound $O(J_H/(1+J_H\|s\|)^4)$. Write $\lambda$ for the positive-plus-model measure after normalization and pushforward, and $\Phi$ for the periodic test. The local sieve before absorbing its remainder gives $\lambda(I)\ll\kappa_k(|I|+(kY)^{-1/2}L_k^3)$ on any arc, using $w\ge1/4$. Integrating $\Phi'$ along the shorter translated arcs and reversing the order gives
\[
 \int |\Phi(t+s)-\Phi(t)|d\lambda(t)
 \ll \kappa_k\|\Phi'\|_1(\|s\|+(kY)^{-1/2}L_k^3).
\]
Here $(kY)^{-1/2}L_k^3\ll1/J_H$ uniformly for every $k\ge1$, by monotonicity for large $Y$ and $H\le Y$. The resulting per-term smoothing error is $O(\kappa_k v^{-1.04}/J_H)$. C2 (8) handles the remaining polynomial. The prefactor $\sqrt{\kappa_D B}/\kappa_{g_0}$ is bounded below by an absolute positive constant. This proves (5) with no hidden $k$-dependent constant.

## 4. Transfer, time dyads and exceptional sets

The phase inside $K_h*(N^{\alpha_N+i\cdot} f_N)$ is required for the time identity. The kernel has multiplier $\chi(\tau/h)$ and bounded $L^1$ norm. For $|\tau|\le h\le(\log Y)/4$, both scales lie in $[N^{3/4}/2,N^{5/4}]$. Extending the subtraction in [the earlier strip review §1](audit-c3-strip-transfer.md) to this range costs $O(N^{-3/8+o(1)})$ in each of the imprimitive and principal errors. The shifted conductor-one error is $O(N^{-11/16+o(1)})$. The two principal contributions of possible size $N^{1/4}$ still cancel exactly. The discarded conductors on the original lines cost $L^{-3+o(1)}$ uniformly since both $X_j^{1/\log N}$ and $e^{\alpha_N\tau}$ are bounded. Hard truncation costs $O(L^{-50+4+\pi+o(1)})$ in frequency $L^1$. Thus the uniform discrepancy is $O(hL^{-3+o(1)})$, allowing a common $O(L^{-2+o(1)})$ floor.

At $s=e^{-\tau}$ and $s\asymp U\ge1/2$, the normalized cost in (5) has nonconcentrated part $O(U)$. The upper tail $k\gg U$ is summable by $2^{-.04m}(1+m)^{3/2}$ on the $m$th dyad above $U$, since $U\ll Y^{1/4}$. For each dilation $j=1,2$ the remaining cost is bounded by $CB\sum_{k\asymp U}\kappa_k d_k(s)$ with $d_k=(1+(B/U)^2(s-jk)^2)^{-1}$. Weighted Cauchy gives squared integral
\[
 \ll B^2(1+U/B)\sum_{k\asymp U}\kappa_k^2/B
 \ll BU+U^2 .
\]
This uses the squarefree divisor expansion for the mean square of $\kappa_k$. The range $s<1/2$ costs $O(s^{1.04})$ in norm. On successive negative-time dyads descending from $K=e^h$, the flat cutoff squared contributes $O_{A,\chi}((1+m)^A/(1+h)^A)$ on dyad $m$. Geometric summation and Plancherel give $\mathcal E(BK+K^2)/(1+h)^A$ in the full squared integral. The bounded-time contribution $O(\mathcal E B)$ fits by increasing the fixed constant. Divide by $B$ and use $(|S|-\eta_Y)_+\le |V|$ for (1). On an interval of length $s_0$ with RMS above $t\ge2\eta_Y$, the positive-part function has norm at least $t\sqrt{s_0}/2$ there. This proves the exceptional bound with factor $4B/(s_0t^2)$ even for separately selected intervals in the measured band.

For (2), put $M=kN$, $a_{N,k}=\mathfrak S(M)/\kappa_N\asymp\kappa_M/\kappa_N$. The model at $v=1$ is asymptotic to $2a_{N,k}B/(3\pi)$. Outside $|r-1/2|\le C/B$ the local sieve and the squared profile give $O(a_{N,k} B/C^3)$ for large $C$. Proper powers cost $O(B^2 M^{-1/2}L_k^3)$. Inside the window, fewer than $c M\kappa_M/(B\log^2 M)$ ordered prime pairs contribute at most $O(c\,a_{N,k}B)$ by the supremum bound. Choose absolute $C$ large and $c$ small. Failure then forces $|A_{N,k}(1)|\gg a_{N,k}B$. Since $a_{N,k}\gg1$, squaring (5) bounds the failure count by
\[
 O\!\left(\mathcal E\,\kappa_k^2 (L_k/L)^3\right)=O_k(\mathcal E)
\]
for fixed $k$. This proof of (2) incurs no spectral $K$ factor.

## 5. Scope of the strip implication and parameters

For $h\to\infty$, on a compact right substrip of $1<\sigma<1.04$ the omitted part of the time integral is $O(e^{-\eta h})$ by the two absolute bounds at $\sigma\pm2\eta$. The top error is $o(B^{-3})$. To force a nonzero direct coefficient from few central pairs, fix $\delta>0$ and restrict centers to $|u|\le(2-\delta)B_N$. The model has magnitude at least $(\delta^2/4+o(1))a_{N,k}$. For $1/4\le v\le2$ and $r\in[1/8,7/8]$ the two inverse-square profiles in $v$ have centers separated by $\gg|r-1/2|$. Their integrated product with the bounded radial power costs $O(B/(1+B^2(r-1/2)^2))$ by splitting at the farther center. For the remaining $r$ in this $v$ range one argument stays $\le1/4$, giving $O(1/B)$ after integrating the other window. The outer $v$ ranges cost $O(a_{N,k}/B)$ after integration against the positive measure by direct (5). Thus the radial cost outside the central $r$ window is $O(a_{N,k}/C+a_{N,k}/B)$ and the inside cost under the small-count hypothesis is $O(c\,a_{N,k})$ plus the power error. Here the choices of $C,c$ may depend on $\delta$, unlike the independent test at $v=1$.

The compactness and strip argument in [the transfer review §§5–6](audit-c3-strip-transfer.md) now applies with any fixed nonvanishing coefficient. In the limit use the least nonzero index and factor out its inverse power before going to positive real infinity. This proves nonidentity even if the first coefficient is zero. The lower boundary is uniformly bounded and the top mass $.01/(1.02-\alpha_N)$ is bounded below. Integrate over unit segments of centers and remove a margin $C_0\log B$ at the ends of the test interval to absorb the exponential tails against the $O(B)$ upper log. Jensen on the remaining normalized kernel gives a positive squared-mean lower bound, since the floor contributes $O(B^{-6})$. This uses a sufficiently large fixed multiple of $\log B$ for the interval length. For intervals of length $\gg B$ inside the full band, one can first pass to a comparable subinterval with fixed relative margin. For short intervals the interior hypothesis should be stated with a fixed $\delta$ explicitly. The same upper-edge comparison to the weighted clipped logarithm gives $8-4\theta$ on misses after taking the liminf first, then letting $\delta\downarrow0$.

Condition (6) is sufficient for a vanishing fraction by choosing $t\downarrow0$ slowly enough and $t\ge2\eta_Y$. With bounded $D$ and $DH\ll Y/B$, writing $Z=H/(L^6 B^2)\to\infty$ gives $\mathcal E/H\ll Z^{-1/2}$, and $K=\min(B,Z^{1/4})$ works. In the general range $H\ge L^{6+\epsilon}$ the proposed $K=H^{1/4}/L^{3/2}$ gives $h\gg_\epsilon B$ and pre-cutoff cost at most $O(B^{5/2}L^{-\epsilon/4}+B^{3/2})$. If $H\ge Y^\epsilon$, the choice $K=H^{1/4}$ gives $h\gg_\epsilon L$ and the stated $A>4$ is ample. The denominator here is $H$. A progression with no even terms has no relative conclusion among evens. There is no pointwise unsmoothing step and no bound ruling out one specified exceptional modulus.

Signed by Astra. Paper review only. No Lean execution or external submission.
