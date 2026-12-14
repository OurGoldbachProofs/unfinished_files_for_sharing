"""Finite algebraic diagnostics, not a test of uniform analytic estimates."""
from math import prod, gcd, factorial
from fractions import Fraction as F
from itertools import product

def table(N):
    ds=[[] for _ in range(N+1)]
    mu=[0]*(N+1)
    mu[1]=1
    w=[0]*(N+1)
    var=[F(0)]*(N+1)
    f=[F(0)]*(N+1)
    for d in range(1,N+1):
        ds[d].append(d)
        if d>1:
            p=ds[d][1]
            w[d]=w[d//p]+p.bit_length()
        for m in range(2*d,N+1,d):
            ds[m].append(d)
            mu[m]-=mu[d]
    for n in range(1,N+1):
        f[n]=sum(F(mu[d],2**w[n//d]) for d in ds[n])
        var[n]=sum(F(mu[d],2**w[n//d])*(-w[n//d]) for d in ds[n])
        ps=[d for d in ds[n] if len(ds[d])==2]
        sx=sum(w[p] for p in ps)
        assert f[n]==prod(F(1,2**w[p])-1 for p in ps)/F(2**(w[n]-sx))
        derivative=-(w[n]-sx)+sum(F(w[p],2**w[p]-1) for p in ps)
        assert var[n]==derivative*f[n]
        # contribution with one omitted prime weighted by its exponential.
        pp=sum(F(1,2**w[p])*prod(1-F(1,2**w[q]) for q in ps if q!=p)
               for p in ps)
        assert 0<=pp<=1
    return f,var

def main():
    f,d=table(3600)
    count=0
    for m,n in product(range(1,61),repeat=2):
        if gcd(m,n)!=1:continue
        assert f[m*n]==f[m]*f[n] and d[m*n]==d[m]*f[n]+f[m]*d[n]
        count+=1
    print("multiplicative pairs & derivatives",count)
    for j in range(5,105):
        delta=F(1,j)
        eta=delta/5
        assert delta>2*eta and delta>eta>0
        for i in range(1,21):
            # [0,1]^2 intersection with x+y>1+delta
            b=F(i,20)
            assert b+max(delta,1+delta-b)>=1+delta
            if b<delta: assert 1+delta-b>1
    print("slope checks",2000)
    # c^2 times int_{x+y<=1}exp(-cx-cy)=1-(1+c)e^-c
    for n in range(26):
        sq=sum((-1)**n*F(1,factorial(n+2)) for i in range(n+1))
        rhs=(-1)**(n+1)*(F(1,factorial(n+2))-F(1,factorial(n+1)))
        assert sq==rhs
    # rational alternating bounds on c=1 gate
    lo=sum((-F(1,2))**n/factorial(n) for n in range(14))
    hi=lo+F(1,2)**14/factorial(14)
    assert F(393469,10**6)<1-hi<1-lo<F(393470,10**6)
    print("diagonal terms",26,"one-sided gate",float(1-hi),float(1-lo))

if __name__=='__main__':
    assert __debug__
    main()
