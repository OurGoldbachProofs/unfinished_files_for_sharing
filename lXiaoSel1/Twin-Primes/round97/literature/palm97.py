"""R97-L20: exact index-removal and telescoping tests, plus finite diagnostics."""
import math
from fractions import Fraction as F
from itertools import product
from decimal import Decimal as D, getcontext
import random
getcontext().prec=46
rnd=random.Random(1979)
def signed_sums(v):
    t=[(0,1)]
    for x in v:
        t.extend([(a+x,-s) for a,s in t])
    return t
def diff(t,a,r):
    return sum(c*(a-z)**r for z,c in t if z<a)
def dec(x):
    return D(x.numerator)/D(x.denominator)
classes=binchecks=0
for trial in range(288):
    l=rnd.randrange(4,10)
    m=rnd.randrange(1,min(5,l-2))
    j=l-m
    x=[rnd.randrange(1,600) for i in range(l)]
    z,y=x[:m],x[m:]
    N=sum(x)
    R=sum(y)
    a=rnd.randrange(1,N)
    X,Z,Y=map(signed_sums,(x,z,y))
    mass=F(1,math.factorial(l))*math.prod(F(N,t) for t in x)
    choice=math.prod(F(z[i],N-sum(z[:i])) for i in range(m))
    jac=F(R,N)**(j-1)
    rem=F(1,math.factorial(j))*math.prod(F(R,t) for t in y)
    pref=math.prod(F(N,N-sum(z[:i])) for i in range(m))
    assert mass*math.perm(l,m)*choice*jac==pref*F(N,R)*rem
    for r in range(min(4,j)):
        w=diff(X,a,r)
        u=[c*diff(Y,a-b,r) for b,c in Z]
        assert w==sum(u)
        assert F(w,N**r)**2==F(R,N)**(2*r)*sum(F(t,R**r)*F(t0,R**r) for t in u for t0 in u)
        assert all(t==0 for t,(b,c) in zip(u,Z) if a-b<0 or a-b>R)
        classes+=1
        q=F(2*r+1,2)
        for colors in product(range(2), repeat=m):
            br=[a,N-a]
            p=F(1)
            for i,h in enumerate(colors):
                if br[h]<=z[i]:
                    break
                # Square the positive density to stay rational at half-odd q.
                p*=F(br[h],sum(br))**2*(q*N/br[h])**2*F(br[h]-z[i],br[h])**(2*r-1)
                br[h]-=z[i]
            else:
                assert p==(q**m*pref)**2*F(math.prod(br),a*(N-a))**(2*r-1)
                binchecks+=1
print('exact mixed expansions and telescoped paths:',classes,binchecks)
# Integral for the first selected mass V/2, V density .5/sqrt(1-v);
# substitute w=sqrt(1-v) to remove endpoint singularity, upper limit .5.
p=D(3).ln()/2
I=sum((D(1)/2)**(2*i+1)/(2*i+1) for i in range(86))
assert abs(I-p)<D('1e-43')
# Pi by independent alternating atan series.
def ar(x):
    return sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(80))
pi=16*ar(D(1)/5)-4*ar(D(1)/239)
P=[(1-p)**2,2*p*(1-p),p*p]
caps=[4*D('3.243310')*z/pi**2 for z in P]
assert abs(sum(P)-1)<D('1e-43')
print('p, binomial masses, true limsup upper coefficients:',float(p),list(map(float,P)),list(map(float,caps)))
# No fit to limiting constants is asserted for these finite, bounded-order rows.
T=1<<16
N=2*T+3
spf=list(range(N))
for p in range(2,math.isqrt(N-1)+1):
    if spf[p]==p:
        for m in range(p*p,N,p):
            if spf[m]==m:spf[m]=p
def sample(n):
    m=n
    x=[]
    while m>1:
        p=spf[m]
        m//=p
        if m%p==0:return ()
        x.append(p)
    return x
for h in (-2,2):
    rows=[0,0,0]
    signed=[0,0,0]
    second=[0,0,0]
    for n in range(T+1,2*T+1):
        if spf[n+h]!=n+h:continue
        x=sample(n)
        if len(x)<3: continue
        terms=[(1,1)]
        for v in x: terms.extend([(a*v,-s) for a,s in terms])
        A=sum(s for a,s in terms if a*a<n)
        if not len(x)%2 or x[-1]**2>n:
            assert A==0
            continue
        b=sum(p**8>n**3 for p in x)
        rows[b]+=1
        signed[b]+=A
        second[b]+=A*A
    print('finite shifted prime',h,'rows, signed, square:',rows,signed,second)

