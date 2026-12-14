"""R97-L42. Exact integer / residue checks, no asymptotic assertions."""
from fractions import Fraction as F
from math import prod, isqrt
from collections import Counter
from itertools import product
X=1<<17
lp=list(range(2*X+3))
for i in range(2,isqrt(2*X+2)+1):
    if lp[i]==i:
        for j in range(i*i,len(lp),i):
            if lp[j]==j: lp[j]=i
def fac(n):
    f=[]
    while n>1:
        f.append(lp[n]); n//=lp[n]
    return f
def mu(n):
    f=fac(n)
    return (-1)**len(f) if len(set(f))==len(f) else 0
def divs(n):
    a=[1]
    for p,k in Counter(fac(n)).items():
        a=[d*p**e for d in a for e in range(k+1)]
    return a
from math import log,exp,factorial
from collections import defaultdict
from itertools import combinations
for h in (-2,2):
    counts=Counter()
    agg=defaultdict(int)
    for n in range(X+1,2*X+1):
        if lp[n+h]!=n+h or not mu(n):continue
        ps=fac(n);d=ps[-1]
        if not (d*d<n<=(16*d)**2):continue
        m=n//d
        A=sum(mu(e) for e in divs(n) if e*e<n)
        if len(ps)%2==0:assert A==0
        counts['rim']+=1
        for j,p in enumerate(ps[:-1],1):
            if p>23:break
            b=prod(ps[:j])
            assert m%b==0 and (m==b or lp[m//b]>p)
            acc=0
            for f in divs(b):
                for w in divs(m//b):
                    r=m//(b*w)
                    if (d*f*w)**2<n:
                        acc-=mu(f)*mu(w)+mu(b//f)*mu(r)
            assert A==acc
            group=int(n>(d*p)**2)
            agg[b,group]+=A
            counts['check']+=1
            if j==1 and group==0:assert A in (0,-2)
            counts[f'j{j}']+=1
    print('actual',h,dict(counts),'cells',len(agg),'sum |cell|', sum(map(abs,agg.values())))
# Ordered 1/j! expansion, no repeats, and all prefix shifts/primes in a finite cut.
N=400
primes=[p for p in range(3,N+1) if p==lp[p]]
def ph(n):
    for p in set(fac(n)):n=n//p*(p-1)
    return n
for p in (3,7,17):
    ds=[F(0)]*(N+1)
    for j in range(5):
        for seq in combinations([r for r in primes if r>p],j):
            w=prod(seq)
            if w<=N:ds[w]+=F((-1)**j*factorial(j),factorial(j)*prod(q-1 for q in seq))
    for w in range(1,N+1):
        assert ds[w]==(F(mu(w),ph(w)) if w==1 or lp[w]>p else 0)
    print('ordered',p,N)
# F(b)-F(a) at 2: F(1)=1, F(2)=2(1-log 2).
e=0.5772156649015329
print('absolute coefficients: negative <1, positive 1..2',2*exp(-e),2*exp(-e)*(2*log(2)-1))

