#!/usr/bin/env python3
"""Finite checks for R97r-V, no asymptotic inference or primality counting."""
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
from math import comb

def lp(q, n=24):
    z=(q-1)/(q+1)
    assert 0<z<1
    a=2*sum(z**(2*j+1)/(2*j+1) for j in range(n))
    return a, a+2*z**(2*n+1)/((2*n+1)*(1-z*z))

def ramp(y,a):
    return max(F(0),1-y/a)

def square(x,a):
    return sum((-1)**j*sum(ramp(sum(s),a) for s in combinations(x,j))
               for j in range(len(x)+1))**2

@lru_cache(None)
def b(x):
    a=sum(x)
    assert 0<a<F(1,2)
    val=4*x[0]*(1-x[0]) if len(x)==1 else 8*x[0]*x[1] if len(x)==2 else 0
    for j in range(1,len(x)):
        for p in combinations(range(len(x)),j):
            y=tuple(x[i] for i in p)
            z=tuple(x[i] for i in range(len(x)) if i not in p)
            val-=b(y)*square(z,(F(1,2)-sum(y))/4)
    return val

def exp_lo_attest(s,n):
    t=F(1); a=t
    for i in range(1,n+1):
        t=t*s/i
        a+=t
    tail=t*s/(n+1)/(1-s/(n+2))
    return a,a+tail

def run():
    lo43,_=lp(F(3,2))
    _,hi53=lp(F(5,3))
    assert lo43>F(40,100) and hi53<F(52,100)
    assert -F(95,100)+lo43>-1 and -F(60,100)+hi53<0
    beams=0
    for i in (1,2,3,10,100):
        u=F(1,2**(i+5))
        t=F(1,2)-u
        for j in range(1,17):
            x=(F(1,3)+(F(2,5)-F(1,3))*F(j,16))*u
            a,ap=u/4,(u-x)/4
            assert b((t,x))+b((t,))==-4*x*(2*u-x)
            for rem in [(F(1,3),),(F(19,100)*u,F(1,3)),
                        (F(1,14)*u,F(1,13)*u,F(1,3))]:
                pwt=square((x,)+rem,a)
                qwt=square(rem,ap)
                assert pwt==square(rem,a)
                w=-b((t,))*pwt-b((t,x))*qwt
                assert w==b((t,))*(qwt-pwt)+4*x*(2*u-x)*qwt
                beams+=1
            assert square((F(19,100)*u,F(1,3)),a)==F(76,100)**2
            assert square((F(19,100)*u,F(1,3)),ap)==1
            assert 1/ap-1/a==4*(x/u)/(u*(1-x/u))

    geom=0
    for k in (6,7,12,19,30,65,100):
        w0=F(k-1)
        lower,upper=exp_lo_attest(w0-F(4,5),4*k)
        u=1/(2*lower); a=u/4
        assert upper/lower<F(101,100)
        assert 1-2*u>F(9,17)
        father=(F(1,2)-u,)
        child=F(1,5),F(3,10)-u
        m=k-2; y=a/(m-F(1,2))
        # Every proper micro-subset leaves the ramp active, the full one does not.
        assert (m-1)*y<a<m*y
        tail=2*u-m*y
        assert tail>a and min(father+child)>a
        assert sum(father+child)+m*y+tail==1
        assert len(father)+len(child)+m+1==k+2
        # e^(14k)>2^(14k), so this suffices for the original lower exponent.
        assert y>F(1,2**(14*k))
        v=sum((-1)**s*comb(m,s)*ramp(s*y,a) for s in range(m+1))
        assert v==(-1)**m*(m*y/a-1) and v!=0
        assert b(father)>0 and b(child)<0
        geom+=1

    c1,c2=lp(F(10,9)); c1*=F(7,6); c2*=F(7,6)
    assert F(12292060160,10**11)<c1<c2<F(12292060161,10**11)
    print(beams,"exact paired ramp checks;",geom,"nonnested geometries")
    print("centre signed contribution in (.12292060160,.12292060161)")

if __name__=="__main__":
    run()

