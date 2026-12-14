"""Finite audit only. All integer cutoffs by integer powers. No imported project code."""
from math import isqrt
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from bisect import bisect_left
X=1<<21
def root(k):
    lo,hi=0,X**2
    t=X**k
    while hi-lo>1:
        m=(lo+hi)//2
        if m**1000<=t: lo=m
        else: hi=m
    return lo
def price(k,m):
    z=Q(k,1000); j=Q(m,1000)
    u=Q(15,100)+Q(70,100)*z+j/4
    v=Q(875,1000)*z+j/8
    assert max(u,v)<1
    print("BC",k,m,u,v)
price(1026,526); price(1030,515)
assert (2*515-31,7*515+5*78,19*515+78)==(999,3995,9863)
T0,T,U,M0,M1=map(root,[1020,1026,515,31,78])
a,b,j,k=map(root,[161,460,170,206])
assert 2*X<(a+1)*(b+1)**2 and 2*X<(b+1)**3
assert M0**1000!=X**31
# Finite partition fixture: D_* and D_0 alone rescaled, no claim of asymptotics here.
D=isqrt(X); D0=D//2
print("X T0 T U (M0,M1] a b j k toy-D0 toy-D",X,T0,T,U,(M0,M1),a,b,j,k,D0,D)
@lru_cache(None)
def fac(n):
    r=2; out=[]
    while r*r<=n:
        while n%r==0:
            n//=r; out.append(r)
        r+=1+(r>2)
    return tuple(out+([n] if n>1 else []))
@lru_cache(None)
def marks(n):
    A=[(1,1)]
    for p in set(fac(n)):
        A+= [(d*p,-v) for d,v in A]
    return tuple((d,v,fac(n//d)) for d,v in A if n>d)
def mask(d):
    return D<d<=U and any(d%w==0 for w in range(M0+1,M1+1))
def paid(d):
    return d<=D or mask(d)
def layer(d,e):
    if d<=D0 or e<=D0: return "short"
    if d*e<=T0: return "old-range"
    if d*e<=T: return "triangle"
    if max(d,e)<=U: return "corner"
    assert not (paid(d) and paid(e))
    if mask(d) or mask(e): return "Maynard"
    if min(d,e)<=D: return "low"
    return "residual"
@lru_cache(None)
def clipped(n):
    f=fac(n); bnd=sum(a<r<=b for r in set(f))
    simple=len(f)==len(set(f))
    band=any(j<r<=k for r in set(f))
    w=(2-bnd)*int(f[0]>a and bnd<=1 and simple and not band)
    s=(-1)**len(f)*w
    t=-2 if len(f)==1 else (int(a<f[0] and not(j<f[0]<=k))+int(f[0]>b) if len(f)==2 and simple else 0)
    assert s==t and w-s==4*int(len(f)==1)
    return w,s
for h in (-2,2):
    counts=Counter(); ex={}; A=S=B=0
    for n in range(X+1,X+12001,2):
        m=n+h
        if len(fac(m))==1:
            w,s=clipped(n);A+=w;S+=s;B+=int(len(fac(n))==1)
        lhs=Counter()
        for (d,v,P),(e,u,R) in product(marks(n),marks(m)):
            g=layer(d,e)
            assert (g=="residual")== (d>D and e>D and d*e>T and max(d,e)>U and not mask(d) and not mask(e))
            counts[g]+=1; ex.setdefault(g,(n,d,e))
            for z in product(P,R):lhs[z]+=v*u
        rhs=Counter()
        if len(set(fac(n)))==len(set(fac(m)))==1:rhs[(fac(n)[0],fac(m)[0])]=1
        assert lhs==rhs
    assert A-S==4*B and all(counts[t]>0 for t in ("triangle","corner","Maynard","residual"))
    print("h, A2, D2, twins",h,A,S,B)
    print(sorted(counts.items()))
    print({g:ex[g] for g in ('triangle','corner','Maynard','residual')})
