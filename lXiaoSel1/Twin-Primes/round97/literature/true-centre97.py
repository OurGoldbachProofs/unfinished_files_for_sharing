"""R97-L25. Arithmetic/finite checks only. Hughes's K is NOT assumed to be 1, 2, or 3."""
from fractions import Fraction as F
from itertools import product
from math import factorial
def subsets(z):
    out=[(0,0)]
    for x in z:
        out+=[(y+x,d+1) for y,d in out]
    return out
def valid(t,z):
    N=t+sum(z)
    return [(y,(-1)**d) for y,d in subsets(z) if N-2*t<2*y<N]
# Rational safety on two geometric series. exp(7/10)>2, log(9/8)>.117.
assert sum(F(7,10)**i/factorial(i) for i in range(6))>2
assert F(1,8)-F(1,128) > F(117,1000)
assert F(5,4)*F(117,1000)-F(101,800)>=F(2,100)
assert F(5,4)*F(7,10)<F(9,10)
assert F(50,2**16)<F(1,1000)
assert 2*3*11*2**102*10**5<2**130
# Exact integer log shapes for both signs, including adjacent even orders.
sign={-2:0,0:0,2:0}
for K in (1,2,3):
    w=120
    D=2*(16**K-1)//15+3
    C=D*2**130
    bands=[F(3,2)*w*16**i for i in range(K)]
    assert sum(bands)<D*w
    for k in range(1,7):
        R=[C*w*3**(i+1) for i in range(k)]
        L=4*10**3*sum(R)
        for b,d in subsets(R):
            assert all(x==b or abs(x-b)>D*w for x,e in subsets(R))
            for gap,dt in product((49,60,71),(0,F(1,2))):
                q=L//2-b-gap
                r=L+dt-sum(bands)-sum(R)-q
                assert min(q,r)>L*F(38,100) and q!=r
                a=valid(bands[0],bands[1:]+R+[q,r])
                z=2*(-1)**(d+1) if (K+k)%2 else 0
                assert len(a)==2 and sum(s for _,s in a)==z
                sign[z]+=1
print("formal +- and even",sign)
# Independent toy exercise on actual n+h prime rows; not the asymptotic parameters.
X=2**18
N=2*X+3
spf=list(range(N))
for p in range(2,int(N**.5)+1):
    if spf[p]==p:
        for x in range(p*p,N,p):
            if spf[x]==x:spf[x]=p
def factors(n):
    y=[]
    while n>1:
        p=spf[n]
        if y and y[-1]==p:return []
        y.append(p); n//=p
    return y
for h in (-2,2):
    count={-2:0,2:0}; total=0; uniq=0
    for n in range(X+1,2*X+1,2):
        if spf[n+h]!=n+h:continue
        y=factors(n)
        if len(y)<3 or not len(y)%2:continue
        ds=[(1,1)]
        for p in y[1:]:
            ds+=[(d*p,-s) for d,s in ds]
        p=y[0]
        vals=[s for d,s in ds if d*d<n<d*d*p*p]
        assert sum(vals)==sum(s*(int(d*d<n)-int(d*d*p*p<n)) for d,s in ds)
        assert len(vals)%2==0
        total+=1
        if len(vals)==2:
            count[sum(vals)]+=1;uniq+=1
    print("toy",h,total,uniq,count)
