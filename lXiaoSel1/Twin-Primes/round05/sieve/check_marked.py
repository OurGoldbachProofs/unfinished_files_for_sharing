"""Rational enclosures for R5. No sampling or primality experiments."""
from fractions import Fraction as F
from decimal import Decimal, localcontext
from json import dumps

def log_bounds(x):
    assert 1 <= x <= 4
    t = (x-1)/(x+1)
    n = 14
    z = 2*sum(t**(2*j+1)/(2*j+1) for j in range(n))
    return z,z + 2*t**(2*n+1)/((2*n+1)*(1-t*t))

def floor(x, scale=10**12):
    return x.numerator*scale//x.denominator

def ceil(x, scale=10**12):
    return -floor(-x, scale)

def render(pair):
    with localcontext() as cxt:
        cxt.prec=24
        return [str(Decimal(f(t))/10**12) for f,t in zip((floor,ceil),pair)]

def c3(v,n=1024):
    # decreasing positive integrand, c_3(v) is half this integral
    step=(1-3*v)/n
    a=b=0
    for j in range(n+1):
        t=v+j*step
        lo,hi=log_bounds((1-v-t)/v)
        if j: a+=floor(lo*step/(2*t))
        if j<n: b+=ceil(hi*step/(2*t))
    return F(a,10**12),F(b,10**12)

def b_low(a,d):
    return tuple(2/d*t for t in log_bounds((d-a)/a))

def mid():
    # Ordinary 10/3 times unweighted cap, versus projected squared cap
    n=2048
    x=(F(1,3),F(3,8),F(2,5))
    results=[[0,0] for _ in range(3)]
    for l,r in zip(x,x[1:]):
        step=(r-l)/n
        for j in range(n):
            a=l+j*step
            b=a+step
            f=lambda t:max(2/(1-t),10/(2+3*t))
            mn=min(f(a),f(b)); mx=max(f(a),f(b))
            c_lo=step/(b*(1-b)); c_hi=step/(a*(1-a))
            M=F(10,3)
            for row,lo,hi in zip(results,(M*mn,mn**2,(M-mx)*mx),
                                        (M*mx,mx**2,(M-mn)*mn)):
                row[0]+=floor(c_lo*lo)
                row[1]+=ceil(c_hi*hi)
    return [[F(z,10**12) for z in pair] for pair in results]

if __name__=='__main__':
    v156=F(156,760)
    v175=F(175,740)
    c156=c3(v156)
    c175=c3(v175)
    c4=(1-4*v156)**3/(36*v156**3)
    assert c156[1] < F(372,1000) and c4 < F(19,1000)
    assert c175[0] > F(2,10)
    B156=b_low(F(156,1000),F(375,1000))
    B175=b_low(F(175,1000),F(375,1000))
    max175=b_low(F(175,1000),F(380,1000))
    assert B175[0] > F(712,1000)
    assert max175[1]<F(833,1000)
    assert B156[0] > F(1809,1000)
    tail=F(10,3)*F(391,1000)/F(75,100)
    assert B156[0]-tail>F(7,100)
    assert F(3,100)*log_bounds(F(25,24))[0]>F(12,10000)
    assert (1+log_bounds(F(604,156))[1])/F(75,100)<F(32,10)
    assert F(6,100)**2*log_bounds(F(25,24))[0]/F(32,10)>F(45,10**6)
    m0,m1,delta=mid()
    print(dumps(dict(B156=render(B156),B175=render(B175),
                     max175=render(max175),c3_156=render(c156),
                     c4_156_upper=render([c4,c4])[1],c3_175=render(c175),
                     mid_unprojected=render(m0),mid_projected=render(m1),
                     mid_saving=render(delta)),indent=2))
