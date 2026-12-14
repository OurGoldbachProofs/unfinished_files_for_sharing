"""R97-L31. Finite combinatorial tests, not an empirical proof of an asymptotic.
Run: py -3 -B occupied97.py
"""
from fractions import Fraction as F
from math import prod,comb,factorial
from itertools import product,combinations
from collections import Counter
from functools import lru_cache

def subsets(row):
    for j in range(len(row)+1):
        yield from combinations(row,j)
def factors(n):
    row=[]; k=2
    while k*k<=n:
        while n%k==0:
            n//=k; row.append(k)
        k+=1 if k==2 else 2
    if n>1:row.append(n)
    return row

# Genuine n+h prime. These are only toy disjoint bands, not Hughes parameters.
X=2**16
prime=bytearray([1])*(2*X+3)
prime[:2]=bytes(2)
for i in range(2,int((2*X+2)**.5)+1):
    if prime[i]:
        for t in range(i*i,2*X+3,i):prime[t]=0
bands=((3,17),(17,43),(43,167))
for h in (-2,2):
    stats=Counter()
    for n in range(X+1,2*X+1):
        if not prime[n+h]: continue
        row=factors(n)
        b=prod(p for p in row if p<=3)
        large=[p for p in row if p>3]
        if len(large)!=len(set(large)):
            stats["rough repetition"]+=1;continue
        m=tuple(tuple(p for p in large if l<p<=r) for l,r in bands)
        occupied=[i for i,z in enumerate(m) if z]
        if len(occupied)<2: continue
        T=occupied[:2];den=prod(len(m[i]) for i in T)
        stats["eligible"]+=1
        if den>1:stats["reweighted"]+=1
        vals=lambda u,v:sum((-1)**len(e) for e in subsets(u) if prod(e)**2 *v**2<n)
        small=sorted(set(p for p in row if p<=3))
        orig=vals(large+small,1)
        sm=sum((-1)**len(d)*vals(large,prod(d)) for d in subsets(small))
        assert orig==sm
        acc=F(0)
        for a in product(*(m[i] for i in T)):
            g=sorted(set(large)-set(a))
            mg=[sum(l<p<=r for p in g) for l,r in bands]
            assert tuple(mg[i]+(i in T) for i in range(3))==tuple(map(len,m))
            assert den==prod(1+mg[i] for i in T)
            acc+=F(sum((-1)**len(c)*vals(g+small,prod(c)) for c in subsets(a)),den)
        assert orig==acc
        if orig!=0:stats["nonzero"]+=1
    assert min(stats.values())>0
    print(h,dict(stats))

# Exact lattice analogue of dJ, with integer labels >c=1, unit width and 1/t.
c=1
@lru_cache(None)
def H(j,s):
    if j==0: return F(s==0)
    if s<(c+1)*j:return F(0)
    return sum((H(j-1,s-t)/t for t in range(c+1,s+1)),F(0))/j
@lru_cache(None)
def D(j,s,a):
    return sum(((-1)**l*H(l,x)*H(j-l,s-x) for l in range(j+1)
                for x in range(max(0,min(a,s+1)))),F(0))

count=0
for j in range(1,8):
    for s in range(2,29):
        assert s*H(j,s)==sum(H(j-1,x) for x in range(s-c))
        for a in range(1,s):
            assert D(j,s,a+1)-D(j,s,a)==sum(
                (-1)**l*H(l,a)*H(j-l,s-a) for l in range(j+1))
            count+=1
print('density and one-step derivatives',count)

# Compare exact cell occupancy with the full selected-particle inversion.
win=((2,3),(4,5))
def sorted_lists(j,s,lo=2):
    if not j:
        if not s:yield ()
    else:
        for t in range(lo,s//j+1):
            for u in sorted_lists(j-1,s-t,t):yield (t,)+u
def marks(v):
    for nu in product(*(range(k+1) for k in v)):
        yield nu,prod(comb(vi,ni) for vi,ni in zip(v,nu))
N=0
for s,j in ((20,3),(24,4),(28,5)):
  for a in range(1,s):
    actual=Counter()
    for row in sorted_lists(j,s):
        key=tuple(sum(t in v for t in row) for v in win)
        w=F(1,prod(row)*prod(factorial(i) for i in Counter(row).values()))
        actual[key]+=w*sum((-1)**len(t) for t in subsets(row) if sum(t)<a)
    model=Counter()
    for k in range(j+1):
      for i in range(k+1):
        nu=(i,k-i)
        for y in product(*[v for ni,v in zip(nu,win) for _ in range(ni)]):
            w=F(1,prod(y)*factorial(i)*factorial(k-i))
            val=w*sum((-1)**len(t)*D(j-k,s-sum(y),a-sum(t)) for t in subsets(y))
            for m,weight in marks(nu):model[m]+=(-1)**(k-sum(m))*weight*val
    assert all(actual[m]==model[m] for m in set(actual)|set(model))
    assert sum(actual.values())==D(j,s,a)
    N+=len(model)
print("full cell inversion",N)

