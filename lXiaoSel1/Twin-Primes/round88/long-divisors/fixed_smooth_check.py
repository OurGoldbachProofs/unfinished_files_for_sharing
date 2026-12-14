"""LD9: finite row-by-row audit.  Only the logarithms are discretized:
v(p)=floor(2^20 log_X p)/2^20 then extended by complete additivity.
All identities, inequalities and boundary tests below use rational arithmetic.
Run: py -3 -B fixed_smooth_check.py.  No limiting assertion is tested."""
from math import log, factorial
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache

X=2**16
N=2*X+2
Q=2**20
spf=list(range(N+1))
for p in range(2,N+1):
    if spf[p]==p:
        for n in range(p*p,N+1,p):
            if spf[n]==n: spf[n]=p
mu=[1]*(N+1)
V=[0]*(N+1)
pmax=[1]*(N+1)
pp=[0]*(N+1)
phi=[1]*(N+1)
for n in range(2,N+1):
    p=spf[n]; k=n//p
    V[n]=int(Q*log(n,X)) if k==1 else V[p]+V[k]
    mu[n]=-mu[k] if k%p else 0
    pmax[n]=max(p,pmax[k])
    pp[n]=V[p] if pmax[n]==p else 0
    phi[n]=phi[k]*(p-1 if k%p else p)

@lru_cache(None)
def divs(n):
    if n==1:return (1,)
    p=spf[n]; b=1; z=[1]
    while not n%p:
        n//=p; b*=p; z.append(b)
    return tuple(r*t for r in z for t in divs(n))

def finite(h,A):
    Y,D=3,231
    T=2*X//A
    assert Y<A<D<T<X
    @lru_cache(None)
    def c(a,t):
        if t>T:return F(0)
        return sum(F(mu[j]*Q,Q-V[a*j]) for j in divs(t//a))
    @lru_cache(None)
    def w(a,d):
        z=sum(mu[d//t]*c(a,t) for t in divs(d) if not t%a)
        if d<=T: assert z==F(mu[d//a]*Q,Q-V[d])
        if mu[d] and d<X:
            t=z*mu[d//a]
            assert F(Q,Q-V[a])<=t<=F(Q,Q-V[d])
        return z
    cnt=Counter()
    labels=set()
    for n in range(X+1,2*X+1):
        if spf[n]<=Y or spf[n+h]!=n+h:continue
        z=n
        while pmax[z]>A:z//=pmax[z]
        cnt['true']+=1
        cnt['V1']+=int(z==1)
        cnt['all smooth']+=int(z==n)
        cnt['2+ giants']+=int(z<n and spf[n//z]!=n//z)
        for a in divs(z):
            if a>T:continue
            labels.add(a)
            lo=hi=F(0)
            for t in divs(z//a):
                d=t*a; m=n//d
                coeff=w(a,d)*V[m]
                if d<=D:lo+=coeff
                elif m==1:assert coeff==0
                else:
                    assert spf[m]>Y and pmax[d]<=A<d and pmax[n]*D<=2*X
                    hi+=coeff
                    cnt['nonzero d>T']+=int(bool(coeff) and d>T)
            if z!=n:
                assert z<=T
                rhs=Q*int(a==z)+(V[n]-Q)*c(a,z)
            else:
                rhs=sum(c(a,a*t)*pp[n//(a*t)] for t in divs(n//a))
                cnt['boundary residual']+=int(bool(rhs))
            assert lo+hi==rhs
            cnt['checks']+=1
    assert all(cnt[j]>0 for j in ('nonzero d>T','2+ giants','boundary residual','V1'))
    print('h,A,labels',h,A,len(labels),dict(cnt))

def exact_short():
    # local inverse of 1-p^(-s)/(p-1) uses consecutive powers, not phi(p^j)
    A=11; Y=3; D=5000
    R=[F(0)]*(D+1); R[1]=F(1)
    for n in range(2,D+1):
        if spf[n]>A:R[n]=R[n//spf[n]]/(spf[n]-1)
    for d in range(1,D+1):
        l=F(mu[d],phi[d]) if pmax[d]<=A and (d==1 or spf[d]>Y) else 0
        s=sum(R[q]*F(mu[d//q],phi[d//q]) for q in divs(d)
              if d==q or spf[d//q]>Y)
        assert s==l
    print('exact short inverse',D)

def enclosed_log(x):
    z=(x-1)/(x+1)
    assert 0<z<F(1,2)
    n=50
    y=2*sum(z**(2*i+1)/(2*i+1) for i in range(n))
    return y,y+2*z**(2*n+1)/((2*n+1)*(1-z*z))

def prices():
    x=F(3,2); c=F('3.24331')
    lo,hi=enclosed_log(x)
    bound=2-c*hi
    assert bound>F('.6849')
    print('alpha=.4 gate lower',float(bound))
    for M,r in ((100,11),(200,23),(400,23)):
        alpha=F(1,M)
        beta=[F(0),F(1,4)][int(M==400)]
        assert beta+(4*r+4)*alpha<F(1,2)
        k=int((F(1,2)-beta)/alpha)
        b=2*F('.7')**(2*r)/factorial(2*r)/(1-F('.49')/((2*r+1)*(2*r+2)))
        err=M*(b/(1-b)+F(2,factorial(k-1)))
        print('alpha,beta,coefficient',str(alpha),str(beta),float(err))
        assert err<([F(1,10**20),F(1,10**61)][int(M>100)])
if __name__=='__main__':
    assert __debug__
    prices()
    exact_short()
    for A in (19,43):
        for h in (2,-2):finite(h,A)