# Independent geometry and arithmetic review of the triple deformation

12 December 2026. Reviewer spectral, second assignment in audit 45. All four frozen SHA-256 digests matched. The [paper](triple-deformation.md) has digest 8d709d94ca58d9de442b7079a14003285aded997043cc5e0bc9250f61153d3a9. The [certificate](triple-certificate.py) has digest 040c4a2eb1dcd307e373aa7e03998f87de9ff43de88068e6cba5dfc58069ecdf.

**Pass for both rows.** The star multiplicities, signs, integral envelopes and numeric thresholds are correct. At $\nu=.1511$ the fourfold sieve calculation changes from a negative pure Möbius coefficient to a positive coefficient after the deformation. I also integrated the actual star densities by a separate rational method. That gives the following tighter enclosures of the limiting coefficients in the same calculation.

| $\nu$ | Deformed $C'$ | Pure Möbius comparator |
|---|---:|---:|
| $.1511$ | $[.000403558028,.000403562204]$ | $[-.000631300868,-.000631297507]$ |
| $.1515$ | $[.004653846631,.004653850674]$ | $[.003688812684,.003688815949]$ |

These constants measure the bound using the fourfold envelope from [the Möbius window (4)](../scout/mu-window.md). They are not estimates of the signed sum at a prescribed even integer. The statement on that sum after transfer is a separate part of the review assignment.

## 1. Multiplicities, signs and projection factors

On the simplex of $k$ coordinates $t_i\ge\nu$, $\sum t_i=1$, use projection measure $dt_1\cdots dt_{k-1}$ divided by $k!\prod t_i$. Ignore hyperplanes of zero measure. The change subtracts the number of triples below $1/2$ from the full Möbius value. At $k=2,3$ there are none. For $k=4$ a triple below half is equivalent to a singleton above half. There are four possible singleton labels and at most one such singleton. The cost is $4/4!=1/6$ times $\int_{3\nu}^{1/2}F_3(s)F_1(1-s)\,ds$. At $k=6$ the ten complementary pairs of triples each contribute once, giving $10/6!=1/72$ times $F_6(1)$. Both enter with a minus sign.

At $k=5$ a triple below half is complementary to a pair above half. Let $R$ count the latter pairs. Distinct such edges intersect because disjoint ones would already exceed the total mass. Three edges forming a triangle force three coordinates to have sum greater than $3/4$, leaving less than $1/4$ for two coordinates each above $.15$. Thus when $R\ge3$ all edges share a unique center. Choosing three edges from a four-edge star gives **four** incidences, whereas choosing all four gives one. Hence
\[
 T_3=V_5(R=3)+4V_5(R=4),\qquad T_4=V_5(R=4).
\]
An additional unselected leaf in a three-edge count is free to be large.

The signed model contribution is $H'$ and the upper sieve cost is $4(H')_+$. With $H'=6-3R$, the five values of $H'-4(H')_+$ are $-18,-9,0,-3,-6$. In the pure case $H=6-2R$ gives $-18,-12,-6,0,-2$. Writing $J=2\int R\,dV_5$ gives exactly
\[
 \begin{aligned}
 C'&=B_3-18I_5+\tfrac92J-12T_3+24T_4-W_4-W_6,\\
 P&=B_3-18I_5+3J-8T_4 .
 \end{aligned}
\]
In particular $T_3$ must be bounded above and $T_4$ below for a lower bound on $C'$. The **same lower bound** for $T_4$ gives an upper bound on $P$.

## 2. Geometric envelopes and the submitted program

Use $c$ for the center, $b=\max(\nu,1/2-c)$ and $d=d_j=(1-c-jb-(4-j)\nu)_+$ for $j=3,4$. With a fixed choice of center and $j$ neighbors the four leaf floors are $b$ for the selected neighbors and $\nu$ for the others. Their excesses are nonnegative and sum to $d$ on the feasible part. The three-dimensional projection volume is $d^3/6$. Using $c$ in place of one of the projection variables incurs unit absolute Jacobian. There are $5\binom4j$ incidences among the $5!$ orderings. No extra permutations survive.

For $j=3$ the product of the leaves is at least $b^3\nu(1+d/b)$ since every floor is at most $b$ and the excesses sum to $d$. For $j=4$ it is at most $((1-c)/4)^4$. Consequently, with $c\in[1/4,1-4\nu]$,
\[
 T_3\le U_3=\int\frac{d_3^3}{36c\,b^2\nu(b+d_3)}\,dc,\qquad
 T_4\ge L_4=\int\frac{d_4^3}{144c\,((1-c)/4)^4}\,dc.
\]
There is no missing support below $1/4$. In fact the respective left endpoints of the nonzero integrands are $1/4+\nu/2$ and $1/3$. Both break at $c_0=1/2-\nu$ with peak excess $t=1/2-3\nu$, then have excess $1-4\nu-c$.

I audited the cell arithmetic at the submitted $M=400000$, $K=10^{15}$. On cell $i$, with $a=M\nu$ and $h=M/2$, the scaled $b$ lies between $\max(a,h-i-1)$ and $\max(a,h-i)$. Substituting the smaller $b$ and smaller $c$ into the excess gives an upper bound on $d_3$. The ratio $d^3/(b+d)$ increases with $d$, and both $b$ occurrences in the denominator can be bounded independently below. For $L_4$ the larger $c,b$ give a lower bound on $d_4$. The denominator uses the larger $c$ and larger $1-c$ independently. The cell width leaves exactly a factor $M$ in each integer expression, with $4^4=256$ in the second. Ceiling the first sum and flooring the second have the required directions.

For the other terms the lower prefix is evaluated before adding cell $i-a$ and the upper after adding it, as required by the two integration endpoints. At 1 both sums finish through cell $M-1-a$. For the cross integrals the reflected index is $M-1-i$ and every endpoint is on the mesh. The signs in both final linear combinations use the correct bounds, and only the display floors are taken after the rational arithmetic.

The unmodified program ran with exit code 0. I also called its function directly and compared the returned fractions to the stronger decimal claims in the paper, since the built-in assertions alone test weaker margins. The exact display was

~~~text
1511 B_low=69542882380 I_hi=4254468149 J_low=2243217813 W4_hi=1289109780 W6_hi=39082169 U3_hi=209862034 L4_low=45932777 C_low=312786142 oldUpper=-584095628 display=floor(1e12*bound)
1515 B_low=71788454286 I_hi=4110806819 J_low=2060523554 W4_hi=1190447926 W6_hi=34282258 U3_hi=188578770 L4_low=41309550 C_low=4570041314 oldUpper=3735300340 display=floor(1e12*bound)
~~~

For the first negative upper bound the safe displayed endpoint is $-584095627\cdot10^{-12}<-.00058409$. The lower bounds exceed $.00031278$ and $.00457004$. Subtracting three fixed costs of $.000003$ each still leaves respectively $.00030378$ and $.00456104$ before vanishing errors. These exceed $.00030$ and $.00450$ in the fixed-parameter order.

## 3. Independent integration of the envelopes and of both star densities

I used a rational power expansion for the star integrals, separately from the cell bounds. Parameterize each of the two sides of the excess peak by $s\in[0,1]$ with $d=t s$. On the left,
\[
 c=c_0-\frac{t}{j-1}(1-s),\qquad b=\nu+\frac{t}{j-1}(1-s).
\]
On the right, $c=c_0+t(1-s)$ and $b=\nu$. The absolute Jacobians are respectively $t/(j-1)$ and $t$.

Let the four floors be $\beta_i$ and write the leaves as $\beta_i+d y_i$, where $y_i\ge0$ and $\sum y_i=1$. Then the exact inner integral has multiplier $d^3/\prod_i\beta_i$ times
\[
 \int_{\sum y_i=1}\prod_{i=1}^4(1+d y_i/\beta_i)^{-1}\,dy_1\,dy_2\,dy_3 .
\]
Write $x_i=d y_i/\beta_i$. For either $\nu$, $\sum x_i\le t/\nu<.31$. In the alternating expansion by total degree $m$, the unsigned terms are the complete homogeneous polynomials $h_m(x)$. They obey $h_{m+1}\le(\sum x_i)h_m$. Therefore the truncations through degrees 19 and 20 give pointwise lower and upper bounds. For each monomial the simplex integral is $\prod m_i!/(3+\sum m_i)!$ by repeated beta integration. Define
\[
 D(q,a)=\sum_{m_1+\cdots+m_q=a}\prod_i m_i!,\qquad D(0,a)=1_{a=0}.
\]
At fixed total degree $m$, selecting degree $a$ on the $j$ selected leaves therefore gives the term
\[
 \frac{5\binom4j}{5!}\frac{(-1)^m |dc/ds|\,t^{3+m}
 D(j,a)D(4-j,m-a)}{(3+m)!\,\nu^{4-j+m-a}}
 \int_0^1 \frac{s^{3+m}}{c(s)b(s)^{j+a}}\,ds .
\]
The zeroth term includes the factor $1/6$ from the projection volume. This same parameterization evaluates $U_3,L_4$ directly, separately from the two alternating expansions.

All the remaining integrands have positive affine denominators. Factor off each affine function's largest endpoint. Its inverse power then uses $(1-\rho v)^{-p}$ for $v=s$ or $1-s$ and $0\le\rho<1/2$. The first omitted term at index $n$ and the whole subsequent tail together cost at most $(2\rho)^n 2^p$ by comparison with the expansion evaluated at $1/2$. I stop when this is at most $10^{-19}$. The retained positive polynomial is at least one, so a factor $1+10^{-19}$ per denominator bounds the relative error. Integration after expansion uses
\[
 \int_0^1 s^n(1-s)^i\,ds=\frac1{(n+i+1)\binom{n+i}i}.
\]
No floating-point integration is involved.

For all other terms I used a rational trapezoid rule with one million intervals, with the error propagation in [the earlier independent check §5](../scout/audit-ford-window.md). Explicitly $L_k=(1-k\nu)^{k-1}/((k-1)!\nu^k)$ bounds $F_k$. Differentiating $uF_k(u)$ gives derivative bounds $U_k=(kL_{k-1}+L_k)/(k\nu)$ and $R_k=(kU_{k-1}+2U_k)/(k\nu)$. The recurrence for node errors has multiplier at most $k(1-k\nu)$ times the sum of the previous error and the trapezoid allowance $R_{k-1}/(12M^2)$. Add $1/K$ for each layer's downward rounding. The cross integral uses the product rule for second derivatives. All support endpoints are mesh nodes and values are taken from the supported side.

The independent results below are outward-rounded **intervals** in units of $10^{-12}$. The rows $C_U,P_U$ are obtained from $C',P$ by replacing the exact stars with $U_3,L_4$ in the respective formulas. They test the same geometric envelopes used by the original program, with different integration errors.

| Term | $.1511$ lower | $.1511$ upper | $.1515$ lower | $.1515$ upper |
|---|---:|---:|---:|---:|
| $B_3$ | 69581546993 | 69581548633 | 71826860701 | 71826862314 |
| $I_5$ | 4254150657 | 4254150678 | 4110498095 | 4110498116 |
| $J$ | 2243633814 | 2243634266 | 2060914427 | 2060914859 |
| $W_4$ | 1288885513 | 1288885629 | 1190235809 | 1190235920 |
| $W_6$ | 39071134 | 39071157 | 34272337 | 34272359 |
| $U_3$ | 209818244 | 209818245 | 188538360 | 188538361 |
| $L_4$ | 45943007 | 45943008 | 41318984 | 41318985 |
| $T_3$ | 206565288 | 206565289 | 185760856 | 185760857 |
| $T_4$ | 46129638 | 46129639 | 41478151 | 41478152 |
| $C_U$ | 360043416 | 360047591 | 4616696576 | 4616700620 |
| $C'$ | 403558028 | 403562204 | 4653846631 | 4653850674 |
| $P_U$ | -629807818 | -629804457 | 3690086022 | 3690089286 |
| $P$ | -631300868 | -631297507 | 3688812684 | 3688815949 |

## 4. Reproducible independent calculation

The following Python 3 code uses only the standard library. Its names CU and PU denote the two envelope expressions. C and P use the full star densities.

~~~python
from fractions import Fraction as Q
from math import factorial as fact, comb
from functools import lru_cache
from array import array

# Expand inverse powers in a common variable, with relative tails below 10^-19.
@lru_cache(None)
def expand(factors):
    poly=[Q(1)]
    for r,p in factors:
        assert 0<r<Q(1,2) and p>0
        a=[Q(1)]
        while (2*r)**len(a)*2**p>Q(1,10**19):
            a.append(a[-1]*r*Q(p+len(a)-1,len(a)))
        b=[Q(0)]*(len(a)+len(poly)-1)
        for i,u in enumerate(a):
            for j,v in enumerate(poly):
                b[i+j]+=u*v
        poly=b
    return poly
@lru_cache(None)
def moment(n,inc):
    return sum(x*Q(1,(n+i+1)*comb(n+i,i))
               for i,x in enumerate(expand(inc)))

# Integral of z**n divided by affine factors specified by endpoint values and power.
def integral(n,*factors):
    scale=Q(1)
    inc,dec=[],[]
    for a,b,p in factors:
        assert min(a,b)>0 and p>=0
        scale/=max(a,b)**p
        if a!=b and p:
            block=(1-min(a,b)/max(a,b),p)
            (inc if a<b else dec).append(block)
    lower=scale*sum(x*moment(n+i,tuple(inc))
                    for i,x in enumerate(expand(tuple(dec))))
    return lower,lower*(1+Q(1,10**19))**len(factors)
def add(*terms):
    return tuple(sum(Q(c)*bounds[i if c>=0 else 1-i]
                     for c,bounds in terms) for i in range(2))
@lru_cache(None)
def counts(j,m):
    if j==0:return int(m==0)
    return sum(fact(i)*counts(j-1,m-i) for i in range(m+1))

# First pair encloses the envelope. The second encloses the exact star density.
def stars(v,j):
    b0=Q(1,2)-v
    t=b0-2*v
    geom=Q(5*comb(4,j),fact(5))
    approx=[]
    actual=[[],[]]
    for left in [True,False]:
        h=t/(j-1) if left else t
        c=b0-h if left else b0+h
        b=v+h if left else v
        if j==3:
            approx.append((h*t**3/(36*v),
                integral(3,(c,b0,1),(b,v,2),(b,v+t,1))))
        else:
            approx.append((256*h*t**3/144,
                integral(3,(c,b0,1),(1-c,1-b0,4))))
        # Odd truncation is a lower bound and even truncation an upper bound.
        for m in range(21):
            for a in range(m+1):
                weight=counts(j,a)*counts(4-j,m-a)
                if weight==0:continue
                g=((-1)**m*geom*h*t**(3+m)*weight/
                   (fact(3+m)*v**(4-j+m-a)))
                bounds=integral(3+m,(c,b0,1),(b,v,j+a))
                actual[1].append((g,bounds))
                if m<=19:actual[0].append((g,bounds))
    return add(*approx),(add(*actual[0])[0],add(*actual[1])[1])
def report(name,A):
    assert type(A[0])==type(A[1])==Q and A[0]<=A[1]
    print(name,A[0]*10**12//1,-(-A[1]*10**12//1))

# Node recurrence with derivative and node-error enclosures.
for digits in [1511,1515]:
    print(digits)
    M, K = 1_000_000, 10**16
    a = digits*M//10000
    v = Q(a,M)
    assert v==Q(digits,10000) and M%2==0 and (M-a)%2==0
    F,L,U,R,E={},{},{},{},{}
    for k in range(1,7):
        L[k]=(1-k*v)**(k-1)/(fact(k-1)*v**k)
        if k==1:
            F[1]=array('q',(K*M//i if i>=a else 0 for i in range(M+1)))
            U[1]=v**-2
            R[1]=2*v**-3
            E[1]=Q(1,K)
            continue
        U[k]=(k*L[k-1]+L[k])/(k*v)
        R[k]=(k*U[k-1]+2*U[k])/(k*v)
        E[k]=k*(1-k*v)*(E[k-1]+R[k-1]/(12*M*M))+Q(1,K)
        F[k]=array('q',[0])*(M+1)
        t=0
        for i in range(k*a+1,M+1):
            t+=F[k-1][i-a-1]+F[k-1][i-a]
            F[k][i]=(k*t)//(2*i)
    def A(k):
        h=Q(F[k][M],K)
        return max(Q(0),h-E[k]),min(L[k],h+E[k])
    def J(i,j,s,t):
        assert s>=i*a and t<=M-j*a
        h=Q(sum((1 if m in (s,t) else 2)*F[i][m]*F[j][M-m]
                for m in range(s,t+1)),2*M*K*K)
        e=Q(t-s,M)*(L[i]*E[j]+L[j]*E[i]+E[i]*E[j]+
                  (R[i]*L[j]+R[j]*L[i]+2*U[i]*U[j])/(12*M*M))
        return h-e,h+e
    h=M//2
    I5=add((Q(1,120),A(5)))
    W6=add((Q(1,72),A(6)))
    B3=add((1,(1,1)),(-Q(1,3),A(3)),(1,J(2,1,2*a,h)))
    Jpair=add((Q(1,6),J(2,3,h,M-3*a)))
    W4=add((Q(1,6),J(3,1,3*a,h)))
    U3,T3=stars(v,3)
    L4,T4=stars(v,4)
    B0=add((1,B3),(-18,I5))
    B1=add((1,B0),(Q(9,2),Jpair),(-1,W4),(-1,W6))
    CU=add((1,B1),(-12,U3),(24,L4))
    C=add((1,B1),(-12,T3),(24,T4))
    PU=add((1,B0),(3,Jpair),(-8,L4))
    P=add((1,B0),(3,Jpair),(-8,T4))
    for l in 'B3 I5 Jpair W4 W6 U3 L4 T3 T4 CU C PU P'.split():
        report(l,locals()[l])
    assert C[0]>CU[1] and P[1]<PU[0]
    if digits==1511:
        assert CU[0]>Q('.00031278') and PU[1]<-Q('.00058409')
    if digits==1515:
        assert CU[0]>Q('.00457004')
~~~

This verifies the arithmetic and geometry of the lower-bound calculation. It does not estimate the remaining fixed-even signed discrepancy or certify a proof in Lean.
