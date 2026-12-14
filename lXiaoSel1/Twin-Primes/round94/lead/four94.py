"""Exact finite Witt tests for four-lines.md.  No external packages."""
from itertools import combinations
from math import comb
from collections import Counter
from hashlib import sha256

def mod4test(q,rows):
    # solve A u=b mod 4; a unit pivot deletes a variable, then divide by 2 once.
    R=[[int(j//q<4 and (j%q)==r[j//q]) for j in range(4*q)]+[r[4]] for r in rows]
    ranks=[]
    for d in (4,2):
        r=0
        for j in range(4*q):
            i=next((i for i in range(r,len(R)) if R[i][j]%2),None)
            if i is None:continue
            R[r],R[i]=R[i],R[r]
            v=R[r]=[x*R[r][j]%d for x in R[r]]
            for i in range(r+1,len(R)):
                a=R[i][j]
                if a:R[i]=[(x-a*y)%d for x,y in zip(R[i],v)]
            r+=1
        ranks.append(r)
        if any(row[-1]%2 for row in R[r:]): return False,ranks
        R=[[x//2 for x in row] for row in R[r:]]
    return True,ranks

def binary(e,poly):
    q=2**e;t=range(q)
    def mul(x,y):
        w=0
        while y:
            if y&1:w^=x
            x<<=1
            if x>=q:x^=poly
            y>>=1
        return w
    f=lambda x:mul(x,x)
    assert all({mul(x,y) for y in t}==set(t) for x in t if x)
    a=next(x for x in t if x>1 and f(x)==(x^1))
    b=f(a)
    assert f(b)==a
    def add(U,V):
        x,u,w=U;y,v,z=V
        C=mul(x,y)
        return x^y,u^v^C,w^z^mul(C,f(x)^f(y)^u^v)^mul(u,v)
    zero=(0,0,0)
    def tot(U):
        r=zero
        for s in U:r=add(r,s)
        return r
    def trace(U):
        r=zero
        for j in range(e):
            r=add(r,U);U=tuple(f(x) for x in U)
        assert set(r)<={0,1}
        return r[0]+2*r[1]+4*r[2]
    def args(x,y):return x,y,x^y,x^mul(a,y)
    c=b^1,a^b,b,1
    def pair(v):
        r=0
        for x,y in combinations(v,2):r^=mul(x,y)
        return r
    dx,dy=[pair([mul(u,v) for u,v in zip(c,args(x,y))]) for x,y in [(1,0),(0,1)]]
    S=dx,dy,0,0
    rows=[]
    for x in t:
        for y in t:
            v=args(x,y)
            R=[(mul(u,z),mul(d,f(z)),0) for u,d,z in zip(c,S,v)]
            r,s,D=tot(R)
            assert r==s==0
            tr=trace((0,0,D))
            assert tr in (0,4) and sum(trace(u) for u in R)%8==tr
            # Sanity: (A,B,C) -> (0,A^2,B^2)
            for U in R:assert add(U,U)==(0,f(U[0]),f(U[1]))
            rows.append(v+(tr//2,))
    ok,ranks=mod4test(q,rows)
    print("binary",q,a,dx,dy,"negative",sum(r[-1]//2 for r in rows),
          "fourth_roots",ok,"pivots",ranks,sha256(str(rows).encode()).hexdigest())
    return ok
def odd(p):
    def D(R):
        v=sum(x**p for x in R)-sum(R)**p
        assert not v%p
        return (v//p)%p
    def tr(x):return ((x%p)**p)%(p*p) # W_2(F_p) Teichmuller
    count=neg=0
    for a in range(2,p):
        b=(a-1,a*(1-a),-a,1)
        for x in range(p):
            for y in range(p):
                U=tuple(c*t*t%p for c,t in zip(b,(x,y,x+y,x+a*y)))
                assert not sum(U)%p
                assert (sum(tr(x) for x in U)-p*D(U))%(p*p)==0
                count+=1;neg+=int(bool(D(U)))
    print("odd",p,count,neg)
for e,f in [(2,7),(4,19),(6,67)]:
    binary(e,f)
for p in (3,5,7,11,13):odd(p)
