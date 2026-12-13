"""Exact arithmetic for fixed-double-rough.md, independent of any experimental prime counts."""
from fractions import Fraction as F
from math import factorial as fac
from decimal import Decimal,localcontext

delta = F(1,500000)
R = F('.0005')
D = F('.499')
P = F('1.02')
K = F('.0001')//delta
assert K==50 and (4*K+6)*delta < R
assert P-2*D>0 and D+R < F('.50') and 2*D+R < 1
assert 4*delta/F('.001') < F('.01')
MplusN=P-D+R
MN=P+R
e1=F('.85')*MN+F('.25')*MplusN+R
e2=F('.875')*MN+F('.125')*MplusN+R
assert e1==F('.9983') and e2==F('.958625')
assert 64*2 < (2*K+2)*(2*K+3)
Delta=F(4*3**24*8**(2*K+1),fac(2*K+1))
assert Delta<F(1,2)
assert D/delta==249500
total=100*Delta/delta**4+2*((1/delta+2)**2+1/delta**2)/fac(100)**2
assert total < F(1,10**29)
assert 8*Delta/delta**4 < F(1,10**29)
def dec(x):
    with localcontext() as ctx:
        ctx.prec=18
        return Decimal(x.numerator)/Decimal(x.denominator)
print("exponents",dec(e1),dec(e2))
print("Delta",dec(Delta),"total bound",dec(total))
print("Jacobi test bound",dec(8*Delta/delta**4))
