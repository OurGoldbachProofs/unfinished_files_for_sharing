"""Exact R92s.5 identities over a splitting prime q.  Inverse phases serve
as complex conjugates. Counts of the rational equation and lift fibres
are ordinary integers; no asymptotic conclusion is inferred.
"""
from collections import Counter
from itertools import product
from math import gcd,lcm
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round91'/'sieve'))
from six_axes_check import prime,root


def test(p):
    m=p-1
    R=range(m)
    xi=root(p,m)
    G=[pow(xi,i,p) for i in R]
    log={v:i for i,v in enumerate(G)}
    divs=[d for d in range(1,m+1) if m%d==0]
    q=4*m*p+1
    while not prime(q):
        q+=4*m*p
    E=[pow(root(q,m),i,q) for i in R]
    counts=cases=0
    for a in divs:
        n=m//a
        D=[d for d in divs if n%d==0]
        for w0 in range(a):
            d=gcd(w0,a)
            N=m//d
            for e in range(1,6):
                if gcd(e,d)!=1: continue
                H=G[::N]
                Z=[[G[(e*t+z*N)%m] for z in range(d)] for t in range(N)]
                assert len(set(H))==d and all(len(set(z))==d for z in Z)
                assert max(Counter(x for z in Z for x in z).values())==gcd(e,m)
                nontrivial=0
                for t in range(N):
                    # Sum of fourth powers before either normalization.
                    r=gcd(t,n)
                    lhs=0
                    for w,j in product(range(w0,m,a),range(d)):
                        def B(sg):
                            return sum(E[sg*(-w*t*log[x-1]+j*log[x])%m] for x in Z[t] if x!=1)
                        lhs+=(B(1)*B(-1))**2
                    rhs=0
                    for x,y in product(H,repeat=2):
                        mult=Counter()
                        for z in Z[t]:
                            A=(x*z-1)*(y*z-1)%p
                            B0=(x*y*z-1)*(z-1)%p
                            if A*B0==0: continue
                            value=A*pow(B0,-1,p)%p
                            mult[value]+=1
                            if (log[value]*r)%n==0:
                                rhs+=E[-w0*t*log[value]%m]
                                nontrivial+=int(x!=1 and y!=1)
                        if x!=1 and y!=1:
                            assert all(k<=2 for k in mult.values())
                        else:
                            assert set(mult)<={1}
                    assert (lhs-n*d*rhs)%q==0
                    counts+=1
                assert nontrivial**2*n<=(2*e*len(D)*N*d**3)**2
                cases+=1
    print('p',p,'(3) classes',cases,'fibres',counts)
    # Direct and inverse mixed complete sums; one representative lift per x.
    total=0
    for D in (1,2,3,4,6):
        M=D*m
        L=lcm(4,M*p)
        q=L+1
        while not prime(q):
            q+=L
        s=next(x for x in range(1,q) if x*x%q==p)
        iz=pow(s,-1,q)
        z,w=root(q,M),root(q,p)
        E=[pow(z,j,q) for j in range(M)]
        W=[pow(w,j,q) for j in range(p)]
        gfun=[[iz*sum(E[D*i*j*sg%M]*W[sg*G[j]%p] for j in R)%q for i in R]
              for sg in (1,-1)]
        for K in range(M):
            g=gcd(D,2*K)
            e=D//g
            u=2*K//g
            d=gcd(u,m)
            N=m//d
            assert g*d==gcd(2*K,M) and gcd(e,d)==1
            l=(K+3)%M
            def base(x):
                return E[(K*x*x+l*x)%M]
            for j in divs:
                if d%j: continue
                for t in range(m//j):
                    Z=range(g*j)
                    V=[(t+(m//j)*v) for v in Z]
                    assert len({(u*v)%m for v in V})==1
                    assert len({(e*v)%m for v in V})==j
                    if len(V)>1:
                        first,step=[base(e*V[k]) for k in (0,1)]
                        assert all((base(e*V[(i+1)%len(V)])*first-base(e*V[i])*step)%q==0
                                   for i in Z)
            for h in range(M):
                def calc(inv):
                    if inv: return sum(E[(2*K*h*x)%M]*gfun[0][(x+h)%m]*gfun[1][x%m]
                                       for x in range(M))%q
                    return sum(E[(2*K*h*x)%M]*W[(G[(x+h)%m]-G[x%m])%p]
                               for x in range(M))%q
                a,b=calc(0),calc(1)
                if h%e:
                    assert a==b==0
                    continue
                v=h//e
                t=u*v%m
                expectedA=(D*s*gfun[0][t]*E[-D*t*log[G[h%m]-1]%M] if h%m else M*(t==0))
                expectedB=(D*m*iz*gfun[0][h%m]*E[-D*h*log[(1-G[t])%p]%M] if t else
                           D*m*m*pow(p,-1,q)*(h%m==0))
                assert a==expectedA%q and b==expectedB%q
                total+=1
        # Mean B_J(g;rho) by two independent Fourier expansions.
        for j in divs:
            J=range(0,m,m//j)
            left=right=0
            for rho,l1 in product(R,range(j)):
                val=1
                for sg in (1,-1):
                    val*=sum(E[sg*D*x*l1%M]*gfun[(1-sg)//2][(rho+x)%m] for x in J)
                left+=val**2
            for h,l1 in product(J,range(0,m,j)):
                val=1
                for sg in (1,-1):
                    r0=(1-sg)//2
                    val*=sum(E[sg*D*x*l1%M]*gfun[r0][x]*gfun[1-r0][(x+h)%m] for x in R)
                if h:
                    assert (val*p-m*m*int(l1!=0))%q==0
                right+=val
            assert (left*m-right*j**3)%q==0
    print('p',p,'direct/inverse spectra',total,'B means',5*len(divs))

if __name__=='__main__':
    assert __debug__
    for p in (5,7,11,13,17,19,23):
        test(p)
