"""R97l annulus: exact finite verification of subset inversion, micromarks,
and exponential comparison margins. The prime examples concern only incidence
algebra with rational surrogate exponents, not the asymptotic estimate.
Run py -3 -B annulus97.py (standard library). Requires sibling bulk97.py.
"""
from bulk97 import alpha, square, denom, partitions, splits, gram
from functools import lru_cache
from fractions import Fraction as Q
from math import isqrt
from hashlib import sha256
from collections import Counter

sig=sha256()
def signed(*args):
    sig.update((' '.join(str(x) for x in args)+'\n').encode('ascii'))

def cert():
    def lg(x,N=10):
        t=(Q(x)-1)/(Q(x)+1)
        a=sum(2*t**i/i for i in range(1,2*N,2))
        return a, a+2*t**(2*N+1)/((2*N+1)*(1-t*t))
    b=lg(Q(4,3))[0]
    assert 2*lg(2)[1]<Q(7,5) and 3*lg(2)[1]+lg(Q(5,4))[1]<Q(231,100)
    r,s,U,v=Q(1,10),Q(4,25),Q(16,5),Q(9,10)
    small=r*(1-r)*(1/s+Q(9,24)+Q(7,5))+4*r*r/s
    k1=16*(1-Q(3,4)**4)/12
    assert 0<small<1 and 0<k1<1
    margins=[(1-r-s)*U-Q(231,100),80*b-Q(41,6)*U,b-Q(41,150),
             14-4*U,14*v-(3+v)*U,7-2*lg(2)[1]]
    assert margins[1]>1 and min(margins)>Q(1,80)
    print('kernel caps',small,k1,'minimum exponent lower bound',min(margins))
    signed(small,k1,*margins)

def marked():
    k=0
    for u in range(2,25):
        for n in range(2,15):
            a=Q(0)
            for d in range(1,min((u-1)//4,n-1)+1):
                a+=sum(Counter(y)[d]*square(y,u)/denom(y) for y in partitions(n))
                cost=sum(Q((max(0,u-4*l)-max(0,u-4*(l+d))
                           -max(0,u-4*(l+1))+max(0,u-4*(l+d+1)))**2,d*u*u)
                         for l in range(n-d))
                if d==1: total=Q(0)
                total+=cost
                assert a==total and a<=Q(16*d,u*u)
                k+=1
                signed(u,n,d,a)
    print('marked dimensions',k)

@lru_cache(None)
def inversion(y):
    d=sum(y)//2
    assert sum(y)==2*d and d>0
    a=1
    f=Q(1)
    all_p=win=Q(0)
    for part,comp,c in splits(y):
        v=sum(part)
        if v>=d:
            continue
        z=c*(-1)**len(part)
        a+=z
        f+=Q(z*(d-v)**2,d*d)
        row=c*alpha(part,d)*square(comp,d-v)
        all_p+=row
        # A rational subannulus 3/50 < x_S <= 49/100 for the toy test
        if 50*v>6*d and 100*v<=98*d:
            win+=row
    assert f-a==all_p
    return a,f,all_p,win

def partition_test():
    ncase=hits=0
    for d in (7,10,12):
        for y in partitions(2*d):
            a,f,z,w=inversion(y)
            ncase+=1
            hits+=int(z!=0)
            signed(d,y,a,f,z,w)
    print('partition cases, nonzero difference',ncase,hits)

def prime_test(X):
    lim=2*X+3
    fac=list(range(lim))
    for p in range(2,isqrt(lim-1)+1):
        if fac[p]!=p: continue
        for i in range(p*p,lim,p):
            if fac[i]==i: fac[i]=p
    for h in (-2,2):
        tot=low=high=ap=an=pos=neg=0
        for n in range(X+1,2*X+1):
            if n+h!=fac[n+h] or n==fac[n]: continue
            a=n
            y=[]
            while a>1:
                p=fac[a]
                a//=p
                if a%p==0:
                    break
                y.append(2*((p**8).bit_length()-1))
            if a!=1: continue
            # distinct prime slots need not have distinct bit exponents
            assert y==sorted(y)
            s,f,z,w=inversion(tuple(y))
            tot+=1
            if len(y)==3:
                low+=1
                ap+=int(s>0)
                an+=int(s<0)
            if len(y)>=5:
                high+=1
                pos+=int(w>0)
                neg+=int(w<0)
            signed(n,h,s,f,z,w)
        assert high>0 and an>0
        print('h, composite rows, order 3 (+/-), >=5 (window +/-)',h,tot,low,ap,an,high,pos,neg)

if __name__=='__main__':
    assert __debug__
    cert()
    marked()
    partition_test()
    prime_test(2**18)
    print(sig.hexdigest())
