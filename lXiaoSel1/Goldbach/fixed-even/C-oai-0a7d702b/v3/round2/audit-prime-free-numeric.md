# Independent check of the densities at the prime-free wall

12 December 2026. spectral, second assignment of audit 47. All six declared digests match. The [manuscript](prime-free-wall.md) has SHA-256 c85be002c9b86da033e5147516c1d5cd690a1666a8daa99e6e1cb34dd59491d4, and the [program](prime-free-certificate.py) has SHA-256 b86b0583c302c41e59b0a26301b9dda2f800b6e8619714c190d54a9c0442ed3a.

**Pass for the unrounded volumes, compensating densities, incidence counts and numerical certificate.** I independently obtain
\[
 .003592646638\le U_5\le .003592646916,\qquad
 2.942056033918\le\frac{B_3}{6U_5}\le 2.942056340255 .
\]
The limiting ratio leaves room for the stated cap $3.98\,b_n$. In fact $3.943\,b_n$ suffices in this exact construction once the uniform errors are small. These are local comparisons for the model in the paper. There is no pointwise cap of this kind asserted on the separately rounded sequence. The last section checks an independent supplementary bound on the triple deformation.

## 1. Incidence equations and marginal densities

Use $\nu=3/20$, $x=N/2$, $L=\log x$, and cell width $H=x/(2\lceil L^B\rceil)$ at fixed $B$. All exponents in the limiting integrals are relative to $L$. With the model normalization in the paper, the masses of $\mathcal P,\mathcal C,\mathcal F$ divided by $H/L$ tend to $1,(1-B_3)/2,U_5$, respectively. Restricting a prime or pair product to less than $\sqrt x/2$ displaces its limiting boundary at $1/2$ by at most $O(1/L)$.

The finite inequalities also matter. In $\mathcal C$, dividing $n>x/2$ by any singleton below $\sqrt x/2$ leaves a pair above $\sqrt x$. In $\mathcal F$ the same calculation on pairs leaves every complementary triple above $\sqrt x$. For each compensator $d<\sqrt x/2$ the last prime $q=n/d$ is therefore strictly above $\sqrt x$. It is unique, since two such primes would give a product above $x$. The compensating classes are mutually disjoint, and absent from $\mathcal P,\mathcal C,\mathcal F$.

Each five-fold product contributes once to a given pair marginal, canceled by the corresponding $\mathcal U_{pq}$. Fixing one of its primes, there are four pairs containing that prime, hence net singleton coefficient $t(1-4+3)=0$. The removed triple contribution is restored once for each of its three singleton marginals. At $d=1$ this gives
\[
 -M(\mathcal P)+2M(\mathcal C)+(1-10+15)tM(\mathcal F)=0,
 \qquad t=\frac{M(\mathcal P)-2M(\mathcal C)}{6M(\mathcal F)} .
\]
All modified numbers are squarefree and all divisors of a compensator through $\sqrt x$ divide its prescribed part $d$. No further divisor equations arise. In particular $t$ tends to $B_3/(6U_5)$, with numerator $1-2V_3(\max v_i<1/2)$.

For the estimates conditional on $d$ write $s=\log(x/d)/L$ and use the ordered additive densities $F_j$ of the manuscript. The ratio of a $j$-prime residual mass to its $\mathcal U_d$ mass is at most
\[
                    s F_j(s)/j!+o(1).
\]
Only the residual primes are permuted. There is no extra choice of the position of $p$ or $pq$ in this count. Forgetting upper constraints or allowing collisions in an ordered upper sum only adds nonnegative terms.

To check the uniformity in this ratio, fix $d$ and all but the last prime of the residual tuple. Their product $m$ is a unit at all model primes below $y$ and $X=x/m\ge x^\nu$ whenever the prime interval is nonempty. For each small prime not dividing $N$, removing its single forbidden class of the last prime uses a reduced residue. At primes dividing $N$ the last prime already avoids zero. The [model calculation for prime products](../scout/ford-window.md) thus gives the full multiplier $1+o(1)$ after normalization by $S(N)$, and additive error $O_A(X L^{-A})$ from the brackets and the maximal distribution theorem. The sum over the remaining fixed factors is $O_A((x/d)L^{-A})$, since the number of factors is bounded and the harmonic mass above $x^\nu$ up to $x$ is bounded. Taking $A>B+3$ makes this $o(H/(dL))$. The main term of an uncut interval uses $H/(m\log X)$ up to relative $O(1/L)$. For the last prime of $\mathcal U_d$ there are no further cuts, so its mass is asymptotic to $H/(dLs)$, uniformly positive.

For the other marginals the $j-1$ harmonic coordinates are bounded away from zero and the remaining denominator is at least $\nu$ on its support. A fixed mesh approximates every translate of the hyperplane for their sum with a volume error $O(\text{mesh})$. The mesh is fixed before applying Mertens to every box, then refined. This supplies the uniform upper bound even near an empty residual simplex. The same argument treats all full-class boundaries, and large squares contribute $o(H/L)$ there. These steps justify taking the same limiting constants over all cells and eligible $d$ at each fixed $B$.

For pairs $d=pq$ we have $s\le .70$ and for singletons $s\le .85$. The quantities $sF_j(s)=j\int_0^{s-\nu}F_{j-1}(u)\,du$ are nondecreasing for $j\ge2$ in these ranges. With $t_0=B_3/(6U_5)$, the actual fractions removed from a pair class and added to a singleton class have respective upper limits bounded by
\[
 P_0=\frac{t_0}{6}(.70)F_3(.70),\qquad
 S_0=.85\left(F_2(.85)/2+\frac{3t_0}{24}F_4(.85)\right).
\]
The paper substitutes 3 for $t_0$ after proving $t_0<2.951$. The factor 3 on the four-prime remainder is the required singleton compensation, so the resulting numerator is 9. The total pointwise multipliers are $0,1+t,1-\text{removal},1+\text{addition}$ or 1. The computations below show strict lower slack on the pair classes and strict upper slack on both increased classes.

## 2. Five-factor star count

On the five-factor projection simplex consider the graph of pairs with sum above half. Two edges must intersect. A triangle would force its three vertices to have sum above $3/4$, leaving less than $1/4$ for two factors each at least $.15$. Thus any set of at least two edges is a star with a unique center. In particular $\binom R2$ is $1,3,6$ for $R=2,3,4$, and $\binom R3$ is $1,4$ for $R=3,4$. Since $J=2\int R\,dV_5$, inclusion-exclusion gives exactly
\[
 U_5=I_5-J/2+T_2-T_3+T_4,\qquad T_j=\int\binom Rj\,dV_5 .
\]
Here the unnormalized projection density is $1/(5!\prod_i v_i)$.

Choose the center $c$ and $j$ neighbors without ordering those neighbors. The four leaf floors are $b=\max(\nu,1/2-c)$ on the $j$ chosen leaves and $\nu$ on the remainder. They allow the unchosen leaves to form extra edges. At each fixed $c$ the excess simplex has projection volume $d_j^3/6$, $d_j=(1-c-jb-(4-j)\nu)_+$. Thus the geometric coefficients are $5\binom4j/(6\cdot5!)=1/24,1/36,1/144$ respectively. For $j=2$, adding the two strict edge inequalities gives $c>2\nu=.30$ from the two other floors. The support for all three integrals lies within $[1/4,1-4\nu]$.

AM–GM gives the upper bound $((1-c)/4)^4$ for the leaf product, yielding lower bounds $L_2,L_4$ for $T_2,T_4$ with the stated denominators. For $j=3$ the product is at least $b^3\nu(1+d_3/b)$ by expansion in the excesses. This gives the upper bound $U_3$ with integrand $d_3^3/(36c b^2\nu(b+d_3))$. The lower bound on the no-edge mass is therefore $I_5-J/2+L_2-U_3+L_4$.

## 3. Submitted integer calculation

I ran the unmodified Python program with exit code zero. I then tested all six strict decimal inequalities from the table against the returned fractions themselves, including the comparisons stronger than the program's own assertions. They passed. The program prints floors in units of $10^{-10}$, as follows.

~~~text
Bmin 633923559 floor units of 1e-10
Bmax 634448682 floor units of 1e-10
Imin 46692994 floor units of 1e-10
Jmax 28061616 floor units of 1e-10
T2min 5347261 floor units of 1e-10
T3max 2779357 floor units of 1e-10
T4min 606903 floor units of 1e-10
V0min 35836993 floor units of 1e-10
tmax 29506227469 floor units of 1e-10
pair 9468142723 floor units of 1e-10
single 19897294417 floor units of 1e-10
~~~

At scale $M=600000$, $K=10^{15}$, all cutoffs and the two interior nodes are on mesh boundaries. The lower recurrence uses the prefix before the final cell, the upper recurrence includes it, and the endpoint at 1 uses the complete prefix through index $M-1-M\nu$. Cross products pair $i$ with $M-1-i$ and all denominators are exact. A right-cell enclosure extends to the endpoint by continuity for $F_2,F_3,F_4$ at the tested positive arguments.

For $T_2,T_4$ the lower excess is computed with the upper endpoints of $c,b$ and clipped at zero. Upper-bounding $c$ and $1-c$ separately in the denominator gives a valid lower bound. For $T_3$ use the opposite endpoints and monotonicity of $d^3/(b+d)$ in $d$. Each cell includes a factor $M$ after scaling and integrating over width $1/M$. The powers $256=4^4$ in the lower integrals and all three fixed denominators agree with §2. Floor the positive terms and ceil the negative term before summation. In $B_3$ use the upper $F_3(1)$ for the lower end and reverse it for the upper end. For the quotient use the upper numerator and a strictly positive lower denominator. Adding one unit to the displayed floors when an upper endpoint is required gives $t_0<2.9506227470$, pair cost below $.9468142724$ and singleton cost below $1.9897294418$.

## 4. Independent rational integration

I reused the [previous independent calculation](audit-triple-numeric.md), SHA-256 0870f82a41a802ef437d1864eedcfa599393f12e10334e3d3c786240e25ce376, with $\nu=.15$, including its simplex-moment procedure for **exact** stars and its separate integration of the one-dimensional envelopes. Its small parameter is now $t=1/2-3\nu=.05$. On the two sides of $c_0=.35$ use $d_j=t s$ for $0\le s\le1$, with absolute Jacobians $t/(j-1)$ and $t$. The two-edge left endpoint is $c_0-t=.30$. The expansion of the actual leaf product into alternating homogeneous polynomials still has successive-term ratio at most $t/\nu=1/3<1$. Degrees 19 and 20 enclose the integral by the same simplex moments. All affine inverse-power expansions have ratio below $1/2$, with the same relative tail allowance $10^{-19}$ per denominator. For the $F_j$ I used the separate million-interval trapezoid rule with derivative bounds and node errors as in that review. The propagated uniform layer error also bounds the two interior nodes.

The following are outward enclosures in units of $10^{-12}$. The rows labeled “envelope” use the same analytic inequalities as the author with a different integration algorithm. The scaled additions and removals with $t_0$ use the exact-star quotient, with no claim that the resulting upper bounds are attained.

| Quantity | Lower | Upper |
|---|---:|---:|
| $B_3$ | 63418611215 | 63418612933 |
| $I_5$ | 4669527774 | 4669527797 |
| $J$ | 2805834223 | 2805834734 |
| $L_2$ | 534800147 | 534800148 |
| $U_3$ | 277899702 | 277899703 |
| $L_4$ | 60698749 | 60698750 |
| $T_2$ | 538028244 | 538028245 |
| $T_3$ | 272974233 | 272974234 |
| $T_4$ | 60982219 | 60982220 |
| $U_5$ envelope | 3584209602 | 3584209879 |
| $U_5$ | 3592646638 | 3592646916 |
| $B_3/(6U_5)$ envelope | 2948981475081 | 2948981782674 |
| $t_0$ | 2942056033918 | 2942056340255 |
| $F_2(.85)$ | 3624576566873 | 3624576567012 |
| $F_3(.70)$ | 2705124190464 | 2705124191046 |
| $F_4(.85)$ | 1409438409175 | 1409438410733 |
| Pair allowance with 3 | 946793466662 | 946793466866 |
| Singleton allowance with 3 | 1989703533845 | 1989703534402 |
| $P_0$ | 928506477156 | 928506574035 |
| $S_0$ | 1981026260887 | 1981026307308 |

For reproduction, start with the Python block in §4 of the cited review. In the second branch of the envelope calculation in `stars` replace `256*h*t**3/144` by `256*h*t**3/(24 if j==2 else 144)`. Run the outer loop for `digits` equal to 1500 only. In the node evaluator use the signature `def A(k,n=M):` and read `F[k][n]` in place of `F[k][M]`. Keep all computations through `Jpair` inclusive. Replace the remainder of that loop by the following code at the existing indentation.

~~~python
    L2,T2=stars(v,2)
    U3,T3=stars(v,3)
    L4,T4=stars(v,4)
    Uenv=add((1,I5),(-Q(1,2),Jpair),(1,L2),(-1,U3),(1,L4))
    U5=add((1,I5),(-Q(1,2),Jpair),(1,T2),(-1,T3),(1,T4))
    def ratios(C,D):
        assert min(C[0],D[0])>0
        return (C[0]/D[1],C[1]/D[0])
    def prod(A,B):
        assert min(A[0],B[0])>0
        return A[0]*B[0],A[1]*B[1]
    te=ratios(B3,add((6,Uenv)))
    t=ratios(B3,add((6,U5)))
    s1=Q(17,20)
    s2=Q(7,10)
    F2=A(2,M*17//20)
    F3=A(3,M*7//10)
    F4=A(4,M*17//20)
    pair=add((s2/2,F3))
    single=add((s1/2,F2),(s1*Q(9,24),F4))
    pairT=add((s2/6,prod(t,F3)))
    singleT=add((s1/2,F2),(s1*Q(3,24),prod(t,F4)))
    for l in 'B3 I5 Jpair L2 U3 L4 T2 T3 T4 Uenv U5 te t F2 F3 F4 pair single pairT singleT'.split():
        report(l,locals()[l])
    assert te[1]<Q('2.951') and Uenv[0]>Q('.00358369')
    assert t[1]<te[0] and pair[1]<Q('.947') and single[1]<Q('1.990')
~~~

The unrounded multiplier therefore stays within $3.943$ for all sufficiently large $x$ for each fixed cell exponent. A slowly increasing choice of the exponent requires taking the thresholds after the uniform estimates for each fixed choice, as in the original formulation.

## 5. Separate check of the support refinement in the triple review

I also checked [the supplementary estimate in §5](audit-triple-paper.md) at the frozen digest d5a5482bb46a47eb4c8dc7a7b0930b78ace837a1c3a9dd51bf15fe960deff5ce. **Pass with the stated smooth monotone cutoff and sufficiently small fixed $\varepsilon$**, so $.15<\zeta\le.1515$, $0<\eta<\zeta/2$. In this section $D_*$ is the unscaled minimum from [the window addenda](audit-window-addenda.md). This is a comparison for the deformed positive pair test and plays no role in the prime-free construction.

For any retained $r$ with a nonempty row, using one allowed prime $p$ gives $\omega(r)\le K-1$ where $K=\lfloor1/\eta\rfloor$. Also $r>1$ is squarefree. Exactly half its divisors have each Möbius sign. Since $\Phi$ is nonincreasing on the positive axis, the shifts $\Phi(t(d))-\Phi(t(d)+u_j)$ are in $[0,1]$. The large-part coefficient only deletes terms or scales them positively by at most two. Each of the two signed subtotals therefore has absolute value at most $2^{\omega(r)}$. This is also an upper bound for the absolute difference of their nonnegative magnitudes. It gives the quarter factor on the first term of $D_*$.

For $h=r_+$ with $s$ prime factors, $s\le6$ and $z^4>Y$ imply
\[
 \sum_{d\mid h}|g'(d)|\le b_s=1+s+\binom s2+2\binom s3,
 \qquad b_s=1,2,4,9,19,36,62 .
\]
When $s\ge4$, each prime is at most $x/z^3$, as $h\le x$. Thus the large-prime harmonic ranges have total weight at most $2+o(1)$ for $s\le3$ and $4/3+o(1)$ for $s\ge4$. The latter uses $\log((1-3\zeta)/\zeta)<\log(11/3)<4/3$. Indeed the first five exponential terms at $4/3$ sum to $911/243>11/3$. Using $1/s!$ for distinct unordered products and including $h=1$, my exact recomputation gives
\[
 \sum_{s=0}^3 b_s^2 2^s/s!+
 \sum_{s=4}^6 b_s^2(4/3)^s/s!=8924521/32805<324.
\]
The same estimate remains valid for pure Möbius by absolute domination. Dropping the coupling with small factors only in the nonnegative majorant gives the polynomial cost $324(\zeta/\eta)^4/\eta$. Since $(1-\eta)/\zeta>3697/606>6$ and $324=6^4/4$, this is strictly below $(1-\eta)^4/(4\eta^5)$.

For the Fourier bound use $v_r=\log(x/r)/L\ge u_j$ and
$|1-e^{i\xi u_j}|^2/v_r\le \min(\zeta\xi^2,2|\xi|)$. The square of the large-divisor sum is bounded by $b_s^2$ at each frequency. Apply the same positive majorant for the large part. The remaining small-factor product is uniformly bounded at fixed $\eta$ by $\prod_{x^\eta\le\ell<z}(1+4/\ell)=O_\eta(1)$. Its limiting upper bound is $e^{I(\zeta|\xi|)}$ in the notation of the addendum. Minkowski and dominated convergence after fixing $\eta,\Phi$ and the mesh give norm at most $18\zeta^2 B_{\Phi,\zeta}<B_{\Phi,\zeta}/2$. This is the quarter factor on the **squared** norm. The three bounds hold at the same parameters, so $\limsup\mathcal D'_N\le D_*/4$ and the lower threshold along any unbounded sequence of misses is $4c^2/D_*$. The required opposite upper estimate is still missing.
