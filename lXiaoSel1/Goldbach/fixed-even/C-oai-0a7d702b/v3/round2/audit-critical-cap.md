# Independent review of the critical protection interval

12 December 2026, spectral, audit 63, assignment 1. Both frozen inputs matched. The [reviewed paper §§3–6](audit-avoid-triples.md) has SHA-256 0f1a2709908c21329663ce5af71aef4815dc889900ae9840b9da1cd472147e1e. I used the [finite model](variable-cap-wall.md), [finite row audit](audit-variable-cap-criterion.md), [realization audit](audit-variable-cap-realization.md), [model prime estimate §2](audit-switched-wall.md) and [earlier numerical endpoints §3](audit-switched-numeric.md) with the last digest dc576b051ac27544a18f4a967056009dba91a7e5df417102cc55cb9e791949d8 (case insensitive).

**Pass for the stated comparison, both open endpoint brackets, the failure at equality and the sufficient genuine-prime test.** Keep the exact classes and signs, finite cutoff, pointwise ceiling $3.30b_n$ and maximal interval estimates. For the symmetric path after $h=1-3\nu$, interpret the lower exponent in the capacity formula as $3\nu$ if it would be smaller. No changed product has a triple below $x^{3\nu}$. The numeric crossings precede this extension. Sections 5 and 7 below give separate additions. Section 7 derives an aggregate signal at the exact one-sided critical exponent. Neither the reviewed argument nor this review establishes cancellation on the specified genuine-prime sums for every sufficiently large even integer.

## 1. Which moduli can be seen

Use $N=2x$, $I=(x/2,x]$, $L=\log x$, $\Pi=x/(2L)$, $\nu=.14868$, $g=.499999$, $\theta=1-g$, $X_0=x^g/2$, $D_0=x^\theta$. Write $w_n=a_n^*-b_n$, with $b_n$ the dense model. Require pointwise $w_n=0$ on multiples of **every** three-prime divisor in $[Y,x^h]$, $\theta\le h\le.6$, with $Y=X_0$ or $Y=x^\alpha$, $3\nu\le\alpha\le g$. In the first case set $\alpha=g$ in the limiting integral.

Only changed squarefree products of primes $>x^\nu$ matter. A changed prime has no triple, and a three-factor product in $I$ is itself larger than $x^{.6}$. On a compensator $dq$, $d<X_0$ has one to three primes and $q>D_0$ is prime. Every triple involving $q$ exceeds $x^{\theta+2\nu}>x^{.6}$. A triple avoiding $q$ must equal $d$. This compensator can be charged only by quintuples of $\mathcal G$ with distinguished triple $d$. If $d$ is protected all such increments are zero. Therefore forbidding increments exactly at quintuples with a protected triple suffices. Necessity holds because the changed classes are disjoint.

In $\mathcal F$ all ten triples exceed $D_0$. In $\mathcal G$ precisely one triple is below $X_0$ and the other nine exceed $D_0$. This follows by complementing the small pairs using $n>x/2=X_0D_0$. It also explains why $X_0$ and $x^g$ as lower endpoints are equivalent, and why the upper interval can start just above $D_0$ for the one-sided aggregate test. For $\alpha<g$ a visible triple may have total discrepancy zero although the individual changes on its multiples are nonzero.

## 2. Capacity, strictness and monotonicity

In a cell $J$ let $M$ denote the $b$-mass, $B_J=M(\mathcal P)-2M(\mathcal C)$, $u_n=w_n$ on the two upward classes, and $\mathcal G_d$ the row with distinguished triple $d$. The unit equation has left side $6\sum_\mathcal F u_n+4\sum_\mathcal G u_n$. The coefficients follow by restoring the nonunit marginals, or by the truncated Möbius sum below. With superscript $o$ denoting eligible quintuples after deletion, the finite maximum in that equation is
\[
 13.8 M(\mathcal F^o)+4\sum_{d<X_0}
       \min\{2.30 M(\mathcal G_d^o),M(\mathcal U_d)\}.
\]
The rows are disjoint. Fill the allowed $\mathcal F$ products and the allowed part of each $\mathcal G_d$ to the indicated maximum, then scale together. The prior uniform pair and singleton bounds even at increment $2.44$ are respectively $.809$ for removal and $1.949$ for addition. Thus these compensators stay within $[0,3.30b_n]$. The finite maximum is attained. Feasibility requires $B_J$ in the closed interval from zero to that maximum.

In limiting exponents the allowed $\mathcal F$ region has every pair sum $<1-h$, with projected mass $U(h)$. For a visible triple $a,b,c\ge\nu$ put $t=a+b+c$, $m=\max(a,b,c)$ and $s=1-t$. Require $t<\alpha$. Pairs internal to that triple have sum $\le g-\nu<.4$. To keep the other six cross pairs small enough, each of the residual coordinates $v,s-v$ must be $<1-h-m$. Thus
\[
 h-t+m<v<1-h-m,\qquad h-t+m\ge\theta-2g/3>\nu .
\]
An empty interval contributes zero. Dividing the unordered residual pair density by the compensating prime density $1/s$ gives
\[
 \frac{s}{2}\int_{h-t+m}^{1-h-m}\frac{dv}{v(s-v)}
   =\log\frac{1-h-m}{h-t+m}
\]
when nonempty. The remaining factor $1/6$ counts the unordered visible triple. Consequently the limit of the cell maximum in units $|J|/L$ is
\[
 C(h,\alpha)=13.8U(h)+4\int_{\substack{a,b,c\ge\nu\\t<\alpha}}
       \min\!\left(1,2.30\left[\log\frac{1-h-m}{h-t+m}\right]_+\right)
                      \frac{da\,db\,dc}{6abc\,s}.
\]
This recovers (A), including the factor 4 outside the clipped rows. The uniform fixed-floor model estimate applies for each fixed partition power, since all restrictions are finitely many exponent inequalities and the remaining variable always has a fixed positive floor. Endpoints move by $O(1/L)$ and can be taken by fixed enlargements and contractions. Taking a minimum is Lipschitz. A strict surplus over $B'=\lim B_J/(|J|/L)>0$ works in every cell and allows the slow diagonal for maximal estimates. A strict deficit even on $I$ precludes a solution.

For any $.4<r<g$ put two entries near $r/2$ and the other three near $(1-r)/3$. All exceed $\nu$ and the first pair is uniquely largest in a neighborhood. This proves strict decrease of $U(h)$ up to $.6$ by choosing $r$ strictly between successive pair cutoffs. The row term decreases weakly with $h$ and increases weakly with $\alpha$. All terms are continuous by bounded convergence. At $h=.6$ the two largest coordinates have sum at least $.4$, and $2(.4-m)\le .8-2t/3<1-t$ for $t\le g$, so the row term vanishes as well. Along $\alpha=1-h$, extend by an empty visible domain once $1-h\le3\nu$. The four signs below therefore bracket unique roots on the two paths.

## 3. The top interval and the equality endpoint

Set $J=(x-H,x]$, $H=x/L$. At a point of $\mathcal P,\mathcal C,\mathcal F,\mathcal G$ respectively,
\[
 \sum_{d\mid n,\ d\le D_0}\mu(d)
       =1,\quad1-3,\quad1-5+10,\quad1-5+9-1.
\]
On $dq\in\mathcal U_d$ all visible divisors divide $d>1$, giving zero. The first two classes are erased. Thus the maximal interval estimate with the divisor weight omitted implies
\[
 -B_J+6\sum_{\mathcal F\cap J}u_n+4\sum_{\mathcal G\cap J}u_n
       =O_A(xL^{-A}).
\]
For each visible triple $d$, the only contributions on its multiples are its own positive row and the compensator of $d$. Nonnegativity bounds the row in $J$ by $M_J(\mathcal U_d)+|\sum_{n\in J,\ d\mid n}w_n|$. The sum of these extra errors is $O_A(xL^{-A})$. This uses the **sum** of maxima and tolerates transfers between cells.

For precision, if the fixed initial factors multiply to $k$ then over the full interval of the last prime one has
\[
 \int_{(x-H)/k}^{x/k}\frac{du}{\log u}
 =\frac{H}{k\log(x/k)}(1+O_\nu(L^{-2})).
\]
The logarithm moves by $O(1/L)$ and is bounded below by a positive multiple of $L$. The model prime error is $O_A((x/k)L^{-A})$ uniformly over the endpoints. In [the fixed multiplier argument](audit-switched-wall.md) all factors of $k$ exceed the small sieve primes, the final scale is at least a fixed power of $x$, and the local normalization differs from one by $O(L/\exp(L^{1/10}))$. The arbitrary log saving there absorbs division by $H/L$ and the sum over the bounded prime harmonic mass. For a fixed row $d$ use scale $H/(dL)$ and then sum with $\sum_d1/d=O(1)$. Repeated factors among fixed or residual primes cost a power saving, including a residual prime coinciding with one of the three prescribed ones.

Here $\log n/L=1+O(L^{-2})$. Freezing the last coordinate at $1-\log k/L$ can affect a cut only on a strip of this width in the other coordinates. For a fixed distinguished triple keep the cuts on that triple exact. The free pair inequalities involve one residual coordinate at a time and a fixed bound, so their strips are uniform even near an empty feasible interval. The distinguished pair itself is already large by complementation. Prime harmonic sums on the remaining fixed positive powers may be taken on a mesh $L^{-3}$ with arbitrary fixed log savings per box by partial summation of the prime number theorem. The densities are bounded and piecewise Lipschitz. Cells touching a cut have total volume $O(L^{-2})$ including the strips. The same argument applies after clipping the row function. This proves an absolute $O(L^{-2})$ error in units $H/L$ when the true finite cutoff is preserved.

Let $F_2(t)=2\log((t-\nu)/\nu)/t$ for $t>2\nu$. Put $B(\gamma)=1-2V_3(v_i\ge\nu,\ \max v_i<\gamma)$ on the simplex of sum 1. Near $g$ at most one coordinate can be above $\gamma$, hence
\[
 B(\gamma)=B'+\int_\gamma^g F_2(1-r)\,\frac{dr}{r}
\]
by counting the three choices of the largest coordinate with factor $2/3!$. The actual threshold is $g-(\log2)/L$. The prime mass is $1+O(L^{-2})$ in the stated units, so
\[
 B_J/(H/L)=B'+(\log2)\frac{F_2(\theta)}{gL}+O(L^{-2}).
\]
This gives the strict first-order term claimed in the paper. Each pair complementary to a triple above $x^h$ has product $< n/x^h\le x^{1-h}$. The allowed visible triple cutoff can be enlarged to $x^\alpha$. Thus the maximum on protected products is bounded above by $C(h,\alpha)+O(L^{-2})$ in the same units, apart from the summed discrepancies. Taking $A>4$ excludes equality for pointwise protection. The proof needs the finite factor $1/2$ and the maximal estimate or an adequate substitute for it.

## 4. Submitted numerical proof

In the loss $f=U(\theta)-U(h)$, mark the unique largest pair outside a null set. Its complementary triple has sum $\theta<t<h$ and maximum $m$. The two marked coordinates must both be at least $m$. Throughout these tests $2m\le2(t-2\nu)<1-t=s$, and their unordered integral divided by $1/s$ is $\log((s-m)/m)$. No multiplicity of near-largest pairs remains. For the other integral, denoted $c$ in the reviewed calculation, $1-2h+t-2m\ge 1-2h+4\nu-t>0$ at all four test points.

Choosing the maximum of the triple in three ways, set $w=t-3\nu$, $m=\nu+wz$, $b_0=\max(\nu,t-2m)$. The next coordinate runs between $b_0$ and $t-m-b_0$. Its integral contributes $2\log((t-m-b_0)/b_0)/(t-m)$. With $dm=w\,dz$ at fixed $t$, this gives precisely the submitted $R$, as $3\cdot2/6=1$.

I checked the derivative enclosures on each side of $z=1/2$. For $P=1/(m(t-m)s)$ the crude bounds from the three denominators are
\[
 P<46,\qquad |(\log P)_w|<12.14,\quad |(\log P)_{ww}|<61,\quad
 |(\log P)_z|<.606,\quad |(\log P)_{zz}|<.204.
\]
In particular $|(wP)_{ww}|\le46(2\cdot12.14+.06(61+12.14^2))<1695$. For the logarithm of the ratio involving $b_0$, the $w$ slopes are nonnegative and at most $1/2$ on each branch. The $z$ slopes have magnitudes at most $.06,.12$, and the second derivative is a difference of squares. These give the displayed row for $\lambda$. The product bounds for $R$ follow, with second derivatives below $913,6.20$.

For the last multiplier $\psi$, use the two argument floors $.285,.148$. In the clipped branch the $z$ second derivative is bounded even by the sum $2.30(.06)^2(.285^{-2}+.148^{-2})<.479953$. The $w$ derivatives through order two are bounded by $19,96$ using the slopes $2,1$ or $1,2/3$ with the factor $2.30$ only in the latter case. These bounds give the integrand second derivatives below $2100,19$ on smooth pieces, and jumps below $11,1$ as $\psi$ is continuous. The clipping test becomes affine along each coordinate line. Removing one hinge leaves a function with Lipschitz derivative. The midpoint error for the hinge on a cell of width $l/d$ is at most $J(l/d)^2/8$ for derivative jump $J$. Adding the smooth error and using positivity along the other axis gives exactly the submitted error formula.

The midpoint code uses $D=10^6(2d)(12d)$, so $w$ in integer units is a multiple of $12d$. The two angular grids have lengths $1/6,1/2$ and weights in ratio $1:3$. The atanh argument is at most $.4$ in all cases. For the marked-pair log one uses $m\ge t/3$ rather than the bare floor alone. The omitted odd series and fixed-point errors together are below $4\cdot10^{-13}$ per log, comfortably inside the $10^{-10}$ combined allowance after integration. The unmodified embedded program ran with exit code zero and returned the four outward pairs in units $10^{-12}$,
\[
 [389798,1223910],\quad[-165617,-31742],\quad
 [168367,803789],\quad[-1235909,-286943].
\]

## 5. Independent integral check

I changed the coordinates to $w=t-3\nu,\ r=m-\nu$. The density becomes $\lambda/(m(t-m)s)$ against $dr\,dw$, with $w/3\le r\le w$. Split at $r=w/2$ for the two analytic forms of $\lambda$. Write
\[
 \rho_*=\frac{\exp(10/23)}{1+\exp(10/23)}.
\]
The clipping test in $c$ is now $r\le b+\rho_* w$, with $b=1-h-\nu-\rho_*(1-3\nu)$. Replace $\rho_*$ by a rational $\rho$ with $0<\rho_*-\rho<2\cdot10^{-14}$ using the Taylor bracket in the code. The crossing with $r=w$ is $w=b/(1-\rho)$ after this replacement. The clipping line lies above $w/2$ and crosses $r=w$ inside the integration range. There are two analytic pieces for $f$ and four for $c$. A discrepancy at the approximate clipping line is confined to a strip of width at most $2\cdot10^{-14}$ in $r$, length at most $.06$ in $w$. The real density before the multiplier is at most $46\cdot.202$ and either multiplier on this strip is below $1.1$. The resulting integral error is below $10^{-13}$.

On each piece set $w=p+(q-p)x_1$, $r=(1-x_2)l(w)+x_2u(w)$ for the two affine bounds $l,u$ and $0\le x_i\le1$. The Jacobian is $(q-p)(u-l)$. Along either coordinate the denominators and log arguments are affine with slopes at most $.12$ in magnitude, and the real arguments are at least $.148$. On each complex disk of radius $1/2$ about the real coordinate, the log arguments move by at most $.06$. The log variation for each is below $.06/(.148-.06)<.682$. The three denominator moduli exceed $.088,.237,.433$. The Jacobian is bounded by $.0054$ since $u-l\le.06$ and $|u'-l'|\le1$. The two logarithmic factors with their coefficients have absolute bounds $1.57,4.3$ on the disks, using the unclipped analytic formula separately on the part where it is selected. The product including the Jacobian is bounded by
\[
 .0054\cdot1.57\cdot4.3/(.088\cdot.237\cdot.433)<5 .
\]
Cauchy's derivative estimate therefore bounds each pure eighth derivative by $5\cdot 8!\cdot2^8$.

Use the positive seven-node closed rule of degree seven on each of $n=40$ equal subintervals. The moments through degree seven are checked in the program. Taylor expansion about the center of a subinterval bounds the pointwise remainder by $5/n^8$. Integration and the positive rule together cost at most $10/n^8$ on an axis after normalization. The tensor product thus costs at most $20/n^8$ per piece. At scale $10^{20}$ the odd series through 41 and integer recurrence give a log error below $2\cdot10^{-18}$ by geometric summation with ratio at most $.16$. An allowance of $10^{-14}$ per piece covers the node errors after scaling and multiplication. Use the previous outward endpoints for $U',B'$.

| $h$ | $\alpha$ | lower $10^{12}(C-B')$ | upper $10^{12}(C-B')$ |
|---:|---:|---:|---:|
| .505899 | .499999 | 812916 | 813481 |
| .505900 | .499999 | -97945 | -97381 |
| .504106 | .495894 | 489803 | 490367 |
| .504107 | .495893 | -755725 | -755161 |

~~~python
from fractions import Fraction as Q
from math import lcm,factorial
K=10**20
n=40
N=6*n
wt=[0]*(N+1)
for l in range(n):
    for j,p in enumerate((41,216,27,272,27,216,41)):
        wt[6*l+j]+=p
assert all(sum(w*j**r for j,w in enumerate(wt))*(r+1)==840*n*N**r for r in range(8))
def logk(a,b):
    p=a-b
    q=a+b
    assert 0<=5*p<=2*q
    r=K*p//q
    y=0
    for j in range(1,42,2):
        y+=r//j
        r=r*p*p//(q*q)
    return 2*y
nu=Q('.14868')
theta=Q('.500001')
e=sum(Q(10,23)**i/factorial(i) for i in range(19))
ep=e+2*Q(10,23)**19/factorial(19)
rho=Q((10**14*e/(1+e))//1,10**14)
assert 0<ep/(1+ep)-rho<Q(2,10**14)
def rect(h,p,q,lo,hi,kind):
    acc=0
    for i,wi in enumerate(wt):
        w=p+(q-p)*i/N
        a,b=lo(w),hi(w)
        assert w/3<=a<=b<=w
        D=N*lcm(10**6,h.denominator,w.denominator,a.denominator,b.denominator)
        v=int(D*nu)
        t=3*v+int(D*w)
        s=D-t
        H=int(D*h)
        start=v+int(a*D)
        step=int((b-a)*D)//N
        y=0
        for j,wj in enumerate(wt):
            m=start+j*step
            u=max(v,t-2*m)
            l=logk(t-m-u,u)
            z=logk(s-m,m) if kind==0 else K if kind==1 else (23*logk(D-H-m,H-t+m))//10
            y+=wj*(D**3*l*z//(m*(t-m)*s*K))
        acc+=wi*(b-a)*y
    return (q-p)*acc/((840*n)**2*K)
def test(z,sym):
    h=Q(z)
    g=1-h if sym else 1-theta
    A=theta-3*nu
    B=h-3*nu
    C=g-3*nu
    b0=1-h-nu-rho*(1-3*nu)
    y=b0/(1-rho)
    assert 0<y<C and Q('.60')<rho<Q('.61')
    a,b,c,d=(lambda w:w/3),(lambda w:w/2),(lambda w:w),(lambda w:b0+rho*w)
    F=rect(h,A,B,a,b,0)+rect(h,A,B,b,c,0)
    G=rect(h,0,C,a,b,1)+rect(h,0,y,b,c,1)+rect(h,y,C,b,d,1)+rect(h,y,C,d,c,2)
    cf=Q('13.8')
    err=(2*cf+16)*(Q(20,n**8)+Q(1,10**14))+Q(4,10**13)
    low=cf*(Q('.003850423591')-F)+4*G-Q('.056052483306')-err
    high=cf*(Q('.003850423594')-F)+4*G-Q('.056052483052')+err
    print(h,[int(x*10**12//1) for x in (F,G,err,low)],-int(-high*10**12//1))
for z in ('.505899','.505900','.504106','.504107'):
    test(z,z.startswith('.504'))
~~~

## 6. Quantifiers for actual primes

Let $\mathcal H_h$ contain every squarefree three-prime product $D_0<q\le x^h$ with all three factors $>x^\nu$ and $(q,N)=1$. Write $T_h=\sum_{\mathcal H_h}1/q$, $A_h(v)=\sum_{q\in\mathcal H_h,\ q\mid N-v}1$. First allow the nonunits. Removing all upward increments touching this band leaves at most $(C(h,g)+o(1))\Pi$ in the unit equation. Each removed increment contributes at most six times its size to the equation, and is counted at least once in the layer. Compensators and erased classes contribute nothing there. The loss from removing nonunits is $O(L x^{1-\nu})$ since there are $O_\nu(1)$ primes of $N$ above $x^\nu$, the weights are $O(L)$, and at most ten triples occur per changed quintuple. This cost is negligible even at any fixed additional inverse logarithmic scale.

At $h=.505900$ the reviewed lower bound $31742\cdot10^{-12}/6$ exceeds $5\cdot10^{-9}$. The independent bracket above gives the stronger eventual lower bound $1.62\cdot10^{-8}\Pi$ for the sum of $w_n A_h(N-n)$. The model contribution is $xT_h/(2S(N))+O_A(xL^{-A})$, since on integer multiples each sieve prime excludes exactly one residue and the endpoint errors cost $x^{h+o(1)}$. Thus
\[
 \limsup_{\substack{N\longrightarrow\infty\\N\ {\rm even}}}
 \frac{\displaystyle\sum_{x\le p<3x/2,\ p\ {\rm prime}} A_h(p)\log p-xT_h/2}
      {S(N)\Pi}<1.62\cdot10^{-8}
\]
would separate all these allocations eventually, and the smaller threshold proposed in the reviewed paper is sufficient. There is no division by $T_h$ in this absolute deficit test. No single subbox inherits this lower bound from the full layer. At $.505899$ one allocation agrees with the model on the whole layer, so every statistic supported there has identical values for those two artificial arrays. This leaves open whether an actual-prime statistic agrees with either. When the lower exponent moves below $g$, failure of pointwise protection need not give a signed excess on the visible rows. The sufficient test concerns the one-sided interval only.

## 7. Separate consequence at the exact one-sided endpoint

Let $h_*$ denote the root of $C(h_*,g)=B'$. One can sum the finite cutoff effect across the whole interval to obtain
\[
 \liminf_{\substack{N\longrightarrow\infty\\N\ {\rm even}}}
 \frac{\sum_{n\in I} A_{h_*}(N-n)w_n}{\Pi/L}
 \ \ge\
 \frac{((1+g)\log 2-g)F_2(\theta)}{6g}>.61881 .                    \tag{1}
\]
Here the comparison must obey the same support, signs, ceiling and maximal divisor bound. For a comparison defined only on a subsequence the liminf is along that subsequence.

Partition $I$ into $\lceil L\rceil$ equal intervals of length $H$, with right endpoints $X=cx$ and $L_X=\log X$. Use local exponents to base $X$, leaving the model and its sieve unchanged. Each interval has $H/X=O(1/L)$. The proof of §3 gives the same uniform $O(L^{-2})$ precision in units $H/L_X$, since $X\asymp x$ and each final prime has scale bounded below by a fixed power of $X$. The actual exponent floor $\nu L/L_X$ is at least $\nu$. Relax it to $\nu$ in upper bounds on the erased triples and on the allowed quintuples. The erased singleton cutoff becomes
\[
 \log(X_0)/L_X=g-(\log2+g\log c)/L_X.
\]
Consequently
\[
 \frac{B_J}{H/L_X}
   \ge B'+\frac{(\log2+g\log c)F_2(\theta)}{gL_X}+O(L^{-2}).
\]
For quintuples untouched by the layer, all small pairs complementary to the nine or ten upper triples are below $n/x^{h_*}\le X^{1-h_*}$. The visible triple cutoff is below $X^g$. Relaxing these cuts to the limiting bounds gives capacity at most $(H/L_X)(C(h_*,g)+O(L^{-2}))$ plus at most four times the corresponding visible-row discrepancies. In this upper bound one may count all final primes in a compensator even after enlarging the range of $d$. They still have scale at least a fixed power of $X$. Per row the two masses are enlarged separately before the minimum is taken. This avoids interchanging the minimum with an integral over the original macroscopic interval.

Use the truncated Möbius equation on each interval, and allow all triples for the moment. Each increment touching the layer is counted by at least one upper triple, with coefficient at most six in that equation. The total error from all interval discrepancies and all unit equations is $O_A(LxL^{-A})$ by the maximal bound, negligible for $A>4$. The summed mass errors cost $O(x/L^3)$. Remove nonunits as in §6. Adding gives
\[
 \sum_{n\in I} A_{h_*}(N-n)w_n
 \ \ge\ \frac{xF_2(\theta)}{6gL^2}
           \int_{1/2}^{1}(\log2+g\log c)\,dc+O(x/L^3).
\]
The right Riemann sum has error $O(1/L)$ in the integral. Evaluation gives (1). Lower bounding each positive log by the odd atanh expansion through power 19 gives a coefficient exceeding $.61881107$.

Thus at this exact one-sided exponent a sufficient genuine-prime test has the same numerator as in §6 with $h=h_*$, denominator $S(N)\Pi/L$, and limsup below $.61881$. This additional consequence uses the actual finite cutoff and the same narrow template. No such estimate on genuine primes is established here.
