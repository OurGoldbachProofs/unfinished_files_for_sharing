"""Exact finite model Gram, CRT, semiprime and E-support tests for R97-L5.
Toy parameters; no estimate of asymptotic constants in this script.
"""
from fractions import Fraction as F
from functools import lru_cache
from math import prod, gcd, isqrt, lcm
from collections import Counter
assert __debug__
X=1<<16; N=2*X+2; D=190
P=list(range(N+1))
for t in range(2,isqrt(N)+1):
    if P[t]==t:
        for m in range(t*t,N+1,t):
            if P[m]==m:P[m]=t
def factors(n):
    z=[]
    while n>1:z.append(P[n]);n//=P[n]
    return z
@lru_cache(None)
def model(p,Z):
    assert p>3 and P[p]==p
    good={d:factors(d) for d in range(1,Z+1) if gcd(d,6*p)==1}
    good={d:ps for d,ps in good.items() if len(set(ps))==len(ps)}
    mu={d:(-1)**len(ps) for d,ps in good.items()}
    G={d:F(1,prod(t-2 for t in ps)) for d,ps in good.items()}
    H=sum(G.values())
    a={d:mu[d]*G[d]*prod(t-1 for t in ps)*sum(G[e] for e in good if d*e<=Z and gcd(d,e)==1)/H for d,ps in good.items()}
    assert a[1]==1 and max(map(abs,a.values()))==1
    val=F(0)
    for d in good:
        for e in good:
            g=lcm(d,e)
            u=a[d]*a[e]/prod(t-1 for t in set(factors(g)))
            val+=u
            # for p | n, g | n and m=n+h prime, average both CRT classes
            for h in (-2,2):
                assert gcd(h,p*g)==1
                assert sorted((1-2*(n%3==0)) for n in (0,p*g,2*p*g) if (n+h)%3)==[-1,1]
    assert val==1/H
    return a
def w(m,p,Z):
    return sum(v for d,v in model(p,Z).items() if m%d==0)**2
for p in (5,7,17,31,73):
    for Z in (1,5,22,31,40,50,84,105,143):
        model(p,Z)
print('exact Grams',model.cache_info().currsize)
for h in (2,-2):
    stats=Counter()
    for n in range(X+1,2*X+1):
        if P[n+h]!=n+h:continue
        f=factors(n);S=sorted(set(f))
        for p in S:
            if not 3<p<=D:continue
            # adjustable illustrative radius, at most 13, avoiding p and 3
            Z=min(13,isqrt(isqrt(X)*9//p))
            W=w(n//p,p,Z)
            if W==0:stats['zero']+=1
            elif W!=1:stats['nontrivial']+=1
            if len(f)==2:
                assert W==1 and S[0]==p
                stats['semi']+=1
            if len(f)==len(S) and S[0]>13 and S[1]<=47:
                assert W==1
                stats['two-mark incidences']+=1
    print(h,sorted(stats.items()))
    assert len(stats)==4
