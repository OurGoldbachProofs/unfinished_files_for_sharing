"""LD10: true odd rows, no lower cutoff. Only finite exact bookkeeping.
All v(p) are rounded down to 20 binary bits and extended completely additively.
Neither a BFI nor a limiting twin-prime assertion can be tested here.
"""
from fractions import Fraction as F
from math import log
from collections import Counter
from functools import lru_cache

X=2**16
D=1024
A=2*X//D
N=2*X+2
Q=2**20
assert A*D==2*X and D*D>2*X and A**3>2*X
sp=list(range(N+1))
for p in range(2,N+1):
    if sp[p]==p:
        for j in range(p*p,N+1,p):
            if sp[j]==j: sp[j]=p
lp=[1]*(N+1)
mu=[1]*(N+1)
V=[0]*(N+1)
La=[0]*(N+1)
for j in range(2,N+1):
    p=sp[j]; k=j//p
    lp[j]=max(p,lp[k])
    mu[j]=-mu[k] if k%p else 0
    V[j]=int(Q*log(j,X)) if k==1 else V[p]+V[k]
    if lp[j]==p:La[j]=V[p]
def dv(n):
    r=[1]
    while n>1:
        k=len(r); p=sp[n]; t=1
        while not n%p:
            t*=p; n//=p
            r.extend(t*r[j] for j in range(k))
    return r
c=[F(0)]*(D+1)
for t in range(1,D+1):
    c[t]=sum(F(mu[d]*Q,Q-V[d]) for d in dv(t))
@lru_cache(None)
def w(d):
    a=sum(mu[d//t]*c[t] for t in dv(d) if t<=D)
    if d<=D: assert a==F(mu[d]*Q,Q-V[d])
    if d<X:
        assert abs(a)*(Q-V[d])<=Q
        if mu[d]: assert a*mu[d]>=1
    return a
def test(h):
    count=Counter()
    for n in range(X+1,2*X+1):
        if sp[n+h]!=n+h:continue
        assert n%2
        z=n
        while lp[z]>A: z//=lp[z]
        count['raw']+=1
        count['twin']+=int(sp[n]==n)
        count['two giants only']+=int(z==1 and sp[n]!=n)
        count['smooth']+=int(z==n)
        count['smooth powers']+=int(z==n and mu[n]==0)
        lo=hi=F(0)
        for d in dv(z):
            m=n//d
            a=w(d)*V[m]
            if d<=D: lo+=a
            elif m>1:
                assert z==n and lp[n]<=A and 3<=m<A and sp[d]<d
                assert abs(a)<=3*Q
                hi+=a
                count['long']+=int(bool(a))
                count['long repeated p']+=int(not mu[d] and bool(a))
                count['long with small p']+=int(sp[d]<=5 and bool(a))
        if z<n:
            assert z<D and hi==0
            assert lo==Q*int(z==1)+(V[n]-Q)*c[z]
        else:
            rhs=sum(c[t]*La[n//t] for t in dv(n) if t<=D)
            count['residual']+=int(bool(rhs))
            assert lo+hi==rhs
    assert min(count[z] for z in ['long repeated p','long with small p','residual','two giants only'])>0
    print('X,D,A,h:',X,D,A,h,dict(count))

if __name__=='__main__':
    assert __debug__
    test(2)
    test(-2)
