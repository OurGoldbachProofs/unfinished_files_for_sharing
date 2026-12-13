"""R77c ordinary .2 layer prices. Fractions only. R76c directed cap is input."""
from math import factorial,comb
from fractions import Fraction as F
assert __debug__
A=F(10,3)-F(14699938849160+52407103242165+16631354715032+6285022905990,10**15)
def layer(k,N=80):
    b=5-k
    W=(2+b)**(N+1)
    p=[0]*(N+1)
    for j in range(N+1):
        u=2*b**j*(2+b)**(N-j)
        for i in range(j+1):p[i]+=u*comb(j,i)*(-2)**i
    p=[factorial(i)*v for i,v in enumerate(p)]
    q=[1]
    for _ in range(k):
        t=[0]*(len(q)+N)
        for i,x in enumerate(p):
            for j,y in enumerate(q):t[i+j]+=x*y
        q=t
    core=F(5*b**(k-1),factorial(k))*sum(F(x,factorial(i+k-1)) for i,x in enumerate(q))
    return core/(W+b**(N+1))**k,core/(W-b**(N+1))**k
P=10**13
def enclosure(m):
    lo,hi=m
    assert lo<=hi
    return int(lo*P),-((-hi*P)//1)
for k in (2,3,4):
    lo,hi=layer(k)
    print(k,enclosure((lo,hi)),enclosure((A*lo,A*hi)))
