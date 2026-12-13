"""Outward exact certificate for LC2. Fractions only in all tests."""
from fractions import Fraction as F

class B:
    def __init__(self,a,b=None):
        self.l=F(a)
        self.r=F(a if b is None else b)
        assert self.l<=self.r
    def __neg__(self):
        return B(-self.r,-self.l)
    def __add__(self,y):
        y=box(y)
        return B(self.l+y.l,self.r+y.r)
    __radd__=__add__
    def __sub__(self,y):
        return self+(-box(y))
    def __rsub__(self,x):
        return box(x)-self
    def __mul__(self,y):
        y=box(y)
        a=[i*j for i in [self.l,self.r] for j in [y.l,y.r]]
        return B(min(a),max(a))
    __rmul__=__mul__
    def __truediv__(self,y):
        y=box(y)
        assert y.l*y.r>0
        return self*B(1/y.r,1/y.l)
    def __rtruediv__(self,x):
        return box(x)/self
    def __pow__(self,n):
        assert n==2
        return self*self
    def inside(self,a,b):
        assert F(a)<self.l<=self.r<F(b), (a,b,self.l,self.r)
    def __repr__(self):
        return "(%.13g,%.13g)"%(float(self.l),float(self.r))

def box(t):
    return t if isinstance(t,B) else B(t)
m=F(25,64)
def face(s):
    b=1/(4*s)
    c=(1-s)*(1-b)
    Q=s*s+b*b+c*c
    M=s*s+b+(1-s)*c
    P=2*c*b
    return b,c,Q,M,P,(Q-m)/(M-m)
def fun(s):
    b,c,Q,M,P,R=face(s)
    return R-1+P/m
u=B('.495338848675','.495338848677')
assert fun(u.l)>0 and fun(u.r)<0
b,c,Q,M,P,R=face(u)
db=-b/u
dc=-(1-b)-(1-u)*db
dQ=2*(u+b*db+c*dc)
dM=2*u+db-c+(1-u)*dc
dP=2*(c*db+b*dc)
deriv=(dQ-R*dM)/(M-m)+dP/m
deriv.inside('-1.2','-1.1')
y=1-u
w=1-R
p=2*w*u-2*y*(1-b)**2+2*R*y*(1-b)
r=2*b-2*c*y-R*(1-y*y)
j=-2*(1-b)*b
k=2*y*(1-2*b)
det=u*j-b*k
h=(b*r-u*p)/det
C=(p+h*j)/b
M.inside('.876','.877')
R.inside('.3540909256','.3540909258')
(1/R).inside('2.82413','2.82414')
det.inside('-.244','-.241')
h.inside('.13616426','.13616429')
C.inside('.9930988','.9930989')
def cash(s):
    t=1-s
    A=1+t*t-2*h*t
    E=(R-2)*t*t+2*h*t-R-C*s
    B0=w*(s*s+t*t)-C-(m*w*(1+h)-5*C/4)
    return 4*A*B0-E*E
p2=8*w-(R-2)**2
p0=cash(0)/(u*u)
p1=cash(1)/(1-u)**2-p0-p2
assert p2.l>2 and p0.l>4 and (p1*p1-4*p2*p0).r< -23
assert (M-Q-h*P).l>F('.27')
a0=1-2*R+h
b0=1-2*R-h
def G(s):
    return a0*(s*s+(2-s)**2)/8-C-((C-w*s)**2+(C-w*(2-s))**2)/4-(m*w*(1+h)-5*C/4)
t=F(3,5)
l=F(3,4)
assert (C*(1-h)-R*h+R-(1-h*h)).l>0 and (C-t*(1+w)).l>0
assert (w/2-C/(4*t)+b0/8).r<0
assert (b0/4-(C-w*l)**2*(1-h)/(8*l*l)).r<0
assert b0.l>0 and (a0/8-w*w/4).r<0
assert (G(t)+b0*t*t/4).l>F('.006') and G(l).l>F('.0019')
print('root',u,'derivative',deriv,'R',R,'h',h,'C',C,'1/R',1/R)
print('quadratic',p2,p1,p0,'discriminant',p1*p1-4*p2*p0)
print('slacks',G(t)+b0*t*t/4,G(l))
