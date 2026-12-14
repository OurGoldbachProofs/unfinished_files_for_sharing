"""Finite algebra of R88e. No assumed distribution and no external packages."""
from math import log2, prod
from fractions import Fraction as F
from functools import lru_cache
from collections import Counter
X,D,A,K=1<<16,2048,64,3
assert A*D==2*X and 2*A<D and A*A>D and A**3>2*X
N=2*X+3
lpf=list(range(N))
for i in range(2,int(N**.5)+1):
    if lpf[i]==i:
        for j in range(i*i,N,i):
            if lpf[j]==j:lpf[j]=i
def P(m):return m>=2 and lpf[m]==m
mu=[1]*N; om=[0]*N; hi=[1]*N; nu=[0]*N; phi=[1]*N
M=16*(1<<20)
for n in range(2,N):
    p=lpf[n]; r=n//p
    mu[n]=0 if r%p==0 else -mu[r]
    om[n]=1+om[r]; hi[n]=max(p,hi[r])
    nu[n]=nu[r]+int(log2(p)*(1<<20))
    phi[n]=phi[r]*(p if r%p==0 else p-1)
@lru_cache(None)
def div(n):
    if n==1:return (1,)
    p=lpf[n]; s=n; pp=[1]
    while s%p==0: pp.append(pp[-1]*p);s//=p
    return tuple(j*k for j in pp for k in div(s))
tags=[a for a in range(1,A+1,2) if om[a]<=K]
def ct(a,t):
    if t>D or t%a:return F()
    return sum((F(mu[e]*M,M-nu[a*e]) for e in div(t//a) if mu[e]),F())
c={(a,t):ct(a,t) for a in tags for t in range(a,D+1,2*a)}
@lru_cache(None)
def W(a,d):
    if d%a:return F()
    w=sum((mu[e]*c.get((a,d//e),F()) for e in div(d//a) if mu[e] and d//e<=D),F())
    if d<=D: assert w==F(M*mu[d//a],M-nu[d])
    if mu[d//a]:assert mu[d//a]*w>=F(M,M-nu[a])
    return w
def RR(a,r):
    f=F(1)
    while r>1:
        p=lpf[r]
        if a%p:return F()
        f/=p
        while r%p==0: r//=p; f/=p-1
    return f
for a in tags:
    for r in range(1,min(301,N//a),2):
        assert F(mu[r]*phi[a],phi[a*r])==sum(RR(a,s)*F(mu[r//s],phi[r//s]) for s in div(r))
    crt=prod((1+F(1,p*(p-2)) for p in div(a) if P(p)),start=F(1))
    alt=prod((F(p-1,p-2) for p in div(a) if P(p)),start=F(1))
    assert F(2,phi[a])*crt==F(2,a)*alt
    if a in (1,3,9,15,27,35):print(a,'K',F(2,a)*alt*(a*A<=D))
print('label count',len(tags))
for h in (2,-2):
    cnt=Counter()
    for n in range(X+1,2*X+1,1):
        if not P(n+h):continue
        cnt['P']+=1
        z=n
        while hi[z]>A:z//=hi[z]
        ag=[a for a in div(z) if a in tags]
        for a in ag:
            cnt['rows']+=1
            F0=F()
            for d in div(z):
                if d%a or d==n:continue
                x=W(a,d)*nu[n//d]
                if d>D and x:
                    assert hi[n]<=A and n//d<A and not P(d)
                    cnt['long']+=1
                    cnt['long-repeat']+=int(mu[d]==0)
                    cnt['long-composite-label']+=int(not P(a) and a>1)
                F0+=x
            if z<n:
                assert F0==M*int(z==a)+(nu[n]-M)*c.get((a,z),F())
                if z==a:
                    if P(n//a):cnt['V']+=1
                    else: 
                        assert om[n//a]==2
                        cnt['double-giant']+=1
            else:
                score=F()
                for r in div(n):
                    if r>1 and lpf[r]==hi[r] and n//r<=D:
                        if P(r):assert A/2<r<=A
                        score+=nu[lpf[r]]*c.get((a,n//r),F())
                assert score==F0
    print(h,dict(cnt))
print('passed')
