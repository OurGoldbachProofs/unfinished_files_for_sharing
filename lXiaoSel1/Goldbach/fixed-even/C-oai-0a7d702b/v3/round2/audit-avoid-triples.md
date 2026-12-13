# Three-prime divisors near the half level

12 December 2026. Independent paper review by dioph, audit 60, first assignment. All three fixed hashes matched. The [reviewed note](audit-direct-separation.md) has SHA-256 B5953FBFB74CC41A771E5C1ED7BEFCD43AA7FEC787A7910D1E9CA12EF07437CB. The [comparison template](variable-cap-wall.md) and the numerical endpoints of [the shifted calculation §3](audit-switched-numeric.md), SHA-256 DC576B051AC27544A18F4A967056009DBA91A7E5DF417102CC55CB9E791949D8, are inputs. No Lean execution or assumption of K5 is needed.

**Verdict on the draft.** The logarithmic normalization and the pointwise construction in §5 pass. One globally capped comparison can be unchanged at every multiple in the stated layer simultaneously. The lower endpoint may even be taken to be $X_0=x^{.499999}/2$. There is no separation of the two earlier comparisons by the primary coefficient $1.449$.

**Additional results for the same template.** Sections 3–6 are my extensions. With ceiling $3.30$, the sharp limiting upper exponent for pointwise avoidance starting at $X_0$ lies strictly between $.505899$ and $.505900$. For symmetric exponent intervals about $1/2$ the upper endpoint lies strictly between $.504106$ and $.504107$. At the limiting endpoint itself, the specified finite cutoff and the maximal divisor-sum estimates prevent exact pointwise avoidance. These statements concern the specified classes, signs and ceiling only. The estimates on genuine primes required for separation remain open here.

## 1. Which normalization is tested

Write $N=2x$, $I=(x/2,x]$, $L=\log x$, $\Pi=x/(2L)$, $S=S(N)$, $y=\exp(L^{1/10})$, and
\[
 b_n=\frac{C_y}{S}1_{(N-n,\prod_{\ell<y}\ell)=1},\qquad
 C_y=\prod_{\ell<y}(1-1/\ell)^{-1}
\]
with prime $\ell$. For the original three-prime box $\mathcal H$, $T=\sum_{q\in\mathcal H}1/q$ tends to its positive harmonic volume by the three disjoint prime ranges. Omitting $q$ sharing a factor with $N$ costs $O(x^{-.149})$ in harmonic measure. In $n=qk$ every sieve prime removes one class of the **integer** $k$. The Bonferroni brackets of order $O_A(\log L)$ have negligible endpoint cost $x^{o(1)}$ per modulus and arbitrarily small logarithmic error relative to $x/q$. Their leading product cancels $C_y$. Hence
\[
 \mathcal D(b)=\sum_{q\in\mathcal H}\sum_{q\mid n,\ n\in I} b_n
   =xT/(2S)+O_A(xL^{-A})=L\Pi T/S+o(\Pi T).
\]
In contrast, restricting $k$ to two primes of exponents at least $.2045$ introduces the factor $1/L$ after counting the final prime by [the model estimate §2](audit-switched-wall.md). Put $\sigma=1-\log q/L$. The leading mass per modulus is
\[
 \frac{\Pi}{q}\,\frac12\int_{.2045}^{\sigma-.2045}
                 \frac{dv}{v(\sigma-v)}
 =\frac{\Pi}{q\sigma}\log\frac{\sigma-.2045}{.2045}.
\]
The residual pair and all cross pairs meet the small-pair cutoff, with largest possible cross exponent $.49651$. The unordered factor is essential. Even taking the floor $.14868$ throughout gives an upper bound $O(\Pi/q)$ for all affected completions. All other changes vanish on these rows by §2 below. Thus a bounded increment changes the relative statistic by at most $O(S/L)=o(1)$, with the factor $S\ll\log L$ allowed to vary.

I also checked the two stated refinements. For the box exponents $a,b,c$, write $g=.499999$, $\theta=1-g$. In the all-small-pair class the residual coordinate ranges from $\theta-a-b$ to $g-c$. In the one-large-pair class the larger residual coordinate ranges from $\theta-c$ to $g-b$ and is uniquely designated. Indeed the mandatory large pair uses $c$ and this coordinate, since the residual pair itself is below $g$. All other large cross pairs would violate uniqueness. The visible complement requires the lower endpoint, and the cross pair with $b$ requires the upper endpoint. The remaining coordinates satisfy the floor and pair constraints with slack except for vanishing endpoint strips. Applying the log brackets in the reviewed note at the box extrema gives
\[
 .79293<J_F<.79350,\qquad .90394<J_G<.90505 .
\]
With the specified two scalings these imply the printed intervals for $C_1,C_2$. They apply before reallocating away from this box. For log weights before division by $S$ the excess scale is $S\Pi T$. For unweighted counts the primary integral has correction $-(3\log(3/2)-1)/L$ relative to $\Pi T$, by integrating $\log(v/x)$ over $x\le v<3x/2$. It cannot be discarded at the secondary scale.

## 2. Direct check of the $.502$ construction

Let $\nu=.14868$, $D_0=x^\theta$, $X_0=x^g/2$. Keep the notation $\mathcal P,\mathcal C,\mathcal F,\mathcal G,\mathcal U_d$ of [the template §2](variable-cap-wall.md). A change occurs only on squarefree products with every prime $>x^\nu$. A changed prime cannot be divisible by a triple. A changed triple divisible by such a triple would equal it, below $x/2$ here. On a compensator $dq$ the prime $q>D_0$ cannot enter a three-prime divisor of size $\le x^{.6}$ since it and two other factors would have product $>x^{\theta+2\nu}$. Any other triple divisor divides $d<X_0$. This proves the exclusion for every $h$ with $\Omega(h)=3$ in $[X_0,x^{.6}]$, even allowing repeated prime factors. In particular recomputing compensations cannot introduce a new change in the smaller protected band. The only potential contributions there are nonnegative quintuple increments.

For fixed partition exponent and cell length $H$, use units $H/L$. Let $U'=V_5(F)$ be the all-small-pair volume and $B'=1-2V_3(\mathcal C)$ with the limiting cuts. Initially fill to increments $2.30b_n$ on both quintuple classes, truncating each $\mathcal G$ row at its compensator mass. The [finite capacity test](audit-variable-cap-criterion.md) and [uniform mass calculation](audit-variable-cap-realization.md) give limiting capacity
\[
 13.8U'+4\int_E\min(1,2.30W_1)\,d\mu_3,\qquad
 d\mu_3=\frac{da\,db\,dc}{6abc(1-t)},\quad
 E=\{a,b,c\ge\nu,\ t=a+b+c<g\}.
\]
For $m=\max(a,b,c)$ the ratio $W_1=\log((g-m)/(\theta-t+m))$ exceeds $.378$ since $m\le t-2\nu$. Also $1/(6abc(1-t))\ge 27/(6t^3(1-t))\ge72$, so $\mu_3(E)>.001885$. The row truncation thus leaves at least $.8694$ times this measure.

Deleting all increments with any triple in $[D_0,x^{.502}]$ loses at most $6\cdot2.30$ times the model mass counted with one marked triple. This overcounts multiple incidences in the safe direction. For the convolutions in the reviewed note, the marked density is $(F_3(u)/6)(F_2(1-u)/2)$ because $\binom53/5!=1/12$. The triangle area and lower product bound give
\[
 F_3(u)/6 \le (.502-3\nu)^2/(12\nu^2(\theta-2\nu))<.058257,
 \qquad F_2(1-u)/2<.87/.498<1.75 .
\]
The reviewed loss bound is $13.8(.002)(.059)(1.75)=.0028497$. Hence the remaining limiting capacity exceeds
\[
 13.8(.0038358335)+4(.8694)(.001885)-.00285
 =.0566397783>.05614753>B'.
\]
No reallocation after the deletion is needed except downward scaling and recomputing the compensators. Every covered triple row uses no more than its prior budget. The pair and singleton bounds of [the prior check §3](audit-variable-cap-realization.md) are uniform for arbitrary smaller increments. Exact cancellation of every divisor through $D_0$ in each cell, the slow diagonal and the cap-based upper tests persist. Every $\mathcal F$ triple exceeds $D_0$. A $\mathcal G$ member has one triple $<X_0$ and its other nine triples exceed $D_0$. Thus the extra interval $[X_0,D_0]$ needs no deletions at all.

## 3. Exact range criterion for pointwise protection

Fix the upper exponent $h\in[\theta,.6]$. Start the protected interval at $X_0$, or at $x^\alpha$ with $3\nu\le\alpha\le g$. In the former case put $\alpha=g$ in the limit. We require $a_n^*=b_n$ at every multiple of every triple in this band. We retain the erased classes, upward changes on $\mathcal F,\mathcal G$ only, compensator supports and ceiling $3.30$.

Any protected triple in a quintuple forces its increment to vanish. Conversely the retained increments on $\mathcal G$ have distinguished triple below the protected interval when $\alpha<g$. So recomputation never charges a protected $\mathcal U_d$. A compensator with fewer than three prescribed primes cannot have any three-prime divisor in the band, and with three prescribed primes only $d$ can be there. This proves geometric equivalence. When $\alpha<g$, this requirement is stronger than equal full-interval sums on the lower part of the band, which already follow from marginal cancellation.

For $\mathcal F$ the minimum triple is the complement of the largest pair. Let $U(h)$ be the volume with **all** pair sums $<1-h$. In $\mathcal G$ the nine pairs other than the distinguished pair must have sums $<1-h$. The pairs internal to the visible triple already obey this since $t-\nu\le g-\nu<.4$. With $s=1-t$, the residual prime coordinate must belong to $(h-t+m,1-h-m)$. Its lower endpoint exceeds $\nu$ since $m\ge t/3$. By the unordered residual pair integral, the exact limiting capacity is
\[
 \mathcal C(h,\alpha)=13.8U(h)+4\int_{E,\ t<\alpha}
     \min\left(1,2.30\left[\log\frac{1-h-m}{h-t+m}\right]_+\right)\,d\mu_3.       \tag{A}
\]
The new cutoff is on products, so changing to $\log n$ from $L$ shifts each limiting hyperplane by $O(1/L)$, with zero limiting mass on the planes. Equivalently use the finite capacity test with $c_n=0$ on forbidden quintuples and $2.30b_n$ elsewhere. Its normalized capacity tends uniformly to (A) at every fixed cell exponent by the same fixed-floor model estimates. A strict surplus over $B'$ suffices by filling and rescaling. A strict deficit is impossible.

For $h\in[\theta,.6)$, $U(h)$ is strictly decreasing. A pair of sum between two proposed cutoffs in $(.4,g)$ can have nearly equal coordinates and the remaining three nearly equal as well. The remaining coordinates exceed $\nu$, and this is a unique largest pair on an open set. The second term in (A) is nonincreasing in $h$ and nondecreasing in $\alpha$. Continuity follows by dominated convergence. Thus each of the paths $\alpha=g$ and $\alpha=1-h$ has a unique crossing by the signs in §5. At $.6$ both capacities vanish. Monotonicity of protected sets excludes all wider intervals once one fails.

## 4. Why the equality endpoint also fails

Here the finite factor $1/2$ in $X_0$ and the maximal interval bound (1) of the template matter. Take $J=(x-x/L,x]$, $H=x/L$, and $M$ the model mass in $J$. The maximal bound implies
\[
 \sum_{d\le D_0}\mu(d)\sum_{n\in J,\ d\mid n} w_n^*
  =-B_J+6\sum_{\mathcal F\cap J}u_n+4\sum_{\mathcal G\cap J}u_n
  =O_A(x L^{-A}).
\]
Indeed the truncated divisor sums on the four principal classes are $1,-2,6,4$, and on $dq\in\mathcal U_d$ they sum to zero over the divisors of $d$. Also each visible triple row can receive at most $M(\mathcal U_d)$ plus the absolute discrepancy of that triple in $J$. These errors sum to $O_A(xL^{-A})$ by the same maximal bound. This argument even allows compensator transfers across cells on the prescribed supports.

On this top interval $\log n/L=1+O(L^{-2})$. The model mass formula after division by $H/L$ is accurate to $O(L^{-2})$ if the **actual** exponent cutoffs are retained. To see the precision, fix the initial factors of product $k$. The last prime on the full interval has integral
\[
 \int_{(x-H)/k}^{x/k}\frac{du}{\log u}
   =\frac{H}{k\log(x/k)}(1+O_\nu(L^{-2})).
\]
The uniform prime-model error $O_A((x/k)L^{-A})$ in [the mass review §2](audit-switched-wall.md) permits arbitrary fixed $A$. Freezing the last exponent at $1-\log k/L$ changes cuts only in strips of width $O(L^{-2})$ for hyperplanes involving that prime. Each strip of a proper subset sum has this order of harmonic volume, including when one fixes the distinguished triple and tests a residual coordinate. Conditions involving only the distinguished triple are retained exactly. For the harmonic sums one may use a mesh of width $L^{-3}$ in the fixed positive exponent ranges. PNT by partial summation gives an arbitrary inverse log error per mesh interval, and the number of cells is a fixed power of $L$. Densities and the truncated row function in (A) are bounded and Lipschitz on the pieces. Boundaries cost their strip volume. Repeated factors cost a power saving as in the mass review. This gives the indicated precision for the full masses and after grouping triple rows, since taking a minimum is Lipschitz and the sum of $1/d$ over eligible triples is bounded.

The prime mass in these units is $1+O(L^{-2})$. Each singleton of an erased triple must have exponent below $g-(\log 2)/L$. Compared with the limiting erased-triple region this loses at least $c/L$ for a fixed $c>0$. For instance let the first exponent be in $(g-(\log 2)/(2L),g)$ and the second in $(.24,.25)$, keeping the third near $.25$. Thus $B_J/(H/L)\ge B'+c'/L$ eventually for some $c'>0$. On the other hand every surviving small pair complementary to a protected-side triple has product $< n/x^h\le x^{1-h}$. Enlarging the allowed distinguished-triple cutoff to $x^\alpha$ can only increase capacity. The two positive sums with their coefficients in the identity are therefore at most $(H/L)(\mathcal C(h,\alpha)+O(L^{-2}))$ plus the summed discrepancies. Taking $A>4$ excludes equality $\mathcal C(h,\alpha)=B'$ for this pointwise problem.

## 5. Two-dimensional certificate

For $h\le.506$ write $w=t-3\nu$, $m=\nu+wz$, $1/3\le z\le1$, $b_0=\max(\nu,t-2m)$ and $s=1-t$. Selecting the maximum of three primes costs a factor 3 and integrating the other coordinate from $b_0$ to $t-m-b_0$ gives density
\[
 R(w,z)=\frac{w}{m(t-m)s}\log\frac{t-m-b_0}{b_0}.
\]
Define $f=U'-U(h)$ and $c$ as the integral in (A) without the factor 4. The whole loss $f$ can be counted **once** by marking the largest pair. Both pair coordinates must be at least $m$. Their unordered integral relative to $1/s$ is $\log((s-m)/m)$, positive throughout this range since $2m<s$. Therefore
\[
 \begin{aligned}
 f&=\int_{\theta-3\nu}^{h-3\nu}\int_{1/3}^1
          R(w,z)\log((s-m)/m)\,dz\,dw,\\
 c&=\int_0^{\alpha-3\nu}\int_{1/3}^1 R(w,z)
             \min(1,2.30\log((1-h-m)/(h-t+m)))\,dz\,dw .
 \end{aligned}
\]
The logarithm in $c$ is positive on the four certified domains. The combinatorial factor for $f$ is still $1/(3!2!)$, with the unique largest pair and the other three factors unordered.

Using the [shifted numerical endpoints](audit-switched-numeric.md), the following intervals for $\mathcal C(h,\alpha)-B'$ are outward integers in units $10^{-12}$. The last two rows use $\alpha=1-h$.

| $h$ | $\alpha$ | mesh count $d$ | lower | upper |
|---:|---:|---:|---:|---:|
| .505899 | .499999 | 480 | 389798 | 1223910 |
| .505900 | .499999 | 1200 | -165617 | -31742 |
| .504106 | .495894 | 550 | 168367 | 803789 |
| .504107 | .495893 | 450 | -1235909 | -286943 |

Split at $z=1/2$ and use $d$ equal midpoint pieces on each axis of each rectangle. The following are absolute upper bounds on each smooth piece. Here $A=w/(m(t-m)s)$, $\lambda=\log((t-m-b_0)/b_0)$ and $\psi$ is the final multiplier of $R$ in either integral, including clipping.

| function | value | $w$ | $ww$ | $z$ | $zz$ |
|---|---:|---:|---:|---:|---:|
| $A$ | 2.76 | 80 | 1695 | 1.68 | 1.58 |
| $\lambda$ | .202 | 3.37 | 11.32 | 1.212 | .653 |
| $R$ | .56 | 26 | 920 | 3.7 | 6.3 |
| $\psi$ | 1.1 | 19 | 96 | 1.43 | .48 |

For verification $w\le.06$, $m\ge\nu$, $t-m\ge2\nu$, $s\ge.49396$. The reciprocal product in $A$ is below 46, with log-derivative bounds $12.14,61$ in $w$ and $.606,.204$ in $z$ for orders one and two. For $\lambda$ the two arguments before taking the ratio are $\nu+wz,\nu+w(1-2z)$ on the left and $\nu+w(1-z),\nu$ on the right. The $w$ slopes have the same sign, so the derivative differences are bounded by the larger absolute term. For $\psi$ the first log arguments $s-m,1-h-m$ exceed $.285$ and the second arguments exceed $.148$. The $w$ slopes in the first integral are bounded by $2,1$ and in the second by $1,2/3$. Both $z$ slopes are bounded by $.06$. The product rule now gives second derivative bounds $2100,19$ for the integrands. The clipping boundary is a single affine comparison along each fixed-coordinate line. At the possible kink the derivative jumps are at most $11,1$ respectively, from $R$ times the derivative of the unclipped multiplier.

For an interval of length $l$ with second derivative bound $M$ and one derivative jump of size at most $J$, the midpoint error divided by $l$ is at most $(Ml^2+3Jl)/(24d^2)$. Subtract a multiple of the positive part centered at the kink. It costs at most $J(l/d)^2/8$ in the one cell meeting it, and the remainder has Lipschitz derivative. Add these relative-to-length bounds on the two axes and multiply by the area. There is no jump for $f$.

The code below uses exact integer arithmetic. For $\log(a/b)$ the ratio $z_0=(a-b)/(a+b)$ is in $[0,.4]$, checked by the bounds above or directly at the sample points. The odd series through 27 has tail at most $2(.4)^{29}/(29(1-.4^2))<2.4\cdot10^{-13}$. Flooring at $K=10^{15}$ in the Horner evaluation contributes less than $100/K$ by the geometric contraction $\le.16$ and the series derivative bound $2/(1-.16)$. The computed ratio is floored within $1/K$. The final $10^{-10}$ allowance covers these errors, the product rounding and clipping on both integrals even after applying $13.8,4$. The calculations for the two pairs of endpoints ran locally with exit code zero.

~~~python
from fractions import Fraction as Q
K=10**15
A=[2*K//i for i in range(1,28,2)]
def lg(a,b):
    z=(a-b)*K//(a+b)
    assert 0<=z<=2*K//5
    zz=z*z//K
    t=0
    for p in reversed(A):
        t=p+t*zz//K
    return t*z//K
def calc(h,d,cut):
    D=10**6 * (2*d)*(12*d)
    U=D//10**6
    v=148680*U
    H=h*U
    total=[]
    for F in [True,False]:
        w0=(500001-3*148680 if F else 0)
        r=(h-500001 if F else cut-3*148680)
        z=0
        for i in range(d):
            w=w0*U+r*(2*i+1)*(U//(2*d))
            t=3*v+w
            s=D-t
            for p,q in [(4*d,1),(6*d,3)]:
                acc=0
                for j in range(d):
                    m=v+(w//(12*d))*(p+(2*j+1)*q)
                    b=max(v,t-2*m)
                    L=lg(t-m-b,b)
                    C=lg(s-m,m) if F else min(K,23*lg(D-H-m,H-t+m)//10)
                    acc+=w*D*D*L*C//(m*s*(t-m)*K)
                z+=q*acc
        total.append(Q(z*r,6*d*d*10**6*K))
    f,c=total
    return f,c
def cert(h,d,cut=499999):
    f,c=calc(h,d,cut)
    ef=Q(6,1000)*Q(2,3)*(2100*Q(6,1000)**2+19*Q(1,2)**2)/(24*d*d)
    eg=Q(54,1000)*Q(2,3)*(2100*Q(54,1000)**2+19*Q(1,2)**2+
             3*(11*Q(54,1000)+Q(1,2)))/(24*d*d)
    err=Q(138,10)*ef+4*eg+Q(1,10**10)
    lo=Q(138,10)*(Q('.003850423591')-f)+4*c-Q('.056052483306')-err
    hi=Q(138,10)*(Q('.003850423594')-f)+4*c-Q('.056052483052')+err
    print(h,d,cut, [a*10**12//1 for a in (f,c,err,lo)],-((-hi)*10**12//1))
cert(505899,480)
cert(505900,1200)
cert(504106,550,495894)
cert(504107,450,495893)
~~~

## 6. Implications for tests on genuine primes

The whole one-sided band through $.505899$ admits pointwise equality to the model, including every selected subbox, every individual multiple and every weight or interval supported there. Discrimination by more accuracy on the same family fails for this allocation. This statement compares to $b_n$ and makes no assertion that genuine primes agree pointwise with the model. In particular the model can have mass on nonunits of $N$ at large primes.

At $h=.505900$, take $\mathcal H_+$ to be the squarefree three-prime products in $(D_0,x^h]$ with factors above $x^\nu$ coprime to $N$. Put $T_+=\sum_{q\in\mathcal H_+}1/q$ and $A_+(v)=\sum_{q\in\mathcal H_+,\ q\mid N-v}1$. Discarding the coprimality restriction temporarily, each quintuple having a triple in that band contributes its nonnegative increment at least once. Its contribution to the unit equation is at most six times this increment. All remaining increments have total capacity at most $(\mathcal C(h,g)+o(1))\Pi$ by (A), since deleting the affected increments only relaxes the triple constraints. Hence the full-band excess is at least $(31742\cdot10^{-12}/6-o(1))\Pi$. Omitting triples sharing a prime with $N$ costs $o(\Pi)$ by the fixed floor, bounded prime harmonic mass and $b_n\ll L$. It follows that every comparison in this template must have
\[
 \sum_{n\in I}A_+(N-n)(a_n^*-b_n)\ \ge\ 5\cdot10^{-9}\Pi
\]
eventually. The primary term for $b$ follows by the integer calculation of §1, with endpoint total $O(x^{.505900+o(1)})$. Thus a sufficient genuine-prime test to distinguish this **whole template** would be
\[
 \limsup_{N\to\infty,\ N\ {\rm even}}
 \frac{\displaystyle\sum_{x\le p<3x/2,\ p\ {\rm prime}} A_+(p)\log p-xT_+/2}
      {S(N)\Pi}
 <5\cdot10^{-9}.
\]
The denominator here has no $T_+$ factor because the capacity deficit was measured in units of $\Pi$ on the whole band. At smaller moduli including visible triples, exact signed cancellation within each triple row prevents the same inference from failures of pointwise protection alone. No test above excludes other templates, larger ceilings or an actual exceptional even integer.
