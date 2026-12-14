"""R97-L28. Exact finite multiplicity and flip tests; not asymptotic verification."""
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

def frozen(den,xs):
    hit=[len(c) for c in subsets(xs) if -den<2*sum(c)<den]
    return len(hit),sum((-1)**m for m in hit)
assert frozen(100,[])==(1,1)
assert frozen(100,[120,-140])==(2,2)
assert frozen(100,[125,260,-385])==(2,0)
for h in (-2,2):
    stats=Counter()
    for n in range(X+1,2*X+1):
        if not prime[n+h]:continue
        row=factors(n)
        if len(row)<3:continue
        p,*rest=row
        valid={frozenset(c) for c in subsets(rest) if prod(c)**2<n<(prod(c)*p)**2}
        if not valid:continue
        sig=sum((-1)**len(c) for c in valid)
        assert sig==sum((-1)**len(c) for c in subsets(row) if prod(c)**2<n)
        stats["rows"]+=1
        stats["unique"]+=len(valid)==2
        stats["incidence"]+=len(valid)
        assert sum(F(1,len(valid)) for _ in valid)==1
        for d in valid:
            for q in d:
                expected={c for c in valid if q in c}
                assert len(expected)*2==len(valid)
                for r in set(rest)-d:
                    other=sorted(set(rest)-d)
                    G=sorted(set(rest)-{q,r})
                    flips={frozenset(c^d) for c in expected}
                    for M in [1,2,4,16]:
                        # M here exponentiated, use l<p**M exactly
                        small=[l for l in G if l<p**M]
                        local=set()
                        for F0 in subsets(small):
                            u=prod(l for l in F0 if l not in d)
                            v=prod(l for l in F0 if l in d)
                            z=prod(d)*u
                            if z*z<n*v*v<(z*p)**2:local.add(frozenset(F0))
                        assert local=={c for c in flips if c<=set(small)}
                        missed=flips-local
                        rev={c for c in missed if r in c}
                        far=missed-rev
                        stats["reverse"]+=bool(rev)
                        stats["far"]+=bool(far)
                        for c in rev:assert set(rest)-(d^c)<=set(G)
                        for c in far:
                            u=prod(l for l in c if l not in d)
                            v=prod(l for l in c if l in d)
                            assert u*p>v and u<p*v and max(c)>=p**M
                        if missed:continue
                        stats["covered"]+=1
                        R=sum((-1)**len(c) for c in local)
                        assert len(valid)==2*len(local)
                        assert sig==2*(-1)**len(d)*R*(len(row)%2)
    print(h,stats)
    assert min(stats.values())>0 and stats['rows']>stats['unique']
print('cost exponent',1-1.25*log(2))

