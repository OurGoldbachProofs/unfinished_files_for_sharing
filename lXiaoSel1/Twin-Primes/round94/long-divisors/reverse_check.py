"""LD27: exact local tests and finite rows. No estimate of a limit."""
from fractions import Fraction as F
from math import log, prod
from functools import lru_cache


def close(x,y):
    assert abs(x-y)<1.e-9*max(1.,abs(x),abs(y)),(x,y)


def local():
    checks=0
    for p in [2,3,5,7,29]:
        for z in map(F,("0","1/5","1/3","1/2","1")):
            Hp=(1-z)/(p-z)
            A=1-F(1,p)+(1-F(1,p))*Hp
            for w in map(F,("0","1/5","1/3","1/2","1")):
                # Condition on n mod p; averaged high valuations at n==0.
                actual=sum(((p-1)*Hp if n==0 else 1)*(1-w if not (n+2)%p else 1)
                           for n in range(p))/p
                if p>2:
                    g=1-F(1,p-1)+Hp
                    Z=A/g+(A-1)/g*w/(p-w)
                    assert actual==A-w/p==g*Z*(1-w/p)
                else:
                    Z=(1+(1-w)*Hp)/(2-w)
                    assert actual==(1+(1-w)*Hp)/2==Z*(1-w/p)
                if w==1:
                    assert Z==1
                checks+=1
    return checks


def divisors(n):
    out=[(1,1)]
    rad=1
    k=0
    p=2
    while p<=n:
        if not n%p:
            k+=1;rad*=p
            out += [(a*p,-s) for a,s in out]
            while not n%p:
                n//=p
        p+=1
        if p*p>n: p=n
        if n==1:break
    return k,rad,out


@lru_cache(None)
def row(n):
    k,rad,D=divisors(n)
    v=lambda d:log(d)/log(n)
    vals=[(s,v(d),v(n//d)) for d,s in D]
    xi=v(n//rad)
    for t in (0.1,3,50):
        K=sum(s*(n//d)**(-t/log(n)) for d,s in D)*(-1)**k
        M=sum(s*d**(-t/log(n)) for d,s in D)
        primes=[p for p,s in D if s<0 and divisors(p)[0]==1]
        close(M,prod(1-p**(-t/log(n)) for p in primes))
        close(K,M*(n//rad)**(-t/log(n)))
    C=lambda j:sum(s*(z**j if z else 0) for s,x,z in vals)
    left=[C(j) for j in (0,.32,.9,1)]
    assert all((-1)**(k-1)*x>=-1.e-10 for x in left)
    right=[]
    for j in (1,1.2,1.7,2):
        y=C(j)
        V=sum(s*x**j for s,x,z in vals)
        Vr=sum(s*(x+xi)**j for s,x,z in vals)
        E=abs(y)-2*C(1)-V
        if k>1:
            close(E,Vr-V)
            assert E<1.e-10 and V>-1.e-10 and y*(-1)**k>-1.e-10
        if j in (1,2) or n==rad:
            close(E,0.)
        right.append(y)
    return left,right,k>1 and n>rad


def parts():
    # The atom at log 1 is included; test the signs of both weight derivatives.
    vals=[F(3),F(-7),F(1),F(4),F(-1)]
    for W in ([i**j for i in range(5)] for j in (1,2)):
        for seq in (W,W[::-1]):
            assert sum(x*y for x,y in zip(vals,seq))==sum(
                sum(vals[:i+1])*(seq[i]-seq[i+1]) for i in range(4))


def test(h,X=1200):
    repeated=both=tot=0
    for n in range(X+1,2*X+1):
        left,_,r=row(n)
        _,right,s=row(n+h)
        repeated+=int(s);both+=int(s and r)
        for x,y in zip(left,right):
            for sigma in (1,-1):
                for tau in (1,-1):
                    close(4*max(0.,sigma*x)*max(0.,tau*y),
                          abs(x*y)+sigma*x*abs(y)+tau*y*abs(x)+sigma*tau*x*y)
                    tot+=1
    return repeated,both,tot


if __name__=="__main__":
    parts()
    print("Euler",local())
    for h in (-2,2):
        print(h,"repeated mixed primes / both / quadrants",test(h))
