"""R94 LD28. Small integer checks of identities, not analytic estimates."""
from fractions import Fraction as F
from math import gcd,isqrt,prod
from functools import lru_cache
from itertools import combinations

assert __debug__

@lru_cache(None)
def fac(n):
    assert n>=1
    for p in range(2,isqrt(n)+1):
        if n%p==0:
            return (p,)+fac(n//p)
    return (n,) if n>1 else ()

@lru_cache(None)
def div(n):
    f=fac(n)
    return tuple(sorted({prod(g) for j in range(len(f)+1)
                         for g in combinations(f,j)}))

@lru_cache(None)
def mu(n):
    f=fac(n)
    return (-1)**len(f) if len(set(f))==len(f) else 0

def smooth(n):return all(p<=13 for p in fac(n))
def rough(n):return all(p>13 for p in fac(n))
def bands(n):
    return int(any(p in fac(n) for p in [3,5]))+int(any(p in fac(n) for p in [11,13]))

@lru_cache(None)
def J(n):
    return sum(F(mu(n//q),q) for q in div(n))

def marked(n):
    rhs=F(0)
    for s in div(n):
        if not smooth(s) or bands(s)<1:continue
        for q in div(n//s):
            if not rough(q):continue
            for f in div(n//s//q):
                if smooth(f):
                    rhs+=J(s)*F(mu(n//s//q//f),q)
    return rhs

@lru_cache(None)
def H(n,q,U):
    # exact log(r0) coefficient testing by a generic integer weight
    ref=[0,0,0,0]
    for r in div(n):
        d=n//r
        z=q*r
        w=r*r+7*r-8
        ref[0]+=mu(d)*w
        if d<=U:ref[1]+=mu(d)*w
        elif z>U:ref[2]+=mu(d)*w
        else:
            for a in div(d):
                if a<=U:
                    ref[1]-=mu(a)*w*sum(mu(b) for b in div(d//a) if z*b<=U)
                elif z*(d//a)>U:
                    val=-mu(a)*w*sum(mu(b) for b in div(d//a) if z*b<=U)
                    ref[3]+=val
    assert ref[0]==sum(ref[1:])
    return int(ref[3]!=0)

def parity(h):
    cells=0
    for l in range(1,27):
        for E in range(1,61):
            g=gcd(l,E)
            if h%g:
                assert not any((l*d+h)%E==0 for d in range(1,E+1))
                continue
            if E%2==0 and g==1:
                q=E//2
                M=q if not q%2 else 2*q
                rhs=-sum(mu(d) for d in range(1,101) if (l*d+h//2)%q==0 and d%2)
                assert all(gcd(d,M)==1 for d in range(1,M+1) if (l*d+h//2)%q==0 and d%2)
            else:
                M=E//g
                rhs=sum(mu(d) for d in range(1,201) if (l//g*d+h//g)%M==0)
                assert all(gcd(d,M)==1 for d in range(1,M+1) if (l//g*d+h//g)%M==0)
            assert rhs==sum(mu(d) for d in range(1,201) if (l*d+h)%E==0)
            cells+=1
    return cells

def model():
    # Integrate y^j times a polynomial density after y=v p, including a cutoff on u*y.
    # Integer weights stand for the boxes b_v, c_u and coefficients of the Mellin mode.
    c={1:2,2:1,4:-1,9:2,16:1,54:-3}
    b={17:3,19:1,23:-1,29:5}
    rows=0
    def integral(a,z,j):return F(max(z,a)**(j+1)-a**(j+1),j+1)
    for s0 in (1,2,4,16,54):
        for j in range(4):
            for i in range(3):
                for L,U in [(0,999999),(700,5000),(4400,30000),(15000,19000)]:
                    prime=free=F(0)
                    for u,cu in c.items():
                        if u%s0 or gcd(u//s0,6)!=1:continue
                        for v,bv in b.items():
                            x=cu*bv
                            prime+=x*(u*v)**j*integral(max(31,F(L,u*v)),min(59,F(U,u*v)),i+j)
                            free+=F(x*u**j,v**(i+1))*integral(max(31*v,F(L,u)),min(59*v,F(U,u)),i+j)
                    assert prime==free
                    rows+=1
    return rows

def compositions(n,k):
    if k==1:yield (n,);return
    for i in range((n+k-1)//k,n-k+2):
        for t in compositions(n-i,k-1):
            if i>=t[0]:yield (i,)+t

def classify():
    # resolution 1/100, lambda=1/100
    rows=[0]*5
    for r in range(1,7):
        for f in compositions(100,r):
            if any(46<=x<=54 for x in f):rows[0]+=1;continue
            if f[0]>82:rows[1]+=1;continue
            if f[0]>54:M=100-f[0];rows[2]+=1
            elif f[0]>=18:M=f[0];rows[3]+=1
            else:
                M=0
                for x in f:
                    M+=x
                    if M>=18:break
                rows[4]+=1
            assert 17<=M<=47 and max(x for x in f)>0
    return rows

if __name__=='__main__':
    nonzero=0
    for n in range(1,5001):
        assert marked(n)==int(bands(n)>=1)*J(n)
        nonzero+=int(marked(n)!=0)
    print("mask",5000,nonzero,"model",model(),"parity",parity(-2),parity(2))
    calls=hit=nontriv=0
    for q in [1,2,3,6,7,10,14]:
        for d in range(1,3201):
            hits=H(d,q,14)
            hit+=hits;nontriv+=int(q>1)*hits;calls+=1
    print("Vaughan",calls,hit,nontriv,"cells",classify())
