"""Finite identities only. Signs are checked on rational surrogates."""
from fractions import Fraction as F
from math import prod

def line():
    ct=0
    for j in range(1,15):
        for i in range(j+1):
            x=F(i,j)
            for k in range(2,15):
                # coefficient multiplied by (-1)^k k!
                a=k*(k-1)*((1-x)*(1-x)**(k-1)/(k-1)-(1-x)**k/k)
                b=k*(k-1)*((1-x**k)/k-x*(1-x**(k-1))/(k-1))-k*(1-x)
                assert a==(1-x)**k and b==x**k-1
                ct+=1
    print("kernel coefficients",ct)

def mixed(X=2400):
    n=2*X+2
    ds=[[] for _ in range(n+1)]
    mu=[0]*(n+1)
    mu[1]=1
    w=[0]*(n+1)
    for p in range(1,n+1):
        ds[p].append(p)
        if p>1:w[p]=w[p//ds[p][1]]+ds[p][1].bit_length()
        for t in range(2*p,n+1,p):
            ds[t].append(p)
            mu[t]-=mu[p]
    J=[0]*(n+1)
    for t in range(X-1,n+1):
        ps=[v for v in ds[t] if len(ds[v])==2]
        # common integral scaling T=2**w[t] for each row
        j=sum(mu[d]*2**w[d] for d in ds[t])
        m=sum(mu[d]*2**w[t//d] for d in ds[t])
        assert j==prod(1-2**w[p] for p in ps)
        assert 2**(w[t]-sum(w[p] for p in ps))*abs(j)==m
        if len(ps)>1:J[t]=j
    for h in (-2,2):
        pairs=[(J[t],J[t+h]) for t in range(X+1,2*X+1)]
        squares=[sum(abs(x*y) for x,y in pairs), sum(x*abs(y) for x,y in pairs),
                 sum(abs(x)*y for x,y in pairs),sum(x*y for x,y in pairs)]
        counts=[]
        for a in (-1,1):
            for b in (-1,1):
                lhs=sum(max(a*x,0)*max(b*y,0) for x,y in pairs)
                assert lhs*4==sum(v*y for v,y in zip((1,a,b,a*b),squares))
                counts.append(sum(a*x>0 and b*y>0 for x,y in pairs))
        print("h and quadrant row counts --,-+,+-,++",h,*counts)

if __name__=="__main__":
    assert __debug__
    line()
    mixed()
