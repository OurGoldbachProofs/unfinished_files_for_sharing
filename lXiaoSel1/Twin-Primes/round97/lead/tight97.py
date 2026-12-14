"""Finite algebra companion for R97i. Powers in small primes retained.
True n+h primes exercise the row identities, not asymptotic estimates.
A separate rational limiting model sets the log coordinates of small primes
to zero, not the primes themselves. No floating point arithmetic.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache as cache0
from hashlib import sha256
from math import gcd, isqrt, prod
assert __debug__
cache=cache0(None)
X=2**40;D=25000;N=2**15
def sieve(n):
    t=bytearray([1])*(n+1)
    t[:2]=b'\0\0'
    for p in range(2,isqrt(n)+1):
        if t[p]:t[p*p::p]=bytes((n-p*p)//p+1)
    return tuple(i for i,x in enumerate(t) if x)
pr=sieve(isqrt(2*X+2))
@cache
def ps(n):
    s=[]
    for p in pr:
        if p*p>n:break
        while n%p==0:s.append(p);n//=p
    if n>1:s.append(n)
    return tuple(s)
@cache
def ds(n):
    s=[1]
    for p in sorted(set(ps(n))):s.extend([p*x for x in s])
    return tuple(sorted(s))
def mu(d):return (len(ps(d))==len(set(ps(d))))*(-1)**len(ps(d))
def ell(d):return next(p for p in pr[1:10] if d%p)
def actual():
    # The square and integer cutoffs are exact; f is a quadratic in
    # ADDITIVE fixed-point coordinates, so its third differences vanish.
    def b(j):return Q(1,prod(p-2 for p in ps(j)))
    @cache
    def sq(d):
        z=isqrt(isqrt(isqrt(X)//d))
        js=[j for j in range(1,z+1,2) if mu(j) and gcd(j,ell(d)*d)==1]
        S=sum(b(j) for j in js)
        return {j:mu(j)*prod(p-1 for p in ps(j))*b(j)/S
                *sum(b(v) for v in js if v*j<=z and gcd(j,v)==1) for j in js}
    @cache
    def C(d,j):
        a=ell(d)
        return (1-(a-1)*(j%a==0))*sum(x for e,x in sq(d).items() if j%e==0)**2
    @cache
    def f(j):
        v=sum((p**64).bit_length()-1 for p in ps(j))
        return (1-Q(v,20*64))**2
    @cache
    def aa(d):
        return sum(mu(j)*f(j) for j in ds(d))-sum(aa(j)*C(j,d//j) for j in ds(d)[1:-1])
    top=X+N+2;lo=X-1
    t=bytearray([1])*(top-lo+1)
    for p in pr:
        if p*p>top:break
        j=(-lo)%p;t[j::p]=bytes((len(t)-j-1)//p+1)
    digest=sha256()
    def row(n,h,k,c):
        j=len(ps(n));r=ps(n)[-1]
        parents=[d for d in ds(n) if 1<d<=D and len(ps(d))<k]
        kids=[d for d in ds(n) if 1<d<=D and len(ps(d))==k]
        low=j<=k+1
        V=(j<=k or (j==k+1 and (not mu(n) or r*D<n)))
        direct=sum(aa(e)*C(e,n//e) for e in parents+kids)
        grouped=0
        for d in parents:
            m=n//d
            arrows=[e//d for e in kids if e%d==0]
            K=C(d,m)-sum(C(d,u)*C(d*u,m//u) for u in arrows)
            grouped+=aa(d)*K
            if low:
                assert len(arrows)==1-int(V) and K==V*C(d,m)
                c['low rows with arrow']+=len(arrows)
            else:
                c['high rows with arrow']+=len(arrows)
                c['multiple arrows']+=len(arrows)>1
        assert grouped==direct
        c['cases']+=1;c['not squarefree']+=not mu(n)
        digest.update(f"{n} {h} {k} {int(V)} {grouped}\n".encode())
    for h in (2,-2):
        c=Counter()
        for n in range(X+1,X+N+1,2):
            if t[n+h-lo]:
                for k in (3,4,5):row(n,h,k,c)
        for k in (3,4,5):
            d=prod(pr[1:k+1]);assert d<=D
            q=X//d+1
            while not (len(ps(q))==1 and len(ps(d*q+h))==1):q+=1
            assert X<d*q<=2*X and mu(d*q)
            row(d*q,h,k,c)
        assert c['multiple arrows'] and c['low rows with arrow']
        print('true',h,dict(c))
    print('sha256',digest.hexdigest())
def limiting():
    small=pr[1:9];U=prod(small)
    cores=(29,31,37,41,43);B=prod(cores)
    coord={p:u for p,u in zip(cores,(1,4,7,10,19))}
    # v_p = coord[p]/100; the fixed small primes have v=0.
    def w(j):return sum(coord.get(p,0) for p in ps(j))
    def f(j):return Q((50-w(j))**2,2500)
    @cache
    def W(d,m):
        a=ell(d);H=50-w(d)
        assert a in small and H>0
        return sum(mu(x)*Q(max(0,H-4*w(x)),H) for x in ds(m) if gcd(x,d*a)==1)**2
    def C(d,j):
        a=ell(d)
        return (1-(a-1)*(j%a==0))*W(d,j)
    @cache
    def aa(d):
        if d==1:return Q(0)
        return sum(mu(j)*f(j) for j in ds(d))-sum(aa(j)*C(j,d//j) for j in ds(d)[1:-1])
    stats=Counter()
    for A in ds(U):
        prefix=ps(A)==small[:len(ps(A))]
        b=prod(p-2 for p in ps(A)) if prefix else 0
        for t in ds(B):
            if len(ps(A*t))>6:continue
            assert aa(t*A)==b*aa(t)
            stats['prefix' if prefix else 'nonprefix']+=1
            if t==1:continue
            for power in (1,2,4):
                for j in (1,B//t,29**2):
                    n=t*j*A**power
                    val=sum(aa(t*e)*C(t*e,n//(t*e)) for e in ds(A))
                    assert val==(A==1)*aa(t)*W(t,j)
                    stats['tower']+=1
                    stats['repeat 3']+=n%9==0
    print('limiting algebra',dict(stats))
def prices():
    ends=[Q(0),Q(1,15),Q(2,15),Q(17,100),Q(1,4)]
    one=4*sum(Q(c,1000)*(b-a) for a,b,c in zip(ends,ends[1:],(530,605,461,336)))
    assert one==Q(4778,10000)
    # Prior directed integral receipts, not rederived in this check.
    gain=2445337422339;loss=4*26108459174
    assert gain-loss==2340903585643 and loss<104440000000
    assert gain-loss>2340900000000
    outer=213925816490111
    assert (gain-loss)*1000+outer==2554829402133111
    print('prices',one,'inner net/1e13',gain-loss,'with outer/1e16',(gain-loss)*1000+outer)
if __name__=='__main__':prices();actual();limiting()
