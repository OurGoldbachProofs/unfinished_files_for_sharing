"""R97-L32 arithmetic/combinatorial check only."""
from fractions import Fraction as F
from math import prod,log
from itertools import combinations
from collections import Counter

checks=0
for n in range(1,80):
    got=Counter()
    for v in range(4):
        for j in range(100):
            i=4*j-v
            if 0<=i<n:got[i]+=1
    assert got==Counter(range(n))
    checks+=n
print('four starts', checks)

for B in (1,3,10,25,50,80,95):
    eps=F(B,100)
    # theta=.5-4 kappa, kappa=1e-6; legal for all sample targets.
    k=F(1,10**6)
    theta=F(1,2)-4*k
    assert k<min(theta,(1-2*theta)/3)
    for z in (1-eps,1+eps):
        I=1-z+z*log(float(z))
        exponent=-1+k+2*z*(1-theta+k)-z*log(float(z))
        assert exponent < -I/2
    print('eps', float(eps), 'upper exponent', exponent)

def factors(n):
    row=[]; k=2
    while k*k<=n:
        while n%k==0:
            n//=k; row.append(k)
        k+=1 if k==2 else 2
    if n>1:row.append(n)
    return row
def subsets(row):
    for j in range(len(row)+1):
        yield from combinations(row,j)

def cell(f):
    b=prod(p for p in f if p<=7)
    j=sum(p>7 for p in f)
    counts=tuple(sum(l<p<=r for p in set(f)) for l,r in ((7,11),(11,13),(13,17)))
    return b,j,counts

# Toy real sample; the analytical M is not replaced by this small cutoff in the proof.
X=2**17
prime=bytearray([1])*(2*X+3)
prime[:2]=bytes(2)
for i in range(2,int((2*X+2)**.5)+1):
    if prime[i]:
        for t in range(i*i,2*X+3,i):prime[t]=0
for h in (-2,2):
    stats=Counter()
    for n in range(X+1,2*X+1):
        if not prime[n+h]: continue
        f=factors(n)
        p=min(f)
        if p>7: continue
        stats['eligible']+=1
        b,j,m=cell(f)
        # admissible toy row-dependent slopes 2/5,3/5
        l=2+((b+j+sum(m))&1)
        N=n**l
        orig=sum((-1)**len(c) for c in subsets(sorted(set(f))) if prod(c)**5<N)
        val=0
        for c in subsets(sorted(set(f)-{p})):
            d=prod(c)
            e=n//(p*d)
            if not d**5<N<=(p*d)**5:continue
            val+=(-1)**len(c)
            if e%p==0:stats['repeat']+=1
            if d==1 or e==1:continue
            q=max(c); r=max(factors(e))
            if min(q,r)<=17 or f.count(q)>1 or f.count(r)>1:continue
            D,E=d//q,e//r
            bb,jj,mm=cell(factors(p*D*E))
            assert bb==b and jj+2==j and mm==m
            assert X**l<=(p*q*D)**5 and (q*D)**5 < (2*X)**l
            assert len(factors(D))+len(factors(E))+3==len(f)
            stats['recovered']+=1
            if any(m):stats['octave']+=1
        assert val==orig
    assert min(stats.values())>0
    print(h,dict(stats))

