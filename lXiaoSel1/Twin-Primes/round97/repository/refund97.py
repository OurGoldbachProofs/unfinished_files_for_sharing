"""R97r-F. Directed absolute credit on the true p,q,J support. Python >=3.9."""
from fractions import Fraction as F
from math import comb,factorial as fac
from itertools import product
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'audit41'))
from tests41 import ln,fmt,ceil,floor
assert __debug__
a,b,c,z,tau=map(F,('.182','.206','.01','.011','.484'))
A,B=ln(F(11,10));A=F(floor(A*10**19),10**19);B=F(ceil(B*10**19),10**19)
g,h=F('.5614594835668851'),F('.5614594835668852')
d=F('.255')
def axis():
    for k in range(1,6):
        alpha=8-F(4,k)
        beta=4*(1-tau)
        x=max(k*a,min(k*b,(1-c+beta/alpha)/2))
        pay=(1-c-x)*max(0,alpha*x-beta)
        assert pay<=d*comb(k,2)
        print('axis',k,x,pay,'<=',d*comb(k,2))
def slack(w):
    return min(F('.16'),1-2*w,(4-7*w)/12,(10-19*w)/20)/c
def lower(s):
    assert s>2
    term=F(0)
    if s<6:
        term=2*ln(s-1)[0]/s
    return max(g-F(2,fac(floor(s))),term)
def upper(s):
    assert s>2
    return min(F(2,3)if s>=3 else 2/s,h+F(2,fac(floor(s))))
def price(w,second):
    r=slack(w)
    v=(1-B)*lower(r-z/c)
    if second and r>2+3*z/c:
        v+=max(0,A*A*lower(r-2*z/c)/2-B**3*upper(r-3*z/c)/2)
    return F(floor(v*10**14),10**14)
def credit(R,second):
    # w=v_p+v_q. Above q>b the area density on each strip is affine.
    assert all((x*R).denominator==1 for x in (a+b,2*b,tau))
    gross=(a-z)*(b-a)*price(a+b,second)
    for k in range(int((a+b)*R),int(tau*R)):
        w=F(k+1,R)
        width=min(b-a,w-F(1,2*R)-b-a)
        assert width>0
        gross+=width/R*price(w,second)
    gross*=8/c
    r=slack(2*b)
    cost=d/(2*c)*ln(b/a)[1]**2*((1-A)*upper(r-z/c)+B*B*upper(r-2*z/c)/2)
    ret=gross-cost
    print('mesh, use exact two, floor14 gross, ceil14 cost, floor14 net',R,second,fmt(gross,14),fmt(F(ceil(cost*10**14),10**14),14),fmt(ret,14))
    return ret
def checks():
    # finite algebra, uniformly weighted distinct exponents stand in for true labels
    count=0
    for k in range(1,6):
        for U in product((a,F('.194'),b),repeat=k):
            if tuple(sorted(U))!=U:continue
            for t in (z,F('.08'),a,b,F('.27'),F('.29'),F('.302')):
                for m in range(1,20):
                    if sum(U)+m*t+c>1:break
                    row=8*m*t*sum(x for x in U if x+t<=tau)
                    bound=min(sum(8*x*(1-x)for x in U),4*m*t*(1-t))
                    assert row-d*comb(k,2)<=bound
                    count+=1
    for j in range(101):
        assert comb(j,2)-3*comb(j,3)<=int(j==2)
        assert int(j==2)<=j-int(j>0)<=comb(j,2)
    print('row checks',count)
if __name__=='__main__':
    axis()
    for r in (1000,10000):
        u=credit(r,False);v=credit(r,True)
    assert slack(tau)-z/c==F('2.1')
    print('floor14 exact-two increment',fmt(v-u,14))
    print('ceil10 original P upper minus net',fmt(F(ceil((F('75.98292')-v)*10**10),10**10),10))
    checks()
