"""Directed checks for signed-second.md. Rational arithmetic only."""
from fractions import Fraction as F
from math import factorial
assert __debug__
a,b,e=F('.144'),F('.272'),F('.00005')
for x,y,z in [(a,a,a),(a,a,b),(a,b,b),(1-3*b,b,b)]:
    r=1-x-y-z
    assert a<=x<=y<=z<=b<=r
    assert 6*174*x*y*z*r*r>1
assert a<1-3*b<b
kap=F(174,24)
assert F('6.325')**2>40 and 65**2>4*7*15*5*2
for eps in [e,F('.001')]:
    assert 3*(F('1.5')+F('6.325')+65*3*eps)<25
    assert 25*F('.10642')/b<10
    assert kap*25*10+10<1823
    assert 2+F('6.325')*eps<3
    assert (F('1.5')*49+65)*eps**2<F('.001')
# log(1000) < 7 and e^7 < 1100.
lo=sum(F(7**i,factorial(i)) for i in range(41))
assert 1000<lo and lo+F(7**41,factorial(41))/(1-F(7,42))<1100
u=F(7**38*1100,factorial(38))
assert u<F('0.0000000003')
cost=3*(kap*(1+2+6+24)+174)*4*u
assert cost<F('.00001')
out=2*(2*F('.10639')-F('.03')-1823*e-F('.00001'))
assert out>F('.183')
print('kappa, tail majorant, PF+14.5 b >',*[float(x) for x in (kap,cost,out)])
