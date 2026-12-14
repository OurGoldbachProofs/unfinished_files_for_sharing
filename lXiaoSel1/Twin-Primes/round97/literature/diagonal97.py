"""R97-L6. Exact block identity, model and degree diagnostics."""
from fractions import Fraction as F
from math import comb,prod,log,ceil
from itertools import product
def one(t,K):
    upper=sum((-1)**i*comb(t,i) for i in range(2*K+1))
    error=comb(t,2*K)
    return upper,error,int(t==0)
cost=0
for k in range(1,8):
    for terms in product(*[[one(t,k+j) for t in range(20)] for j in range(3)]):
        U=prod(a for a,b,c in terms); exact=prod(c for a,b,c in terms)
        diff=sum(b*prod(A for j,(A,B,C) in enumerate(terms) if j!=i) for i,(a,b,c) in enumerate(terms))
        assert U-diff<=exact<=U
        cost+=1
    assert sum(F(2*(k+j),2**j) for j in range(300))<4*k+4
print('tuples',cost)
# Model local upper and exact prices; mark r distinct from external p.
def add(primes):
    v=[F(1)]
    for p in primes:
        v=[x+y/F(p-1) for x,y in zip(v+[0],[0]+v)]
    return v
for W in ((3,5,7,11,13,17,19,23,29,31),(37,41,43,47,53,59,61,67,71,73)):
    z=add(W)
    exact=prod(F(p-2,p-1) for p in W)
    for k in range(1,6):
        U=sum((-1)**i*v for i,v in enumerate(z[:2*k+1]))
        assert U-z[2*k]<=exact<=U
        for p in (79,83,89,101,157):
            rr=[r for r in (79,83,89,101) if r!=p]
            A=sum(F(1,r-1) for r in rr)
            assert U/(p-1)==sum(U/((p-1)*(r-1)) for r in rr)/A
print("models",50)
for j in (3,5,8,12):
    c=10**-j;k=ceil(log(1/c));delta=(4*k+7)*c
    assert delta<.5 and (4*k+6)*c<delta
    print(j,k,delta)
