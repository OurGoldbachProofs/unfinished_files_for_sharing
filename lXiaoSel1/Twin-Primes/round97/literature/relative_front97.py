"""R97-L13. Discrete reciprocal-slice tests; no simulated prime law."""
from fractions import Fraction as F
from collections import Counter
from functools import lru_cache
from itertools import product
from math import comb, factorial, prod
assert __debug__
counts=Counter()
def parts(m,lo=1):
    if not m:
        yield ()
    for i in range(lo,m+1):
        for z in parts(m-i,i):yield (i,)+z
@lru_cache(None)
def split(x):
    c=Counter(x)
    forkeys=tuple(c)
    data=[]
    for a in product(*(range(c[i]+1) for i in forkeys)):
        S=tuple(i for i,b in zip(forkeys,a) for _ in range(b))
        C=tuple(i for i,b in zip(forkeys,a) for _ in range(c[i]-b))
        mul=prod(comb(c[i],b) for i,b in zip(forkeys,a))
        data.append((S,C,mul))
    return tuple(data)
def delta(x,f):
    return sum(mult*(-1)**len(S)*f(sum(S)) for S,C,mult in split(x))
def dens(x):
    return F(1,prod(i**j*factorial(j) for i,j in Counter(x).items()))
@lru_cache(None)
def W(x,radius4):
    def f(t):return max(F(0),1-F(4*t,radius4))
    return delta(x,f)**2
def sq(h,radius4):
    def f(t):return max(F(0),1-F(4*t,radius4))
    return sum((f(t)-f(t+1))**2 for t in range(h))
def test(r,base):
    # r,N and base=gamma*r are integral lattice coordinates, X is not sampled.
    N=50*r
    def H(t):return int(t<=r)-F(4*max(0,r-t)**2,N*N)
    @lru_cache(None)
    def b(x):
        return delta(x,H)-sum(mult*b(S)*W(C,base-sum(S))
                              for S,C,mult in split(x) if C)
    raw=[H(0)]
    signed=[F(0),F(0)]
    for h in range(1,base):
        src=tent=price=F(0)
        for x in parts(h):
            dm=dens(x)
            v=dm*b(x)
            src+=dm*delta(x,H)
            tent+=dm*W(x,base)
            price+=v
            signed[int(v<0)]+=v
            counts['parts']+=1
        assert tent==sq(h,base)
        assert src==H(0)-H(1)==-F(4*(2*r-1),N*N)
        assert price==src-sum(raw[t]*sq(h-t,base-t) for t in range(h))
        raw.append(price)
        counts['active step' if h>r else 'ordinary']+=1
    # Discrete analogue of the primitive: atom plus u0/(u0-h) per slice.
    atom=raw[0]
    cumul=atom+sum(x*base/(base-i) for i,x in enumerate(raw[1:],1))
    assert F(4,base)*cumul==sum(4*x/(base-i) for i,x in enumerate(raw))
    assert all(signed) and atom>0
    counts['atoms']+=1
for r in range(5,13):
    for base in sorted({r,(3*r+1)//2,min(19,2*r-1)}):
        test(r,base)
# Rigorous exponent comparisons, including the variable eta.
def logs(x):
    t=(x-1)/(x+1)
    s=sum(2*t**j/j for j in range(1,65,2))
    return s,s+2*t**65/(65*(1-t*t))
assert logs(F(4,3))[0]/10-F(13,640)>F(1,640)
assert -F(7,32)+logs(F(25,8))[1]/10+F(27,1280)<-F(2,25)
assert F(1920,640)==3
for j in range(1,1001):
    eta=F(j,1000)
    assert logs(1+eta/4)[0]>=eta/4-eta**2/32
    assert (1-eta)*eta/4-eta/4+eta**2/32==-7*eta**2/32
    counts['transition']+=1
print(dict(counts))
lo,hi=logs(F(25,24))
print('both slopes in',float(F('0.16')-4*hi),float(F('0.16')-4*lo))

