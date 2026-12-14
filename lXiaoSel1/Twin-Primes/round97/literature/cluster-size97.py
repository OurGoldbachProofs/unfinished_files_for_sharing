"""R97-L30. Genuine finite row tests and formal logarithmic-bin checks only."""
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

from math import floor,sqrt,lgamma
for h in (-2,2):
    stats=Counter()
    for n in range(X+1,2*X+1):
        if not prime[n+h]:continue
        row=factors(n)
        if len(row)<3:continue
        p,*rest=row
        valid={frozenset(c) for c in subsets(rest) if prod(c)**2<n<(prod(c)*p)**2}
        if not valid:continue
        A=sum((-1)**len(c) for c in valid)
        stats['unsigned-square']+=len(valid)**2
        stats['signed-square']+=A*A
        k=len(row)-3
        for d in valid:
            q=max(d)
            r=max(set(rest)-d)
            targets=[e for e in valid if q in e]
            assert len(targets)*2==len(valid)
            for e in targets:
                if r in e:
                    stats['rr']+=1
                    assert set(rest)-e <= set(rest)-{q,r}
                    assert prod(set(rest)-e)**2<n<(prod(set(rest)-e)*p)**2
                elif e==d:stats['fixed']+=1
                else:
                    stats['flip']+=1
                    flip=d^e
                    assert flip<=set(rest)-{q,r}
                    assert prod(d-e)<p*prod(e-d) and prod(e-d)<p*prod(d-e)
                    m=floor(log(log(max(flip))/log(p)))
                    assert all(log(l)<exp(m+1)*log(p) for l in flip)
                    assert 0<=m<=log(log(n)/log(p))
    assert stats['unsigned-square']==2*(stats['rr']+stats['fixed']+stats['flip'])
    print(h,stats)
# Formal toy: huge additive lengths stand for log primes. Chosen labels outside
# both divisions. Gaps, two maximum flips and their directions are checked.
tested=0
for m in range(14,31):
    marks=[1, 2, 3, 4, 7, 9, 11]
    U=exp(m)
    for x in product((-1,1),repeat=len(marks)-1):
        signs=dict(zip(marks[1:],x))
        F0={2,4,7}
        assert max(F0)<U*exp(-12)
        lplus=1.4*U
        lminus=lplus+sum(l*signs[l] for l in F0)+.02
        assert 1.2*U<lminus<1.6*U
        high=[2**51,2**52,2**53] # conceptual; use F to avoid doubles
        total=F(10**21)
        lplus=F(lplus)
        lminus=F(lminus)
        d0={l for l in signs if signs[l]<0}|{lminus}
        q=total/2-F(1,2)-sum(d0)
        d=d0|{q}
        r=total-sum(high)-lplus-lminus-sum(marks)-q
        assert q>F(38,100)*total and r>F(38,100)*total
        dnew=(d^F0)^{lplus,lminus}
        assert dnew-d>= {lplus} and d-dnew>= {lminus}
        assert max(dnew-d)==lplus and max(d-dnew)==lminus
        assert floor(log(float(max(dnew^d))))==m
        for b in d,dnew:assert F(4,10)<total/2-sum(b)<F(6,10)
        tested+=1
print('toy reconstructions',tested)
# The sum in (2) integrated with (x+1) costs k+1, no extra k.
for k in range(1,101):
    assert F(factorial(k)+factorial(k-1),factorial(k-1))==k+1
    for n in range(30):
        assert sum(1 for m in range(n+1) if m<=n-m)==n//2+1
print('Gamma labels',100*30)

