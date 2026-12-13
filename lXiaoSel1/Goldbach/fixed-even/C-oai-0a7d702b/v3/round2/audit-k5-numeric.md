# Independent arithmetic review of the five-factor switch

12 December 2026, spectral. Audit 50, assignment 2. All four frozen SHA-256 inputs matched. The [draft](../scout/k5-window.md) has digest eee19ed022cd75a5cf2f5ad5f056f1dabc1326211985c5e13fc3a46313f14b73 and the [certificate](../scout/k5-certificate.py) has digest 3ae4449440e8e42f5cc06f2f7aadd586882618365837396519db9394ccf87509.

**Pass for the coefficient calculation, signs and all seven positive decimal claims.** The fivefold coefficient at $\nu=.1498$ survives the submitted one-sided rounding. Direct integration also gives a positive doubled coefficient at the same cutoff. This strengthens a dash in the draft, which explicitly records only the limitations of its own certificate.

This review takes the draft's sieve inputs, limiting switch, fixed-region bounds and boundary deletion as hypotheses. In particular, the implication for reflected primes depends on the separate verification of the use of Karalis–Cleveland Proposition 5.3. The computations enclose limiting coefficients of the bound. They do not estimate the unknown signed term at any fixed even integer. I use no weighted transfer from the earlier range $\zeta>.150$.

## 1. Arithmetic of the switch

Write $u_0=128/25$, $a=(u_0-1)/2=103/50$ and $R=(1/\sigma-1)/2$. After the preceding limits at fixed $\sigma$, the coefficient divided by $e^{-\gamma}$ is $2R+1-2\int_a^R f(s)\,ds+o(1)$. The term from the initial upper sieve uses $F(.49/\sigma)=1+o(\sigma)$. Integrating $(sF(s))'=f(s-1)$ gives
\[
 \int_2^R f(s)\,ds=(R+1)F(R+1)-3F(3)=R+1-2e^\gamma+o(1).
\]
Substitution and the initial formula for $f$ yield
\[
 K_0=4-e^{-\gamma}+4\int_0^{3/50}\frac{\log(1+t)}{2+t}\,dt.
\]
The correction is at most $(3/50)^2$. Truncating $6\operatorname{atanh}(9/11)=\log1000$ below through power 203 bounds $\gamma$ above by $H_{1000}$ minus that truncation, less than $.578$. For $e^{.578}$ the omitted tail after degree 13 is below $2/14!$ by a geometric majorant. The resulting upper bound $1.783$ gives $4-1000/1783+.0036<3.442748<3.443$.

An independent enclosure is $3.442001717035\le K_0\le3.442001717036$. For $n=2^{20}$, the composite trapezoid error for $1/x$ from $n$ to infinity gives
\[
 0\le\gamma-H_n+\log n+1/(2n)\le\sum_{i=n}^\infty 1/(6i^3)
 \le1/(6n^3)+1/(12n^2).
\]
I enclosed $H_n$ by flooring every term at scale $10^{30}$ and adding $n$ units for the upper bound. I used $40\operatorname{atanh}(1/3)=\log n$ through power 41 with a geometric tail, then the alternating exponential through powers 21 and 22. In the correction integral both factors are positive. The lower product uses the alternating series for $\log(1+t)$ through degree 16 and for $(2+t)^{-1}$ through degree 15. The upper product uses degrees 17 and 16. Integrating the polynomial products gives rational bounds.

## 2. Divisor signs and the fifth layer

At the three cutoffs, $0<\varepsilon<10^{-5}$ gives $\zeta=\nu-2\varepsilon>.148$. Thus $7\zeta>1$ and $4\zeta>1/2$. On squarefree rough arguments away from the discarded hyperplanes, the relevant divisor weights by subset size $0,1,2,3$ are $1,-1,1,-j$ for sums below $1/2$. In particular $-5$ is a weight on each qualifying triple. The sign of the whole divisor sum can vary.

* For two factors the sum is zero. For three it is $-2$ when every component lies below half, otherwise zero. This gives $B_3=1-F_3(1)/3+\int_{2\nu}^{1/2} F_2(s)F_1(1-s)\,ds$ after restoring the three choices of a component above half.
* For four, a largest component above half leaves three small singleton and three small pair divisors and one triple, giving $1-3+3-j=1-j$. Otherwise the complementary pairs give $1-4+3=0$. For six every pair is small and exactly ten triples are small, giving $1-6+15-10j$. The combined cost is $(j-1)W$ with $W=W_4+W_6$, where the multipliers in $W_4,W_6$ are respectively $4/4!$ and $10/6!$.
* For five every singleton is small. The $R$ pairs above half correspond to the $R$ small triples, giving $H_j=1-5+10-R-jR$. Disjoint large pairs would exceed total mass one. A triangle forces three coordinates above $3/4$ in sum, incompatible with the other two exceeding $.148$ each. Any set of at least two such pairs has a unique common center. Hence $R\le4$.

On the five-factor simplex the integrand after taking the upper estimate only on the positive part is $H_j-k(H_j)_+$ for $k=3.443$. Write $I_5=F_5(1)/120$, $J=2\int R\,dV_5=\frac16\int_{1/2}^{1-3\nu}F_2(t)F_3(1-t)\,dt$, $T_i=\int\binom Ri\,dV_5$ for $i=2,3,4$, and $V_r^*=V_5(R=r)$. The factor in $J$ is $2\binom52/5!$. The positive parts for $j=1,2,5$ are respectively
\[
 6-2R+2\,1_{R=4},\qquad
 6-3R+3\,1_{R=3}+6\,1_{R=4},\qquad
 6\,1_{R=0}.
\]
Consequently
\[
 \begin{aligned}
 C_1&=B_3+(k-1)(-6I_5+J)-2kT_4,\\
 C_2&=B_3+(k-1)(-6I_5+3J/2)-3kT_3+6kT_4-W,\\
 C_5&=B_3+6I_5-3J-6kV_0^*-4W.
 \end{aligned}
\]
The last line follows directly from the five values $6-6k,0,-6,-12,-18$ after the charge. Equivalently $C_5-C_2=3(kV_1^*-J/2-W)$. In this latter calculation both appearances of $J$ in the submitted code use the same lower estimate. Combining them first gives $3(k-2)/2>0$, which justifies the direction. Subtracting an unrelated lower estimate for $J$ in the increment could fail. My independent calculation uses
\[
 V_0^*=I_5-J/2+T_2-T_3+T_4,\qquad
 V_1^*=J/2-2T_2+3T_3-4T_4
\]
by binomial inversion and checks agreement of the two expressions for $C_5$.

## 3. Geometry and one-sided integration

Fix center $c$ and $i$ selected neighbors with floors $b=\max(\nu,1/2-c)$, the other leaves having floor $\nu$. The residual $d=(1-c-ib-(4-i)\nu)_+$ gives projection volume $d^3/6$ and the incidence factor is $5\binom4i/120$. For $i=2,3,4$ the lower support endpoints are respectively $2\nu,1/4+\nu/2,1/3$, all above $1/4$. The leaf product is between $b^i\nu^{4-i}(1+d/b)$ and $((1-c)/4)^4$ by expansion and AM–GM. This proves both directions of (7) with denominators $36$ and $144$ for three and four neighbors.

For $V_1^*$ choose the sole large pair in ten ways. With remaining triple of sum $t$ and maximum $m$, one chosen coordinate ranges over $[L,U]=[1/2-t+m,1/2-m]$. We have $L>m$ and $m\le t-2\nu<t/2$ because $t<1/2<4\nu$. Thus $U>L$ and the other three have no large pair. The chosen pair integral is $2\log(U/L)/(1-t)$, giving multiplier $20/120$. Since the log is positive, one can first replace $1/(abc)$ by $27/t^3$. Now the remaining triangle measure is uniform with projection area $(t-3\nu)^2/2$. The second derivative of the log with respect to $m$ is $L^{-2}-U^{-2}>0$. Inclusion-exclusion for the rescaled maximum gives mean $3/3-3/6+1/9=11/18$. Applying Jensen after the product bound yields (8) with
\[
 \bar m=\nu+(11/18)(t-3\nu),\qquad
 u=(t-2\bar m)/(1-t)=(15\nu-2t)/(9(1-t)).
\]

For the submitted cells, the prefix for a lower bound on $F_i$ stops before cell $r-M\nu$, the upper prefix includes it, and the factor $i/t$ uses the opposite endpoints. The endpoint at one includes through cell $M-1-M\nu$ on both sides. The reflected cell is $M-1-r$. Thus $B_3,J$ are bounded below and $I_5,W_4,W_6$ above. On each star cell, $d^3/(b+d)$ is increasing in $d$ and decreasing in $b$. Using minimum $c,b$ for the two upper estimates and maximum $c,b$ in the lower excess, then maximizing $c,1-c$ separately in its denominator, gives the stated directions. For Jensen put $a=M\nu$. On cell $r$ the argument $u$ is at least $(15a-2(r+1))/(9(M-r))>0$. The odd log series through degree 11 and all its integer products are rounded down. The remaining prefactor including cell width is bounded below by $27M(r-3a)^2/(12(r+1)^3(M-r))$.

The original program ran with exit code zero. I compared its returned rational numbers directly to each positive decimal in §1, including the last displayed digit, beyond the built-in assertions. All floors agree with §4. At $.1498$ the unrounded lower bound on $C_5$ lies between $33177193$ and $33177194$ in units of $10^{-12}$. The slack above $.00003$ exceeds $.000003177193$ before the two errors. Under the stated inputs a miss forces the advertised bound on $\mathcal M_5$ by first choosing fixed $\varepsilon$ small enough and then taking every sufficiently large even $N$.

## 4. Independent enclosures and the remaining margin

I reused the [rational simplex checker](audit-triple-numeric.md) §3 with the incidence factor for $i=2$ added. With $d_{\max}=1/2-3\nu$ the ratio in its alternating expansion is bounded here by $d_{\max}/\nu<.338$, still below one. Degrees 19 and 20 remain valid lower and upper truncations since $h_{m+1}(x)\le(\sum x_i)h_m(x)$ for the complete homogeneous terms. The polynomial moment of each leaf monomial of degree $m$ is $\prod m_i!/(m+3)!$. The new $i=2$ volume prefactor is $5\binom42/(120\cdot6)=1/24$. The ordered densities use a separate trapezoid recurrence at one million cells with derivative and rounding allowances given in that checker. No arithmetic sieve or weighted transfer assertion from the old range enters here.

For a separate integration of (8) set $a=3\nu$, $d=1/2-a$, $t=a+ds$. The numerator $15\nu-2t=15\nu-1+2d(1-s)$ has a positive polynomial expansion. Expand the inverse powers of $t$ and $1-t$ at their larger endpoints by the same positive series as in the simplex checker. Each factor costs at most $1+10^{-19}$ in relative upper error. For odd $j\le23$ the integral of the log term uses multiplier $36d^3/(j9^j(1-a)^{j+1})$ and beta moments of $s^2$ times the three expansions. Here $u$ increases and stays below $.3$. The omitted log tail costs at most $2(.3)^{25}/(25(1-.3^2))$ since the integral of the prefactor is less than one. I also integrated both upper and lower star envelopes directly.

At $.1498$ all entries below are outward intervals in units of $10^{-12}$.

| Quantity | Lower | Upper |
|---|---:|---:|
| $T_3$ upper envelope | 291907802 | 291907803 |
| $T_4$ lower envelope | 63728139 | 63728140 |
| $T_4$ upper envelope | 65188039 | 65188040 |
| Jensen integral | 928552431 | 928552432 |
| $T_2$ | 564810559 | 564810560 |
| $T_3$ | 286611753 | 286611754 |
| $T_4$ | 64033105 | 64033106 |
| $V_1^*$ | 933065868 | 933066129 |
| $V_0^*$ | 3631593571 | 3631593855 |
| $C_2$ with geometric envelopes | −13388622 | −13384499 |
| $C_5$ with geometric envelopes and Jensen | 81717485 | 81722862 |

Integrating the actual region volumes gives the following intervals in the same units. For $K_0$ use monotonicity in $k$ since the slope is the negative integrated positive part.

| $\nu$ | $k$ | $C_1$ | $C_2$ | $C_5$ |
|---|---:|---:|---:|---:|
| .1498 | 3.443 | [−613679508,−613676180] | [47614264,47618387] | [189338746,189348643] |
| .1499 | 3.443 | [397817371,397820676] | [1050315401,1050319493] | [1209166744,1209176549] |
| .1500 | 3.443 | [1407402220,1407405503] | [2051134049,2051138109] | [2226421348,2226431062] |
| .1498 | $K_0$ | [−588023462,−588020134] | [72160805,72164927] | [211090895,211100791] |

Thus for the same $k=3.443$ at $.1498$ there is room for $.00018$ in the fivefold test and $.00004$ in the doubled test, separately under the same hypotheses and fixed-parameter order. Neither lower bound provides the missing cancellation on the actual signed sum.

## 5. Reproduction

Run this Python block from the v3 directory. It reads the prior independent checker only after matching its digest, reuses its numerical routines and replaces its old test rows and coefficient calculations. Output pairs are outward integer endpoints at scale $10^{12}$.

~~~python
from hashlib import sha256
from pathlib import Path
p=Path("round2/audit-triple-numeric.md")
assert sha256(p.read_bytes()).hexdigest()=="0870f82a41a802ef437d1864eedcfa599393f12e10334e3d3c786240e25ce376"
src=p.read_text(encoding="utf8").split("~~~python\n",1)[1].split("    B0=add",1)[0]
src=src.replace("256*h*t**3/144","256*h*t**3/(24 if j==2 else 144)")
src=src.replace("[1511,1515]","[1498,1499,1500]")
head,loop=src.split("# Node recurrence",1)
exec(head)

n,S=2**20,10**30
hh=Q(sum(S//i for i in range(1,n+1)),S)
r=Q(1,3)
lg=40*sum(r**i/i for i in range(1,42,2))
g0=hh-lg-Q(1,2*n)
ga=g0-40*r**43/(43*(1-r*r))
gb=g0+Q(n,S)+Q(1,6*n**3)+Q(1,12*n**2)
def expm(x,m):
    return sum((-x)**i/fact(i) for i in range(m+1))
def corr(m,n):
    return 4*sum((-1)**(i+1+l)*Q(3,50)**(i+l+1)/(i*2**(l+1)*(i+l+1))
                 for i in range(1,m+1) for l in range(n+1))
K0=4-expm(ga,22)+corr(16,15),4-expm(gb,21)+corr(17,16)
report('gamma',(ga,gb))
report('K0',K0)
def extra(v):
    a,d=3*v,Q(1,2)-3*v
    c0=Q(1,2)-v
    upper=add(*((h*d**3/144,integral(3,(c,c0,1),(b,v,3),(b,v+d,1)))
                for h,c,b in [(d/3,c0-d/3,v+d/3),(d,c0+d,v)]))
    assert (15*v-1)/Q(9,2)<Q(3,10) and 15*v>2
    assert 27*d**3/(6*a**3)<1
    inc=expand(((2*d,3),))
    dec0=d/(1-a)
    lo=Q(0)
    for j in range(1,24,2):
        dec=expand(((dec0,j+1),))
        num=[comb(j,l)*(15*v-1)**(j-l)*(2*d)**l for l in range(j+1)]
        poly=[Q(0)]*(len(inc)+j)
        for i,z in enumerate(inc):
            for l,y in enumerate(num):
                poly[i+l]+=y*z
        base=36*d**3/(j*9**j*(1-a)**(j+1))
        lo+=base*sum(x*y/((3+p+q)*comb(2+p+q,q))
                     for p,x in enumerate(dec) for q,y in enumerate(poly))
    hi=lo*(1+Q(1,10**19))**2+2*Q(3,10)**25/(25*(1-Q(3,10)**2))
    return upper,(lo,hi)
exec("# Node recurrence"+loop+r"""
    L2,T2=stars(v,2)
    V1=add((Q(1,2),Jpair),(-2,T2),(3,T3),(-4,T4))
    V0=add((1,I5),(-Q(1,2),Jpair),(1,T2),(-1,T3),(1,T4))
    W=add((1,W4),(1,W6))
    for l in 'B3 I5 Jpair W4 W6 U3 L4 T2 T3 T4 V1 V0'.split():
        report(l,locals()[l])
    def exact(k):
        c1=add((1,B3),(-6*(k-1),I5),(k-1,Jpair),(-2*k,T4))
        c2=add((1,B3),(-6*(k-1),I5),(3*(k-1)/2,Jpair),(-3*k,T3),(6*k,T4),(-1,W))
        c5=add((1,B3),(6,I5),(-3,Jpair),(-6*k,V0),(-4,W))
        alt=add((1,c2),(3*k,V1),(-Q(3,2),Jpair),(-3,W))
        assert max(alt[0],c5[0])<=min(alt[1],c5[1])
        return c1,c2,c5
    for k in [Q(3443,1000),K0[1],K0[0]]:
        for i,bds in zip((1,2,5),exact(k)):
            report('C'+str(i),bds)
    U4,L1=extra(v)
    k=Q(3443,1000)
    pure=add((1,B3),(-6*(k-1),I5),(k-1,Jpair),(-2*k,U4))
    triple=add((1,B3),(-6*(k-1),I5),(3*(k-1)/2,Jpair),(-3*k,U3),(6*k,L4),(-1,W))
    quint=add((1,triple),(3*k,L1),(-Q(3,2),Jpair),(-3,W))
    for l in 'U4 L1 pure triple quint'.split():
        report(l,locals()[l])
    assert U4[0]>T4[1] and V1[0]>L1[1]
""")
~~~
