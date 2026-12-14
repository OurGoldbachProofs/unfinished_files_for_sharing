"""Finite rational checks only for flat-barrier.md; no external package."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import product
from decimal import Decimal, getcontext
getcontext().prec = 32
assert __debug__

def q(D,k):
    x = 1-F(2*k,D*D)
    a,b = 1,x
    for i in range(2,D+1):
        a,b = b,2*x*b-a
    return b

def check(D):
    # Newton first, then power expansion with Stirling conversion.
    a = [q(D,i) for i in range(D+1)]
    raw = []
    while a:
        raw.append(a[0])
        a=[y-x for x,y in zip(a,a[1:])]
    m = sum(t/factorial(i) for i,t in enumerate(raw))
    assert m<0
    cp=F(1)
    power=[F(1)]+[F(0)]*D
    S=[1]+[0]*D
    for j in range(1,D+1):
        cp*= -F(2, j*(2*j-1))*(1-F((j-1)**2,D*D))
        S=[0]+[r*S[r]+S[r-1] for r in range(1,D+1)]
        for r in range(1,D+1):
            power[r]+=cp*factorial(r)*S[r]
    assert raw==power
    w=[F(1)]+[(-1)**i*raw[i]/(1-m) for i in range(1,D+1)]
    assert all(t>0 for t in w)
    assert sum((-1)**i*t/factorial(i) for i,t in enumerate(w))==0
    for k in range(D*D+1):
        f=(q(D,k)-m)/(1-m)
        assert abs(f)<=1
        if k<=D+2:
            assert f==sum((-1)**i*t*comb(k,i) for i,t in enumerate(w))
    return m,w

def coupon(D,w,j):
    # j w_r/r! (j-1)! times [x^(j-1)] (sum_(s>=1) (b^s-l^s)x^s/(s*s!))^r.
    # Substitute b/l=2 in this identity to keep it rational; not the true e_j.
    l=F(1,D*D)
    b=2*l
    left=right=0
    for r in range(1,min(D,j-1)+1):
        a=c=0
        for ns in product(range(j),repeat=r):
            if sum(ns)!=j-1: continue
            u=F(factorial(j-1))
            for n in ns:
                if n:u*=(b**n-l**n)/(n*factorial(n))
            # Tag zero powers with sentinel integral 1; they must cancel.
            if all(ns):a+=u
            c+=u*sum((-1)**i*comb(ns.count(0),i) for i in range(ns.count(0)+1))
        assert a==c and a>0
        left+=j*w[r]*a/factorial(r)
        right+=j*w[r]*c/factorial(r)
    assert left==right and left>0

for D in range(4,19):
    m,w=check(D)
    if D==6:
        assert m==F(-33115,1062882)
        assert sum(F(1,factorial(j)) for j in range(11))+F(2,factorial(11))<D*(1-F(5469,10000))
        assert F(277,10000)<F(1,D*D)
        for j in range(2,8): coupon(D,w,j)
        print("D=6",m,"w",*w)
        print("nu < ",1-Decimal(1).exp()/D,"alpha < ",Decimal(1)/(D*D))
print("PASS: D=4..18 Newton and Stirling, all bounded grid; D=6 test j=2..7 on ratio 2.")

