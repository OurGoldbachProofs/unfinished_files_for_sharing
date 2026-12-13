"""Rational audit for RV; finite tests do not replace the continuous argument."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
assert __debug__
def root(a,d=10**20):
 r=isqrt((a*d*d)//1)
 return Q(r,d), Q(r+1,d)
def floorprice(s):
 t,_=root(2*s-1)
 return (4*t-2*s)**2/4
def cubic(t):return t**3-2*t**2-7*t+4
def sign(t):return t**3-3*t**2+1
l=Q(1,2);r=Q(13,25)
assert cubic(l)>0>cubic(r) and sign(r)>0
for _ in range(70):
 m=(l+r)/2
 if cubic(m)>0:l=m
 else:r=m
for t in [Q(i,1000) for i in range(1,1001)]:
 s=(1+t*t)/2
 f=(4*t-t*t-1)**2/4
 fp=t*t-6*t+9-2/t
 assert 4*t*(1-f-(1-s)*fp)==(1-t)**2*cubic(t)
K=Q(10,3);s0=Q(3,5);s1=Q('.5997')
assert Q('.44654')**2<2*s1-1<Q('.447')**2
assert K*K*floorprice(s0)>Q('.96319')
assert K*K*floorprice(s1)>Q('.956')
R=10000
assert (2*(1-Q(1,R-1))-2*K/Q(R-2))/K>s1
print('s*',float((1+l*l)/2),'F*K^2',*[float(K*K*floorprice(s)) for s in (s0,s1)])
# Whole grid of four proportions. For each capacity pair use four thinning choices.
count=0
for x,y,z,w in product(range(13),repeat=4):
 a=x*z+y*w;b=(12-x)*(12-w)+(12-y)*(12-z)
 for i,j in ((1,1),(1,2),(2,1),(2,2)):
  A=a*i;B=b*j;D=4*12*12
  assert 0<=A+B<=D
  # If (A+B)/D > 4-2sqrt3, test |A-B|/D >= 2t - (A+B)/D
  if (4*D-A-B)**2<12*D*D:
   assert (abs(A-B)+A+B)**2>=4*D*(2*A+2*B-D)
  count+=1
print('thinned configurations',count)
for i in range(27,101):
 t=Q(i,100); x,y,z,w=1,t,t,1
 A=(x*z+y*w)/2;B=(1-t)**2/2
 assert A+B==(1+t*t)/2 and (A-B)**2==(4*t-t*t-1)**2/4
 assert B==((1-x)*(1-w)+(1-y)*(1-z))/2
 # equality remains after exchange
 xx,yy,zz,ww=1-x,1-y,1-w,1-z
 assert (xx*zz+yy*ww)/2==B and ((1-xx)*(1-ww)+(1-yy)*(1-zz))/2==A
print("exchange tests",74)
