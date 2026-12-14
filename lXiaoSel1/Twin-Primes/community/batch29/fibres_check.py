"""Integer regressions for residue-fibres; no test establishes an asymptotic."""
from fractions import Fraction as Q
from functools import lru_cache
from collections import defaultdict
from itertools import product
from math import gcd,isqrt,factorial

@lru_cache(None)
def factor(n):
    ps=[]
    j=2
    while j*j<=n:
        while n%j==0: ps.append(j); n//=j
        j+=1
    if n>1: ps.append(n)
    return tuple(ps)

def prime(n): return n>=2 and factor(n)==(n,)
def mu(n):
    a=factor(n)
    return (-1)**len(a) if len(set(a))==len(a) else 0

@lru_cache(None)
def divisors(n):
    return sorted({a for t in range(1,isqrt(n)+1) if n%t==0 for a in (t,n//t)})

@lru_cache(None)
def ramanujan(b,t):
    return sum(e*mu(b//e) for e in divisors(gcd(t,b)))

def check_rows():
    # Genuine primality and multiplicities; bands/weights scaled for small toys.
    X=1500
    rows=defaultdict(list)
    for h in (-2,2):
        for n in range(X+1,2*X+1):
            if not prime(n+h) or factor(n)[0]<=3: continue
            for d in divisors(n):
                if d<=30 or n//d<=3: continue
                for p in set(factor(d)):
                    low=p<=35
                    if not low and p<43: continue
                    z=p if low else n//p
                    assert z*(n//z)==n
                    w=(n//d).bit_length()*mu(d//p)
                    if w: rows[h,low,z].append((n//z,d,w))
    assert {k[:2] for k in rows}==set(product((-2,2),(False,True)))
    kernels=orth=multiple=noncop=0
    tests=list(product((5,6,7,9,11,12,15),(2,5)))
    for (_,_,z),entries in rows.items():
        for r,U in tests:
            freq=[b for b in divisors(r) if b>=U]
            data=defaultdict(lambda:[0]*r)
            for t,d,w in entries:
                for c in range(r):
                    coeff=r*int((z*t-c)%r==0)-sum(ramanujan(b,(z*t-c)%b)
                             for b in divisors(r) if b<U)
                    assert coeff==sum(ramanujan(b,(z*t-c)%b) for b in freq)
                    if prime(r):
                        assert coeff==r*int((z*t-c)%r==0)-1
                    data[d][c]+=w*coeff
                    kernels+=1
            cuts=sorted(data)
            block=[v for v in zip(*(data[a] for a in cuts))]
            # All prefixes and all signed interval maxima, independently per class.
            for a in block:
                P=[0]
                for v in a: P.append(P[-1]+v)
                assert max(P)-min(P)==max(abs(P[j]-P[i])
                    for j in range(len(P)) for i in range(j+1))
            if len(cuts)>1: multiple+=1
            for I in (cuts,cuts[::2],cuts[:1]):
                F=[(t,w) for t,d,w in entries if d in I]
                S=sum(sum(data[d][c] for d in I)**2 for c in range(r))
                def rhs(a):
                    return r*sum(w*y*sum(ramanujan(b,(a*(t-u))%b) for b in freq)
                           for t,w in F for u,y in F)
                assert S==rhs(z)
                if gcd(z,r)==1: assert S==rhs(1)
                elif S!=rhs(1): noncop+=1
                orth+=1
    assert noncop and multiple
    print("rows/kernels/parseval/multiple-d/nonunits-cannot-drop-z:",len(rows),kernels,orth,multiple,noncop)

def check_prices():
    d=Q(4913,10000); U=Q(1,10000)
    lo=Q(4868,10000); hi=Q(4873,10000)
    x=lo+Q(5,1000); y=hi+Q(51,10000)
    assert x==Q(4918,10000)>d and y==Q(4924,10000)<Q(524,1000)
    assert y+44*U==Q(4968,10000)<Q(1,2)
    assert 264*U<Q(1,2)<1-hi and (1-y)/(1-lo)>Q(98,100)
    b=Q(2,factorial(20))*Q(7,10)**20/(1-Q(49,100*21*22))
    assert 0<b<Q(1,10**20) and 0<b/(1-b)<1
    # Loss from classes c(c+h)=0 is exactly 4/r for an odd prime.
    n=0
    for r in range(3,201,2):
        if prime(r):
            for h in (-2,2):
                assert sum(abs(Q(1,r)-Q(int(c*(c+h)%r!=0),r-2)) for c in range(r))==Q(4,r)
                n+=1
    # Modulus exceeds support length. This is just the pigeonhole step.
    p,l=1009,7
    T=[t for t in range(101,201) if prime(t) and prime(p*l*t+2)]
    r=149
    occupied={p*l*t%r for t in T}
    assert T and len(occupied)==len(T)
    assert sum(abs(Q(sum(1 for t in T if p*l*t%r==c))-Q(len(T),r))
               for c in range(r))==2*len(T)*(1-Q(len(T),r))
    print("admissible-prices/negative-support/empty:",n,len(T),r-len(occupied))

if __name__=="__main__":
    check_rows()
    check_prices()
