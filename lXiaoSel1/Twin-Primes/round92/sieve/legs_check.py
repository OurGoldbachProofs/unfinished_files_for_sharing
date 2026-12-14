"""R92s.4. Exact finite checks of the lifted reduction and coset transport.
The final exponent and the cited upper bounds are not tested by examples.
"""
from collections import Counter,defaultdict
from itertools import product
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round91'/'sieve'))
from six_axes_check import prime,root


def check(p,D):
    m=p-1
    M=D*m
    R=range(m)
    V=range(M)
    xi=root(p,m)
    X=[pow(xi,i,p) for i in range(M)]
    q=M*p+1
    while not prime(q):
        q+=M*p
    z,w=root(q,M),root(q,p)
    E=[pow(z,i,q) for i in V]
    W=[pow(w,i,q) for i in range(p)]
    def S(K,l,sign):
        return sum(E[(sign*(K*v*v+l*v))%M]*W[sign*X[v]%p] for v in V)%q
    deals=maps=0
    for K in V:
        lhs=sum((S(K,l,1)*S(K,l,-1))**3 for l in V)
        g=gcd(D,2*K)
        e=D//g
        u=(2*K)//g
        rhs=negative=0
        for v,r in product(R,repeat=2):
            h,k=v*e,r*e
            a,b,c=(X[h]-1,X[k]-1,X[-h-k if h+k<M else (-h-k)%m]-1)
            diag=0
            for x,y in product(R,repeat=2):
                phase=E[D*u*(v*(x+h)+r*(y+h+k))%M]
                diag+=phase
                F=(a*X[x]+b*X[y]+c)%p
                rhs+=phase*(p*(F==0)-1)
            assert (diag-(u*v%m==u*r%m==0)*m*m)%q==0
            negative+=diag
        assert (negative-m*m*gcd(u,m)**2)%q==0
        assert (lhs-rhs*(D**4)*m*(g**2))%q==0
    for R0 in range(1,m+1):
        if m%R0:
            continue
        L=lcm(R0,D)
        for t0 in range(L):
            g=gcd(D,2*t0)
            a=gcd(2*L//g,m)
            w0=2*t0//g
            dist=Counter((2*k//g)%m for k in range(t0,M,L))
            assert set(dist)==set(range(w0%a,m,a)) and len(set(dist.values()))==1
            assert gcd(w0,a)<=2*D*gcd(t0,R0)
            deals+=1
        for u in R:
            for t0 in range(R0):
                images=defaultdict(set)
                inverse=defaultdict(set)
                fibres=defaultdict(set)
                for t in range(t0,m,R0):
                    for K in range(u*t%m,M,m):
                        assert gcd(K,R0)<=gcd(u,m)*gcd(t0,R0)
                        r=gcd(2*K,M)
                        N=M//r
                        if N==1:
                            continue
                        R1=R0//gcd(R0,r)
                        assert N%R1==0
                        s=2*K//r
                        v=pow(s,-1,N)
                        images[r].add((s%R1,v%R1))
                        for v1 in {v,v+N,v-N}:
                            K1=-s*(v1*D)**2%(2*r*M)
                            assert (K1+D*D*v)%N==0
                            assert gcd(K1,R1)<=D*D
                            inverse[r].add(K1%R1)
                            fibres[r,K1].add(t)
                        maps+=1
                assert all(len(a)==1 for a in images.values())
                assert all(len(a)==1 for a in inverse.values())
                assert all(len(a)<=2*D*D*gcd(u,m) for a in fibres.values())
    print(p,D,'q',q,'moments',M,'direct',deals,'inverse',maps)

if __name__=='__main__':
    assert __debug__
    for p in (5,7,11,13,17,19):
        for D in (1,2,3,4,6):
            check(p,D)
