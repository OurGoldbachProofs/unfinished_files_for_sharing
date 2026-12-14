"""R91s. Exact modular checks of (4), the two lifts, and the six affine faces.
No p-uniform saving follows from finite examples.
Run py -3 -B six_axes_check.py. Only standard library.
"""
from math import gcd, isqrt
from fractions import Fraction as F
from itertools import product
from collections import Counter


def prime(p):
    return p>=2 and all(p % d for d in range(2,isqrt(p)+1))


def root(q,n):
    assert (q-1)%n==0
    for s in range(2,q):
        y=pow(s,(q-1)//n,q)
        if len({pow(y,j,q) for j in range(n)})==n:
            return y
    raise AssertionError((q,n))


def test(p):
    m=p-1
    R=range(m)
    K=range(1,p)
    q=p*m+1
    while not prime(q):
        q+=p*m
    xi=root(p,m)
    u,e=root(q,m),root(q,p)
    log={pow(xi,j,p):j for j in R}
    inv=[0]+[pow(j,-1,p) for j in K]
    def e0(t):
        return pow(u,t%m,q)
    def e1(t):
        return pow(e,t%p,q)
    def tr(a,sg):
        return {v:sum(x*e0(sg*i*log[v]) for i,x in enumerate(a))%q for v in K}
    g=[sum(e1(v)*e0(i*log[v]) for v in K)%q for i in R]
    def T(a,b,c):
        return sum(g[(i-j)%m]*a[i]*b[j]*c[(i+j)%m] for i,j in product(R,repeat=2))%q
    def lifted(a,b,c,sg):
        d={t: ((a[t//2]+a[(t+m)//2])*pow(2,-1,q)%q,
               (a[t//2]-a[(t+m)//2])*pow(2,-1,q)*e0(-(t//2))%q)
           for t in range(0,m,2)}
        for j,x in enumerate(a):
            v,w=d[(2*j)%m]
            assert (v+w*e0(j)-x)%q==0
        return sum(g[(sg*(s-2*j))%m]*d[(2*(s-j))%m][l]*e0(l*(s-j))*c[s]*b[j]
                   for l,s,j in product(range(2),R,R))%q
    S={t:(r,s) for r in (1,xi) for s in K if s<=m//2 for t in [(r*s*s)%p]}
    assert len(S)==m
    for act in [[(z*z%p,z) for z in K]]+[
        [(inv[s],r*s%p) for s in K if s<=m//2] for r in (1,xi)]:
        assert max(Counter(a for a,b in act).values())<=2
        for x in range(p):
            assert max(Counter((a*x+b)%p for a,b in act).values())<=2
    samples=0
    for j in range(5):
        a=[(t*t+3*t+j+1)%13 for t in R]
        b=[(t**3+7*t+3*j+1)%17 for t in R]
        c=[(t*t+5*t+j+2)%11 for t in R]
        if j==4:
            c=[int(t==m//2) for t in R]
        w=T(a,b,c)
        assert lifted(a,b,c,1)==lifted(b,a,c,-1)==w
        A,B,C=tr(a,1),tr(b,-1),tr(c,-1)
        direct=sum(C[z]*A[z*z*t%p]*B[t]*e1(z*t) for z,t in product(K,repeat=2))
        assert direct%q==m*w%q
        for t,(r,s) in S.items():
            left=sum(A[z*z*t%p]*C[z]*e1(z*t) for z in K)
            right=sum(A[r*v*v%p]*C[v*inv[s]%p]*e1(r*s*v) for v in K)
            assert left%q==right%q
            left=sum(B[t*inv[z]**2%p]*C[z]*e1(t*inv[z]) for z in K)
            right=sum(B[r*v*v%p]*C[s*inv[v]%p]*e1(r*s*v) for v in K)
            assert left%q==right%q
            samples+=2
    chirps=0
    for k in R:
        a=[sum(e0(k*r*r-i*r) for r in R)*pow(m,-1,q)%q for i in R]
        b=[sum(e0(k*r*r+i*r) for r in R)*pow(m,-1,q)%q for i in R]
        c=[sum(e0(-2*k*r*r+i*r) for r in R)*pow(m,-1,q)%q for i in R]
        assert T(a,b,c)==sum(e0(2*k*r*r)*e1(pow(xi,r,p)) for r in R)%q
        for d in (k,-2*k):
            h=gcd(2*d,m)
            assert sum(1 for v in R if (2*d*v)%m==0)==h
        chirps+=1
    print('p,q,doubled slices,chirps:',p,q,samples,chirps)


def clipping():
    # m=16, U supported on the annihilator of H sends 1_H to itself.
    # Choose both multipliers active, with the inequality 1/4 attained.
    m=16
    H={0,4,8,12}
    assert {j for j in range(m) if all((i*j)%m==0 for i in H)}==H
    assert len(H)**2==m
    q=F(1,4)
    y=[q if i in H else 0 for i in range(m)]
    a=[2*x for x in y]
    d=[x/2 for x in y]
    e=d.copy()
    assert sum(x*x for x in a)==1
    assert [x+v+w for x,v,w in zip(y,d,e)]==a
    assert q*(sum(d)+sum(e))==F(1,4)
    print('two active clipping prices:',len(H),q*(sum(d)+sum(e)))


if __name__=='__main__':
    assert __debug__
    for p in (3,5,7,11,13,17,19,23,29,31,37,41,43):
        test(p)
    clipping()
