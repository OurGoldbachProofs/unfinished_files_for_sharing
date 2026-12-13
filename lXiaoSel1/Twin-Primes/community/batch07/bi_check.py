"""BI exhaustive checks on small inputs, not a proof for arbitrary real odds."""
from fractions import Fraction as F
from itertools import combinations,combinations_with_replacement
from math import factorial as fact, comb, prod
from random import Random
from collections import Counter
assert __debug__
def parts(v, r):
    out=[1]+[0]*r
    for x in v:
        for j in range(r,0,-1):out[j]+=x*out[j-1]
    return out
def trunc(v,r):
    return sum((-1)**i*x for i,x in enumerate(parts(v,r)))
check=Counter()
def test(v,r):
    a=tuple(sorted(v,reverse=True))
    n=len(a)
    m=n-r+1
    expect=sum(a[:m])
    # For each complement size j the minimum truncation at odd j
    # occurs on the largest j+m-1 parameters: all first derivatives
    # are negatives of even upper bounds. This shortcut is used only here.
    w=[trunc(a[:m+j-1],j) for j in range(1,r+1,2)]
    assert (min(w)>=0)==(expect<=1)
    assert (min(w)>0)==(expect<1)
    check['test']+=1;check['eq']+=int(expect==1)
    if expect>1:check['fail']+=1
for t in range(2,60,2):
    b=F(1+3*t+sum(F(comb(t,j)*2**j,fact(j-2)) for j in range(2,t+1)),2**t)
    assert b<t+1
    if t<=6:print('odds',t,b)
for n in range(2,11):
    for v in combinations_with_replacement([F(1,9),F(1,5),F(1,3),F(1,2),F(2,3)],n):
        for r in range(2,n+1,2):test(v,r)
rng=Random(711)
for n in range(3,14):
    for j in range(24):
        r=rng.randrange(1,n//2+1)*2
        v=[F(rng.randint(1,200),201) for _ in range(n)]
        v=[p/sum(sorted(v,reverse=True)[:n-r+1]) for p in v]
        if max(v)<1:test(v,r)
# Full node enumeration, including all non-symmetric cardinal perturbations.
for n in range(2,9):
    for r in range(2,n+1,2):
        for v in ([F(1,5)]*n,[F(i+1,n+1) for i in range(n)],[F(1,2)]*n):
            pos=tuple(range(n));nodes=[sum(1<<j for j in S) for i in range(r+1) for S in combinations(pos,i)]
            def card(I,J):
                return int(I&J==J)*trunc([1]*(I&~J).bit_count(),r-J.bit_count())
            w={J:prod(x for i,x in enumerate(v) if J>>i&1)*trunc([x for i,x in enumerate(v) if not (J>>i&1)],r-J.bit_count()) for J in nodes}
            assert sum(w.values())==1
            s=sum(sorted(v,reverse=True)[:n-r+1])
            assert (min(w.values())>=0)==(s<=1) and (min(w.values())>0)==(s<1)
            for I in nodes:
                assert all(card(I,J)==int(I==J) for J in nodes)
                assert sum(w[J] for J in nodes if I&J==I)==prod(x for i,x in enumerate(v) if I>>i&1)
                check['nodes']+=1
            if s>=1:
                J=next(J for J in nodes if w[J]<=0 and J.bit_count()==r-1)
                for I in range(1<<n):
                    assert card(I,0)+F(1,n+1)*card(I,J)>=int(I==0)
                    check['pointwise']+=1
v=[F(3,5),F(3,5),F(0)]
assert trunc(v,2)==prod(1-p for p in v)
print(dict(check))