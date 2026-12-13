"""Exact checks for HB2 Möbius threshold reduction; not an analytic proof."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import isqrt
assert __debug__
S=100000
T=24990
R=29000
m=23500
y=13000
rbig=4000
s0=49990
for l,s,a,b in [(s0,52000,4000,17000),(52000,53992,9000,14510)]:
    if l==s0:
        assert a+y<=b
    else:
        assert b>F(3,2)*a and 2*(b-a)>a
        assert l-T-1>3*a and R<2*b and y<b
    e1=F(3*s+m+b,2*S)
    e2=F(3*s+2*m+2*S-a,4*S)
    e3=F(3*s+2*m-3*rbig,2*S)
    assert max(e1,e2,e3)<=F(99994,S)
    assert s+m+b+rbig<S  # V=Q²M/X, d2>=Q/(X^.04 f)
    print('modulus band',l,s,'exponents',e1,e2,e3)
assert 53992+45900<S
# Complete local Fourier identity, checked in cyclotomic integer coordinates.
for p in (2,3,5,7,11):
    def vector(a,u,v):
        c=Counter((u*j+v*a*pow(j,-1,p))%p for j in range(1,p))
        return tuple(c[k]-c[p-1] for k in range(p-1))
    ram=lambda t:-1 if t%p else p-1
    for a in range(1,p):
        for u,v in product(range(p),repeat=2):
            want=vector((a*u*v)%p,1,1) if u*v else (ram(u)*ram(v)//(p-1),)+(0,)*(p-2)
            assert vector(a,u,v)==want
print('Kl_2 local transform 2,3,5,7,11: PASS')
# Check exact HB2 identity coefficientwise in prime-log vectors.
def factor(n):
    f=Counter()
    for p in range(2,isqrt(n)+1):
        while n%p==0:
            f[p]+=1
            n//=p
    if n>1:f[n]+=1
    return f
def mu(n):
    f=factor(n)
    return 0 if any(t>1 for t in f.values()) else (-1)**len(f)
def divisors(n):
    return [d for d in range(1,n+1) if n%d==0]
for x in (5,19,32,101,503):
    z=isqrt(2*x)
    for n in range(x+1,2*x+1):
        got=Counter()
        for a in divisors(n):
            if a>z:continue
            for p,e in factor(n//a).items():
                got[p]+=2*mu(a)*e
            for b in divisors(n//a):
                if b>z:continue
                for t in divisors(n//a//b):
                    for p,e in factor(t).items():
                        got[p]-=mu(a)*mu(b)*e
        want=Counter([next(iter(factor(n)))]) if len(factor(n))==1 else Counter()
        assert got==want,(n,got,want)
print('HB2 exact log-vector identities: PASS')
