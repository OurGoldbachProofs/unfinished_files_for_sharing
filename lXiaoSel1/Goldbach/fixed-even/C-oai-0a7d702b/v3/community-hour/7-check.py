"""Finite tests only, distinct from the arithmetic miss condition."""
from fractions import Fraction as Q
from itertools import product
from math import sqrt
def budget(w,r,y,f):
    E=lambda a:sum(i*j for i,j in zip(w,a))
    def dot(a,b):return E([i*j for i,j in zip(a,b)])
    m=E(r)
    z=[[k-E(row)for k in row]for row in f]
    b=[dot(row,r)for row in z]; d=[sum(abs(dot(u,q))for q in z)for u in z]
    s=sum(x*x/t if t else Q(0)for x,t in zip(b,d))
    assert s<=dot(r,r)-m*m
    e=[x+t-4 for x,t in zip(r,y)]
    slack=dot(r,y)+s-m*(4-m)
    assert slack<=0 or slack**2<=dot(r,r)*dot(e,e)
    return s
w=[Q(1,3),Q(2,3),Q(0)]
f=[[1,0,2],[0,0,7],[2,-1,10]]
count=0
for r in product(range(5),repeat=3):
    for y in ([4-i for i in r],[3,2,1]):
        assert budget(w,r,y,f)==budget(w,r,y,f*2)
        count+=1
assert Q(4,3)*Q(8,3)==Q(32,9)
assert Q(64,10000)*(Q(2155,10000)*Q(4,3)-4*Q(312,10000))>Q(104,100000)
assert Q(64,10000)*(Q(214,1000)*Q(4,3)-Q(128,1000))>Q(1,1000)
for lower,target,err,gap in [(6870,6790,10,70),(820,795,5,20)]:
    assert lower-target-err==gap
assert Q(1,2)-Q(15,200)-Q(2,100000)==Q(42498,100000)
print("7 cases",count,"exact, tolerances and mixed floors pass")
