"""B39. Finite consistency checks only; not evidence for an asymptotic rate."""
from collections import defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import comb, gcd, isqrt, lcm, prod

assert __debug__

@lru_cache(None)
def factors(n):
    a={}
    d=2
    while d*d<=n:
        while n%d==0:
            a[d]=a.get(d,0)+1
            n//=d
        d+=1
    if n>1:a[n]=1
    return a

def prime(n):
    return n>1 and n in factors(n)

def divs(n):
    a=[1]
    for p,j in factors(n).items():
        a=[v*p**k for v in a for k in range(j+1)]
    return a

def moeb(n):
    z=factors(n)
    return (-1)**len(z) if all(i==1 for i in z.values()) else 0

def periods():
    # Work at the actual CRT classes of a scaled pair on each complete period.
    tests=empty=forced=coeffs=0
    N=2*3*5*7*11
    candidates=divs(N)
    for p,r,b,t in [(103,17,113,47),(79,31,83,17),(97,67,103,23),
                    (79,53,83,23),(211,37,223,103),(79,31,101,53)]:
        assert all(prime(x) and x>11 for x in (p,r,b,t))
        s=2*pow(r,-1,p)%p
        s+=p*((2*pow(t,-1,b)-s)*pow(p,-1,b)%b)
        hist=defaultdict(int)
        for j in range(N):
            y=s+p*b*j
            if gcd(y,6)!=1:continue
            u,v=(r*y-2)//p,(t*y-2)//b
            assert p*u+2==r*y and b*v+2==t*y
            hist[gcd(u,N),gcd(v,N)]+=1
        base=N//3
        assert sum(hist.values())==base
        for f,g in product(candidates,repeat=2):
            h={(u,v):w for (u,v),w in hist.items() if u%f==v%g==0}
            cnt=sum(h.values())
            delta=Q(cnt,base)
            pred=Q(1,lcm(f,g))
            if f*g%3==0:pred*=Q(3,2)
            if f*g%2==0 or (r-t)%gcd(f,g):pred=Q(0)
            assert delta==pred and delta<=Q(2,lcm(f,g))
            tests+=1
            if cnt==0:
                empty+=1
                continue
            for ell in factors(N):
                a,d,c=(Q(sum(w for (u,v),w in h.items() if ok(u,v)),cnt) for ok in
                       (lambda u,v:u%ell==0,lambda u,v:v%ell==0,
                        lambda u,v:u%ell==v%ell==0))
                if (f*g)%ell:
                    assert a==d==Q(1,ell-(ell==3))*(ell!=2)
                    assert c==a*int((r-t)%ell==0)
                else:
                    assert 1-a-d+c==0
                    if not f%ell:assert a==1 and c==d
                    if not g%ell:assert d==1 and c==a
                    forced+=1
                # Numerator and the two geometric series, through exponent 3.
                def coef(i,j):
                    if min(i,j)<0:return 0
                    return (1-ell*a*(i>0)-ell*d*(j>0)+ell**2*c*(i*j>0))/ell**(i+j)
                for i,j in product(range(4),repeat=2):
                    val=coef(i,j)-Q(1,ell)*(coef(i-1,j)+coef(i,j-1))+Q(1,ell**2)*coef(i-1,j-1)
                    assert val=={(0,0):1,(1,0):-a,(0,1):-d,(1,1):c}.get((i,j),0)
                    coeffs+=1
    print("period, pairs, incompatible, forced factors, convolution",N,tests,empty,forced,coeffs)

def patterns():
    ps=(2,3,5,7,11,13,17)
    ds=divs(prod(ps))
    levels=[1,20,100,10000,prod(ps)]
    checks=0
    for j in range(len(ps)+2):
        if j<=len(ps):
            b={d:int(len(factors(d))==j) for d in ds}
        else:
            b={d:(d%13-6)/Q(6) for d in ds}
        lam={f:sum(moeb(f//t)*b[t] for t in divs(f)) for f in ds}
        assert all(abs(t)<=2**len(factors(f)) for f,t in lam.items())
        for d in ds:
            assert b[d]==sum(lam[t] for t in divs(d))
            for F in levels:
                rem=b[d]-sum(lam[t] for t in divs(d) if t<=F)
                assert abs(rem)<=sum(2**len(factors(t)) for t in divs(d) if t>F)
                checks+=1
    # The local Rankin series in (9), with a variable v standing for ell^a.
    for ell,v in product(ps,range(1,10)):
        s=sum(Q((2**(i+j))*(4*v**i if i+j else ell),ell)
              for i,j in product((0,1),repeat=2))
        assert s==1+Q(8+24*v,ell)
    print("pattern truncations, local Rankin factors",checks,len(ps)*9)

def toy(X):
    # The first weights are set to 1. Verify exact signs by clearing
    # the logarithms of the divisors as a single positive rational ratio.
    # The duality identity uses integer signs and an indicator on leg two.
    D=17
    marks=(3,5,7)
    groups=defaultdict(list)
    @lru_cache(None)
    def finite(q):
        assert q>D**2
        ratio=prod(Q(q//d)**moeb(d) for d in divs(q) if d>D)
        sign=int(ratio>1)-int(ratio<1)
        full=ratio*prod(Q(q//d)**moeb(d) for d in divs(q) if d<=D)
        facts=factors(q)
        assert full==(next(iter(facts)) if len(facts)==1 else 1)
        omega=sum(facts.values())
        if sign>0:assert omega>=3
        if omega==1:assert not sign
        if omega==2:
            assert ratio==Q(1,min(facts)) if min(facts)<=D or len(facts)==1 else ratio==Q(1,q)
        hits=tuple(v for v in marks if q%v==0)
        sem=int(bool(hits) and omega==2)
        if sem:
            assert sign==-1 and len(hits)==1
            assert ratio==Q(1,hits[0])
        return sign,hits,sem
    for p in range(47,90):
        if not prime(p):continue
        for r in range(11,44):
            if not prime(r):continue
            assert min(p,r)>max(marks)
            q=X//p+1
            q+=(-2*pow(p,-1,r)-q)%r
            for q in range(q,2*X//p+1,r):
                s=(p*q+2)//r
                assert r*s==p*q+2
                if gcd(s,6)==1:
                    groups[s].append((p,r,*finite(q)))
    scores=defaultdict(int)
    pos=neg=semis=0
    for s,block in groups.items():
        for (p,r,sig,V,J0),(b,t,_,_,J) in product(block,repeat=2):
            if p==b or s*(r-t)**2<=X or not J:continue
            semis+=J0
            for v in V:
                scores[p,r,v]+=s*sig
                pos+=sig>0
                neg+=sig<0
    assert min(pos,neg,semis)>0 and neg>=semis
    dual={f:int(y>0)-int(y<0) for f,y in scores.items()}
    gram=omit=0
    for s,block in groups.items():
        def first(p,r,sig,V,J):
            return sig*sum(dual.get((p,r,v),0) for v in V)
        gram+=s*sum(first(*x) for x in block)*sum(t[-1] for t in block)
        for x,y in product(block,repeat=2):
            if x[0]==y[0] or s*(x[1]-y[1])**2<=X:
                omit+=s*first(*x)*y[-1]
    assert gram-omit==sum(abs(y) for y in scores.values())
    print("toy X, rows, J-J, positive and negative incidences vs J, dual labels",
          X,sum(map(len,groups.values())),semis,pos,neg,len(scores))

def rates():
    for P,R,D,m in [(1600,200,3290,8400),(4000,1000,490,6000)]:
        assert 2*P+R+2*D+2*5==9990
        assert 2*D<m and D-200>=290 and 2*R<m-4
        assert 200*Q(1,8)>2*5*Q(1,4)
    assert 3+8+2*24-500==-441
    assert -440//2+2==-218
    for i,e in product(range(1,8),range(13)):
        assert (e+1)**i<=comb(e+2**i-1,e)

if __name__=="__main__":
    rates()
    periods()
    patterns()
    for X in (400000,1200000):
        toy(X)
