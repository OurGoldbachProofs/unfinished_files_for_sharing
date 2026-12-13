"""R30: rational arithmetic at the top end of the selection model."""
from fractions import Fraction as f
assert __debug__
a,b=f('.144'),f('.272')
e=f('.001')
low=f(20,3)*f('2.829') # (10 * 2/3 * 2^(3/2))
assert f('2.829')**2>8
high=f('1.01')*(f('1.5')+f('8.95'))
assert f('8.95')**2>80
rmin=1-2*b
assert 1+2*e/(rmin-3*e)<f('1.01')
assert 2*rmin/(rmin/2-e)<5
assert low+high<30
B=(1-a)*(1-2*a)
W=b-a
D=31*(B+W*(1-2*a)+W**2)
R=3*a**3*(1-3*a)
print('low+high, B/R,D/R',*[float(x) for x in (low+high,B/R,D/R)])
print('PF lower at theta=.99995, twin zero',float(4*f('.10639')-D/(20000*R)))
assert B/R<120 and D/R<4400
assert 4*f('.10639')-f(4400,20000)>f('.205')

