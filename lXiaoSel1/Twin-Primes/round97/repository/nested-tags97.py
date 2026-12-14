"""R97r-U. Finite algebra and support checks only."""
from fractions import Fraction as Q
from itertools import product,combinations
from collections import Counter
from math import prod,comb
from functools import cache

@cache
def sets(n):
    if n==0: return ((),)
    res=[]
    for parts in sets(n-1):
        for j in range(len(parts)):
            p=list(parts)
            p[j]+= (n-1,)
            res.append(tuple(p))
        res.append(parts+((n-1,),))
    return tuple(res)

def raw(n):
    # mock labels record products of disjoint factors, sorted after grouping
    def tag(a): return tuple(sorted(prod(2*i+3 for i in b) for b in a))
    v=tuple(range(n))
    f=Counter()
    f[tag((v,))]=3-3*2**(n-1)+3**(n-1)
    for a in sets(n):
        if len(a)==2: f[tag(a)]+=1
        if len(a)==3:
            f[tag(a)]+=1
            for j in range(3): f[tag((a[j],a[(j+1)%3]+a[(j+2)%3]))]-=1
    exact=Counter({tag(tuple((i,) for i in v)):1})
    support=sum(abs(f[t]-exact[t]) for t in f.keys()|exact.keys())
    if n<=3: assert support==0
    else: assert support<=1000*(3-3*2**(n-1)+3**(n-1))
    return support

def bonf(N,m):
    u=[sum((-1)**j*comb(n,j) for j in range(2*(m+i)+1)) for i,n in enumerate(N)]
    return prod(u),sum(comb(n,2*(m+i)+1)*prod(u[:i]+u[i+1:]) for i,n in enumerate(N))

def ladder():
    tested=0
    for ns in product(range(15),range(9),range(4)):
        vals=[bonf(ns,m) for m in range(1,7)]
        I=int(not sum(ns))
        assert all(0<=h-I<=b for h,b in vals)
        for first in range(8):
            # f and proxy before and after one nested error turns on
            for f,g in [(1,-6),(0,36),(0,-150),(2,1)]:
                fs=[f if m<first else g for m in range(1,7)]
                h=[v[0] for v in vals]
                val=h[0]*fs[0]+sum((h[i]-h[i-1])*fs[i] for i in range(1,6))
                val+=(I-h[-1])*fs[-1]-sum((I-h[i-1])*(fs[i]-fs[i-1]) for i in range(1,6))
                val+=I*(f-fs[0])
                assert val==I*f
                tested+=1
    return tested

def short():
    # exact polynomial (Q/c)^4, repeated primes coalesce in the lcm
    ps=(3,5,7,11,13,17,19,23)
    W={p:Q(j+1,8) for j,p in enumerate(ps)}
    poly=Counter()
    for tup in product(ps,repeat=4):
        supp=tuple(sorted(set(tup)))
        assert sum(W[p] for p in supp)<=4
        poly[supp]+=prod(W[p] for p in tup)
    expected=sum(v/prod(p-1 for p in u) for u,v in poly.items())
    avg=Q(0)
    for bits in product((0,1),repeat=len(ps)):
        S={p for p,b in zip(ps,bits) if b}
        x=sum((W[p] for p in S),Q(0))
        v=sum(a for u,a in poly.items() if set(u)<=S)
        assert x**4==v
        if x>=1: assert v>=int(x)**4
        avg+=v*prod(Q(1 if p in S else p-2,p-1) for p in ps)
    assert expected==avg
    return len(poly),avg

if __name__=='__main__':
    print('basis l1 errors', [raw(n) for n in range(1,7)])
    print('ladder',ladder())
    print('short',short())

