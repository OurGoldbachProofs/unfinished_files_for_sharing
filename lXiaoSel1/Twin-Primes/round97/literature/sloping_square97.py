"""R97-L9 pointwise integers only; no asymptotic inference."""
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
def phi(d):return prod(p-1 for p in fs(d))
def b(d):return Q(1,prod(p-2 for p in fs(d)))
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

from itertools import combinations_with_replacement
from bisect import bisect_left
@lru_cache(None)
def lcm_table(Z):
    js=[i for i in range(1,Z+1,2) if mu(i)]
    S=sum(b(i) for i in js)
    a={i:mu(i)*phi(i)*b(i)/S*sum(b(j) for j in js if gcd(i,j)==1 and i*j<=Z) for i in js}
    c=defaultdict(Q)
    for i,ai in a.items():
        for j,aj in a.items():
            c[lcm(i,j)]+=ai*aj
    assert sum(v/phi(j) for j,v in c.items())==1/S
    for p in ss[1:]:
        if p>Z:break
        gram=sum(v/phi(lcm(j,p)) for j,v in c.items())
        exact=sum(b(j) for j in js if j*p>Z and j%p)/(S*S*(p-1))
        assert gram==exact
    return c,a
for z in range(1,65):lcm_table(z)
print('conditioned Gram',sum(bisect_left(ss,z+1)-int(z>=2) for z in range(1,65)))

def tent(c,t,H):
    signed=[(0,1)]
    for x in t:signed += [(y+x,-v) for y,v in signed]
    return sum(v*max(H-abs(c-y),0) for y,v in signed)
count=0
for size in range(6):
    for t in combinations_with_replacement(range(1,9),size):
        for H in (2,4,7):
            active=tuple(x for x in t if x<=H)
            for last in (1,4,8):
                a=tent(0,t+(last,),H)
                b0=tent(0,active,H)-(-1)**len(active)*tent(last+sum(active),active,H)
                assert a==b0
                count+=1
print('tent',count)

def group(p,q):
    j=0
    if p**10*q>isqrt(X):return -1
    while (p**(20<<j))*q<=isqrt(X):j+=1
    return j
@lru_cache(None)
def Z(q,k):
    t=1
    while (t+1)**(2*k)*q**(k-1)<=isqrt(X)**(k-1):t+=1
    return t
def u(q,e,k):
    if q**4<X:
        counts=Counter(group(r,q) for r in fs(e))
        return int(all(j>=0 and c<=2*(j+1) for j,c in counts.items()))*mu(e)
    return lcm_table(Z(q,k))[0].get(e,0)
def xi(d,k):
    if d==1:return 1
    q=fs(d)[-1]
    if q*q>X:return 0
    return -u(q,d//q,k)
def point(n,k):
    A=sum(xi(d,k) for d in ds(n))
    marks=Q(0)
    for q in sorted(set(fs(n))):
        if q*q>X:continue
        U=sum(u(q,d,k) for d in ds(n//q) if d==1 or fs(d)[-1]<q)
        if q**4>=X:
            a=lcm_table(Z(q,k))[1]
            assert U==sum(s for r,s in a.items() if n%r==0)**2
        assert U>=0
        if q==fs(n)[0]:assert U==1
        else:marks+=U
    assert A==int(fs(n)[0]**2>X)-marks
    return A
def rows(n,k,c):
    if len(fs(n))>k+1:return
    A=point(n,k)
    F=Q(0);M=Q(0);aa={}
    g=lambda d:(1-Q(2*((d**8).bit_length()-1),(n**8).bit_length()-1))**2
    for d in sorted(ds(n)):
        if d*d<=n:F+=mu(d)*g(d)
        if d<=1 or d>D:continue
        a=mu(d)*g(d)-xi(d,k)-sum(aa[e]*coeff(e).get(d//e,0) for e in ds(d) if 1<e<d)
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
            for k in (4,6,9):rows(n,k,c)
    print('recursion',h,dict(c))


