"""Exact finite tests for R93c. No floating point or numerical operator claim."""
from itertools import product
from collections import Counter
from math import gcd
assert __debug__
def power(z,n,p):
    a,b=z; u,v=1,0
    for _ in range(n):
        u,v=(a*u-b*v)%p,(a*v+b*u)%p
    return u,v
# i^2=-1, p=3 mod 4. Tr(i(a+ib))=-2b.
for p,d in [(7,2),(7,4),(11,3),(11,4),(11,6),(19,5),(19,10),(23,12)]:
    assert p%4==3 and 2<=d<p and (p+1)%d==0
    S=list(product(range(p),repeat=2))
    C=Counter(-2*power(z,d,p)[1]%p for z in S)
    assert len({C[j] for j in range(1,p)})==1
    assert C[0]-C[1]==(d-1)*p
    print('q d norm',p*p,d,C[0]-C[1])
# Actual incidence vs full q nonzero and zero blocks, in an exact splitting field
# modulo r; paired coefficients, plainer direct convolution for the RHS.
def blocks(q,r,omega,e):
    assert pow(omega,q,r)==1 and omega!=1
    R=range(q)
    V=list(product(R,repeat=e))
    def F(a,x):return (a*a*x+a*x**3,a*x*x)[:e]
    def f(x,y):return (x+sum(y)**2+5*x*y[0]+y[-1]**3+13)%r
    def dot(u,v):return sum(x*y for x,y in zip(u,v))%q
    hat={(x,t):sum(f(x,y)*pow(omega,-dot(t,y),r) for y in V)%r for x in R for t in V}
    total=sum(f(x,y) for x in R for y in V)
    assert sum(hat[x,(0,)*e] for x in R)%r==total%r
    pairs=0
    for a in R:
        for b in V:
            direct=sum(f(x,tuple((-u-v)%q for u,v in zip(F(a,x),b))) for x in R)
            freq=sum(pow(omega,-dot(t,b),r)*sum(pow(omega,-dot(t,F(a,x)),r)*hat[x,t] for x in R)
                     for t in V if any(t))
            assert (len(V)*direct-total-freq)%r==0
            pairs+=1
    print('affine blocks q e rows',q,e,pairs)
blocks(7,29,pow(2,4,29),1)
blocks(5,11,3,2)
# Sharp truly asymmetric instance x^2 y + x y^3 + z^2 on subsets is not
# required here; check the stated symmetric example on nontrivial subsets.
q=101
for X,Y,Z in [(range(89),range(91),range(83)),(range(1,q,2),range(0,q,2),range(9,q))]:
    values={(x*x*y+x*y*y+z*z)%q for x,y,z in product(X,Y,Z)}
    B=set(range(q))-values
    V=Counter((y,z*z%q) for y,z in product(Y,Z))
    assert max(V.values())<=2
    assert not any((x*x*y+x*y*y+h)%q in B for x in X for y,h in V)
    assert len(B)*len(X)*len(Y)*len(Z)<=8*q**3
    print('missing total',len(B),len(X)*len(Y)*len(Z))
print('PASS')
