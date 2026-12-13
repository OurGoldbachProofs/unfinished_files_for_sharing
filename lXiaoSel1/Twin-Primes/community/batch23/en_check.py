"""Finite checks for EN and RF. No claim of asymptotic or empirical primality verification."""
from fractions import Fraction as F
from itertools import product,combinations
from math import gcd, prod,comb
from collections import defaultdict
assert __debug__
V=tuple(range(3))
E=list(combinations(V,2))
def subsets(v):
    return [s for k in range(len(v)+1) for s in combinations(v,k)]
def prob(x,y,t):
    z=x*y*t
    v={(1,1):z,(0,1):y-z,(1,0):x-z,(0,0):1-x-y+z}
    assert min(v.values())>=0 and sum(v.values())==1
    return v
z=0
for tt in product([0,F(1,2),1,2],repeat=3):
    px=[F(1)]*3
    laws=[]
    for j,((u,v),t) in enumerate(zip(E,tt)):
        x=F(j+2,9)
        y=(1-x)/(1-t*x) if t<1 else F(1,t)
        # Positive supporting slope ratio on a subunit edge tight for the chosen x.
        if t<1:
            c=x*(1-t)/((1-x)*(1-t*x))
            assert c*(1-x)*(1-t*x)==x*(1-t)
            assert (1-y)/(1-t*y)==x
        px[u]*=x;px[v]*=y
        laws.append(prob(x,y,t))
    fin=defaultdict(F)
    for a in product(*[list(law) for law in laws]):
        fired=[1]*3
        for (u,v),(i,j) in zip(E,a):
            fired[u]*=i; fired[v]*=j
        fin[tuple(fired)]+=prod(law[s] for law,s in zip(laws,a))
    for S in subsets(V):
        assert sum(p for states,p in fin.items() if all(states[j] for j in S))==prod(px[j] for j in S)*prod(t for e,t in zip(E,tt) if set(e)<=set(S))
        z+=1
assert F(1,3)>F(1,2)**2
# Asymmetric two-vertex optimum when no pair may fire and target a=(1,2).
for denom in range(1,31):
    assert max(min(F(i,denom),F(denom-i,2*denom)) for i in range(denom+1))<=F(1,3)
assert prob(F(1,3),F(2,3),0)[(0,0)]==0
print('EN exact joint margins',z)
def bpair(k,r):
    upper=sum((-1)**t*comb(k,t) for t in range(r+1))
    return upper,upper-comb(k,r+1)
z=0
for hits in product(range(8),repeat=3):
 for r in (0,2,4):
    q=[bpair(k,r) for k in hits]
    d=prod(u for u,l in q)-(sum(hits)==0)
    assert 0<=d<=sum((u-l)*prod(q[j][0] for j in range(3) if i!=j) for i,(u,l) in enumerate(q))
    z+=1
print('block truncations',z)
z=0
P=(2,3,5,7); w=prod(P)
for S in subsets((0,2,4,6))[1:]:
    for d in range(1,17):
        for a in range(d):
            if gcd(d,prod(a+s for s in S))!=1: continue
            val=sum(all(gcd(a+d*i+s,w)==1 for s in S) for i in range(w))
            assert F(val,w)==prod((1-F(len({s%p for s in S}),p)) for p in P if d%p!=0)
            z+=1
print('admissible CRT',z)
z=0
for k in [2,3]:
    for p in P:
        vertices=list(product([0,1],repeat=k))
        counts=[[0]*p**2 for _ in combinations(vertices,2)]
        for base,*h in product(range(p),repeat=k+1):
            x=[(base+sum(a*b for a,b in zip(h,v)))%p for v in vertices]
            for j,(a,b) in enumerate(combinations(x,2)):counts[j][a*p+b]+=1
        assert all(n==p**(k-1) for c in counts for n in c)
        z+=len(counts)
print('two-vertex cube ranks',z)