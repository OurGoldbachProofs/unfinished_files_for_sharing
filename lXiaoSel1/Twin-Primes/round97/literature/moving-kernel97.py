"""R97-L27. Exact signed split, strict-boundary and one-dimensional Plancherel checks.
These tests do not check Hughes, prime distribution, or limiting estimates."""
from random import Random
from itertools import product
from collections import defaultdict
from math import pi
rng=Random(72197)

def signs(vals):
    pairs=[(0,1)]
    for v in vals:
        pairs += [(s+v,-f) for s,f in pairs]
    return pairs

def group(vals,A):
    p,*rest=vals
    n=sum(vals)
    assert p<min(A,n-A)
    ref=sum(f for s,f in signs(vals) if s<A)
    direct=sum(f for s,f in signs(rest) if A-p<=s<A)
    got=0
    active=0
    # Once q and r have been fixed, q is the smaller maximum and all
    # residual entries above it have a forced side.
    for i,q in enumerate(rest[:-1]):
        r=rest[-1]
        free=rest[:i]
        for s,f in signs(free):
            z=A-q
            if z-p<=s<z:
                got-=f
                active+=1
            z=n-A-q
            if z-p<s<=z:
                got-=f*(-1)**(len(vals)-1)
                active+=1
    assert got==ref==direct
    return got,active

def energy(t,f):
    d=defaultdict(int)
    for a,sgn in signs(f):
        d[a]+=sgn;d[a+t]-=sgn
    prev=cur=val=0
    for a in sorted(d):
        val+=(a-prev)*cur**2
        cur+=d[a]
        prev=a
    assert cur==0
    # integral of (1-cos(x*y))/x^2 dx = pi |y|; combine zero-charge atoms
    checksum=-sum(s*h*abs(a-b) for a,s in d.items() for b,h in d.items())
    assert checksum==2*val
    return val

ng=ni=ne=0
for j in range(4,13):
    for _ in range(100):
        vals=sorted(rng.sample(range(1,150),j))
        n=sum(vals)
        if n%2:
            vals=[2*v for v in vals]
            n*=2
        for A in (n//2,rng.randrange(vals[0]+1,n-vals[0]),sum(vals[:2]),n-sum(vals[:2])):
            if vals[0]<A<n-vals[0]:
                a,ni0=group(vals,A)
                ng+=1;ni+=ni0
        if j<=9:ne+=energy(vals[0],vals[1:-2])
print("cut groups / orientations / integrated square",ng,ni,ne)
# The constant 4/pi^2 comes from the ordinary center mass; verify the
# microscopic radial change in a finite list by direct integer determinant.
for j in range(3,24):
    s=17*j
    # variables (u_1,...u_j) as functions of total and first j-1 proportions
    numer=list(range(1,j+1))
    den=sum(numer)
    # multiply radial column by den then add rows to the last one
    rows=[[numer[i]]+[s*int(i==l) for l in range(j-1)] for i in range(j-1)]
    rows.append([numer[-1]]+[-s]*(j-1))
    total=[sum(col) for col in zip(*rows)]
    assert total==[den]+[0]*(j-1)
    assert abs(total[0]*s**(j-1))==den*s**(j-1)
print("ordinary diagonal constants: even",0,"odd",4/pi**2)
