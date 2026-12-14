"""Stress fixture for a joint, Boolean +/-2 table. No limiting constants tested."""
from math import log
from random import Random
from collections import Counter
X=2**18
N=2*X+20
A=89
Y,w=5,3
sf=list(range(N+1))
lam=[1]*(N+1)
for i in range(2,N+1):
    if sf[i]==i:
        for j in range(i*i,N+1,i):
            if sf[j]==j:sf[j]=i
    lam[i]=-lam[i//sf[i]]
P=lambda k: int(k>1 and sf[k]==k)
J=lambda k: k==1 or sf[k]>Y
def prob(k):
    assert k%6 in (1,5)
    n=k-2 if k%6==1 else k+2
    if not J(n): return P(k)
    return (1+lam[n])*3/log(k)   # W_3, no other local factors in this fixture
stars=set()
rng=Random(8871)
for t in range(X//6-3,(2*X)//6+4):
    a,b=6*t-1,6*t+1
    p,q=prob(a),prob(b)
    assert 0<=p<=p+q<=1
    r=rng.random()
    if r<p:stars.add(a)
    elif r<p+q:stars.add(b)
for k in range(X-3,2*X+4):
    if k in stars:
        for h in (2,-2):
            assert not P(k+h) and k+h not in stars
for h in (2,-2):
    rows=Counter()
    for n in range(X+1,2*X+1):
        k=n+h
        if not J(n):continue
        if k in stars:
            assert lam[n]==1
            rows['rough-hit']+=1
        if P(n):assert k not in stars
    for a in range(1,A+1):
        if not J(a):continue
        for q in range(X//a+1,2*X//a+1):
            if not P(q):continue
            n=a*q
            k=n+h
            assert J(n)
            expected=(1-lam[a])*3/log(k) if k%6 in (1,5) else 0
            assert (prob(k) if k%6 in (1,5) else 0)==expected
            if lam[a]>0:
                rows['excluded-q-tests']+=1
                assert k not in stars
                rows['genuine-in-excluded']+=P(k)
            elif k in stars:
                rows['eligible-hits']+=1
    assert min(rows.values())>0
    print(h,dict(rows))
print('PASS: single table, no collisions with itself or true prime neighbors')
