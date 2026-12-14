"""R97-L26. The bands here check exact combinatorics only, not the analytic transfer."""
from fractions import Fraction as F
from itertools import combinations,product
from math import prod,log,pi,exp,comb,factorial,gamma
from collections import Counter

def factors(n):
    a=[]
    k=2
    while k*k<=n:
        if n%k==0:
            n//=k
            if n%k==0:return []
            a.append(k)
        k+=1 if k==2 else 2
    if n>1:a.append(n)
    return a

def subsets(a):
    for i in range(len(a)+1):
        yield from combinations(a,i)
X=2**17
prime=bytearray([1])*(2*X+3)
prime[:2]=bytes(2)
for i in range(2,int((2*X+2)**.5)+1):
    if prime[i]:
        for j in range(i*i,2*X+3,i):prime[j]=0

def mark(abc,K):
    # For a chosen cutoff on the large pivots: check the whole reconstruction,
    # not just one factor per band. Multiple primes in a band must not overcount.
    def index(l):
        return 1 if 5<=l<=13 else 2 if 17<=l<=37 else 3 if 41<=l<=73 else 0
    groups=[[l for l in abc if index(l)==i] for i in range(1,4)]
    nonempty=[i+1 for i,g in enumerate(groups) if g]
    if len(nonempty)<K:return False
    n=prod(abc)
    target=Counter()
    def record(c,frac,out):
        d=prod(c)
        if d*d>=n or (d*abc[0])**2<=n:return
        b=[l for l in abc[1:] if l not in c]
        for q in c:
            if q<=73:continue
            for r in b:
                if r>73:out[(d,q,r,len(c)-1)]+=frac
    for c in subsets(abc[1:]):record(c,F(1),target)
    count=Counter()
    for T in combinations(nonempty,K):
        for aa in product(*(groups[i-1] for i in T)):
            gg=[l for l in abc if l not in aa]
            if any(index(l) and index(l)<max(T) and index(l) not in T for l in gg):continue
            rho=F(1,prod(1+sum(index(l)==i for l in gg) for i in T))
            for subset in subsets(aa):
                for c in subsets(gg[1:]):
                    record(c+subset,rho,count)
                    d=prod(c+subset)
                    phase=.5*log(prod(gg))-log(prod(c))+sum((-.5 if l in subset else .5)*log(l) for l in aa)
                    assert abs(phase-(.5*log(n)-log(d)))<3.e-14
    assert target==count
    return len(target)

for h in (-2,2):
    summary=Counter()
    for n in range(X+1,2*X+1):
        if not prime[n+h]:continue
        abc=factors(n)
        if len(abc)<3:continue
        a0=abc[0]
        valid=[c for c in subsets(abc[1:]) if prod(c)**2<n<(prod(c)*a0)**2]
        if not valid:continue
        summary['rows']+=1
        for c in valid:
            d=prod(c);b=n//(d*a0)
            w=(.5*log(n)-log(d))/log(a0)
            assert 0<w<1
            assert abs((.5*log(n)-log(b))/log(a0)+w-1)<1.e-13
            assert abs(sum(4*log(q)*log(r) for q in c for r in abc[1:] if r not in c)-4*log(b)*log(d))<1.e-11
            summary['+' if len(c)%2==0 else '-']+=1
        assert sum((-1)**len(c) for c in valid)==sum((-1)**len(c) for c in subsets(abc) if prod(c)**2<n)
    print(h,summary)
checks=0
for m in range(1,6):
    for mid in combinations([5,7,11,17,19,43],m):
        for high in ((79,83),(79,83,101),(79,83,89,101)):
            for K in (1,2):
                checks+=mark((3,)+mid+high,K)
assert checks>0
E=.5772156649015328606
C=exp(-E/2)/gamma(1.5)
assert abs(.25*C*C-exp(-E)/pi)<1.e-14
for k in range(1,60):
    assert sum(comb(k,m)*(-1)**m for m in range(k+1))==0
    assert all(F(comb(k,m),factorial(k))==F(1,factorial(m)*factorial(k-m)) for m in range(k+1))
print("marked pivot recoveries:",checks,"limit",exp(-E)/pi,"per sign",exp(-E)/(2*pi))
