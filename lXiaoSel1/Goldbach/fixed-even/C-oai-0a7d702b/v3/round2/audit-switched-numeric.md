# Independent numerical audit of the shifted comparison

12 December 2026, spectral. Audit 51, assignment 2. All four fixed digests matched. The [draft](switched-wall.md) has SHA-256 3b39007debe5ec7be63471ee301159b10d86e140842b2abee8fbac94bb6cd018 and the [program](switched-wall-certificate.py) has SHA-256 551840dbed788512b4ea6f5da4fd2aac4d65c80f605a4a894ae1f377b185fd1a.

**Pass at $.14868$.** Direct integration at the shifted boundary also permits $.14870$, $.14871$ and even $.1487176229$. With the same construction, $\delta=10^{-6}$ and pointwise cap $3.44$, the limiting five-factor multiplier hits the cap at a unique
\[
                       .1487176229<\nu_*<.1487176230 .
\]
This refines the numerical part of the comparison, subject to the separately reviewed model mass estimates. The threshold concerns this specific change of weights. It gives no obstruction to a proof using additional information on genuine reflected primes.

## 1. Lost strips

Put $g=1/2-\delta$. The extra factor $1/2$ in the finite cutoff $X_0$ costs $O(1/L)$ in the limiting exponent and ensures the complementary product is strictly above $T$ even at the bottom of every cell. Work in projection measure divided by $r!\prod v_i$ in dimension $r-1$. Hyperplane equalities have zero limiting volume.

For a fixed lost singleton of a triple, its logarithm lies in $[g,1/2]$ and the next logarithm ranges over length at most $1-g-2\nu$. Use $1/\nu^3$ for the reciprocal product. The prefactor $2\cdot3/3!=1$ includes the change in the numerator $B$. For a fixed lost pair of a quintuple, use the pair sum, its first coordinate and two remaining free coordinates. This has unit absolute Jacobian. The sum ranges over length $\delta$, the first coordinate over length at most $1/2-2\nu$, and the last triangle has area at most $(1-g-3\nu)^2/2$. A union bound over ten pair labels and the factor $1/5!$ give
\[
 0\le B'-B\le\delta(1-g-2\nu)/\nu^3,\qquad
 0\le U-U'\le 10\delta(1/2-2\nu)(1-g-3\nu)^2/(240\nu^5).
\]
Overlaps only reduce the lost mass relative to these bounds.

## 2. Original certificate and the costs

The unmodified program ran with exit code zero. Direct rational comparisons passed all six displayed inequalities, including those stronger than the internal assertions. Outward integer endpoints in units $10^{-12}$ follow.

| Computed bound | Floor | Ceiling |
|---|---:|---:|
| lower $B$ | 56005340304 | 56005340305 |
| upper $B$ | 56085867673 | 56085867674 |
| lower $U$ | 3836171887 | 3836171888 |
| upper $B'$ | 56147522866 | 56147522867 |
| lower $U'$ | 3835833502 | 3835833503 |
| upper $t_0=B'/(6U')$ | 2439605491378 | 2439605491379 |
| pair removal upper bound | 808706344678 | 808706344679 |
| singleton addition upper bound | 1948262353922 | 1948262353923 |

The lower prefix integral stops before the final intersecting cell, the upper includes it. At the endpoint one both prefixes finish through index $M-1-M\nu$. The reflected index $M-1-i$ is correct. Upper values from the right cell at $1-2\nu,1-\nu$ also bound the node by continuity. The signs in $B$ give the upper numerator from the lower $F_3(1)$ and upper cross integral. At the original half boundary, the no-edge lower denominator uses the lower $F_5(1)/120$, upper pair mass, lower two-edge and four-edge stars, and upper three-edge star. The incidence coefficients $1/24,1/36,1/144$ follow from $5\binom4j/(6\cdot120)$. The lower excesses use larger $c,b$, with $c$ and $1-c$ separately maximized in the denominator. The upper integrand uses smaller $c,b$ and larger excess by monotonicity of $d^3/(b+d)$. The loss in the second strip is subtracted after these steps. The lower bound on $U'$ clears $.0038358335$ by more than $2.94\cdot10^{-12}$.

The multiplier on the five-factor class is $1+t$. The pair compensator removes a fraction bounded in the limit by $t_0(1-2\nu)F_3(1-2\nu)/6$, since precisely the three residual factors are unordered. For each singleton the addition is bounded by $(1-\nu)(F_2(1-\nu)/2+t_0F_4(1-\nu)/8)$. The $1/8$ is $3/4!$ from restoring three times the singleton marginal of the five-factor class after four pair removals. At a fixed floor, $sF_j(s)$ is increasing on the supported range for $j\ge2$. At a fixed $s$, $F_j(s)$ is nonincreasing in the floor by inclusion. Thus on the entire interval $\nu\ge.14868$ with $0<t_0\le2.44$ the same formulas at $.14868$ with $t_0$ replaced by $2.44$ are upper bounds. The independent calculation below gives $.808811028311$ and $1.948291359066$ as valid upper endpoints, leaving strict slack against one and $2.44$.

## 3. Direct integration with the shifted cutoff

There cannot be two singletons above $g$ in a triple, since $2g+\nu>1$. In a quintuple two disjoint pairs above $g$ are excluded by the same inequality. A triangle would leave less than $1-3g/2$ for two coordinates, whereas $2\nu>1-3g/2$. Thus every choice of $j\ge2$ large edges has a unique common center. Let $T_j$ integrate the number of choices of $j$ large edges against $dV_5$. Counting the three possible exceptional singleton labels and ten pair labels gives the exact formulas
\[
 \begin{aligned}
 B'&=1-F_3(1)/3+\int_{2\nu}^{1-g}F_2(s)F_1(1-s)\,ds,\\
 U'&=F_5(1)/120-\frac1{12}\int_g^{1-3\nu}F_2(s)F_3(1-s)\,ds+T_2-T_3+T_4 .
 \end{aligned}
\]
For each star use $c_0=g-\nu$, $t=1-c_0-4\nu$ and $d=t z$ for $0\le z\le1$. On the left take $c=c_0-t(1-z)/(j-1)$, $b=\nu+t(1-z)/(j-1)$. On the right take $c=c_0+t(1-z)$, $b=\nu$. The leaves have floors $b$ on the chosen neighbors, $\nu$ otherwise. These formulas follow by solving $d=1-c-jb-(4-j)\nu$ with $b=\max(\nu,g-c)$. The smallest left endpoint is $2g-1+2\nu>1/4$ here. The excess-to-floor ratio is at most $t/\nu<.364$. Thus the [independent simplex expansion](audit-triple-numeric.md) §3 through odd and even degrees 19 and 20 still brackets each star, with coefficient $5\binom4j/120$ before integrating the remaining simplex. In particular that method integrates the actual leaf product. The affine inverse-power tails use relative allowance $10^{-19}$ per factor.

I adapted the convolution integrals to a rational mesh which puts both the new floor and the new pair cutoff on exact nodes. Define $G_k(u)=F_k(k\nu+u)$ for $0\le u\le X=1-r\nu$ for $r=3,5$. Then
\[
 G_1(u)=1/(\nu+u),\qquad
 (k\nu+u)G_k(u)=k\int_0^u G_{k-1}(w)\,dw.
\]
For $r=3$ take $a=1-g-2\nu$ and for $r=5$ take $a=1-g-3\nu$. Divide the consecutive segments of lengths $a,X-2a,a$ each into $m$ equal pieces. Reflection about $X/2$ preserves nodes. The cross integrals are now respectively $\int_0^aG_2(u)G_1(X-u)\,du$ and $\int_0^aG_3(u)G_2(X-u)\,du$. Endpoint values of the lower layers also supply $F_2(1-\nu)$ on the first grid and $F_3(1-2\nu),F_4(1-\nu)$ on the second.

Let $L_k=X^{k-1}/((k-1)!\nu^k)$ bound $G_k$. Differentiating the recurrence gives derivative bounds $U_k=(kL_{k-1}+L_k)/(k\nu)$, $R_k=(kU_{k-1}+2U_k)/(k\nu)$, starting at $\nu^{-2},2\nu^{-3}$. For maximal cell width $h$ and flooring scale $K$, the node error starts at $1/K$ and continues as
\[
 E_k=\frac{kX}{k\nu+X}\left(E_{k-1}+\frac{R_{k-1}h^2}{12}\right)+1/K .
\]
Indeed the integrated error grows proportionally to the traversed length $u$ and $ku/(k\nu+u)$ increases in $u$. Cross products use the product rule for the second derivative and node error $L_iE_j+L_jE_i+E_iE_j$.

The results below are outward decimal intervals, using $m=500000$, $K=10^{16}$.

| $\nu$ | $B'$ | $U'$ | $t_0$ |
|---|---:|---:|---:|
| .14868 | [.056052483052,.056052483306] | [.003850423591,.003850423594] | [2.426247471459,2.426247484011] |
| .14870 | [.056164011144,.056164011398] | [.003846505053,.003846505056] | [2.433551597657,2.433551610209] |
| .1487176229 | [.056262288214,.056262288467] | [.003843052507,.003843052511] | [2.439999976609,2.439999989161] |
| .1487176230 | [.056262288772,.056262289025] | [.003843052488,.003843052491] | [2.440000013233,2.440000025785] |

The quotient is continuous here by bounded convergence. The denominator stays positive because the all-equal quintuple is interior. Raising the floor only shrinks both classes, so $U'$ is nonincreasing and $B'$ increases strictly. For strictness put one triple coordinate between the two floors and the others near half its complement, all below $g$. This gives a lost set of positive measure. Thus the two last rows bracket the unique crossing of $2.44$ on this interval. At the upper row the limiting multiplier $1+t_0$ itself violates the cap, regardless of the compensation estimates. At the lower row the fixed slack suffices after the uniform errors vanish. No assertion is needed at equality. All these floors have $1/2+\delta+\nu<.66$ as required in the subsequent range check.

## 4. Reproduction

Run the following Python from v3. Only the checked numerical routines of the prior review are reused. Output intervals are outward integers at scale $10^{12}$.

~~~python
from pathlib import Path
from hashlib import sha256
p=Path("round2/audit-triple-numeric.md")
assert sha256(p.read_bytes()).hexdigest()=="0870f82a41a802ef437d1864eedcfa599393f12e10334e3d3c786240e25ce376"
src=p.read_text(encoding="utf8").split("~~~python\n",1)[1].split("# Node recurrence",1)[0]
src=src.replace("256*h*t**3/144","256*h*t**3/(24 if j==2 else 144)")
src=src.replace("stars(v,j)","stars(v,j,g)").replace("b0=Q(1,2)-v","b0=g-v").replace("t=b0-2*v","t=1-b0-4*v")
exec(src)

def grid(v,g,order,m):
    d=v.denominator*g.denominator
    vf=int(d*v)
    cut=int(d*g)
    w=d-order*vf
    a=d-cut-(2 if order==3 else 3)*vf
    assert 0<a<w-a
    # Three equal cell counts, mirrored grid.
    lengths=(a,w-2*a,a)
    X=Q(w,d)
    step=Q(max(lengths),d*m)
    K=10**16
    L,U,R,E,F={},{},{},{},{}
    for k in range(1,order+1):
        L[k]=X**(k-1)/(fact(k-1)*v**k)
        if k==1:
            U[k]=v**-2
            R[k]=2*v**-3
            E[k]=Q(1,K)
        else:
            U[k]=(k*L[k-1]+L[k])/(k*v)
            R[k]=(k*U[k-1]+2*U[k])/(k*v)
            E[k]=k*X/(k*v+X)*(E[k-1]+R[k-1]*step**2/12)+Q(1,K)
        arr=array('q',[0])*(3*m+1)
        if k==1:arr[0]=K*d//vf
        else:prev=F[k-1]
        ind=tot=0
        den=k*vf*m
        for dx in lengths:
            for _ in range(m):
                ind+=1
                den+=dx
                if k==1:arr[ind]=K*d*m//den
                else:
                    tot+=dx*(prev[ind-1]+prev[ind])
                    arr[ind]=k*tot//(2*den)
        assert den==m*(k*vf+w)
        F[k]=arr
    def val(k):
        z=Q(F[k][-1],K)
        return z-E[k],z+E[k]
    i,j=(2,1) if order==3 else (3,2)
    y=Q(sum((1 if n in (0,m) else 2)*F[i][n]*F[j][3*m-n] for n in range(m+1)),2*m*K*K)*Q(a,d)
    e=Q(a,d)*(L[i]*E[j]+L[j]*E[i]+E[i]*E[j]+
               (R[i]*L[j]+R[j]*L[i]+2*U[i]*U[j])*Q(a,d*m)**2/12)
    return {k:val(k) for k in F},(y-e,y+e)
def prod(A,B):
    assert A[0]>0 and B[0]>0
    return A[0]*B[0],A[1]*B[1]
def calc(v,g,m):
    P,I=grid(v,g,3,m)
    Q5,Y=grid(v,g,5,m)
    B=add((1,(1,1)),(-Q(1,3),P[3]),(1,I))
    T2,T3,T4=[stars(v,j,g)[1] for j in [2,3,4]]
    U=add((Q(1,120),Q5[5]),(-Q(1,12),Y),(1,T2),(-1,T3),(1,T4))
    assert B[0]>0 and U[0]>0
    t=B[0]/(6*U[1]),B[1]/(6*U[0])
    pair=add(((1-2*v)/6,prod(t,Q5[3])))
    single=add(((1-v)/2,P[2]),((1-v)/8,prod(t,Q5[4])))
    paircap=add(((1-2*v)*Q(244,600),Q5[3]))
    singlecap=add(((1-v)/2,P[2]),((1-v)*Q(244,800),Q5[4]))
    for l in 'B Y T2 T3 T4 U t pair single paircap singlecap'.split():
        report(l,locals()[l])
    return t,pair,single
g=Q(499999,10**6)
for s in ['.14868','.14870','.1487176229','.1487176230']:
    print(s)
    calc(Q(s),g,500000)

~~~
