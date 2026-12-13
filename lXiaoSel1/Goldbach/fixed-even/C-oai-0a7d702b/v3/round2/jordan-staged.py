"""Exact upper certificates for a staged V3 Selberg square. No numerical libraries.
Run with py -3 -X utf8 jordan-staged.py . Decimals are reports only.
"""
from fractions import Fraction as Q
from math import isqrt, factorial as fac, comb
from functools import lru_cache
from bisect import bisect
from collections import Counter
import json
assert __debug__
P=10**46
M=240
T=3000
A=Q(1,6)
E=Q(4999,10000)
B=Q(9,20)
U0=(E-A)/2

def ceil(q):
    return -((-q)//1)
def sqrtupper(q):
    assert q>=0
    t=isqrt(q.numerator*P**2//q.denominator)
    return Q(t+1,P)

def moment(z,y,u,m=None):
    if m is None: m=z
    assert m>=z>=1 and y>=u>0
    return sum(comb(z,j)*Q(fac(m),fac(m-j)*fac(j-1))**2*u**(-j)*
       sum(comb(j-1,h)*y**(j-1-h)*(-u)**h*Q(fac(j+h-1)*fac(2*m-2*j),fac(2*m-j+h)) for h in range(j)) for j in range(1,z+1))

def intervals(n):
    for i in range(n):
        a=A+(B-A)*i/n
        b=A+(B-A)*(i+1)/n
        u=(E-b)/2
        assert 0<u<=U0<A<=a<b<=B and 2*u+b==E
        yield a,b,u

def logupper(y):
    assert y>=1
    x=(y-1)/(y+1)
    return 2*sum(x**i/i for i in range(1,12,2))+2*x**13/(13*(1-x*x))

def integer_moments(K,n):
    z=5
    base=K*moment(z,Q(1),U0)/z**(K+1)
    tags=Q(0);used=Counter()
    for a,b,u in intervals(n):
        t,z=min((moment(z,1-a,u)/z**K,z) for z in range(2,7))
        used[z]+=1
        tags+=Q(ceil(P*t*(b-a)/a),P)
    return base,tags,dict(used)

def H(n,k):
    return sum(Q(1,i**k) for i in range(1,n+1))
def zeta(k):
    val=sum(P//(i**k) for i in range(1,T+1))
    return Q(val,P)+Q(1,(k-1)*(T+1)**(k-1)), Q(val+T,P)+Q(1,(k-1)*T**(k-1))
Z={h:zeta(h) for h in range(2,30)}
def small(m):
    out=[(P,P)]
    c=[None]
    for k in range(1,30):
        v=2*H(m,k)-(2**k-1)*H(2*m,k)
        lo,hi=(v,v) if k==1 else [v+(2**k-3)*z for z in Z[k]]
        c.append(((lo*P)//1,ceil(hi*P)))
        terms=[[a*b for a in c[i] for b in out[k-i]] for i in range(1,k+1)]
        L=sum(map(min,terms))//(P*k)
        R=-((-sum(map(max,terms)))//(P*k))
        assert 0<=L<=R
        out.append((L,R))
    return [Q(r,P) for l,r in out]
B2=small(2);B3=small(3)
C=[]
for j in range(30):
    C.append(((C[-1] if j else 0)+9*B2[j])/5)

def make_grid():
    H=25*M+2
    L=[[0]*H for i in range(30)]
    for i in range(M,H):
        L[1][i]=(P*M+i-1)//i
    for k in range(2,30):
        su=0
        for i in range(M,H):
            su+=L[k-1][i-M]
            L[k][i]=(su+i-1)//i
    return L
L=make_grid()
@lru_cache(None)
def all_l(d,j,base):
    return [sum((j+k-1 if base else 1)*L[k][i] for k in range(max(1,d-j),30-j)) for i in range(len(L[0]))]

def bound(d,lo,hi,u,base):
    assert 0<lo<=hi and u<=lo and hi/u<25
    large=Q(0);only=Q(0)
    first=lo*M//u
    last=hi*M//u
    for j in range(30):
        if j<=28:
            vec=all_l(d,j,base)
            large+=B3[j]*Q(max(vec[max(0,first-j*M):last+1]),P)/u
        if j>=d and j*u>=lo:
            only+=2*sqrtupper(j*B3[j]*C[j-1])*(j-1 if base else 1)/lo
    tail=Q(29 if base else 1,2**30)*moment(2,hi,u,3)
    return large,only,tail

def staged(K,n):
    base=bound(K+1,Q(1),Q(1),U0,True)
    tags=[Q(0)]*3
    for a,b,u in intervals(n):
        ds=bound(K,1-b,1-a,u,False)
        for i in range(3):tags[i]+=Q(ceil(P*ds[i]*(b-a)/a),P)
    return base,tags

def rect(q):
    return [q*10**9//1, ceil(q*10**9)]
def report(base,tags,extra):
    debit=3*logupper((1-B)/B)
    profit=1-debit-sum(base)-sum(tags)
    print(json.dumps(dict(extra=extra,scale=10**9,base=list(map(rect,base)),tags=list(map(rect,tags)),semiprime=rect(debit),profit=rect(profit))))
    return profit
if __name__=='__main__':
    t,u,z=integer_moments(9,170)
    assert report([t],[u],dict(K=9,n=170,degree=z))>Q(9,100)
    b,c=staged(8,68)
    assert report(b,c,dict(K=8,n=68,degree=3))>Q(1,10)
    b,c=staged(7,68)
    report(b,c,dict(K=7,n=68,degree=3))
