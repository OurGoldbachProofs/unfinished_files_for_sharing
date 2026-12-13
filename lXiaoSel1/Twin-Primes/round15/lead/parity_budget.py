"""R15 integer enclosure, no floating-point assertions."""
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
    def grid(l,h):return [(i,min(h,i+7)) for i in range(l,h,7)]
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
    assert baseline+accum>Q*802//1000
def upper():
    # R_.154 to R_.265, using marks up to .260 only.
    n=636;R=6000;a=924;b=1560
    assert b-a==n and 7*a>R and 3*b<R and R-3*b>a and R-3*a<a+2*b
    F=3*R-15*a # 5a * (.6/a-3)
    m=2000;u=Q
    for j in range(m):
        u+=hi(up(5*a*m+F*(j+1),5*a*m)*F,10*a*m+j*F)
    u=hi(10*u,3)
    def t(i):return max(6*R//5-2*i,min(R-i,2*R-5*i)) # only to .26
    M=0
    for i in range(a,b):
        tt=t(i+1)
        assert 4*a<tt<=8*a
        M+=4*R*lo(tt-2*a,2*a)//((i+1)*t(i))
    om=[hi(Q,i) for i in range(a,b)]
    def conv(A,B):
        c=[0]*(len(A)+len(B)-1)
        for j,x in enumerate(A):
            for k,y in enumerate(B):c[j+k]+=x*y
        return [hi(v,Q) for v in c]
    wt=conv(om,conv(om,om))
    E=0
    for j,cell in enumerate(wt):
        h=R-3*a-j
        l=h-3
        def J(x,y2):
            if 2*x>=y2:return 0
            return hi(R*up(y2*(h-x),x*(2*l-y2)),l)
        val=hi(Q*R*(2 if h>b else 1),2*l)
        if h>=2*a:
            val+=hi(3*J(a,h)+2*J(a,min(h,2*h-2*b))+5*J(b,h),10)
        if h>=3*a:
            val+=hi((3 if h>2*a+b else 2)*Q*R*(h-3*a)**2,120*a*a*(max(l,3*a)-2*a))
        E+=val*cell
    E=hi(10*E,18*Q)
    cap=u+hi(E-M,2)
    print('U <=',u/Q,'M >=',M/Q,'E <=',E/Q,'cap <=',cap/Q)
    assert cap*100<325*Q
if __name__=="__main__":
    assert __debug__
    improve();upper()
