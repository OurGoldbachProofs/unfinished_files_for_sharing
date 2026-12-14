"""R97-L34. Finite identities and log budgets only; no limit claims."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
from math import gcd, lcm, prod, log, isqrt

@lru_cache(None)
def fac(n):
    k=2; f=Counter()
    while k*k<=n:
        while n%k==0:n//=k; f[k]+=1
        k+=1 if k==2 else 2
    if n>1:f[n]+=1
    return f
@lru_cache(None)
def divisors(n):
    return tuple(prod(w) for w in product(*[[p**i for i in range(k+1)] for p,k in fac(n).items()]))
def small(n):return prod(p**k for p,k in fac(n).items() if p<=5)
def phi(n):return prod((p-1)*p**(k-1) for p,k in fac(n).items())
def exact_ledger():
    cases=nonzero=over=0
    for i,j in product(range(4),repeat=2):
        b=3**i*5**j
        mass=F(1,3**i) if i else F(1,2)
        mass*=F(1,5**j) if j else F(3,4)
        for d in range(1,600,2):
            row=sum(F(s,phi(lcm(d,b*c))) for c,s in ((1,1),(3,-1),(5,-1),(15,1)))
            assert row==mass*(b%small(d)==0)/phi(d//small(d))
            nonzero+=bool(row);over+=bool(row) and gcd(d,b)>1
            cases+=1
    print("exact lcm model, matched, shared prime",cases,nonzero,over)

X=2**15
prime=bytearray([1])*(2*X+3)
prime[:2]=bytes(2)
for p in range(2,isqrt(2*X+2)+1):
    if prime[p]:prime[p*p::p]=bytes((2*X+2-p*p)//p+1)
# Small toy bands, not the growing octaves of the proof.
def occ(n):
    return [tuple(p for p in fac(n) if u<p<=v)
            for u,v in [(5,13),(13,37),(37,79),(79,383),(383,2*X)]]
def code(b,d):return X+(911*b+239*d+13*b*d)%(X+1)
def seam(n,b,d):
    t=code(b,d)
    return (-1)**(d%3)*len(divisors(b))*(int(n<=t)-min(1,max(0,.5+log(t/n)/.17)))
def reconstruct(h):
    cn=Counter()
    for n in range(X+1,2*X+1):
        if not prime[n+h]:continue
        cn['prime rows']+=1;b=small(n)
        if any(k>1 for k in fac(n//b).values()):continue
        raw=Counter();alt=defaultdict(F)
        for d in divisors(n):
            if d>3*isqrt(X):continue
            e=n//d
            h0=[i for i,C in enumerate(occ(e)) if C]
            if len(h0)<2:continue
            raw[d]=1
            cn["rich"]+=1
            cn["moving seam"]+=seam(n,b,d)!=0
            cn["small overlap"]+=gcd(d,b)>1
        for T in combinations(range(5),2):
            for piv in product(*(occ(n)[i] for i in T)):
                a=prod(piv);g=n//a
                for d in divisors(g):
                    if d>3*isqrt(X):continue
                    u=occ(g//d)
                    h1=[i for i,C in enumerate(u) if C or i in T]
                    if tuple(h1[:2])!=T:continue
                    alt[d]+=F(1,prod(1+len(u[i]) for i in T))
                    cn['choices']+=1
                    assert seam(n,b,d)==seam(n,small(g),d)
        assert dict(raw)==alt
    print(h,dict(cn))
def exponents():
    z=0
    for lam in (F(0),F(1,50),F(1,10),F(3,25)):
      for B in range(3):
        for m in (2,3,4,5):
            eps=(F(1,4)-2*lam)/m
            p=int(8//eps)+1
            k=eps/F(2**(p*(B+3)+8))
            theta=F(1,2)-eps/8
            s=F(3,4)-lam
            beta=max(lam,2*k)
            assert k<min(theta,(1-2*theta)/3)
            goal=-F(1,4)+2*lam+eps
            assert s-1+3*beta+F(2,p)+F(2**(p*(B+3)),p)*k<goal
            assert -s+1-theta+beta+2**(B+1)*k<goal
            z+=1
    print("two margins",z)
exact_ledger()
for h in (-2,2):reconstruct(h)
exponents()
