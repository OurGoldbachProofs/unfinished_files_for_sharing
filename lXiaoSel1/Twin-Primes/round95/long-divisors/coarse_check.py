"""R95 LD32. Integer/rational receipts; not a verification of the sieve inputs."""
from fractions import Fraction as Q
from math import factorial
assert __debug__
def loglo(x):
    assert x>=1
    z=(x-1)/(x+1)
    return 2*sum(z**(2*i+1)/(2*i+1) for i in range(50))

delta,lam=Q('.018'),Q('.074')
assert 4*delta<lam and 7*(Q('.5')+delta)+5*lam==Q('3.996')
assert 19*(Q('.5')+delta)+lam==Q('9.916')
assert sum(Q('.57')**i/factorial(i) for i in range(10))>1/Q('.57')
assert (Q('.57')+Q(1,720))/2<Q('.286')
# Euler gamma < H_100 - log 100 < log 1.8 .
assert sum(Q(1,j) for j in range(1,101))<loglo(Q(10))*2+loglo(Q('1.8'))
A=8*Q('.286')/lam*((Q('.5')+2*Q('1.8'))/8+Q('2.7')/24)
assert A<Q('19.4')
print('exception multiplier',float(A))
# Dickman upper solution on [0,14] plus analytic factorial tail.
N,F=20000,10**30
up=[F]*(N+1)
S=F*N
for j in range(N+1,14*N+1):
    up.append((S+j-1)//j)
    assert 0<=up[-1]<=up[-2]
    S+=up[j]-up[j-N]
def J(x):
    i=int(x*N)
    assert x*N==i and 1<=x<=14
    return Q(sum(2*(j+1-i)*up[j] for j in range(i,14*N)),N*N*F)+Q(32,factorial(14))
def floor10(x,n):
    return (10**n*x)//1
def up10(x,n):
    return -floor10(-x,n)
def cert(s):
    a=Q(s)
    t=delta/a
    V=1/(2*a)
    v=J(t)
    err=Q('19.4')*a*a+Q('2.288')*a*v+Q(28,factorial(int(V+t-7)))
    # Extra one-sided cost for 4-8a replacing the true model on the upper side.
    rho=16*a*(int(V)+1)/factorial(int(V))
    ordinary=a*(4+8*loglo(2-4*a))
    margin=ordinary-8*a-err
    cut=Q('3.85059995')-8*a-err
    u=Q('2.54720094')-8*a-err
    d=Q('2.54791827')-8*a-err
    print(s,*[up10(x,8) for x in (v,err+rho)],*[floor10(x,8) for x in (cut,ordinary,margin,u,d)])
    if s=='.0075':
        assert v<Q('.071235') and err+rho<Q('.002314')
        assert cut>Q('3.788286') and margin>Q('.008368')
        assert u>Q('2.484887') and d>Q('2.485604')
        assert d-(Q('2.5420601')-ordinary)>Q('.014225')
for s in ('.003','.005','.006','.0072','.0075','.008','.009','.01','.012'):
    cert(s)
# Check sufficient margins for the constructive witness in §2 in discrete samples.
# w, y, z, alpha in units 1/1000; avoid threshold ties by choosing sigma=.0005.
n=0
for r in range(61):
    for alpha in range(61):
        for z in range(min(r+18,2*r+alpha)):
            if z<r: continue
            b=2*(z-r)
            assert alpha+z>b and 2*b+1<74
            for w in (b+1,74):
                assert 2*(500+z-r)-w<1000
                assert 7*(500+z-r)+5*w<4000
                assert 19*(500+z-r)+w<10000
            n+=1
print('strict exponent samples',n)