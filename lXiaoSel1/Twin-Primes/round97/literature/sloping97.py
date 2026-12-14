"""R97-L7 pointwise integers only; no asymptotic inference."""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from math import prod,isqrt,gcd,lcm
assert __debug__
X=2**32
D=980
def primes(B):
    ok=bytearray([1])*(B+1)
    ok[:2]=b'\0\0'
    for p in range(2,isqrt(B)+1):
        if ok[p]:ok[p*p::p]=bytes((B-p*p)//p+1)
    return tuple(i for i,x in enumerate(ok) if x)
ss=primes(isqrt(2**37+4))
@lru_cache(None)
def fs(n):
    v=[]
    for p in ss:
        if p*p>n:break
        while n%p==0:
            n//=p; v.append(p)
    if n>1:v.append(n)
    return tuple(v)
def mu(x):
    m=fs(x);return (-1)**len(m) if len(m)==len(set(m)) else 0
@lru_cache(None)
def ds(n):
    a=[1]
    for p in sorted(set(fs(n))):a += [p*d for d in a]
    return a
def alpha(d,k,n):
    a=fs(d)
    if not a:return 1
    return int((a[-1]*(a[-2]**k if len(a)>1 else 1))**2<=n)
def phi(d):return prod(p-1 for p in fs(d))
def b(d):return Q(1,prod(p-2 for p in fs(d)))
def point(n,k):
    fac=fs(n)
    assert 1<=len(fac)<=k+1
    A=sum(mu(d)*alpha(d,k,n) for d in ds(n) if d*d<=n)
    N=sum(q>fac[0] and q*q<=n and (q*fac[0]**k)**2>n for q in set(fac))
    assert A==(len(fac)==1)-N,(k,n,A,N)
    return A
small=Counter()
for n in range(2,30001):
    k=max(1,len(fs(n))-1)
    for z in sorted({k,k+1,max(k,4),max(k,9)}):
        small[point(n,z)]+=1
print('pointwise',sum(small.values()),sorted(small.items()))
ex=prod((31,37,41,43,47))
assert point(ex,4)==-4
assert sum(mu(d) for d in ds(ex) if d*d<ex)==6

@lru_cache(None)
def coeff(d):
    ell=next(p for p in ss[1:] if d%p)
    z=isqrt(isqrt(isqrt(X)//d))
    js=[i for i in range(1,z+1,2) if mu(i) and gcd(i,d*ell)==1]
    S=sum(b(i) for i in js)
    a={i:mu(i)*phi(i)*b(i)/S*sum(b(j) for j in js if gcd(i,j)==1 and i*j<=z) for i in js}
    c=defaultdict(Q)
    for i,ai in a.items():
        for j,aj in a.items():
            w=lcm(i,j)
            c[w]+=ai*aj;c[w*ell]-=(ell-1)*ai*aj
    assert c[1]==1 and sum(v/phi(d*j) for j,v in c.items())==0
    assert max(c)*d<isqrt(X)
    return c
def rows(n,k,c):
    if len(fs(n))>k+1:return
    A=point(n,k)
    F=Q(0);M=Q(0);aa={}
    g=lambda d:(1-Q(2*((d**8).bit_length()-1),(n**8).bit_length()-1))**2
    for d in sorted(ds(n)):
        if d*d<=n:F+=mu(d)*g(d)
        if d<=1 or d>D:continue
        a=mu(d)*(g(d)-alpha(d,k,n))-sum(aa[e]*coeff(e).get(d//e,0) for e in ds(d) if 1<e<d)
        aa[d]=a
        M+=a*sum(v for j,v in coeff(d).items() if (n//d)%j==0)
    if not any(d>D and d*d<=2*X for d in ds(n)):
        assert F-M==A
        c['off']+=1
    else:c['edge']+=1
    c['negative']+=A<0
    c['repeat']+=not mu(n)
for h in (2,-2):
    c=Counter()
    for n in range(X+1,X+2**14,2):
        if len(fs(n+h))==1:
            for k in (3,4,6):rows(n,k,c)
    print('recursion',h,dict(c))

U=2**36
for h in (2,-2):
    for q in (17,19):
        d=13*q
        assert 13**10>U and q**8<U and d**4<U
        for r in (1,127):
            j=U//(r*d)+1
            while len(fs(j))!=1 or len(fs(d*r*j+h))!=1:j+=1
            n=d*r*j
            assert U<n<=2*U and (r==1 or r**50>(U//d+1)**9)
            assert point(n,4)<0 and q<r*j
            print('credit',h,n,fs(n),-point(n,4))
lo=2*sum(Q(1,(2*i+1)*9**(2*i+1)) for i in range(12))
assert Q(21,100)*lo**2>Q(1045,10**5)
print('k4 floor x 1e10',int(10**10*Q(21,100)*lo**2))

