#!/usr/bin/env python3
"""R97r-W finite certificate and parameter checks. No third-party dependencies."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import exp, gcd, isqrt, log, prod

CERT = {
 49681: [(2,4,13),(3,3,2),(5,1,2),(23,1,3)],
 218087: [(2,1,5),(11,1,2),(23,1,2),(431,1,2)],
 21714149: [(2,2,2),(1861,1,2),(2917,1,2)],
 6080476519044493: [(2,2,2),(3,1,2),(107,1,2),(218087,1,2),(21714149,1,2)],
 1167451491656542657: [(2,6,5),(3,1,2),(6080476519044493,1,2)],
 3030091279: [(2,1,3),(3,1,3),(197,1,2),(947,1,2),(2707,1,2)],
 10211407610231: [(2,1,7),(5,1,2),(337,1,2),(3030091279,1,2)],
 61268445661387: [(2,1,2),(3,1,2),(10211407610231,1,2)],
 1223408322966575617: [(2,9,5),(3,1,2),(13,1,3),(61268445661387,1,2)],
 512543: [(2,1,5),(251,1,2),(1021,1,2)],
 16401377: [(2,5,3),(512543,1,2)],
 9285311561011: [(2,1,2),(3,1,2),(5,1,2),(113,1,2),(167,1,2),(16401377,1,2)],
 1690910947129469167: [(2,1,3),(3,2,3),(67,1,2),(151,1,2),(9285311561011,1,2)],
 10627: [(2,1,2),(3,1,2),(7,1,3),(11,1,2),(23,1,2)],
 4327314401: [(2,5,3),(5,2,2),(509,1,2),(10627,1,2)],
 311566636873: [(2,3,5),(3,2,5),(4327314401,1,2)],
 18551923825965913: [(2,3,5),(3,2,5),(827,1,2),(311566636873,1,2)],
 1187323124861818433: [(2,6,3),(18551923825965913,1,2)],
 82757: [(2,2,2),(17,1,2),(1217,1,2)],
 10559: [(2,1,23),(5279,1,2)],
 10485973957: [(2,2,2),(3,1,2),(82757,1,2),(10559,1,2)],
 629158437421: [(2,2,2),(3,1,7),(5,1,2),(10485973957,1,2)],
 3774950624527: [(2,1,3),(3,1,2),(629158437421,1,2)],
 192220485800914841: [(2,3,3),(5,1,3),(19,1,2),(67,1,2),(3774950624527,1,2)],
 1153322914805489047: [(2,1,3),(3,1,2),(192220485800914841,1,2)],
 49669: [(2,2,2),(3,1,2),(4139,1,2)]
}

@lru_cache(None)
def prime(n):
    if n<10000:
        return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
    cells=CERT[n]
    assert prod(q**e for q,e,_ in cells)==n-1
    # For each prime factor ell of n, every q^e here divides ell-1:
    # the corresponding witness has order | n-1 but not | (n-1)/q.
    for q,e,w in cells:
        assert prime(q) and pow(w,n-1,n)==1
        assert gcd(pow(w,(n-1)//q,n)-1,n)==1
    return True

def boxlog(q, n=32):
    z=(q-1)/(q+1)
    assert 0<z<1
    a=2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return a,a+2*z**(2*n+1)/((2*n+1)*(1-z*z))

def test_parameters():
    bars=((F(42,100),F(49,100)),(F(27,100),F(31,100)),(F(32,100),F(38,100)))
    for x,y,z in product(*bars):
        eta=x+y+z-1
        assert F(1,100)<=eta<=F(18,100) and x-2*eta>=F(6,100)
        for q in (x,y+z):
            L,H=boxlog(1/(1-q))
            assert -F(14,10)+L>-1 and -F(12,10)+H<0
        assert 0<(1-x)/4<F(1,5) and 0<(1-y-z)/4<F(1,5)
        for s in (F(5,100),F(6,100)):
            assert s<min((1-x)/4,(1-y-z)/4)
        for U in (F(1,10000),F(1,10**6)):
            assert F(7,2)+(5*x+7*eta)*U<F(39,10)
            assert F(19,2)+(x+19*eta)*U<F(99,10)
    return bars

def finite_support():
    X=2**60
    g,p,q,r=4099,49669,347,149
    d=g*p*q*r
    t,tp=g*p,g*q*r
    assert d**10>X**7 and d==10526380822393
    for h,s in [(-2,1327),(2,1289)]:
        z=[g,p,q,r,5,17,s]
        n=prod(z)
        assert X<n<=2*X and len(set(z))==7
        assert all(prime(f) for f in z) and prime(n+h)
        for a in [t,tp]:
            assert a**20>n**9 and a**100<n**47
        # 1 - 2 log_n(t) is in (.06,.10) giving 2<w<3 (8/3<e<3).
        assert F(3,50)>F(27,512) and F(1,10)<F(1,9)
        assert all(f**10>n for f in (g,p,q,r)) and 5**80>n
        # Exact parent order 2 and 3 therefore have b = +/-4 beta(1-beta).
        print("fixed shift/n/prime;", h,n,n+h)

    # All four private-label hits actually occur in the SAME g fibre and dyad.
    assert X<2**625  # The short table through X^(5^-4) is empty here.
    for i,j,a,b,s in [(0,0,49681,349,1297),(0,1,49681,347,1367),
                      (1,0,49669,349,1879),(1,1,49669,347,1289)]:
        fs=[g,a,b,r,5,17,s]
        n=prod(fs)
        assert X<n<=2*X and len(set(fs))==7 and all(prime(x) for x in fs)
        assert prime(n+2) and int(n%p==0)==i and int(n%(q*r)==0)==j
        for d1 in (t,tp,g*a,g*b*r):
            assert d1**20>n**9 and d1**100<n**47
        print("same anchor true +2 private-label cell;",i,j,n)

def constants(bars):
    lam=[log(float(b/a)) for a,b in bars]
    offset=exp(-.5772156649015329-sum(lam))
    print("centre dry (rounded evaluation)",-offset*prod(lam))
    # Strict Riemann enclosure of the wet integral, with exact rational grid prices.
    k=90
    scales=10**18
    def floor(t):return t.numerator//t.denominator
    def bound(intervals,f):
        st=[(b-a)/k for a,b in intervals]
        vol=prod(st)
        lo=hi=0
        for idx in product(range(k),repeat=len(st)):
            a=[intervals[j][0]+st[j]*d for j,d in enumerate(idx)]
            b=[w+d for w,d in zip(a,st)]
            lo+=floor(scales*vol*f(*a))
            hi+=-floor(-scales*vol*f(*b))
        return F(lo,scales),F(hi,scales)
    u,v=bound(bars[:1],lambda x:1/(x*(1-x)**2))
    l,r=bound(bars[1:],lambda y,z:1/(y*z*(1-y-z)**2))
    m=64*(F(6,100)**4-F(5,100)**4)
    assert 0<m*u*l<m*v*r
    print("centre wet (rounded outer Riemann endpoints)",
          -offset*float(m*v*r),-offset*float(m*u*l))

if __name__=="__main__":
    bars=test_parameters()
    finite_support()
    constants(bars)
