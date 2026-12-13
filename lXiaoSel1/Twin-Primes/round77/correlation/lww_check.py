"""R77c. Exact directed costs for a restricted Q_0 diagonal. No prime-pair data."""
from fractions import Fraction as F
assert __debug__
l,r,c=map(F,('.3749','.375','.3751'))
d=min(1-r,(2+3*l)/5)
def loglo(x):
    y=(x-1)/(x+1)
    assert 0<=y<=F(1,2)
    return 2*sum(y**(2*i+1)/(2*i+1) for i in range(40))
def m3(a):
    x=(1-3*a)/(1-2*a)
    assert 0<x<1
    h=b=t=F(0)
    for i in range(1,80):
        h+=F(1,i); b=(b+h)/2
        t+=b*x**(i+1)/(i+1)
    return t+x**81/(1-x)
def price(a,corner):
    assert 2*a<d<4*a and F(1,4)<a<l<r<c
    G=m3(a)
    raw=2/d*loglo((d-a)/a)
    cost=2/(F(1,2)-r)
    assert cost==16
    gain=F(0)
    if corner:
        assert c>F(3,8) and c<1-2*a<F(2,5)
        w=2*a-r
        k=(1-2*a-c)**2/(4*(1-2*a)*((1-c)/2)**2)
        assert 0<2/w<cost and c>1-2*c
        gain=(cost-2/w)*k
    net=raw-(1-l)*(cost*G-gain)
    assert net>0
    return raw,G,gain,net,net*(r-l)/(r*(1-r))
for s,corner,t in [('.265',False,'2.0e-6'),('.302',False,'6.1e-6'),
                   ('.302',True,'1.16e-5'),('.30438',True,'1.26e-6'),
                   ('.30460',True,'2.75e-7')]:
    v=price(F(s),corner)
    print(s,int(corner),*map(float,v))
    assert v[-1]>F(t)
