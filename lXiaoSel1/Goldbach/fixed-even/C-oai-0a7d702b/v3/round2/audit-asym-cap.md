# Independent review of the asymmetric capacity and its cutoffs

12 December 2026, spectral. Audit 72. All four frozen inputs matched. The [reviewed paper](asym-cap.md) has SHA-256 d08a05a6be4051b92a41d8ad6508cc087d30c9a4e79cea60c1f753107118b0ba.

**Pass for the restricted deficit $\Delta>.0051415317$, for the one-mark slack and for the two leading thresholds.** The independent lower bound in §4 is $\Delta>.0042356$ even granting every visible triple row its full compensator budget. This second calculation needs no numerical clipping and suffices against $.004223$ in unit capacity. I retain the $3.30$ ceiling, signs, compensator supports and maximal interval estimates of the [specified comparison](variable-cap-wall.md). None of these inequalities tests genuine primes without a separate estimate for those primes.

## 1. Necessity, incidence and attainability

Use the paper's $\nu=.14868,\ \theta=.500001,\ g=.499999,\ \alpha=2.30$, with $A=.156,\ h=.520$ and either no additional cuts or $B=.3333,\ C=.2155$. On a marked multiple only an upward quintuple change can occur. An erased triple divisible by the three-prime modulus would equal that modulus, outside $(x/2,x]$. A compensator has one prime $>x^\theta$ and residual product $<x^g/2$. No label of the mark is that large and the mark itself exceeds $x^\theta$. Ignoring marks sharing a prime with $N$ costs $O(L x^{1-\nu})=o(\Pi)$ since $N$ has $O_\nu(1)$ prime factors above the floor and a changed product has at most ten marks.

By the Möbius and visible-row equations of [audit 63, §3](audit-critical-cap.md), the required unit total is $(B'+o(1))\Pi$ and the row budgets hold with summed $o(\Pi)$ slack. Removing all marked increments leaves the other rows feasible as upper constraints. A removed increment $u_n$ contributes $6u_n$ or $4u_n$ to the unit total and at least $u_n$ to the incidence sum. Hence $6E/\Pi\ge B'-C_0-o(1)$. This is a necessary condition on the **sum** over the family. There is no lower bound of this size on every individual slice. In particular a comparison with $6E/\Pi\le .004223+o(1)$ fails already by §4.

The remaining unmarked maxima and any needed fraction on $\mathcal F$ with exactly one mark can be realized simultaneously. The latter cost one incidence per six units and consume no $\mathcal G$ triple budget. The uniform bounds on singleton and pair compensators hold for arbitrary smaller increments by [the finite audit §2](audit-variable-cap-criterion.md). The positive one-mark slack ensures feasibility on each cell for every fixed partition power, then on a slow diagonal. This proves the strict-sided sharp leading threshold in the reviewed paper, leaving the exact equality case undecided.

## 2. Geometry and clipping

Sort the five coordinates as $a\le b\le c\le d\le e$. Write $s=a+b+c$, $p=a+b$, $S=1-s$. For $\mathcal F$ all triples exceed $\theta$ in the limit off null faces. For $\mathcal G$ the distinguished triple satisfies $s<g$ and is the smallest three, since its largest cross pair requires $d>\theta-p>c$. All other triples exceed $\theta$. The upper restrictions on the sorted marked labels are coordinatewise downward closed. Consequently $(a,b,c)$ detects the first mark on $\mathcal F$, and $(a,b,d)$ detects a further mark there or the first mark on $\mathcal G$. The condition for this latter test after $a\le A,\ p<B$ is $d<D=\min(C,h-p)$. For $\mathcal G$, $c\le g-2\nu<C$ and $D>\theta-p$. For marked $\mathcal F$, $D\ge c$. Throughout the tested ranges $D\le.525-2\nu<S/2$. The boundaries cost zero limiting volume.

With $s,c$ fixed, $a$ ranges from $l=\max(\nu,s-2c)$ to $u=\min(A,p/2)$. Integrating $1/(a(p-a))$ gives the positive-part log divided by $p$ in the draft, with additional factor $1/c$. Sorting accounts for all permutations. For the ordered residual pair the integral from $y$ to $S/2$ is $J(y)=S^{-1}\log((S-y)/y)$. This gives $J(c)$ for all marked $\mathcal F$ and $J(D)$ for exactly one mark. For a fixed distinguished triple, the unrestricted and surviving $\mathcal G$ masses before row truncation use $J(\theta-p)$ and $J(D)$ respectively. The compensator has density $1/S$. Their difference in available increments is therefore
\[
  \frac{\min(1,\alpha S J(\theta-p))-\min(1,\alpha S J(D))}{S}.
\]
The two budgets must be clipped separately. Applying one cap to the difference could overstate the loss. The unrestricted integral $G$ uses no cuts and $A=.2$ is redundant as $a\le g/3$. This proves
\[
 \Delta=B'-13.8U'+13.8F-4G+4G_{\rm loss}.
\]
The limiting passage follows as in [audit 63, §2](audit-critical-cap.md), retaining cuts on the fixed triple and interval cuts on the ordered remaining prime. All cuts move by $O(1/L)$ from the finite thresholds, the floor is positive and the two minima are Lipschitz. The prime harmonic mass $T_\infty$ uses the same sorted measure on $\theta<s<h$, without the residual pair.

## 3. Submitted programs and errors

Both unmodified programs ran with exit code zero. [asym-cap.py](asym-cap.py) has digest 137cca1c25e23d47adb82d57eae7d8628d4cbab7b74f303e8a05c6623e8cd084 and asym-cut.py digest 4ff8a8356d4b7f54eb6d0665c8c1c58eeb06e16e3aa801616f67edb478461894. The cumulative floors and the auxiliary full-domain threshold table agree with the outputs. I also read the returned rationals beyond the printed digits. In units $10^{-18}$ the restricted floors for $T,F,F_1,G,G_{\rm loss}$ before error allowances are respectively
\[
 780736579935791,\quad688188376077616,\quad559399112137955,\quad
 2006419978722322,\quad188393721915938 .
\]
The returned deficit brackets rounded outward are
\[
 \begin{aligned}
 .005141531799445567&\le\Delta_{\rm cut}\le .005141532530845568,\\
 .005415823970326261&\le\Delta_{\rm full}\le .005415824781726262 .
 \end{aligned}
\]
The full loss before allowances has floor $201029882567863$ in the same units, so even its double error fits the printed interval. The use of $U'$ above and $B'$ below for the lower bound has the correct sign. The script charges two errors in $G-G_{\rm loss}$ for the cut and three for the full calculation. The lower bounds on $13.8F_1-\Delta$ exceed $.0025781750$ and $.0024923678$, respectively. Dividing the deficits by $6T_\infty$ with opposite endpoints reproduces the two threshold intervals.

For the quadrature proof I checked the following points.

* The changes of branch for $l,u$ and the nonempty interval test use $c=(s-\nu)/2,s-2A,(s-A)/2$ together with $s/3,s-2\nu$. The extra cuts use $c=s-B,C,s+C-h$. At a saturation switch $y=\zeta S$ where $\zeta=(1+\exp(10/23))^{-1}$. For $y=k-s+c$ the line is $c=\zeta-k+(1-\zeta)s$, and $y=C$ gives the extra vertical cut. The degree-29 exponential bracket moves $\zeta$ by less than $10^{-30}$. The two branches coincide at the exact switch and have uniformly bounded slopes nearby, so the switch error is negligible. The 32-node moments and positivity were checked by exact arithmetic in both runs.
* On the active cells the three intervals for affine arguments in §5 of the paper contain the indicated quantities. At radius $3.75$ the relative displacement is at most $3.75(.04)/.188<.80$. Each complex log has modulus at most $|\log(.188)|+\log 5<3.4$ by its series about the midpoint. For the largest product use $13.6$ for the four logs, $2(2.30)(6.8)$ for the clipped difference on fixed branches, and $125/(.188\cdot.2995\cdot.515)$ for the reciprocal product. This is below $3\cdot10^6$. The degree-30 Cauchy tail is at most $3\cdot10^6(4/15)^{31}/(1-4/15)<6.6\cdot10^{-12}$. Under the cell substitution each monomial of total degree at most 30 has degree at most 30 on each axis, increased by one on the first axis by the Jacobian. Positivity and total area below $.01$ charge at most $1.32\cdot10^{-13}$.
* At scale $P=10^{22}$ the atanh tail after power 51 is below $5/P$. In Horner evaluation the contraction is at most $.1764$, the scaled square error below $1.84/P$, and the internal polynomial magnitude below $2/(1-.1764)$. These give rounding error below $30/P$. Affine endpoints and interpolation each need only finitely many floors, with coordinate errors bounded by $25/P$ including the subtractions in $s-2c$ and $S-D$. As every real factor is above $.14$, the four log arguments together cost less than $2000/P$ including arithmetic. Using $cp>.04$, Jacobian weight below $.005$ with error $25/P$ and $S>.47$ yields the stated $40000/P$ bound per node. There are at most $47\cdot9\cdot32^2$ nodes per integral, costing below $1.74\cdot10^{-12}$. Thus $10^{-11}$ per integral suffices.

For the optional omitted-region estimate, the integral for $\mathcal G$ is an upper bound by allowing the displaced third coordinate from $b$ to $g-a-b$ and dropping its cap. At the last maximization on $s=\theta$, fixed $b$ requires $a\le\min(A,b,\theta-2b)$. When the last bound binds, $c=b$ and the upper expression is $13.8J(b)$, decreasing in $b$. Otherwise the paper's derivative comparison applies. This spells out the ordering boundary and leaves the maximum at $a=b=\nu$. The proposed $19.351$ upper bound follows.

## 4. A second certificate independent of the clipped integrals

Ignore all restrictions and even the sizes of eligible increments in $\mathcal G$ except for the visible row budgets. Then
\[
 G-G_{\rm loss}\le\int_0^{g-3\nu}
    \frac{w^2\,dw}{12\nu^2(\nu+w)(1-3\nu-w)}.
\]
Indeed at $a+b+c=3\nu+w$ the projected triangle area is $w^2/2$, the unordered factor is $1/6$ and $abc\ge\nu^2(\nu+w)$ by expansion. Integrate $w^2$ exactly on each cell and minimize the two variable denominator factors separately.

Compute $F$ from the sorted variables $s,a,b$, with $c=s-a-b$. Partition $[\theta,h]\times[\nu,A]$ into $n^2$ rectangles. In one rectangle with endpoints $s_0,s_1,a_0,a_1$, keep only the common interval
\[
 \max(a_1,s_1-a_0-C)\le b\le\min((s_0-a_1)/2,B-a_1).
\]
Divide it in $m$ pieces. On a piece with right endpoint $b_1$ one has $abc\le a_1 b_1(t-b_1)$, $t=s_1-a_0$, by monotonicity up to $t/2$. Put $Q=1-s_1$. Since $1-2c/S\ge z(b)=1-2(t-b)/Q>0$,
\[
 J(c)\ge \frac{2}{1-s_0}\left(z(b)+z(b)^3/3+z(b)^5/5\right).
\]
The polynomial in $b$ is convex on this range. Its midpoint value bounds its mean below on each piece. The following independent integer calculation floors the contribution of each piece and rounds the visible-row allowance upward. It reuses only the earlier [shifted endpoints](audit-switched-numeric.md) for $B',U'$.

~~~python
P=10**20
def independent(n,m):
    D=10**6*n*2*m
    U=D//10**6
    v=148680*U
    da=7320*(U//n)
    ds=19999*(U//n)
    f=0
    for i in range(n):
        s=500001*U+i*ds
        Q=D-s-ds
        q2=Q*Q
        for j in range(n):
            a=v+j*da
            t=s+ds-a
            b0=max(a+da,t-215500*U)
            b1=min((s-a-da)//2,333300*U-a-da)
            if b1<=b0:continue
            assert (b1-b0)%m==0
            db=(b1-b0)//m
            A=2*P*D*da*ds*db
            B=15*Q**5*(D-s)*(a+da)
            for b in range(b0+db,b1+1,db):
                z=Q-2*t+2*b-db
                assert 0<z<Q and 2*b<=t
                f+=A*z*(15*q2*q2+5*q2*z*z+3*z**4)//(B*b*(t-b))
    g=0
    w0=0
    for i in range(1,n+1):
        w=53959*(U//n)*i
        g-=(-P*D*(w**3-w0**3))//(36*v*v*(v+w0)*(D-3*v-w))
        w0=w
    gap=56052483052*10**8-4*g+69*(f-3850423594*10**8)//5
    print(n,m,f,g,gap)
independent(512,12)
~~~

The resulting integers at scale $10^{20}$ give
\[
 F\ge .00068641130622379195,\qquad
 G-G_{\rm loss}\le .00203837637163778835,\qquad
 \Delta\ge .00423560799413717551.
\]
This last deduction does not need one-mark attainability, the saturation geometry, or the precise value of $T_\infty$. It is on the scale of the unit equation, so a budget stated in incidence units must be multiplied by six first.
