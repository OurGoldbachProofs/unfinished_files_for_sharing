"""FL checks: exact rationals and small arithmetic examples, not an asymptotic proof."""
from fractions import Fraction as F
from itertools import product
from math import isqrt,prod
from collections import Counter
assert __debug__
s=F(224,899)
assert s==(F(9,4)-F(1,100))/(9-F(1,100))
assert (s-F(2555,100000))**2>F(1,20)
# Exhaust exact category histograms. Counts are common+, common-, both, neither,
# where the first two categories are exclusive and both belongs to H=0.
cases=0
for N in range(1,34):
    for a in range(N+1):
        for b in range(N-a+1):
            for c in range(N-a-b+1):
                p,q=F(a+c,N),F(b+c,N); both=F(c,N)
                flip=F(2*a*b,N*N)
                delta=max(s-p,0)+max(s-q,0)
                assert flip>=2*max(s-both-delta,0)**2
                var=F(a+b,N)-F(a-b,N)**2
                assert 2*flip<=var
                cases+=1
# An exact equality case for the finite relaxation; 3 uniform cyclic slots.
D=F(9,4);theta=F(1,100);eps=F(1,200)
r=(D-theta+eps)/(4*D-theta+eps)
N=r.denominator;u=r.numerator
for c in [0,u//3,u]:
    stat=Counter()
    for i in range(N):
        x=4*D if i<u else theta-eps
        y=4*D if (u-c<=i<2*u-c) else theta-eps
        stat[x,y]+=1
    assert sum(x*n for (x,y),n in stat.items())==D*N
    assert sum(y*n for (x,y),n in stat.items())==D*N
    assert stat[4*D,4*D]==c
    assert F(2*stat[4*D,theta-eps]*stat[theta-eps,4*D],N*N)==2*(r-F(c,N))**2
print("histograms, sharp row denominator, overlap choices",cases,N,3)
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
# Small, hand-picked t cells instead of asymptotic scales. Keep q cell and mod 3.
pool=((7,13,19,31,37),(43,61,67,73,79))
anchors=list(product(*pool));assert len({prod(a) for a in anchors})==len(anchors)
assert all(prime(t) and t%3==1 for C in pool for t in C)
for X in [500,1000,1600,2300]:
    classes={v:[q for q in range(X+1,11*X//10+1) if prime(q) and (q-v)%3==0] for v in (-1,1)}
    assert min(map(len,classes.values()))>0 and max(map(len,classes.values()))<100
    # log X>1 means theta=.01 is reached exactly when there is a hit.
    used=set();H={};counts=Counter()
    for t in anchors:
        hits=[]
        for v in (-1,1):
            n=0
            for q in classes[v]:
                y=prod(t)*q-2*v
                assert y not in used and (y+v)%3==0 and y%2
                used.add(y)
                n+=prime(y)
            if n:hits.append(v)
        H[t]=hits[0] if len(hits)==1 else 0
        counts[tuple(hits)]+=1
    flips=total=expected=0
    for j in (0,1):
        for a in anchors:
            for b in anchors:
                if a[j]!=b[j]:continue
                flips+=H[a]*H[b]==-1
                total+=1
        for x in pool[j]:
            C=Counter(H[a] for a in anchors if a[j]==x)
            expected+=2*C[1]*C[-1]
    assert expected==flips
    print("toy X",X,"rows",counts,"flip",F(flips,total))