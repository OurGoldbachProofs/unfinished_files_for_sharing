"""Exact checks of exponents, finite CRT/convolution, and directed constants."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb, gcd, lcm, prod

D, A, B = Q(".165"), Q(".161"), Q(".162")
P_UP, R_UP = Q(".16"), Q(".02")
LQ, UQ = Q(".84"), Q(".85")

def margins():
    assert P_UP < A < B < D < 2*A and 6*A > UQ
    assert D-B == Q(".003") and D-A == Q(".004")
    assert LQ-5*B == Q(".030") and UQ-5*A == Q(".045")
    assert Q(".045") < D and Q(".045") < A
    assert (LQ-5*B)/2 < R_UP < A/2
    low = P_UP+R_UP+4*B+D
    upper = P_UP+R_UP+5*B+(D-A)
    assert low == Q(".993") and upper == Q(".994")
    assert 1-Q(".984") == Q(".016") and 1-Q(".981") == Q(".019")
    assert 2*(P_UP+R_UP) < 1
    return low, upper

def factor(n):
    ans = {}
    d = 2
    while d*d <= n:
        while n%d == 0:
            ans[d] = ans.get(d,0)+1
            n //= d
        d += 1
    if n > 1:
        ans[n] = ans.get(n,0)+1
    return ans

def sf(n):
    a = factor(n)
    return None if any(e>1 for e in a.values()) else list(a)

def divs(n):
    return [d for d in range(1,n+1) if n%d == 0]

def mob(n):
    u = sf(n)
    return 0 if u is None else (-1)**len(u)

def logadd(vec,n,c):
    # Represent c log n on the independent formal prime logs.
    for p,e in factor(n).items():
        vec[p] = vec.get(p,0)+c*e
        if vec[p] == 0:
            del vec[p]

def addvec(vec,v,c):
    for p,a in v.items():
        logadd(vec,p,c*a)

def g0(t,r):
    if t in (2,r):
        return Q(0)
    return Q(1,2) if t == 3 else Q(1,t)

def g(d,r,f=1):
    return prod((1 if f%t == 0 else g0(t,r) for t in factor(d)),start=Q(1))

def S0(Q0,D0,r,f=1):
    out={}
    for d in range(1,D0+1):
        c=mob(d)*g(d,r,f)
        logadd(out,Q0,c)
        logadd(out,d,-c)
    return out

def polynomial():
    # Small distinct prime tags, each below D0; every pair and square above D0.
    vset = (7,11,13,17,19)
    D0 = 31
    assert max(vset) < D0 < min(vset)**2
    tested = fifth = 0
    for r in (5,23,37):
        for k in range(1,6):
            for vs in combinations(vset,k):
                f = prod(vs)
                Q0 = f*125
                cond = S0(Q0,D0,r,f)
                rec = S0(Q0,D0,r)
                for v in vs:
                    addvec(rec,S0(Q0//v,D0//v,r),-Q(v-1,v))
                assert cond == rec
                tested += 1
    f = prod(vset)
    for m in range(2,D0+1):
        if gcd(f,m)>1:
            continue
        n = f*m
        lhs={}
        # Only d dividing n and below D0 are used.
        for d in range(1,D0+1):
            if n%d == 0:
                logadd(lhs,n//d,-mob(d))
        rhs={}
        pm = list(factor(m))
        if len(pm)==1:
            logadd(rhs,pm[0],-1)
        for v in vset:
            for d in divs(m):
                if v*d <= D0:
                    logadd(rhs,n//(v*d),mob(d))
        assert lhs == rhs
        fifth += 1
    return tested,fifth

def residues():
    total = 0
    for p,r in ((31,5),(37,7),(43,11)):
        for f in (1,13,13*17):
            for d in range(1,63):
                if sf(d) is None:
                    continue
                mod=lcm(6*r,f,d)
                hit = 0
                for q in range(0,mod,lcm(f,d)):
                    n=p*q+2
                    if n%r == 0 and gcd(n//r,6)==1:
                        hit+=1
                assert Q(hit,mod)==g(d,r,f)/(3*r*f)
                total += 1
    var = []
    for p,r,pp,rr in ((13,7,17,11),(13,7,13,11),(13,7,13,7)):
        mod=lcm(6,p,pp)
        vals=[(int((r*s-2)%p==0)-Q(1,p))*
              (int((rr*s-2)%pp==0)-Q(1,pp))
              for s in range(mod) if gcd(s,6)==1]
        var.append(sum(vals)/len(vals))
    assert var==[0,-Q(1,13**2),Q(12,13**2)]
    return total,var

def log_bounds(x):
    assert x>1
    z=(x-1)/(x+1)
    n=10
    lo=2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
    hi=lo+2*z**(2*n+1)/((2*n+1)*(1-z*z))
    return lo,hi

def prices():
    al,ah=log_bounds(Q(162,161))
    tl,th=log_bounds(Q(85,84))
    cl=al**2/2-ah**3/3+al**4/8-ah**5/30
    ch=ah**2/2-al**3/3+ah**4/8-al**5/30
    dl=Q(".003")*(Q(".08")-4*th)
    dh=Q(".003")*(Q(".08")-4*tl)
    assert Q(".0000190912968")<cl<ch<Q(".0000190912969")
    assert Q(".0000979865082")<dl<dh<Q(".0000979865083")
    assert Q("1.87068951e-9")<cl*dl<ch*dh<Q("1.87068952e-9")
    rel=[sum((-1)**(k+1)*comb(j,k) for k in range(1,6)) for j in range(6)]
    corr=[(-1)**(k+1)*(k-1) for k in range(1,6)]
    assert rel==[0,1,1,1,1,1] and corr==[0,-1,2,-3,4]
    return corr,float(cl),float(dl),float(cl*dl)

if __name__=="__main__":
    assert __debug__
    print("endpoint exponents", *margins())
    print("formal-log checks", *polynomial())
    print("conditional CRT and row covariance", *residues())
    print("five signs and directed price", *prices())
