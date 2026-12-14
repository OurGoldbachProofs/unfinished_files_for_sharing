"""R92s.3. Exact roots and inverse roots in a split finite field.
Unnormalized Gauss sums: the omitted real scale is the same in each test.
Numerical coverage does not test any assertion about arbitrarily large p.
"""
from collections import Counter
from functools import lru_cache
from itertools import product
from math import gcd
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round91'/'sieve'))
from six_axes_check import prime,root


def test(p):
    m=p-1
    q=2*m*p+1
    while not prime(q):
        q+=2*m*p
    z,w,xi=root(q,2*m),root(q,p),root(p,m)
    R=range(m)
    V=[pow(xi,x,p) for x in R]
    e=[pow(z,x,q) for x in range(2*m)]
    E=e[::2]
    W=[pow(w,x,q) for x in range(p)]
    G=[[sum(W[sg*V[t]%p]*E[sg*t*x%m] for t in R)%q for x in R] for sg in [1,-1]]
    divisors=[i for i in range(1,m+1) if m%i==0]
    D={i:range(0,m,i) for i in divisors}
    def fourth(F,J):
        return sum((sum(E[-x*t%m]*F[0][x] for x in J)*
                    sum(E[x*t%m]*F[1][x] for x in J))**2
                   for t in range(len(J)))%q
    def mixed(u,v,x,sg):
        a,b=G[sg],G[1-sg]
        return a[x]*a[(x+u+v)%m]*b[(x+u)%m]*b[(x+v)%m]%q
    # §1: doubled modulus and flat support, including k odd.
    for k in R:
        for l in R:
            A=[sum(e[sg*(k*x*x+2*l*x-2*y*x)%(2*m)] for x in R)
               for y in R for sg in (1,-1)]
            g=gcd(k,m)
            assert [(A[i]*A[i+1])%q for i in range(0,len(A),2)]==[
                (g*m)%q if (l-y+k*(m//g)//2)%g==0 else 0 for y in R]
            for x,y in product(R,repeat=2):
                assert (k*((2*x+y)**2+y*y-2*x*x)+2*l*(x+y)-2*(k*(x+y)**2+l*(x+y)))%(2*m)==0
    # §2: all pairs of subgroups and all compatible origins.
    @lru_cache(None)
    def B(f,u,v,t):
        J=D[f]
        T=[[mixed(u,v,x,s) for x in R] for s in range(2)]
        Y=[[T[s][(x+t)%m] for x in R] for s in range(2)]
        a=fourth(Y,J)
        if p<=13 or t==0 and u<=2:
            b=sum(Y[0][x]*Y[1][(x+h)%m]*Y[1][(x+k)%m]*Y[0][(x+h+k)%m]
                  for x,h,k in product(J,repeat=3))
            assert (a-b*len(J))%q==0
        return a*pow(len(J),-4,q)%q
    def pair(d,i,f):
        return sum(B(f,u,v,t%f) for u,v,t in product(D[i],D[i],D[d]))*pow(len(D[i]),-2,q)%q
    count=shifts=0
    for d,i,f in product(divisors,repeat=3):
        if i%d==f%d==0:
            assert pair(d,i,f)==pair(d,f,i)
            count+=1
    # §3: exact fourth moment in t, Fourier convolution in x, orbit and r.
    for a0 in divisors:
        for z0 in range(a0):
            a=gcd(2*a0,m)
            n=m//a
            d=gcd(2*z0,a)
            b=a//d
            H=D[d*n]
            tset=range(n)
            val=[(2*z0+a*t)%m for t in tset]
            assert sorted(val)==sorted(set(2*k%m for k in range(z0,m,a0)))
            for w0 in val:
                assert gcd(w0,m)==d*gcd(w0//d,n)
                assert sorted(set((w0*n*x)%m for x in R))==list(H)
                for x in R:
                    r=gcd(x,n)
                    assert sorted(a*x*h%m for h in tset)==sorted(list(D[a*r])*r)
            norm=0
            for x,y in product(R,repeat=2):
                f=[[G[s][w0*x%m]*G[s][w0*y%m]*G[1-s][w0*(x+y)%m]%q for w0 in val]
                     for s in (0,1)]
                norm+=sum((sum(f[0][t]*E[a*t*l%m] for t in tset)*
                           sum(f[1][t]*E[-a*t*l%m] for t in tset))**2 for l in tset)
            rhs=0
            for t,h,k in product(tset,repeat=3):
                P=[[mixed(a*h*x,a*k*x,val[t]*x%m,s) for x in R] for s in (0,1)]
                term=sum(P[0][x]*P[0][y]*P[1][(x+y)%m] for x,y in product(R,repeat=2))
                if h==1:
                    assert (term*m-sum(sum(E[-x*l%m]*P[0][x] for x in R)**2*
                                       sum(E[x*l%m]*P[1][x] for x in R) for l in R))%q==0
                rhs+=term
            assert (norm-rhs*n)%q==0
            shifts+=1
    print(p,q,'lifts',m*m,'interchange',count,'U2',B.cache_info().currsize,'cosets',shifts)

if __name__=='__main__':
    assert __debug__
    for p in (5,7,11,13,17,19):
        test(p)
