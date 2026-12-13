"""Exact rational checks. No arithmetic occurrence of a multiple zero is assumed."""
from fractions import Fraction as Q
from itertools import product
from math import log

def solve(t,g,j,verbose=False):
    assert Q('2.85')*g<=t<=Q('2.9')*g and Q('11.25')*g<=j<=12*g
    a,b=t-g,j+2*g-t
    x0=a*a/(t+j)
    r0=a/(a+b)
    H=lambda r:r*(t-g*r*r)/(1+r)
    M=lambda r,x:t-x+x/(r*r)+2*g+4*r*r*g*(t-x-g*r*r)/x
    assert 6*r0<=1 and Q('.229')*g<x0<Q('.29')*g
    assert H(Q('1.6'))<Q('.21')*g and H(Q('1.5'))>=Q('.36')*g
    assert (a-x0)**2==x0*(b+x0) and a-x0==r0*(b+x0)
    assert Q('2.9')+2+4*Q('1.6')-Q(5,9)*Q('.229')<Q('11.25')
    if verbose:
        def bracket(lo,s):
            hi=Q(lo)+Q(1,10**11)
            assert s(Q(lo))>0>s(hi)
            print(lo,'..',float(hi))
        bracket('.15440985343',lambda r:r0-r)
        bracket('.08027920898',lambda x:x0-x)
        bracket('1.57571091713',lambda r:H(r)-x0)
        bracket('1.62341194555',lambda r:j-M(r,H(r)))
        bracket('1.70229466312',lambda r:t-r*r*g)
        print('t/g,j/g,a/2',float(t/g),float(j/g),float(a/2))
    witness=0
    for i in range(1600,1704):
        r=Q(i,1000)
        if r*r*g>=t: break
        y=t-r*r*g
        assert M(r,y)<j
        x=H(r)
        if M(r,x)>j:
            lo,hi=x,y
            for k in range(15):
                mid=(lo+hi)/2
                if M(r,mid)>j: lo=mid
                else: hi=mid
            x=hi
        c=r*(y-x)/x
        assert 0<c<=1 and x<x0 and (c==1)==(x==H(r))
        d=4*c*r*g+x/(r*r)
        assert t-x+d+2*g==M(r,x)<=j
        assert r*r*g+c*x/r==t-x
        witness+=1
    return witness
T,G,J=map(Q,('.91644309296','.316254','3.570733'))
n=solve(T,G,J,True)
for t,j in product(map(Q,('2.85','2.9')),map(Q,('11.25','12'))):
    n+=solve(t,Q(1),j)
print('outer feasible test arrays',n)
checks=0
for B,u,v,d,e,h in product(map(Q,range(3)),repeat=6):
    T,U,J=B+u+v,v+e+h,u+v+d+2*e+h
    if T and U and J: assert u==T-B-U+e+h
    assert d+2*v+2*e+h==J-T+B+2*v
    checks+=1
print('table identities',checks)
m2,m3=log(.735/.265),.0975
print('independent model ONLY',1-m2+m3,1-1.2*m2+1.2**2*m3,1-m2+.8**2*m2*m3-.8**4*m3**2)
