"""Batch 14, bottom-up checks. Finite fixtures are not estimates of asymptotic counts."""
from math import isqrt, prod
from itertools import product
from collections import defaultdict
from fractions import Fraction as Q
def prime(n):
    return n>1 and all(n%j for j in range(2,isqrt(n)+1))
def pair(a,b,h):
    return a*b*h+2,a*b*(h+2)-2
pops=0
for p in range(5,44):
    if not prime(p):
        continue
    r=p-1
    by_a=[[h for h in range(1,p) if (a*h+2)%p] for a in range(p)]
    by_c=[[int((c*(h+2)-2)%p!=0) for h in range(p)] for c in range(p)]
    for a,c in product(range(p),repeat=2):
        count=sum(by_c[c*b%p][h] for b in range(1,p) for h in by_a[a*b%p])
        predicted=r*r-r*bool(a)-(r-1)*bool(c)+int(bool(a*c*(a+c)%p))
        assert count==predicted
        assert Q(count*p*p,r**4)>=Q((r*r-1)**2,r**4)
        pops+=1
print("local m, m' pairs at primes 5..43:",pops)
# A miniature a-pool only; no claim to instantiate the large-m Y_i.
A=[7,13,19,31,37,43]
assert all(a%3==1 and prime(a) for a in A)
for h,u,v in [(227153,[37],[37,43]),(227159,[43],[13]),(227393,[43],[19])]:
    b=61
    assert prime(b) and b%3==1 and h%3==2 and prime(h)
    assert b**3<h<1.10*b**3
    for k,want in enumerate((u,v)):
        assert [a for a in A if prime(pair(a,b,h)[k])]==want
    for a in A:
        n,z=pair(a,b,h)
        assert (n%3,z%3)==(1,2) and z-n==2*(a*b-2)
print("actual prime patterns at h=227153,227159,227393: shared, disjoint, disjoint")
# A true collision of the second output inside the b,h cells.
X=222**3
A=[37,43]; B=[223,229]; H=[11397557,11098931]
assert all(prime(b) and b%3==1 and 222<b<=1.05*222 for b in B)
assert all(prime(h) and h%3==2 and X<h<=1.1*X for h in H)
assert pair(37,223,11397557)[1]==pair(37,229,11098931)[1]==94041259307
groups=defaultdict(set)
for a,b,h in product(A,B,H):
    n,z=pair(a,b,h)
    groups[z].add(n)
assert len(groups)==6 and sum(map(len,groups.values()))==8
assert set(groups).isdisjoint(set.union(*groups.values()))
bits=list(product((0,1),repeat=len(groups)))
mean=defaultdict(int); scores=defaultdict(int)
for bitvector in bits:
    labels={}
    for (z,block),v in zip(groups.items(),bitvector):
        labels[z]=2*v
        for n in block:
            assert n not in labels
            labels[n]=2*(1-v)
    for s,f in labels.items():mean[s]+=f
    for a,c,b,h in product(A,A,B,H):
        n=pair(a,b,h)[0]; z=pair(c,b,h)[1]
        scores[a,c,b,h]+=labels[n]*labels[z]
assert set(mean.values())=={len(bits)}
assert all(v==len(bits)*int(a!=c) for (a,c,b,h),v in scores.items())
print("actual collision blocks; all fair-bit assignments; tested products:",len(groups),len(bits),len(scores))
# Conditional and unconditional blockwise inclusion-exclusion signs, exhaustively by counts.
from math import comb
checks=0
for degrees in [(0,2,4),(2,4,6),(4,6,8)]:
    for counts in product(range(13),repeat=3):
        U=[sum((-1)**k*comb(n,k) for k in range(d+1)) for n,d in zip(counts,degrees)]
        width=[comb(n,d+1) for n,d in zip(counts,degrees)]
        high=prod(U); low=high-sum(width[i]*prod(U[:i]+U[i+1:]) for i in range(3))
        assert low<=int(not any(counts))<=high
        checks+=1
print("signed block envelopes:",checks)
