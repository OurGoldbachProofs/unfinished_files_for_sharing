"""R91s.3. Exact finite diagnostics for the tapers, weighted incidence,
(10) and exponent arithmetic. Only standard library, no asymptotic inference.
Run py -3 -B spectral_check.py.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd
from six_axes_check import root, prime


def calc(p):
    m=p-1
    G=range(1,p)
    R=range(m)
    xi=root(p,m)
    ex={pow(xi,j,p):j for j in R}
    inv=[0]+[pow(j,-1,p) for j in G]
    q=m*p+1
    while not prime(q):q+=m*p
    z,w=root(q,m),root(q,p)
    c=lambda i,x:pow(z,i*ex[x%p]%m,q)
    def hat(f):
        return [0]+[sum(f[j]*c(-j,x) for j in R)*pow(m,-1,q)%q for x in G]
    counts=Counter()
    S={0,1,3%m}
    n=len(S)
    def ss(r,t):
        U={0}
        for e in [1]*r+[-1]*t:
            U={(x+e*y)%m for x in U for y in S}
        return U
    def taper(b,u,a,r,t):
        U={a*k%m for k in ss(r+1,t)}
        W=[sum((b*k-u+a*s)%m in U for s in S) for k in R]
        T={a*k%m for k in ss(r,t)}
        assert all(0<=W[k]<=n and ((b*k-u)%m not in T or W[k]==n) for k in R)
        return W
    for b,u,a,r,t in [(1,1,1,1,0),(1,-1,2,1,1),(2,0,1,1,0),(1,2,3,0,2),(2,3,1,0,0)]:
        H=taper(b,u,a,r,t)
        J=taper(b,2*u,a,2*r+2,2*t+2)
        assert all(not H[x]*H[y] or J[(x+y)%m]==n for x,y in product(R,repeat=2))
        # Test the formula before taking absolute values in (5), including
        # both orientations and a phase in f.
        for e in [1,2]:
            f=[v**e*c(i,xi) for i,v in enumerate(H)]
            v,U=hat(f),hat(J)
            for x,y in product(G,repeat=2):
                sm=sum(U[inv[h]]*v[h*x%p]*v[h*y%p] for h in G)
                assert (n*v[x]*v[y]-sm)%q==0
                counts["taper"]+=1
    # Verify weighted collinearity substitution including all zero differences.
    if p<=7:
        a,b,c1,d,e,f=([0]+[(i*i+k*i+k+1)%7 for i in G] for k in range(6))
        left=right=0
        for x,y,x1,y1,u,v in product(G,repeat=6):
            if ((x-1)*(y-1)-(x1-1)*(y1-1))%p==0:
                left+=a[u]*b[v]*c1[u*x%p]*d[v*y1%p]*e[u*x1%p]*f[v*y%p]
            if ((x-u)*(y1-v)-(x1-u)*(y-v))%p==0:
                right+=a[u]*b[v]*c1[x]*d[y]*e[x1]*f[y1]
            counts["collinear"]+=1
        assert left==right>0
    # Arbitrary nonsymmetric weights, not a subgroup test. g0=sqrt(p) g;
    # bar is implemented by replacing both roots of unity with inverses.
    g,gbar=([sum(pow(w,sg*x,q)*c(sg*i,x) for x in G)%q for i in R] for sg in [1,-1])
    for z0 in range(2):
        u,v,W=([((j+k)*(j+1+z0)+k)%7 for j in R] for k in [1,2,3])
        U,V,C=hat([x*x for x in u]),hat([x*x for x in v]),hat(W)
        left=0
        for d in range(1,m):
            M=[g[x]*gbar[(x+d)%m]%q for x in R]
            Mc=[gbar[x]*g[(x+d)%m]%q for x in R]
            B=[[sum(M[(i-j)%m]*v[j]**2*Mc[(k-j)%m] for j in R)%q
                for k in R] for i in R]
            left+=W[d]*sum(u[i]**2*u[k]**2*B[i][k]*B[k][i] for i,k in product(R,repeat=2))
        right=0
        Csum=sum(C)
        for x,a,b in product(G,repeat=3):
            P=U[inv[x]]*V[a]*U[b*inv[a]%p]*V[x*inv[b]%p]%q
            for t in G:
                R0=(x*t-1)*(a*t-1)%p
                R1=(t-1)*(b*t-1)%p
                if R0 and R1:
                    right+=P*(m*C[R1*inv[R0]%p]-Csum)
                    counts["trace"]+=1
        assert (left-right*m**4*p**2)%q==0, (p,z0,left%q,right%q)
    # Cover both types of slant blocks, including nonunit maps.
    for A,B in product([1,2,3,4],repeat=2):
        D=max(2,gcd(A,m),gcd(B,m),gcd(A+B,m),F(len(ss(1,1)),n))
        for side in [0,1]:
            L=A if side==0 else 1
            covered=set()
            shifts=[]
            for v in R:
                U={(v+L*x)%m for x in S}
                if covered.isdisjoint(U):
                    covered.update(U)
                    shifts.append(v)
            for t in R:
                assert any((t-v)%m in {L*x%m for x in ss(1,1)} for v in shifts)
                cnt=sum((t+(1 if side else -1)*v)%m in {L*x%m for x in ss(2,1)} for v in shifts)
                assert cnt<=D**(4 if side else 5)
            counts["packing"]+=1
    print(p,q,dict(counts))


def loss():
    k=F(1,100000)
    for r in [2,3]:
        assert 5+12*(1-F(1,r))+F(75,2*r)+F(9,2)<36
    assert F(5,2)-11*k+11*k==F(5,2)
    assert (16+8*160+F(21,32)+1)*k<F(1,64)
    assert (F(5,2)-11*k)/5-16*k>F(1,3)
    assert 15*F(1,1000)+F(1,5)-F(1,4)<0
    assert 15*F(1,1000)+F(1,16)-F(3,32)<0
    print('explicit gap before logs:',F(1,64)-(16+8*160+F(21,32)+1)*k)


if __name__=='__main__':
    assert __debug__
    for p in [3,5,7,11,13,17,19,23,29]:calc(p)
    loss()
