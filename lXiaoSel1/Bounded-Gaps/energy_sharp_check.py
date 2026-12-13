"""Deterministic arithmetic for energy-sharp.md. Run in assertion mode."""
from fractions import Fraction as F
from collections import Counter
from itertools import product
from math import gcd,lcm,isqrt,prod
from functools import cache
assert __debug__
s,s0=F('.53992'),F('.4999')
D=F('.515')
U,gamma=F('.06'),F('.03')
v0,cut=F('.059'),F('.135')
delta=s+D-1
powers=[
    2*U+gamma+3*s/2+D-s0,
    (s+D+1-v0)/2,
    s+D+s/4-(D-cut)/2,
    s+3*D/4+D/8,
    (3*s+D+2-cut)/4
]
assert D-v0<s0 and 3*delta<2*cut
assert max(powers)==F('.99994')
print('powers',list(map(float,powers)),'worst',max(powers))
for D0 in range(1,13):
    for d in product(range(D0,2*D0),repeat=4):
        L=lcm(*d)
        mult=prod(d)
        if any(lcm(*(d[:i]+d[i+1:]))!=L for i in range(4)):continue
        assert mult%(L*L)==0
        pair=prod(gcd(x,y) for i,x in enumerate(d) for y in d[:i])
        assert pair<=L*(mult//(L*L))**3
print('denominator inequality for dyadic scales 1..12 PASS')
@cache
def factor(k):
    f=Counter()
    for p in range(2,isqrt(k)+1):
        while k%p==0:
            f[p]+=1
            k//=p
    if k>1:f[k]+=1
    return f
def mu(k):
    f=factor(k)
    return 0 if any(t>1 for t in f.values()) else (-1)**len(f)
@cache
def divs(k):
    return [d for d in range(1,k+1) if k%d==0]
def add(c,n,x):
    for p,v in factor(n).items():c[p]+=v*x
for X,z,U0,Y in [(100,14,9,3),(333,25,17,5),(701,37,23,7)]:
    assert z==isqrt(2*X) and U0*U0*Y>2*X and Y<z
    for t in range(X+1,2*X+1):
        a,b,c,d=(Counter() for _ in range(4))
        for h in divs(t):
            if h<=U0:continue
            m=t//h
            for k in divs(m):
                for l in divs(m//k):
                    if k*l<=Y:continue
                    w=mu(k)*mu(l)
                    if max(k,l)<=z:
                        add(a,h,w)
                        add(b,m//(k*l),w)
                    add(c,h,w)
                    add(d,m//(k*l),w)
            if m>z:add(c,h,-2*mu(m))
            for k in divs(m):
                if k>z and len(factor(m//k))==1:
                    p=next(iter(factor(m//k)))
                    d[p]-=2*mu(k)
        assert a==c and b==d,(t,a,b,c,d)
print('u,v cut overlap via mu*1 and mu*log PASS')