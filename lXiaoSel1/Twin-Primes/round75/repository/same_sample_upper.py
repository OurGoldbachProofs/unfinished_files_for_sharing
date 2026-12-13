"""R75: endpoint-only rational check, conditional on the analytic prices cited in same-sample-upper.md."""
from fractions import Fraction as F
def log(z):
    x=(z-1)/(z+1)
    assert 0<x<1
    lo=2*sum(x**(2*i+1)/(2*i+1) for i in range(16))
    return lo,lo+2*x**33/(33*(1-x*x))
K=F(3268322,10**6)
assert F(10,3)-F(55563963194215+9447478752333,10**15)<K
left=K*log(F(349,302))[1]
right=K*log(F(3,2))[1]
a=5*log(F(9,8))[1]+2*log(F(16,15))[1]-3*log(F(25,24))[0]
b=2*log(F(10,9))[1]+F(2,15)
for n,t in zip(('left','middle','right','full'),(left,a+b,right,left+a+b+right)):
    print(n,'upper rounded in trillionths',-(-t*10**12//1))
assert left+a+b+right<F(2737518,10**6)

