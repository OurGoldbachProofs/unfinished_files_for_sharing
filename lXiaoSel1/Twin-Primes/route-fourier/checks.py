"""Self-check (paper route, 2026-12-13). Bounds by fractions; finite DFT checks use
floating point only to catch indexing/sign errors and are not a proof of (5)."""
from fractions import Fraction as F
from math import gcd,pi,log,isqrt
from cmath import exp
from itertools import product

def ex(t):
    return exp(2j*pi*(t%1))

def exponents():
    t=F(3,200)
    for u,cap in [(F(1,4),-F(3,20)),(F(8,25),-F(7,1200))]:
        # log_Q of the four P terms + integrated width. These are increasing in u=log_X Q.
        m=max(-F(1,4), F(3,2)-1/(2*u),1-1/(3*u),F(1,2)-1/(6*u))+t
        print("A worst power of Q at",u,":",m)
        assert m<=cap
    a,b=F(8,25),F(12,25)
    terms=(F(2,25)+(t-F(1,2))*a, -F(1,100)+t*b,
           F(2,25)+(t+F(1,2))*b-F(1,3), F(2,25)+t*b-F(1,6))
    print("B powers of X:", *terms)
    assert max(terms)==-F(7,2500)
    print("Volume exponent:", 2*b+b/200-1)
    assert 2*b+b/200<1
    # Add one logarithm for all dyadic groups
    aL=1+14+36-max(0,min(256//4,160//2))
    bL=1+11+36-min(150//2,160//2)
    assert (aL,bL)==(-13,-27)
    print("Thin version final log exponents:", aL,bL)

def divs(q):
    return [d for d in range(1,q+1) if q%d==0]

def local_chars(p,v):
    q=p**v
    # return each character as a map from units to complex values.
    if p==2:
        if v==1: return [{1:1}]
        n=q//4
        return [{(s*pow(5,j,q))%q:s**sgn*ex(r*j/n) for s in (-1,1) for j in range(n)}
                for sgn in range(2) for r in range(n)]
    n=q-q//p
    g=next(x for x in range(2,q) if x%p and len({pow(x,j,q) for j in range(n)})==n)
    return [{pow(g,j,q):ex(j*r/n) for j in range(n)} for r in range(n)]

def chars(q):
    f=[]
    z=q
    for p in range(2,q+1):
        if z%p: continue
        v=0
        while z%p==0: z//=p; v+=1
        f.append((p**v,local_chars(p,v)))
    U=[a for a in range(q) if gcd(a,q)==1]
    D=divs(q)
    for ls in product(*(c for m,c in f)):
        c={a:1 for a in U}
        for (m,_),chi in zip(f,ls):
            for a in U: c[a]*=chi[a%m]
        # kernel criterion for factorization through the surjection U(q) -> U(d).
        d=next(d for d in D if all(abs(c[a]-1)<1e-8 for a in U if (a-1)%d==0))
        yield (c,d)

def pset(X):
    return [p for p in range(X+1,2*X+1) if all(p%d for d in range(2,isqrt(p)+1))]

def test(X,Q):
    P=pset(X)
    def S(a):
        return sum(log(p)*ex(a*p) for p in P)
    C=sum(log(p)*log(p+2) for p in P if p+2 in P)
    D=sum(log(p)**2 for p in P)
    M=X+3
    assert abs(C-sum(abs(S(j/M))**2*ex(-2*j/M) for j in range(M))/M)<1e-7
    assert abs(D-sum(abs(S(j/M))**2 for j in range(M))/M)<1e-7
    worst=0
    tested=0
    for q in range(1,Q+1):
        Cq=list(chars(q)); n=len(Cq)
        U=list(Cq[0][0]); assert len(U)==n
        for c,d in Cq:
            assert abs(sum(c[a].conjugate()*ex(a/q) for a in U))<=d**.5+1e-8
            assert abs(sum(c[a]*ex(-2*a/q) for a in U))<=3*q**.5+1e-8
        for b in (0,1/(3*X)):
            lo={a:0j for a in U}; hi=lo.copy()
            for c,d in Cq:
                psi=sum(log(p)*c[p%q]*ex(p*b) for p in P)
                coef=psi*sum(c[a].conjugate()*ex(a/q) for a in U)/n
                dest=lo if d*d<=q else hi
                for a in U: dest[a]+=c[a]*coef
            worst=max(worst,max(abs(lo[a]+hi[a]-S(a/q+b)) for a in U))
            lhs=sum(ex(-2*a/q)*(abs(S(a/q+b))**2-abs(hi[a])**2) for a in U)
            rhs=sum(ex(-2*a/q)*(lo[a]*(lo[a]+hi[a]).conjugate()+hi[a]*lo[a].conjugate()) for a in U)
            assert abs(lhs-rhs)<1e-5
            tested+=1
    assert worst<1e-7
    print("X/M, C, D, complete numerator blocks, worst abs S reconstruction:", X,M,C,D,tested,worst)

if __name__=="__main__":
    exponents()
    test(103,48)
    test(257,64)
