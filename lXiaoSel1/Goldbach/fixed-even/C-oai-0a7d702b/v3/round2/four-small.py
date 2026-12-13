"""Exact margins and divisor polynomial for the secondary-scale three-prime test."""
from fractions import Fraction as F
from math import comb
from itertools import product
r,s,t,e=14901,15001,20121,2000
for l,u,a,b,c in [(14903,22350,r,t,s+e),(22350,27400,t+e,s,r),
                  (30100,37500,r+s,t,e),(37500,42490,s+t+e,r,0)]:
    slack=(l-a,100000-2*u-b-2*c,178125-u-a-5*b-2*c,200000-2*u-a-4*b-3*c)
    print("K5",l,u,slack)
    assert min(slack)>0
selected={}
for i,j,k in product(range(12),range(4),range(3)):
    if i+j+k<2:continue
    a=max(i*9000,13700*i*(i>=2),F(42490*i,3)*(i>=3))
    lo=max(a+j*27400,42490*min(i,j)+9000*max(0,i-j)+27400*max(0,j-i))
    hi=i*14903+j*30100
    if lo+42490*k>100000 or hi+k*100001<100000:continue
    if k==2:
        if not i+j:
            h=1
        else:
            assert 100000-lo-42490<50000
            h=0
    elif k==1:
        gmin,gmax=100000-hi,100000-lo
        if 50000<gmin<=gmax<57700:
            h=1
        else:
            assert gmax<50000 or gmin>57700
            h=0
    else:h=0
    H=1-i-j-h+comb(i,2)+2*i*j+comb(j,2)-3*comb(i,2)*j-3*comb(i,4)
    print((i,j,k),h,H)
    if H:selected[i,j,k]=H
assert selected=={(1,3,0):6,(3,2,0):-6,(5,1,0):-30,(7,0,0):-90}
assert max(57700,2*30100,30100+2*14903,4*14903)<=60400
a=F(14903,100000); g=F(42490,100000); m=F(274,1000)
s0=(3*g-1)/2
SM3=(1-3*g+2*a)**3/(72*s0*m**3)
SSS=(3*a-g)**3/(36*a*a*(g-2*a))
print('6 SM3, 6 SSS/.084',float(6*SM3),float(6*SSS/F(84,1000)))
ratio=F(1001,1000)*(1+6*SM3+6*SSS/F(84,1000))
print('upper ratio interval in millionths',ratio*10**6//1,ratio*10**6//1+1)
assert ratio<F(100908,100000)
