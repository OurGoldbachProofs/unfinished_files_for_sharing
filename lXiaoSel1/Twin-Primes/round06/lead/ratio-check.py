"""Rational certificate for the signed one-sided shell criterion.
Inputs: lower factor at 1/7, moving marked upper bounds and 10/3 for the
true triple-prime product shell. This is not a numerical primality test.
"""
from fractions import Fraction as Q
from math import floor,ceil
import json

def log2sided(t, n=25):
    assert 1<=t<=3
    v=(t-1)/(t+1)
    s=2*sum(v**(2*i+1)/(2*i+1) for i in range(n))
    return s,s+2*v**(2*n+1)/((2*n+1)*(1-v*v))

def c3(a):
    # z=1/u-2, y=(z-1)/(z+1); integral 2 atanh(y)/(1-y), 0<=y<=h
    h=(1-3*a)/(1-a)
    assert 0<h<=Q(1,3)
    n,k=12,24
    s=2*sum(h**(2*j+2+i)/((2*j+1)*(2*j+2+i))
            for j in range(n) for i in range(k))
    err=2*h/((1-h)*(1-h*h))*(h**(2*n+1)/(2*n+1)+h**(k+1))
    return s,s+err

def outwards(val,upper=True):
    t=10**12
    return '%s/10^12'%((ceil if upper else floor)(val*t))

def test(a,b0,req):
    # A=.25.. <4/15; exact primitive integral for the second interval.
    assert Q(1,4)<=a<Q(4,15)
    d=(Q(3,2)*a)/(1-Q(5,2)*a)
    T=Q(7,2)*log2sided(Q(3))[0]-4*log2sided(Q(2))[1]-2*log2sided(d)[1]
    c,C=c3(a)
    U=Q(10,3)*C
    excess=T-2*U
    assert T>b0 and excess>req
    if a==Q(53,200):
        assert Q(7,16)*T-U>Q(1,1000)
        print('margin at relative cap 1/8:',outwards(Q(7,16)*T-U,False))
    return {'a':str(a),'T_lower':outwards(T,False),'c3_upper':outwards(C),
            'c3_lower':outwards(c,False),'N3_upper':outwards(U),
            'N1_or_N2_lower':outwards(T-U,False),
            'excess_lower':outwards(excess,False),
            'test_cutoff':str(req),
            'B_margin_at_cutoff':outwards((excess-req)/2,False)}

print(json.dumps([test(Q(1,4),Q(10725,10000),Q(9,100)),
                  test(Q(129,500),Q(899,1000),Q(1,10)),
                  test(Q(53,200),Q(745,1000),Q(9,100))],indent=2))



