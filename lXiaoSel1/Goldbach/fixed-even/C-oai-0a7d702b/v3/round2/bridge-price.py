"""Aggregate signed price gain. Exact integer arithmetic."""
from fractions import Fraction as Q
from functools import lru_cache
M=100000
K=10**9
def up(a,b):return -(-a//b)
@lru_cache(None)
def lg(a,b): # log(a/b) scaled by K, with lower and upper endpoint
    assert a>=b>0 and 2*(a-b)<=a+b
    x=(a-b)*K//(a+b)
    y=up((a-b)*K,a+b)
    l=h=0
    p=x;q=y
    for j in range(1,16,2):
        l+=2*p//j
        h+=up(2*q,j)
        p=p*x*x//(K*K)
        q=up(q*y*y,K*K)
    return l,h+up(8*q,51)
def price(m):
    a=Q(m,M)
    b=a+Q(1,M)
    g=Q(1,2)-a/2-Q(1,M)
    r=3*b-g
    de=1-2*g-b
    t=(3*g-1)/2
    d=(1-3*g+2*b)**3/(12*t*(g-t)**3)
    e=(r**3/6-(r-de)**3/8)/(Q('.065')*b*b*(g-2*b))
    c=(d+e)*K*2/Q('.027')
    return -(-c//1)
def calc(nu,h=10,last=15400):
    acc=num=0
    for a in range(nu,last,h):
        A=min(a+h,last)
        cst=price(A)
        for s in range(50001,52000,h):
            S=min(s+h,52000)
            T=M-s;t=M-S
            allrows=up(M*(K+lg(T-nu,nu)[1]),t)+up(K*M*(T-3*nu)**2,12*nu*nu*(t-2*nu))
            for b in range(A,min((s-A)//2,33329-A),h):
                B=b+h
                c=s-A-B; C=S-a-b
                if c<B or A+B>=33330 or C>=21550: continue
                y0=max(nu,T-50000+B)
                good=M*lg(t-y0,y0)[0]//T
                U=min(50000-a-b,52000-s+A)
                if b<last and U>b:
                    good-=up(M*lg(U*(t-b),b*(t-U))[1],t)
                net=334*good//100-allrows-cst
                if net<=0: continue
                acc+=3*net*(A-a)*h*(S-s)*10**18//(2*A*B*C*K)
                num+=1
    print(nu,h,last,num,acc,flush=True)
    return acc
if __name__=='__main__':
    for v in (14970,14964):
        calc(v,10)
