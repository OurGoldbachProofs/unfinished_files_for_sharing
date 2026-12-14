"""Deterministic tests of thin §§1,3 and orders §§1-4; not asymptotic certificates.
PowerShell: py -3 -X utf8 -B thin_check.py. Uses standard library only.
"""
from collections import Counter
from itertools import product
from fractions import Fraction as Q
from math import gcd, log
from cmath import exp,pi
assert __debug__
G=lambda n,x:exp(2j*pi*(x%n)/n)
def close(a,b):
    assert abs(a-b)<1e-8*(1+abs(a)+abs(b)),(a,b)

def value(c,n):return sum(v*G(n,t) for t,v in c.items())

def cycles(p):
    m=p-1
    root=next(x for x in range(2,p) if len({pow(x,i,p) for i in range(m)})==m)
    z=[pow(root,i,p) for i in range(m)];lg={r:i for i,r in enumerate(z)}
    gg=[sum(G(p,u)*G(m,j*lg[u]) for u in lg)/p**.5 for j in range(m)]
    count1=count2=count3=0
    for a in range(2,m+1,2):
        if m%a: continue
        n=m//a
        for w0 in range(0,a,2):
            d=gcd(w0,a);N=m//d
            for T in {tuple(range(n)), tuple(range(0,n,2)),tuple(sorted({0,n//3,n-1}))}:
                R=len(T)
                lhs=rhs=0
                # Complete sum_j |A_j|^4; zero masks included in both versions.
                for u,t in product(range(N),T):
                    w=w0+a*t
                    for j in range(d):
                        A=sum(G(m,-w*u*lg[(z[v]-1)%p]+j*v) for v in range(u,m,N) if v)/d
                        lhs+=abs(A)**4
                lhs/=N*R
                for X,Y,V in product(range(0,m,N),range(0,m,N),range(m)):
                    vv=((V+X)%m,(V+Y)%m,(V+X+Y)%m,V)
                    if 0 in vv:continue
                    ff=[lg[(z[b]-1)%p] for b in vv]
                    f=ff[0]+ff[1]-ff[2]-ff[3]
                    rhs+=sum(G(m,-(w0+a*t)*V*f) for t in T)
                rhs/=m*d*d*R
                close(lhs,rhs)
                count1+=1
                # Compare the T Fourier fourth moment to the ordered expansion in (7).
                I=range(m);U={}
                sums=Counter()
                for t,j in product(T,T):sums[(t+j)%n]+=1
                for t in T:
                    w=w0+a*t
                    U[t]=[gg[w*x%m]*gg[w*y%m]*gg[w*(x+y)%m].conjugate()
                          for x,y in product(I,I)]
                lhs=sum(abs(sum(U[t][j]*G(n,b*t) for t in T))**4
                        for b in range(n) for j in range(m*m))/n
                rhs=0
                for t,r,s in product(T,repeat=3):
                    v=(r+s-t)%n
                    if v not in T: continue
                    F=[gg[(w0+a*t)*x%m]*gg[(w0+a*v)*x%m]*
                       (gg[(w0+a*r)*x%m]*gg[(w0+a*s)*x%m]).conjugate() for x in I]
                    rhs+=sum(F[x]*F[y]*F[(x+y)%m].conjugate() for x,y in product(I,I))
                    count2+=1
                close(lhs,rhs)
                for j in range(m*m):
                    assert max(abs(sum(U[t][j]*G(n,b*t) for t in T))**4 for b in range(n)) <= (
                       len(sums)*sum(abs(sum(U[t][j]*G(n,b*t) for t in T))**4
                                      for b in range(n))/n +1e-6)
                    count3+=1
    return count1,count2,count3

def energy():
    # CRT periodic points and primary recurrence for arbitrary test vectors.
    npoints=0
    for N in range(1,301):
        v=[Q((i*i+19*i+N+1)%13,13) for i in range(N)]
        # Direct row sum for the all-ones case.
        w=N;fac=[]
        for p in range(2,N+1):
            a=0
            while w%p==0:
                w//=p;a+=1
            if a:fac.append((p,a))
        lhs=sum(Q(gcd(N,x),N) for x in range(N))
        rhs=Q(1)
        for p,a in fac:rhs*=1+a*Q(p-1,p)
        assert lhs==rhs
        npoints+=N
        if len(fac)==1:
            p,a=fac[0];q=N//p
            b=sum(v[i]*v[j]*Q(gcd(N,i-j),N) for i,j in product(range(N),repeat=2))
            blocks=[v[r::p] for r in range(p)]
            lo=sum(x[i]*x[j]*Q(gcd(q,i-j),q) for x in blocks
                   for i,j in product(range(q),repeat=2))
            masks=list(map(sum,blocks))
            top=(sum(masks)**2-sum(t*t for t in masks))/N
            assert b==lo+top
    return npoints

def cutoff():
    # Check (4) zero-error envelope and the ranked increment cutoff.
    primes=[n for n in range(2,2000) if all(n%k for k in range(2,int(n**.5)+1))]
    tests=0
    for p in primes:
        for j in (4,7,12,16):
            z=p**(-1/j); A=1
            for a in range(1,31):
                A=max(A,z*A+z**a)
                assert abs(A-max((r+1)*z**r for r in range(a+1)))<1e-8
                tests+=1
    nmax=15000
    tau=[0]*(nmax+1)
    for i in range(1,nmax+1):
        for j in range(i,nmax+1,i):tau[j]+=1
    best=1;m=1
    increments=sorted(((log(1+1/j)/log(p),p,j) for p in primes for j in range(1,22)),reverse=True)
    it=iter(increments);z,p,j=next(it)
    for r in range(1,nmax+1):
        best=max(best,tau[r])
        while m*p<=r:
            m*=p;z,p,j=next(it)
        assert best <= (r/m)**z*tau[m]+1e-8 <=2*best+2e-8
    return tests,best,m,tau[m]

if __name__=='__main__':
    print("thin",[(p,cycles(p)) for p in [3,5,7,11,13,17,19]])
    print("orders",energy(),cutoff())
