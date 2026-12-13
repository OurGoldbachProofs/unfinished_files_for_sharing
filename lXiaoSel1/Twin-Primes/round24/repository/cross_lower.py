"""R24: rational lower bounds on the two Y orientations and I with itself.
Old upper certificates from R20/R21/R22 are inputs, not re-proved here.
"""
from fractions import Fraction as F
assert __debug__
def logs(v):
    x=(v-1)/(v+1)
    assert 0<x<=F(1,2)
    lo=2*sum(x**(2*j+1)/(2*j+1) for j in range(40))
    return lo,lo+2*x**81/(81*(1-x**2))
def B(x):
    # Integral log(v)/(1+v) over [1,x]. y=1-1/v
    y=1-1/x
    assert 0<y<F(1,2)
    h=c=t=F(0)
    for j in range(1,80):
        h+=F(1,j)
        c=(h+c)/2
        t+=c*y**(j+1)/(j+1)
    return t,t+y**81/(1-y)
A=F('3.268322')
G=F('3.09276')
e0=F('.03517188172'); e1=F('.035174825')
c=logs(F(147,53))[0]
t0,t1=B(F(94,53))
m=1+c+t0
L=F(10,3)*logs(F(3))[0]-4*logs(F(17,9))[1]-2*logs(F(53,45))[1]
assert L>0 and A>m and G>m
base=2*A*m-A*A
hybrid=A*m-G*(A-m)-A*e1
raised=hybrid+L*e0
mixed=raised-A*t1
ii=mixed-A*t1
for k in ('c','t0','t1','m','L','base','hybrid','raised','mixed','ii'):
    print(k,float(globals()[k]))
assert base>F('3.16039') and hybrid>F('3.24744')
assert raised>F('3.27526') and mixed>F('2.95656')
assert ii>F('2.63787')

