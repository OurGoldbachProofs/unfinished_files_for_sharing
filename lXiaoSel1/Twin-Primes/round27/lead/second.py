"""R27 R15-based integer enclosure, no floating-point assertions."""
from math import gcd
from functools import lru_cache
Q=10**14
def hi(a,b):return (a+b-1)//b
@lru_cache(None)
def logbase(a,b):
    assert b<=a<=2*b
    u=a-b;v=a+b
    h=Q*u//v;t=0
    for j in range(21):
        t+=2*h//(2*j+1)
        h=h*u*u//(v*v)
    return t
def lo(a,b):
    assert b<=a<=64*b
    k=0
    while a>2*b:b*=2;k+=1
    d=gcd(a,b)
    return logbase(a//d,b//d)+k*logbase(2,1)
def up(a,b):return lo(a,b)+1024
def improve():
    R=28000
    def grid(l,h):return [(i,min(h,i+2)) for i in range(l,h,2)]
    A=grid(18*R//100,2*R//7)
    B=grid(7*R//100,R//7)
    def x(t):return min(R-t,2*R-5*t) # 2 R x
    def lower(z,v):return 4*R*lo(z-2*v,2*v)//z
    def upper(z,v):return hi(4*R*up(z-2*v,2*v),z)
    accum=0;cells=0
    for t,T in A:
        for v,V in B:
            if 2*V>=t or T-v>=R//5 or T>=2*R//7:continue
            y=max(8*R//7-2*t,R-t-v)
            yl=max(8*R//7-2*T,R-T-V)
            if y>=8*v or x(T)<=y or yl<=4*V:continue
            c=min(lower(x(T),v),lower(x(t),v))-upper(y,v)
            if c>0:
                accum+=c*(T-t)*(V-v)//(V*(T-v))
                cells+=1
    baseline=7*lo(3,1)//2-4*up(2,1)-2*up(159,135)
    print('cells',cells,'lift >=',accum/Q,'old >=',baseline/Q,'new >=',(baseline+accum)/Q)
    assert baseline+accum>Q*8032//10000

if __name__=="__main__":
    assert __debug__
    improve()
