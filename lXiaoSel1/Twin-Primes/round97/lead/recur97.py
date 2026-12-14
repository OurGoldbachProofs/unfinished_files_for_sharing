"""R97g exact finite checks. No primality oracle: elementary sieving and trial division."""
from fractions import Fraction as Q
from functools import lru_cache
from collections import Counter, defaultdict
from math import gcd, isqrt, prod, lcm
from hashlib import sha256
assert __debug__
X=2**40; N=2**16; k=3; D=25000; bound=isqrt(2*X+3)
def prime_table(B):
    a=bytearray([1])*(B+1); a[0]=a[1]=0
    for p in range(2,isqrt(B)+1):
        if a[p]:a[p*p::p]=bytes((B-p*p)//p+1)
    return [i for i,x in enumerate(a) if x]
primes=prime_table(bound)
@lru_cache(None)
def factors(x):
    out=[]
    for p in primes:
        if p*p>x:break
        while x%p==0:out.append(p);x//=p
    if x>1:out.append(x)
    return tuple(out)
def prime(x):
    assert 1<x<=(2*X+3)
    return len(factors(x))==1
@lru_cache(None)
def radical_divs(x):
    v=[1]
    for p in set(factors(x)): v += [t*p for t in v]
    return sorted(v)
def mu(x):
    f=factors(x)
    return (-1)**len(f) if len(f)==len(set(f)) else 0
def phi(x):
    f=set(factors(x))
    return x//prod(f)*prod(p-1 for p in f)
def b(x):return Q(1,prod(p-2 for p in factors(x)))
@lru_cache(None)
def f(x):
    # Toy dyad log bit-count; actual d<sqrt(n) is still checked separately.
    w=(x**64).bit_length()-1
    return (1-Q(2*w,40*64))**2
marks,sw,sc,alpha={},{},{},{}
active=Counter()
def C(d,m):return sum(sc[d].get(j,0) for j in radical_divs(m))
for d in range(3,D+1,2):
    if not mu(d) or len(factors(d))>k:continue   # the other alpha are zero
    ell=marks[d]=next(p for p in [3,5,7,11] if d%p)
    Z=isqrt(isqrt(isqrt(X)//d))
    assert d*Z**4<=isqrt(X)<d*(Z+1)**4
    ds=[j for j in range(1,Z+1,2) if mu(j) and gcd(j,2*ell*d)==1]
    S=sum(map(b,ds)); a=sw[d]={}
    for r in ds:
        a[r]=mu(r)*b(r)*phi(r)/S*sum(b(j) for j in ds if j*r<=Z and gcd(j,r)==1)
    assert a[1]==1 and all(abs(t)<=1 for t in a.values())
    cc=defaultdict(Q); norm=0
    for r,x in a.items():
        for s,y in a.items():
            j=lcm(r,s); norm+=x*y/phi(j)
            cc[j]+=x*y
            cc[ell*j]-=(ell-1)*x*y
    sc[d]=dict(cc)
    assert norm==1/S and cc[1]==1
    assert sum(v/phi(d*j) for j,v in cc.items())==0
    assert all(d*j<=isqrt(X) and mu(j) and gcd(d,j)==1 for j in cc)
    ds=radical_divs(d)
    alpha[d]=mu(d)*(f(d)-1)-sum(alpha[e]*sc[e].get(d//e,0) for e in ds[1:-1])
    assert alpha[d]==sum(mu(j)*f(j) for j in ds)-sum(alpha[e]*C(e,d//e) for e in ds[1:-1])
    active[ell]+=1; active['moving']+=len(a)>1
print('Gram/recursions',len(alpha),sorted((str(t),v) for t,v in active.items()))
def rows():
    # Count exactly the primes flanking n, using a segmented dyad prefix.
    low=X-1; high=X+N+2
    aa=bytearray([1])*(high-low+1)
    for p in primes:
        if p*p>high:break
        j=(-low)%p
        aa[j::p]=bytes((len(aa)-j-1)//p+1)
    for n in range(X+1,X+N+1,2):
        for h in [2,-2]:
            if aa[n+h-low]:yield n,h
def check(n,h,c,dg):
    assert n%2 and X<n<=2*X
    fs=factors(n); j=len(fs); ds=radical_divs(n); edge=any(D<b and b*b<=2*X for b in ds)
    M=0
    for d in ds:
        if d not in alpha:continue
        ell=marks[d]; m=n//d
        W=sum(a for r,a in sw[d].items() if m%r==0)**2
        V=(1-(ell-1)*(m%ell==0))*W
        assert V==C(d,m)
        M+=alpha[d]*V
        c['W != 1']+=int(W!=1)
    F=sum(mu(r)*f(r) for r in ds if r*r<n)
    A=sum(mu(r) for r in ds if r*r<n)
    R=F-M
    if j<=4 and not edge:
        assert R==A
        if mu(n):
            assert A==int(j==1)-2*int(j==3 and fs[-1]**2<n)
        c['off'+str(j)]+=1
    if j<=4 and edge:
        c['edge nonzero']+=int(A!=R); c['edge']+=1
    if j>=5:c['upper']+=1
    c['repeat']+=int(not mu(n)); c['all']+=1
    dg.update(f"{n} {h} {j} {A} {R}\n".encode())
cc={h:Counter() for h in (2,-2)}; dg=sha256()
for n,h in rows():check(n,h,cc[h],dg)
for h in (2,-2):
    print('prefix',h,cc[h])
    for d in [9,105]:
        q=X//d+1
        while not (prime(q) and prime(d*q+h)):q+=1
        check(d*q,h,Counter(),dg)
        print('exact giant',h,d,q,d*q+h)
    a=next(p for p in primes if p>=8500)
    b0=next(p for p in primes if p>=9900)
    p=next(p for p in primes if 13500<p<D and prime(a*b0*p+h))
    assert p*p<a*b0*p
    check(a*b0*p,h,Counter(),dg)
    print('balanced',h,a,b0,p,a*b0*p+h)
print('sha256',dg.hexdigest())

