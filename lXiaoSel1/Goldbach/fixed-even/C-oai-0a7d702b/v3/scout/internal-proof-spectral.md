# What the internal proofs give at one even integer

Local paper review for batch 58, 12 December 2026. The six fixed input digests matched. Source anchors below are relative to NumberTheory in the local checkout of `openai/math@0a7d702ba75db81ba09de7600adeefcd637588c1`. I use ER for `ExtendedRiemannHypothesis/`, P for its `Primes/` and Z for `Ostmann/ZeroDensity/`. References to statements on the community board use the frozen local copy.

**Decision.** The useful transfer is a fixed, compact, central test obtained from the Ostmann contour argument. Even without assuming zeros on the critical line, all strip zeros up to height $(256\log N)^2$ suffice on paper with normalized error $O(N^{-1/2}\log^2 N)$. Reaching that height uses a derivative estimate below in addition to the source. No bound reviewed forces a deficit in the odd moment. Single-modulus Kloosterman estimates fall short of [the mixed-cusp estimate](../round2/mixed-cusp.md). The fixed-field Gaussian formula and an all-moduli prime estimate have different uniformity. The direct radical test accepts every prime-supported squarefree summand in [the staged statistic](../round2/jordan-staged.md), including the unwanted rows.

## 1. A usable fixed test for the odd moment

Let $N>2$ be even, $X=2N/3$, $L=\log N$, $s$ the real smooth transition from 0 to 1 on $[0,1]$. Put
\[
 w(t)=s(8t-5)-s(8t-6),\qquad W(u)=w(3u/2),\qquad
 F(z)=\int_0^\infty w(t)t^{z-1}\,dt .
\]
The two definitions are exactly the composition in `Ostmann/Construction/SmoothLogCellProfile.lean:13–14,23–38` and `SmoothPrimeMeanTest.lean:12–46` in that directory. Thus $0\le W\le1$, $W(1/2)=1$, and $W$ vanishes off $[5/12,7/12]$. The reflection $s(1-x)=1-s(x)$ gives $W(1-u)=W(u)$, also see `../Analysis/AffineBernstein/SmoothPositivePart.lean:13–21`.

For each odd character $\chi\bmod N$ let $\chi_*$ denote its primitive inducer of conductor $d$. Its parity is unchanged, so $d>1$ and $\chi_*$ is nonprincipal. Set
\[
\begin{aligned}
 A_\chi&= N^{-1/2}\sum_m\Lambda(m)\chi(m)W(m/N),\\
 Z_\chi(T)&=N^{-1/2}\sum_{\substack{0<\Re\rho<1,\ |\Im\rho|\le T\\ L(\rho,\chi_*)=0}}
                      X^\rho F(\rho),\\
 D_N&=N^{-1}\sum_{(m,N)=1}\Lambda(m)^2 W(m/N)^2,\qquad
 \|B\|_-^2=\frac2{\varphi(N)}\sum_{\chi(-1)=-1}|B_\chi|^2 .
\end{aligned}
\]
The zeros are repeated with analytic multiplicity. In particular $\rho=1/2$ is included. With $T=(256L)^2$, the paper consequence of the indicated inputs is
\[
 D_N-\|Z(T)\|_-^2=
 \frac1N \sum_{\substack{p+p'=N\\p,p'\ {\rm prime}}}
 (\log p)(\log p')W(p/N)W(p'/N)
       +O(N^{-1/2}L^2).                                             \tag{1}
\]
The same holds at $T=N^{1/7}$ using only the source's eighth-order Mellin decay. Under local GRH one can replace that latter power by $1/14$. A lower bound $D_N-\|Z(T)\|_-^2\ge N^{-.49}$ for every sufficiently large even $N$ would yield $\gg N^{.51}/L^2$ ordered pairs. This lower bound is open.

### 1.1 Actual proof inputs

* Z `PublishedComplexZeroDensity.lean:26–42` requires positive modulus, primitivity and nontriviality. An abstract enumeration there alone need not be complete. Z `CharacterZeroCopies.lean:17–20,31–66` uses one label for each integer from 0 to analytic order minus 1. `Ostmann/Characters/CharacterFaithfulEnumeration.lean:14–48` produces the required bijection from countability and infinitude. This fills the argument $e$ of Z `SmoothActualExplicitFormula.lean:13–34`.
* Z `SmoothContourLimit.lean:14–44` takes rectangles from $-1/2$ to 2 along selected heights, using the horizontal limits and convergence of the finite zero sums. Z `SmoothExplicitIdentity.lean:14–42` divides out the contour factor, with the residue sum **added** to the prime sum. Z `SmoothLeftContourBound.lean:34–60` bounds the remaining line uniformly. With the definitions in Z `PublishedSmoothExplicitFormula.lean:23–31`, the resulting unnormalized inequality, for every primitive nonprincipal $\psi\bmod d$ and every $X\ge2$, is
\[
 \left|\sum_m\Lambda(m)\psi(m)w(m/X)+
 \sum_\rho X^\rho F(\rho)+1_{\psi(-1)=1}F(0)\right|
      \le E X^{-1/2}\log(2d).
\]
The $F(0)$ term is absent for odd characters. It is unrelated to the critical-line term at ordinate zero.
* Z `CharacterFullZeroCount.lean:12–42` splits at $\Re z=1/2$ and reflects the left part to the inverse character. For $U\ge0$ the multiplicity sum is at most $32(U+1)\log(d(U+2))/\log(14/13)$. The finite bounded-height sets are supplied by the enumeration. This is the individual estimate before the $Q^2$ family summation in Z `SmoothZeroCountFamily.lean:13–35`.
* Z `SmoothMellinBounds.lean:12–26,61–87` supplies the shifted product at any integer order $j$ and the bound by four times the sup norm of the $j$-th derivative. The stated eighth-order specialization yields $\ll (1+|\Im z|)^{-8}$ in the strip. With dyadic zero counting the normalized tail is $\ll N^{1/2}T^{-7}\log(2NT)$ for $T\ge1$, or $\ll T^{-7}\log(2NT)$ with local GRH. Both advertised power choices cost $O(N^{-1/2}L)$.

### 1.2 Paper sharpening of the height for this particular test

Use the standard formula $s(x)=g(x)/(g(x)+g(1-x))$ with $g(x)=e^{-1/x}$ for $x>0$ and zero otherwise. This formula is also visible in the local Mathlib comparison copy described in §5. I give the bound independently so the additional analytic input is explicit.

For $0<x\le1/8$, on $|z-x|\le x/2$ one has $\Re(1/z)\ge 2/(3x)$ by inversion of the disk and $|1/(1-z)|\le16/13$. Hence the holomorphic quotient of the two exponential expressions is bounded by $4e^{-2/(3x)}$ there, since $e^{-16/13}-e^{-16/3}>1/4$. Cauchy's estimate gives $4j!(2/x)^j e^{-2/(3x)}\le4\cdot3^j(j!)^2$. Use reflection near 1. For $1/8\le x\le7/8$ take radius $1/512$. Both reciprocal imaginary parts are at most $512/63^2<.13$ in absolute value. The denominator has real part at least $\cos(.13)$ times the sum of the moduli. Thus the quotient is bounded by 2. With smoothness at 0 and 1 this proves
\[
 \|s^{(j)}\|_\infty\le4\cdot512^j(j!)^2,\qquad
 \|w^{(j)}\|_\infty\le8\cdot4096^j(j!)^2 .
\]
The source's shifted product or $j$ integrations by parts give $|F(\sigma+i t)|\le32(4096j^2/|t|)^j$ for $0\le\sigma\le1$ and $j\ge1$. Choose $j=\lfloor\sqrt{|t|}/128\rfloor$, using the direct integral for $j=0$. Thus
\[
 |F(\sigma+i t)|\le128 e^{-c_0\sqrt{|t|}},\qquad c_0=(\log4)/128.
\]
On $|\Im\rho|>T$ take out $e^{-c_0\sqrt T/2}$ and sum the other half by the individual count on unit shells. The normalized tail is $\ll \sqrt N\log(2d)e^{-c_0\sqrt T/2}$ without GRH. At $\sqrt T=256L$ the exponential is $N^{-\log4}$, which suffices. Under local GRH the factor $\sqrt N$ disappears. In that case $T=[256(A+2)\log L]^2$ for fixed $A>0$ suffices for $O_A(L^{-A})$ accuracy **in the squared mean**, by the norm argument below. This last accuracy alone need not resolve a deficit of size $N^{-.49}$.

### 1.3 Orthogonality, imprimitive terms and the exact missing sign

For each prime dividing $N$, at most one of its powers lies in the interval of relative width $7/5<2$. Consequently replacing $\chi_*$ by $\chi$ costs at most $\sum_{p\mid N}\log p\le L$ before normalization. Combining with the contour error and the stated heights gives $\max_{\chi\ {\rm odd}}|A_\chi+Z_\chi(T)|\ll N^{-1/2}L$ for the choices in (1). Under local GRH the zeros agree with the strip zeros of the imprimitive function, since the extra Euler factors have no zeros at positive real part. Then each summand equals $N^{i\gamma}W^*(1/2+i\gamma)$ using $W^*(z)=(2/3)^z F(z)$.

`DirichletL/Mellin/LogProfiles.lean:173–175,187–215,249–253` gives multiplicative orthogonality and complete Plancherel on the units of a finite commutative ring. Apply it to $\mathbb Z/N\mathbb Z$ and insert $1-\chi(-1)$. Support forces $m\equiv n$ to be equality and $m\equiv -n$ to mean $m+n=N$. This yields
\[
 D_N-\|A\|_-^2=N^{-1}\!\sum_{m+n=N,\ (mn,N)=1}
                \Lambda(m)\Lambda(n)W(m/N)W(n/N)\ge0 .
\]
Chebyshev gives $D_N\ll L$. By Cauchy the difference of squared norms is $\le(2\sqrt{D_N}+\|A+Z\|_-)\|A+Z\|_-$, hence $O(N^{-1/2}L^{3/2})$. Z `SmoothPrimePowerRemoval.lean:25–56` gives the supported sum and a $2\sqrt X\log X$ bound for nonprime Mangoldt mass with bounded coefficients. Remove powers **after** orthogonality, costing $O(N^{-1/2}L^2)$ by the other factor's maximum. Any prime pair not coprime to $N$ has $p=p'=N/2$ and costs at most $L^2/N$. This proves (1).

In the archived `alpoge-li-liu-fixed-smooth-` family the exact window is $W_b(u)=s(16u-6)s(10-16u)$, and the statements start at $625001627654$. On the left half $W=s(12u-5)\le s(16u-6)$ on its support and the second board factor equals one. Reflect for the right half. Hence $W\le W_b$, and the exact arithmetic deficit for $W_b$ dominates the one for $W$. A fixed margin above $1/32$ in (1) would imply the board's arithmetic floor eventually. The shrinking target here does not supply that fixed constant or the finite initial range. The board's height-cutoff problem omits the central zeros and asks for a separate $5/32$ gap. Its proved prime-zero transfer has a $1/32$ tolerance. None of these tolerances is interchangeable with (1).

### 1.4 Negative controls for cancellation

`LogProfiles.lean:257–259,284–322` changes to a finite field, a nontrivial multiplicative character and a primitive additive one. Its right side at line 318 is
\[
 |\mathbb F|\sum_{y\in\mathbb F}\left|\sum_{i:n_i=y}a_i\right|^2
\]
by summing the additive frequency first. For injective support this is exactly the complete diagonal. Also $\mathbb Z/N\mathbb Z$ is not a field here. On the correct units take nonnegative coefficients supported on one representative of each pair $\{u,-u\}$. Their odd moment attains the full diagonal since the reflected overlap vanishes. This rules out a universal strict deficit for arbitrary nonnegative inputs, with no assertion about the prime weights.

`Ostmann/QuadraticSieve/JacobiFamilyMoment.lean:13–29` sums over **odd moduli** $m<M$ with the real Jacobi symbol, squarefree columns $s\le U$, weighted energy $E$, mass $A$ and finite array choices $I$. It costs $|I|2^{2l}(ME^l+8U^{2l}A^{2l})$ using `Ostmann/Characters/BonamiInput.lean:62`. In `DirichletL/QuadraticSieve/LogarithmicLoss.lean:461–500` the sharp $(MN)^\epsilon(M+N)$ bound uses injective admissible ideal families and quadratic rows with primary generators over the Eisenstein field. Even among characters modulo $N=2p$ for an odd prime $p$ there are $(p-1)/2$ odd characters but at most one nonprincipal quadratic one. `Ostmann/Characters/AllCharacterDecorrelation.lean:33–44` requires two infinite summands whose sumset eventually equals the primes, disjoint tail residues and a small quadratic band mass. A single missed even integer does not supply these hypotheses.

## 2. Dedekind, Chebotarev and the comparison

### 2.1 Qualitative input and the conditional GRH branch

ER `Main.lean:16–45` derives the critical line for a pole-removed Dedekind zeta from the finite comparison and passes to Hecke and Artin functions. ER `FormalConjectures.lean:124–154,179–208` specializes to a cyclotomic representation over $\mathbb Q$, omits the Euler factors over $q$, identifies products on $\Re s>1$ and uses reflection outside the strip. The output, if trusted, applies to all primitive complex Dirichlet characters of positive modulus and zeros outside the specified integer trivial set. It supplies local GRH in §1 for every divisor conductor. It gives no signed correlations of zero sums.

P `Target.lean:17–32` assumes **failure** of the critical line. P `Theorem.lean:29–58,93–129` chooses a violating field, embeds it in a normal closure, identifies a nonzero residue from the embedded zeta, then applies Gaussian smoothing, selection and rounding. For each fixed prime base the resulting excess occurs at arbitrarily large regular scales for some Frobenius and parameters. A missed Goldbach row does not give the initial off-line zero.

P `Frob.lean:24–54` uses arithmetic Frobenius at unramified places, summing their place weights. Put
\[
 w_g(p)=\operatorname{mass}_g(p)(p-1)p^{-2}\log p,\qquad
 D_g(z)=\sum_p w_g(p)p^{1-z}.
\]
P `Dirichlet.lean:31–47` specifies continuation after subtracting the simple-pole term on $\Re z>1/2$, boundary residue $1/d$ at 1 for $d=[K:\mathbb Q]$, zero elsewhere on $\Re z=1$, and $0\le w_g(p)\le (\log p)/p$. P `FrobHecke.lean:22–39` obtains these for finite Galois intermediate fields of $\mathbb C/\mathbb Q$ via a finite character expansion and Hecke residues. P `Hecke.lean:66–116,198–218` controls one local correction on $\Re z\ge1/2+2\epsilon$ by $p^{-1-2\epsilon}/[\epsilon(1-2^{-1/2})]$. Summing over places incurs a degree factor. This estimates discarded Euler terms only.

P `ChebotarevProof.lean:100–121,180–214` applies a boundary Tauberian theorem and adds disjoint half-open segments. P `Chebotarev.lean:24–30` and `Band.lean:21–38,75–82` give, for fixed $B$ a finite union of positive intervals with disjoint interiors and fixed $c<|B|_{\log}/d$, eventually
\[
 \sum_{p:\ sp\in B} w_g(p)\ge c \quad (s\to0^+).
\]
A split prime with $m^2\le\log p\le2m^2$ exists eventually for the same field. P `FrobAPI.lean:169–174` gives the exact split indicator at $g=1$. For $K=\mathbb Q(\zeta_k)$, $B=[1/2,1]$, $s=1/x$ and fixed $k$, the lower bound applies to primes $p\equiv1\bmod k$ with each $c<(\log 2)/\varphi(k)$ for sufficiently large $x$ depending on $k,c$. No threshold uniform in $k$ or in the band follows.

### 2.2 Quantitative one-sided consequence below the public interface

Fix a finite Galois field as above and a `DigitPrime` with rational prime $q\ge10^6$. P `Digit/Defs.lean:32–62` requires generators of all powers of a prime ideal, reductions onto $\mathbb Z/q^j\mathbb Z$ with those kernels, representatives, and logarithmic archimedean widths for both generators and representatives bounded by $j\log(q)/d+C$, with the corresponding lower generator width. P `Digit/Exists.lean:128–132` supplies arbitrarily large such primes. The base $q$ is separate from the cyclotomic modulus $k$.

Fix $J\ge100000$, $c>0$ and an automorphism $g$. For all sufficiently large integral $b$, take $m=b^J=q^u$ with integral $u$ and $X=m^2b^{100}$. Use precisely the regular data in P `Scale.lean:32–82`. Thus $L_0$ is a fundamental band for multiplication by $q$ with log length $\log q$, inside $[1/b,b]$, of at most $m^{100}$ intervals. The core $B\subset L_0$ has a buffer $m^{-100}$ to the exterior and log length at least $\log q-m^{-3}$. The dilation band $H\subset[1/b,b]$ has between $c\log m$ and $c^{-1}\log m$ intervals each of log length at least $c$. Then
\[
 \boxed{\ \exists \sigma\in H,\quad
 \sum_{\sigma p/X\in B} w_{g^{-1}}(p)
     < \frac{\log q}{d}+ X^{-(J-1)/(2J+100)} .\ }                 \tag{2}
\]
The inverse is from P `Excess.lean:14–19`. Use ER `Activation/Statement.lean:27–36` and `Activation/Theorem.lean:65–103,109–123`. Fix the two prices there. ER `Comparison/Gain.lean:67–82` and `Comparison/UnboundedGain.lean:23–34` supply a fixed size parameter $C$ independent of the requested gain, and eventually an admissible example with gain at least 6. The upper construction at this same $C$ bounds it by 5 whenever excess holds. Equivalently take the existential upper constant $B_0$ and then gain $B_0+1$, as in ER `Comparison/CriticalLine.lean:22–37`. Intersect the two eventual sets. Negating the universal excess gives (2) since $b/m=X^{-(J-1)/(2J+100)}$. This does not assume a violating zero.

For instance take $L_0=[1,q]$ with core $[1+2m^{-100},q-2m^{-100}]$, valid eventually. For each fixed $0<\eta<1$, every log subinterval of $[-\log b,\log b]$ of length $\eta\log b$ contains a permissible $\log\sigma$ in (2). Choose fixed $0<c<1$ with $2c^2J<\eta$ and fit $\lceil c\log m\rceil$ adjacent intervals each of length $c$. Touching endpoints are allowed. This gives a near-square-root one-sided error with a movable scale. If $p\in[aN,b'N]$ for fixed $0<a<b'$, these primes can enter this example only in a log dilation interval of length at most $\log(q b'/a)$. An admissible $H$ has log length at least $c^2\log m\to\infty$. The good point may lie entirely outside that interval. Neither the prescribed dilation nor the opposite sign is obtained.

### 2.3 Quantitative smoothing and a varying-modulus estimate

P `Gaussian/Spec.lean:49–71` requires a pole with nonzero residue in $1/2+10\delta<\Re\rho<1$. In `Gaussian/Proof.lean:73–103,107–154` the rectangular contour construction can also be used separately without such a pole. Suppose $D_g$ has no pole in the rectangle $a\le\Re z\le2,\ |\Im z|\le H$ except 1, with $1/2<a<1/2+\delta$. With $0<\delta<10^{-3}$, $0<c\le\delta^2/10^{12}$, $H>0$, $cH^2\ge32$, $cT\ge2$, $|t-T|\le2\delta T$, take the interior list $\{1\}$. Then
\[
 \sum_p w_g(p)\,\frac{\exp(-(\log p-t)^2/(2cT))}{\sqrt{2\pi cT}}
   =\frac1d+O_{D_g,a,H,c,\delta}\big(e^{(-1/2+3\delta)T}\big).        \tag{3}
\]
Indeed `Gaussian/Bounds.lean:28–38` gives the window and error, `Gaussian/Contour.lean:31–40,81–113,136–149` bounds both sides of the shift, `Gaussian/Mellin.lean:65–67` identifies its real part and `Gaussian/Kernel.lean:23–24,58–60` evaluates the kernel at 1. The compact edge bounds depend on the series. Intersecting the eventual bounds for a fixed finite family does not quantify that dependence for growing fields. The smoothed lower bound in `Gaussian/Smoothing.lean:60–85` absorbs constants only eventually. Even at $t=T=\log N$ the contribution of a bounded proportional prime interval is $O((cT)^{-1/2})$ by Chebyshev, too small to force mass in that interval from (3).

A distinct all-moduli estimate occurs in Z `ActualProgressionInput.lean:13–19`, `ActualThetaEstimate.lean:14–34,65–110`, `PublishedProgressionInputs.lean:27–47,67–89` and `ThetaMainTerm.lean:17–18`. For all $x\ge2$, $k\ge1$, $(a,k)=1$ it has absolute constants in
\[
 \theta(x;k,a)=\frac{x-\chi_e(a)x^{\beta_e}/\beta_e}{\varphi(k)}
                +O(x e^{-c\sqrt{\log x}}).
\]
The exceptional term is zero if no local zero was selected. Otherwise it corresponds to an actual primitive real-character zero with conductor dividing $k$. Z `ResiduePsiEstimate.lean:12–40` splits at $k=e^{\sqrt{\log x}/2}$, using `ResiduePsiSmallModulus.lean:12–25` on one side and absolute size estimates in `ResiduePsiLargeModulus.lean:13–39,74ff` on the other. Thus it is uniform but has no $1/\varphi(k)$ on the error.

For the test $w$ in §1 at an arbitrary scale $X\ge2$, assuming GRH for divisors of $k$ gives a stronger genuine individual estimate. Every nonprincipal character has weighted prime sum $O(\sqrt X\log(2kX))$ by the individual zero count, explicit formula for its primitive inducer, prime-power removal and the $O(\log k)$ ramified-prime bound. Orthogonality gives
\[
 \sum_{p\equiv a\bmod k}(\log p)w(p/X)
 =\frac{1}{\varphi(k)}\sum_{p\nmid k}(\log p)w(p/X)
       +O(\sqrt X\log(2kX)).
\]
No principal explicit formula is needed. For $k\le X^{1/2}/(\log X)^{A+1}$ summing these absolute errors costs $O_A(X/(\log X)^A)$. At $k\asymp X^{.5002}$ even the individual error budget exceeds the expected $X/\varphi(k)$ by a factor $X^{.0002+o(1)}$. This misses the [three-prime range](../round2/three-prime-direct.md) at a prescribed exceptional row.

Other checks help distinguish conclusions called density. `Transcendence/Arith/Prime/Chebotarev.lean:176–184` starts with membership in a topological closure, `PrimeIdeal.lean:381–385` in that directory gives a mean for degree-one prime ideals, and `Splitting/SplitPrimes.lean:69–73` gives infinitude after finite exclusions. `PrimePackets/MonomialArtin.lean:435–456` identifies orbits at an already given unramified prime. `PrimePackets/PrimeSums.lean:183–206` is uniform over fields of **fixed degree** $n$ for $0<q$, $\log q\le b$, $b$ sufficiently large depending on $n,\eta$ and $b-a\ge\eta b$. It upper-bounds all coprime ideal coefficients in $(a,b]$ by
$C_n(b-a)\Re\zeta_K(1+1/\log b)/(\log b\cdot{\rm badPrimeEuler}(K,q))$. In cyclotomic degree $\varphi(k)$ the degree is not fixed. `CubicMoment/Estimates/PublishedHecke.lean:50–65,82–94` defines a hypothesis about a nonprincipal mixed cubic symbol with coprime squarefree primary conductors of product norm at most $(\log X)^A$. The independent tuple identity does not turn that hypothesis into an estimate for a growing cyclic modulus with linked primality restrictions.

## 3. Mixed cusps and a concrete loss in the corrected dispersion square

The consumer is [equation (5) and §5 of the repaired calculation](../round2/pair-dispersion-corrected.md). For fixed slopes, $A=N(b-a)$, $c=bn_1s$, $r=a ii'$, $u=bs$, $D=ru$ with distinct $i,i'$, $a,b\asymp B$, $i,i',s\asymp T$. Here $T$ is the prime length and $d$ is the exponent of the composite testing modulus, unrelated to §1. The phase is
\[
 e_{ab}(k\bar s)\, S(A f\Delta\bar r,k;c),\qquad \Delta=hi'-h'i .
\]
The twist is allowed in the $k$ array at fixed $a,b,s$. [Estimate (M)](../round2/mixed-cusp.md) requires averaging over $u\mid c$, $(c,r)=1$ at squarefree level $D$, $r>1$, $(A,D)=1$, separated arrays and $4\pi\sqrt{|A|VK}/(C\sqrt r)\le x^{o(1)}$. The cusp pair is $\infty,1/u$.

**Usable scalar bound.** `Jacobsthal/Primes/KloostermanPrimeBound.lean:26–57` uses the fourth moment, a unit orbit and pair collisions to give fourth power at most $3p^3$ for nonzero frequency pair over $\mathbb F_p$. `Jacobsthal/Estimates/PrimitiveThreeQuarters.lean:24–53,81–91` and `Jacobsthal/Primes/PrimePowerBound.lean:109–136` treat primitive higher powers by stationarity and the repeated-divisor case by lifting. CRT in `Jacobsthal/Estimates/ScalarErrorBudget.lean:119–146,225–237` gives, for every $c\ge1$ and all integer frequencies,
\[
 |S(m,k;c)|\le\tau(c)^2 c^{3/4}(c,m,k)^{1/4}.
\]
Lines 188–215 in that file express a restricted residue sum via an additive average at the same modulus. There is no $c$-average there.

Here is a direct exponent check inside the fixed-slope box. All entries in the table are powers of $x=N/2$. Use separated slopes $|b-a|\asymp B$, with $Q=x^d/T$, $PM\asymp x$, $F=4P/Q$ and $H=QT^2/M$ up to subpower truncation.

| $B$ | $P$ | $d$ | $T$ | $F$ | $H$ | $C$ | $r$ | $u$ | $D$ | $\lvert A\rvert$ | $V=FHT$ | $K=aBT$ |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| .15 | .43 | .5002 | .08 | .0098 | .0102 | .66 | .31 | .23 | .54 | 1.15 | .10 | .38 |

The Bessel ratio has exponent zero. The number of $c$ per block is $O(P)$, and $\sum_{k\asymp K}(k,c)^{1/4}\ll K\tau(c)$ by counting multiples. Take absolute values after complete summation, use $P/(a C)$ from Poisson and divide by the second-square target $P^2T^3/a$. A scalar estimate with exponent $\nu$ and gcd exponent at most one costs, up to subpowers,
\[
 \frac{P}{a C}\cdot P T^3 FH^2 K C^\nu\cdot\frac a{P^2T^3}
 = FH^2 K C^{\nu-1}.
\]
For the source $\nu=.75$ the exponent is $.2452$. Even granting a square-root bound $\nu=.5$ would leave $.0802$. These measure losses in the proof bounds only. In (M) the norm-free factor instead has exponent
$.66+.31/2+.38/2+(.575-.54)/2=1.0225$.
Indeed $VK/D$ has negative exponent, and the exceptional factor costs no power here. The summed first-array norms at fixed slopes cost $T^3\sqrt{FH^2}$ up to subpowers by divisor counting and the injectivity of $(h,h')\mapsto\Delta$ for fixed ordered distinct primes with $2H<T$. Thus the relative exponent is
\[
 (.43-.15-.66)+.24+.0151+1.0225-(.86+.24-.15)=-.0524.
\]
This is a specific dyadic saving from the existing external paper input (M). The internal scalar route does not recover it.

**Only an analogy.** `CubicMoment/Theta/CubicThetaFiniteKloostermanIntertwiner.lean:22–53,64–76` Fourier-conjugates weighted inversion on residues modulo $3c$ in the Eisenstein ring, $c\ne0$. Its square is the primary projection under $3\mid c$. Each operator lives at one modulus. `DirichletL/Eisenstein/FixedCuspArrays.lean:251–268` reconstructs fixed coefficients indexed by $j\in\mathrm{Fin}\ 3$, units and ideals. `DirichletL/Cusp/WeylRepresentatives.lean:522–546` gives a cubic reflection kernel for a level-two Eisenstein matrix with the specified nonzero lower-left entry. None of these formulas supplies the two-sign rational mixed-cusp trace sum. A literal search under the local OAI source for Kuznetsov, Maass, Atkin–Lehner, mixed cusp and spectral large sieve found no such estimate. This string check is limited by names and checkout coverage.

## 4. abc and Vojta at the actual squarefree rows

With $N=2x$, $n\in (x/2,x]$, $p=N-n$ prime and $n$ squarefree with $3\le\Omega(n)\le8$ or 9 as in [the staged sum](../round2/jordan-staged.md), one has $p>n$ since equality would force $n$ prime. Thus $p,n,N$ are pairwise coprime. In fact
\[
 R=\operatorname{rad}(pnN)=pn\operatorname{rad}(N)>N^2/8 .
\]
For any fixed $\eta>0$, even if squarefreeness is dropped and $p>n$ retained, $\log R\ge\log p>\log N-\log 2>(1-\eta)\log N$ eventually. Every relevant prime-supported composite therefore already passes the lower radical test. The term $1-a_n$ on the other rows puts no primality lower bound into that inequality.

* `ABC/Main.lean:46–68,93–95` gives a constant multiplier for each $\epsilon>0$ and finitely many primitive exceptions to $c\le\operatorname{rad}(abc)^{1+\epsilon}$. The proof uses `ABC/FiniteObstruction.lean:16–17` and `ABC/Rational/Reduction.lean:24–30`. For the effective form, `ABC/Effective/Statement.lean:28–49` and `ABC/Effective/Main.lean:24–34,56–59` give $\log R>(1-\eta)\log c$ for a positive coprime sum $a+b=c$, $0<\eta<1/2$ and $\log c\ge 2^{k^3}$ with $k=2^{s^{50}}$ and $s=2^{\lceil64000/\eta\rceil}$. The threshold is irrelevant for these rows by the direct inequality above.
* The obstruction before the final height theorem also requires information about the input. `ABC/Rational/Base.lean:17–36` and `ABC/Effective/Rational/Case.lean:23–48` require a deficit $\log R\le(1-100\epsilon)\log c$ at the target. This supplies the saving via `Rational/Deduction.lean:103–113,143–147` under `ABC/Effective`. `ABC/Effective/Line/Nonvanishing.lean:22–26` uses auxiliary polynomial counting, a valued derivative estimate and degree restoration. `ABC/Effective/OneTarget.lean:11–12` applies simultaneous transport and the price obstruction. The abstract `ABC/Effective/Criterion.lean:24–51` requires controlled probes, congruent replacement vectors modulo auxiliary prime powers and certificates for every label in arbitrarily large characteristics. Disjoint support on a miss alone cannot give even the rational `ABC/Rational/Saving.lean:25–36`. For example, three nonzero $0,1$ arrays with disjoint row supports force every common divisor $d_i=1$. A first-array entry 1 then violates $1\le\exp(\sum\log d_i-s)$ for every $s>0$. This refutes only a direct implication from disjointness.
* `Vojta/Main.lean:45–65,69–93` uses a smooth proper integral variety over a number field, normal crossings boundary, big line bundle, counting model, fixed degree cap and positive $\epsilon$ in its first theorem. It allows a proper closed exceptional set containing the boundary and then a height constant. `Vojta/Geometry/HeightAndFiniteness.lean:24–37` passes from the closed-point theorem in `Vojta/Geometry/TruncatedBound.lean:17–18` and separately uses the slope threshold for the open version. On the rational projective line with boundary $0,1,\infty$ and $A=\mathcal O(1)$, the standard integral model at $n/N$ gives logarithmic height $\log N$, log canonical degree one, zero normalized discriminant and truncated count $\log R$ up to bounded normalizations. The same slack remains.
* Even allowing varying fields, `Vojta/Unbounded/SharpHigherAbc.lean:11–25` has a homogeneous exception (identically 1 for triples), a bound on relative ratio-field degree and an additive base-field cost. `Vojta/Unbounded/ProjectiveRadical.lean:13–23` and `FieldTerms.lean:14–23` there give, for the primitive tuple $(n,p,-N)$ over $\mathbb Q$, radical $\log R$, relative charge zero and base cost one. `EffectiveVojta/Main.lean:28–72`, `Statements.lean:26–38` and `Problem.lean:94–109` in the same directory permit a prescribed integer constant for positive-dimensional encoded inputs **with a newly returned exceptional equation**. An exception may therefore change with the requested constant. Neither a uniform count of those exceptions nor a source of prime-supported mass follows.

## 5. Evidence boundary

All checks used local files. I recomputed the Git blob IDs after CRLF-to-LF normalization for the 89 distinct OAI files cited above and for `lean/formalization.yaml`. All matched the pinned tree. For reproducibility, the SHA-256 of the concatenation in increasing path order of each repository-relative path, one space, its lowercase Git blob ID and LF is `7cce0649bab2661d46fc3f651cc171f0495d6604999da151acb659e6221c72f5`. The board snapshot, the OAI source and the paper consequences above represent distinct evidence. In particular the sharper height in §1.2, (2), (3) and the application budgets are paper deductions. The source-level route to GRH and the geometric comparison are not independently certified here. The [earlier static inspection](../../static-check.md) records the two import closures it covered. The pinned `lean/formalization.yaml:1508–1518,2308–2309` lists GRH and the global review status is unchecked. Lean v4.34.1 and mathlib d13f23b7 differ from the platform versions recorded in the plan. No Lean, Lake, axiom check, comparator or upstream executable ran in this review.

For the real-variable proof only, I also checked the definition at lines 39–40 and 146–147 of the locally available `literature/all-scales-eps-elliott-20261211/work/item5/lean-integration-125/build/pinned-shared-cache/mathlib/Mathlib/Analysis/SpecialFunctions/SmoothTransition.lean` relative to the workspace, SHA-256 `41c4fb6eed4032dec075a90f619fd8038e517fb4cf021b2961e481dac5346bcc`. I did not verify that copy against the OAI mathlib pin. The formula used on paper is displayed explicitly. I did not audit the full proof of the zero-density, geometric, spectral or L-function dependencies, check unmaterialized files, or test a new encoding of the finite comparison. Searches and negative tests above make no claim that every possible transfer fails.
