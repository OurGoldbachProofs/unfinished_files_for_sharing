"""R92s. Finite checks of (3),(5)-(8) before the asymptotic estimates.
Roots of unity and their inverses are reduced together in a finite field.
Run py -3 -B progressions_check.py; deterministic, standard library only.
"""
from pathlib import Path
import sys
from collections import Counter
from itertools import product
from math import gcd

sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round91'/'sieve'))
from six_axes_check import root,prime


def test(p):
    m=p-1
    q=p*m+1
    while not prime(q):
        q+=m*p
    z,w=root(q,m),root(q,p)
    xi=root(p,m)
    R=range(m)
    E=[pow(z,i,q) for i in R]
    W=[pow(w,i,q) for i in range(p)]
    v=[pow(xi,i,p) for i in R]
    log={x:i for i,x in enumerate(v)}
    P=[(i,log[(1-x)%p]) for i,x in enumerate(v) if i]
    def sub(a,b):
        return ((a[0]-b[0])%m,(a[1]-b[1])%m)
    def wedge(a,b):
        return (a[0]*b[1]-a[1]*b[0])%m
    def at(a,b):
        return (a[0]*b[0]+a[1]*b[1])%m
    assert len(P)==m-1
    assert len({sub(a,b) for a,b in product(P,repeat=2) if a!=b})==(m-1)*(m-2)
    G=Counter()
    N=Counter()
    lattice=0
    for x,y,s in product(P,repeat=3):
        U,V=sub(x,s),sub(y,s)
        if x!=s:
            G[wedge(U,V)]+=1
        # Include the origin and both coefficient axes in the short box.
        # Use nearest signed representatives (both signs if tied, for shortest).
        ker=[(i,j) for i,j in product(R,repeat=2)
             if (i*U[0]+j*V[0])%m==(i*U[1]+j*V[1])%m==0]
        N.update(ker)
        if x==s:
            continue
        J,r=divmod(m*m,len(ker))
        assert not r and J*gcd(*U,m)>=m
        D=min([m]+[max(min(i,m-i),min(j,m-j)) for i,j in ker if i or j])
        for i,j in ker:
            assert gcd(j,m)*wedge(U,V)%m==0
        for L in {m,m//2,m//3+1}:
            count=sum((int(i<L)+int(m-i<L))*(int(j<L)+int(m-j<L))
                      for i,j in ker)-1
            assert 0<=count*D*J<=12*L*L*D+3*L*J
            lattice+=1
    assert N[0,0]==len(P)**3
    vectors=list(product(R,repeat=2))
    directions={u:[at(x,u) for x in P] for u in vectors}
    P_hat={u:sum(E[i] for i in I)%q for u,I in directions.items()}
    def hat(r,u):
        return P_hat[r*u[0]%m,r*u[1]%m]
    for i,j in vectors:
        assert sum(hat(i,u)*hat(j,u)*hat(-i-j,u) for u in vectors)%q==m*m*N[i,j]%q
    for L in range(1,m+1):
        F=[sum(E[i*t%m] for t in range(L))*sum(E[-i*t%m] for t in range(L))%q
           for i in R]
        val=0
        for I in directions.values():
            B={i:sum(F[(x-i)%m] for x in I)-L*len(P) for i in set(I)}
            mult=Counter(I)
            val+=sum(t*t*mult[y] for y,t in B.items())
        box=[i for i in range(1-L,L) if i]
        expected=m*m*sum((L-abs(i))*(L-abs(j))*N[i%m,j%m] for i,j in product(box,repeat=2))
        assert (val-expected)%q==0
    Dmat=[[wedge(x,y) for y in P] for x in P]
    for k in R:
        A=[[E[(-2*k*d)%m] for d in row] for row in Dmat]
        tr3=sum(A[i][j]*A[j][h]*A[h][i] for i,j,h in product(range(len(P)),repeat=3))%q
        val=sum(E[2*k*d%m]*n for d,n in G.items())%q
        assert (tr3-len(P)**2-val)%q==0
        goal=m*(p*(m*m+3*m*(m-1)+val)-m*m*gcd(2*k,m)**2)%q
        for c in (1,xi):
            def moment(ell,sg):
                return sum(E[sg*(k*i*i+ell*i)%m]*W[sg*c*v[i]%p] for i in R)%q
            assert goal==sum((moment(l,1)*moment(l,-1))**3 for l in R)%q
    print(p,q,'relations',m*m,'lattice',lattice,'Peaks',m,'tables',2*m)


if __name__=='__main__':
    assert __debug__
    for p in (5,7,11,13,17,19,23):
        test(p)
