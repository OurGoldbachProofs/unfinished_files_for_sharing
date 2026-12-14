"""R92s.2. Finite (2)--(7) identities and ramification checks.
The p-uniform Hasse--Weil estimate is not inferred from examples.
"""
from pathlib import Path
import sys
from collections import Counter
from itertools import product
from math import gcd,lcm

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round91'/'sieve'))
from six_axes_check import root,prime

def powers(p):
    m=p-1
    q=p*m+1
    while not prime(q):
        q+=m*p
    z,w=root(q,m),root(q,p)
    xi=root(p,m)
    W=[pow(w,i,q) for i in range(p)]
    E=[pow(z,i,q) for i in range(m)]
    R=range(m)
    K=range(1,p)
    T=range(2,p)
    v=[pow(xi,i,p) for i in R]
    log={x:i for i,x in enumerate(v)}
    log1={i:log[(1-i)%p] for i in T}
    def gauss(sg):
        return [sum(E[sg*i*j%m]*W[sg*v[j]%p] for j in R)%q for i in R]
    A,B=gauss(1),gauss(-1)
    assert [a*b%q for a,b in zip(A,B)]==[1]+[p]*(m-1)
    def jac(x,y):
        return sum(E[(x*log[t]+y*log1[t])%m] for t in T)%q
    for x,y in product(R,repeat=2):
        j=jac(x,y)
        if (x+y)%m:
            assert (j*p-A[x]*A[y]*B[(x+y)%m])%q==0
        elif x:
            assert (j+E[x*(m//2)%m])%q==0
        else:
            assert j==m-1
    count=blocks=0
    for s in range(3,min(p,11)):
        for a in range(1,s//2+1):
            for c in range(a+1,s//2+1):
                b,d=s-a,s-c
                h=gcd(a,b,c,d)
                i,j,k,l=(r//h for r in [a,b,c,d])
                n=i+j
                assert gcd(gcd(i,j),k*l)==gcd(gcd(k,l),i*j)==1
                assert lcm(i,j)!=lcm(k,l)
                u=sum(gcd(x,y) for x in [i,j] for y in [k,l])
                assert 4<=u<=2*n
                def powers_on_curve(a,b):
                    return [(a*log[x]+b*log1[x])%m for x in T]
                F,J=powers_on_curve(i,j),powers_on_curve(k,l)
                pts=Counter((x-y)%m for x,y in product(F,J))
                critical=(F[(i*pow(n,-1,p)%p)-2]-J[(k*pow(n,-1,p)%p)-2])%m
                for j0 in R:
                    # Tame Riemann--Hurwitz (the branch collision reduces the defect by 2).
                    genus2=2-2*n*n+(n*n-u)+(n*n-n)+(2*n-2*int(j0==critical))
                    assert 0<=genus2<=n+2 and genus2%2==0
                    assert (abs(pts[j0]-p-1)-(3*n+2))<=0 or (
                        abs(pts[j0]-p-1)-(3*n+2))**2<=genus2*genus2*p
                # Independently count the sum-zero part including z=-1.
                L=Counter((a*log[x]+b*log[y]-c*log[(x+y-1)%p])%m
                          for x,y in product(K,repeat=2) if (x+y-1)%p)
                minus=Counter((s*x+(b-c)*(m//2))%m for x in R)
                V=[A[a*x%m]*A[b*x%m]*B[c*x%m]*B[d*x%m]%q for x in R]
                transforms=[sum(E[-t*x%m]*V[x] for x in R)%q for t in R]
                for t in R:
                    lifts=[x for x in R if (h*x-t)%m==0]
                    assert L[t]==minus[t]+sum(pts[x] for x in lifts)
                    assert transforms[t]==m*(p*L[t]-len(lifts)*m*m)%q
                    count+=1
                for g in range(1,m+1):
                    if m%g:
                        continue
                    H=range(0,m,g)
                    Vbar=[B[a*x%m]*B[b*x%m]*A[c*x%m]*A[d*x%m]%q for x in R]
                    l1=sum(V[x]*V[y]*Vbar[(x+y)%m] for x,y in product(H,repeat=2))%q
                    l2=0
                    for t in range(m//g):
                        vf=sum(E[-t*x%m]*V[x] for x in H)%q
                        assert (vf*g-sum(transforms[t+r*(m//g)] for r in range(g)))%q==0
                        l2+=vf*vf*sum(E[t*x%m]*Vbar[x] for x in H)
                    assert l1*len(H)%q==l2%q
                    blocks+=1
    print(p,q,'Jacobi',m*m,'curves/freqs',count,'subgroups',blocks)

if __name__=='__main__':
    assert __debug__
    for p in (5,7,11,13,17,19,23,29,31):
        powers(p)
