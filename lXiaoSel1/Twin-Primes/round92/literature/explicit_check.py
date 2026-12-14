"""Finite path/sign/rank checks for explicit.md. Standard library; not a proof of cohomological vanishing."""
from itertools import product
from math import isqrt
from fractions import Fraction as F

def rank(rows,n):
    a=[[F(z) for z in r] for r in rows]; i=0
    for j in range(n):
        s=next((k for k in range(i,len(a)) if a[k][j]),None)
        if s is None: continue
        a[i],a[s]=a[s],a[i]
        for k in range(i+1,len(a)):
            q=a[k][j]/a[i][j]
            a[k]=[z-q*t for z,t in zip(a[k],a[i])]
        i+=1
    return i

def path(E,p,x,k):
    n=2*k-1; d={}
    for i in range(k):
        for j,sg in ((i-1,1),(i+1,-1)):
            for (u,v),c in E.items():
                vec=[0]*n; vec[2*i]=v
                if j==i-1: t=2*i-1
                else: t=2*i+1
                if t in range(n): vec[t]=u; w=c
                else: w=c*pow(x,u,p)
                z=tuple(vec); d[z]=(d.get(z,0)+w*sg)%p
    return {z:w for z,w in d.items() if w}

def root(p):
    q=p+1
    while any(q%j==0 for j in range(2,isqrt(q)+1)): q+=p
    return q,next(x for x in range(2,q) if pow(x,p,q)==1)

for p in (7,13,19,31):
    q,z=root(p); G=range(1,p); D=pow(p,-1,q)
    E={(1,1):1,(2,1):-1,(2,-1):1,(3,-1):-1}
    A={1:4}; B={1:2,-1:4}
    assert all(F(abs(i),A[1])+F(abs(j),B[j])<=1 for i,j in E)
    P=lambda x,y: sum(c*pow(x,i,p)*pow(y,j,p) for (i,j),c in E.items())%p
    assert all(P(1,y)==0 for y in G)
    for k in (2,3,4):
        for x in (1,2):
            support=path(E,p,x,k)
            assert rank(support,2*k-1)==2*k-1
            assert all(sum(F(abs(v),A[1] if i%2 else B[1 if v>0 else -1]) for i,v in enumerate(mon))<=1 for mon in support)
            if x==1: assert all(sum(bool(t) for t in row)==2 for row in support)
    S=lambda x,t: D*sum(pow(z,(P(x,y)-P(t,y))%p,q) for y in G)%q
    for x in (1,2):
        row=sum(S(x,t)*S(t,x) for t in G)%q
        direct=D**2*sum(pow(z,(P(x,y)-P(t,y)+P(t,w)-P(x,w))%p,q) for y,t,w in product(G,repeat=3))%q
        assert row==direct
        print("p=%d q=%d x=%d diagonal=%d anisotropic norm^2 cap=%d"%(p,q,x,row,sum(A.values())*sum(B.values())))

