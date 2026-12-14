"""R92r-C. Exact finite algebra; this is NOT a numerical BV estimate."""
from math import gcd,lcm,prod,comb
from fractions import Fraction as F
from collections import Counter
assert __debug__
P=[p for p in range(2,128) if all(p%d for d in range(2,p))]
counts=Counter()
for q in range(1,51):
    for v in range(1,251):
        if gcd(v,6)>1:continue
        for h in (-2,2):
            j=v+h
            if gcd(j,6)!=1 or j<=0:continue
            if gcd(j,q)>1 and not(q in P and q>=5 and j%q==0):continue
            for e in [1,5,7,11,35]:
                if j%e or gcd(e,6*q)>1:continue
                g=gcd(v,q)
                y=v//g
                R=lcm(6,q//g)*e
                assert gcd(y,R)==1 and g*R==lcm(6,q,e)
                assert (gcd(j,q)==1 or g==1)
                counts['crt']+=1
                counts['g and q/g share']+=int(gcd(g,q//g)>1)
                counts['nonunit prime row']+=int(j%q==0 and q>1)
def cheb(k,D=6):
    x=1-F(2*k,D**2)
    a,b=1,x
    for _ in range(D-1):a,b=b,2*x*b-a
    return b
def coeff(m,r):
    return sum((-1)**(r-i)*comb(r,i)*cheb(m+i) for i in range(r+1))
coeffs={(m,r):coeff(m,r) for m in range(10) for r in range(7)}
def lam(n):
    t=1
    for p in P:
        while n%p==0:n//=p;t=-t
    return t if n==1 else -t
for g in range(1,45):
    for y in range(1,101):
        marks=[p for p in P[1:8] if g%p]
        m=sum(g%p==0 for p in P[1:8])
        terms=[(1,0)]
        for p in marks:
            if y%p==0:terms.extend([(d*p,r+1) for d,r in terms])
        exact=lam(g*y)*cheb(sum((g*y)%p==0 for p in P[1:8]))
        assert exact==lam(g)*sum((-1)**r*lam(y//d)*coeffs[m,r] for d,r in terms)
        counts['Newton rows']+=1
squares={}
for p in P[1:8]:
    ds=[1]
    for z in P[1:8]:
        if z!=p:ds+=[d*z for d in ds]
    for d in ds:
        assert p*p*d not in squares
        squares[p*p*d]=(p,d)
counts['square moduli']=len(squares)
for n in range(3,800,2):
    T=prod(F(1,p) for p in P[1:8] if n%p==0)
    Z=1
    for p in P[1:8]:
        if n%p:continue
        Z*=1-(1-F(1,p))
    assert T==Z
    counts['soft-product']+=1
print(dict(counts))
assert all(counts.values()) and counts['g and q/g share']>0
