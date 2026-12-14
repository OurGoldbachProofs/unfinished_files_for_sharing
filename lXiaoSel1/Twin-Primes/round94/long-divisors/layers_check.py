"""R94 LD29; finite diagnostics with exact polynomial checks and log brackets."""
from fractions import Fraction as F
from decimal import Decimal as D, getcontext
from math import isqrt, comb, factorial
from itertools import product
from functools import lru_cache
getcontext().prec=45
assert __debug__

def gamma(j):
    a=[1]
    for v in range(j):
        b=[0]*(len(a)+1)
        for r,n in enumerate(a):
            b[r]+=v*n
            b[r+1]+=n
        a=b
    return [F(v,factorial(j-1)) for v in a]

def beta(j,r):
    # Exact finite differences with polynomial v; test each low degree, then v^r.
    poly=gamma(j)
    for i,w in enumerate(poly[:r]):
        assert w*sum((-1)**(r-k)*comb(r,k)*k**i for k in range(r+1))==0
    return sum((-1)**(r-k)*comb(r,k)*k**r*poly[r] for k in range(r+1))/factorial(r)

def prices():
    for j in range(2,7):
        a=gamma(j)
        assert sum(a)==j and sum((-1)**r*q for r,q in enumerate(a))==0
        assert 2*sum(q for r,q in enumerate(a) if (r-j)%2)==j
        assert all(x==beta(j,r) for r,x in enumerate(a[1:],1))
    N=23
    w=F(1,3)
    lo=2*sum(w**(2*i+1)/(2*i+1) for i in range(N))
    hi=lo+2*w**(2*N+1)/((2*N+1)*(1-w*w))
    left,right=F(16,3)-4*hi,F(16,3)-4*lo
    assert 0<F(1,2)-F(5,4)/left<F(1,2)-F(5,4)/right<F(1,80)
    print("j=5/2; A and negative fractions:",float(left),float(right),float(F(1,2)-F(5,4)/left),float(F(1,2)-F(5,4)/right))

@lru_cache(None)
def factor(n):
    for p in range(2,isqrt(n)+1):
        if n%p==0:return [p]+factor(n//p)
    return [n] if n>1 else []

@lru_cache(None)
def log(p):return D(p).ln()

def check(n):
    e=factor(n);p=set(e)
    r=len(p);sq=len(e)==r
    x=[log(q)/log(n) for q in p]
    g=max(D(0),1-sum(x))
    w=[(D(0),1)]
    for q in x:w+=[(s+q,-u) for s,u in w]
    rates=[]
    for j in (4,5,6,7,8,9):
        ell=(j+1)//2
        def powhalf(y):return y**(j//2)*(abs(y).sqrt() if j%2 else 1)
        C=sum(u*powhalf(1-s) for s,u in w)
        V=sum(u*powhalf(s) for s,u in w)
        err=abs(C)-(-1)**ell*V-2*C*int(r<ell and (ell-r)%2)
        eps=D("1e-34")
        if sq:assert abs(err)<=eps
        if r<ell:
            assert abs(err)<=(2**r)*D(j)/2*g+eps
        else:
            assert err<=eps
            if j%2==0:assert abs(err)<=eps
        if r<=ell:assert C>=-eps
        else:assert (-1)**(r+ell)*C>=-eps
        if j==5:rates=[int(C<-eps),int(err<-eps and r>=ell),int(not sq)]
    return rates

if __name__=="__main__":
    prices()
    for h in (-2,2):
        n0=12000
        a=[n+h for n in range(n0+1,2*n0+1) if len(factor(n))==1]
        out=[sum(z) for z in zip(*(check(n) for n in a))]
        print("h, primes, negatives, high corrections, repeated:",h,len(a),out)
