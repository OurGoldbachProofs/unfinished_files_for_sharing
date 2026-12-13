"""RG/GR. Exact small regressions; no sampled density claim."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import gcd
from collections import Counter
assert __debug__

def tab(a):
    n=len(a);p=[i for i,x in enumerate(a) if x]
    s=Counter((i+j)%n for i in p for j in p)
    d=Counter((i-j)%n for i in p for j in p)
    return [s[i] for i in range(n)],[d[i] for i in range(n)]
def dif(r,s):return [x-y for x,y in zip(r,s)]
def cert(a,b):
    r,d=a;t,e=b;n=len(d)
    h=dif(r,t);c=dif(d,e);x=c[2]
    H=sum(y*y for y in h);C=sum(y*y for y in c)
    assert 2*x*x*(n-1)<=(n-3)*C<=(n-3)*H
    return x!=0 and 2*x*x*(n-1)==(n-3)*H
tests=0
for n in [5,7,9,11]:
    tight=0
    for m in range(1,(n+1)//2):
        # Independent unordered pairs of sets; the symmetric omissions are trivial.
        t=[tab([i in s for i in range(n)]) for s in combinations(range(n),m)]
        for x,y in combinations(t,2):
            tests+=1;tight+=cert(x,y)
    assert (tight>0)==(n in [5,7])
    print('N,tight unordered up to complements',n,tight)
print('binary',tests)
for p in (5,13,17,29,37,41,73,89,113,197,257,401):
    n=3*p
    def ch(x):return (pow(x%p,(p-1)//2,p)+1)%p-1
    F=[];G=[]
    for i in range(n):
        j=(0,-2,2)[i%3]
        u=ch(i) if j==0 else 0
        v=int(i%p==0) if j==0 else ch(i-j)+int((i-j)%p==0)
        assert abs(u)+abs(v)==1
        F.append((1+v+u)//2);G.append((1+v-u)//2)
    assert sum(F)==sum(G)
    r,d=tab(F);t,e=tab(G)
    c=dif(d,e);assert c==dif(r,t)
    for i,a in enumerate(c):
        if i in (2,n-2):assert a==p-1
        else: assert abs(a)<=2
    assert sum(a*a for a in c)==2*(p-1)**2+5*(p-1)
print('CRT',12)
for n in range(5,205,2):
    T=[0 if j==0 else n-3 if j in {2,n-2} else -2 for j in range(n)]
    assert sum(T)==0 and sum(T[j]**2 for j in range(n))==2*(n-3)*(n-1)
    assert all(sum(T[j]*(1+int(j==k)) for j in range(n))==T[k] for k in range(n))
print('real',100)
for a,b in product(range(11),repeat=2):
    p,r=Q(a,40),Q(b,40)
    law=[((0,0),(0,1),p*r),((0,0),(0,0),1-p-r),
         ((1,1),(1,0),p*r),((1,0),(1,0),p*(1-r)),((0,1),(0,1),r*(1-p))]
    assert sum(x for _,_,x in law)==1 and all(x>=0 for _,_,x in law)
    for side in [0,1]:
        assert [sum(row[side][j]*row[2] for row in law) for j in (0,1)]==[p,r]
    assert all(c[0]==d[0] and sum(d)<2 for c,d,_ in law)
    assert sum(x for c,d,x in law if c!=d)==2*p*r
print('coupled tables',121)
hits=0
for B in (8,16,32,64,128,256):
    def block(x): return x+1 if x%6==5 else x-1 if x%6==1 else x
    # Deterministic singleton x=6j is tagged separately.
    def key(x):return (x%6 in [1,5],block(x))
    for s in range(2*B,8*B):
        g={}
        for n in range(max(B,s-4*B+1),min(4*B,s-B+1)):
            i,j=key(n),key(s-n)
            if i==j:assert abs(s-2*n)<=2;continue
            used=g.setdefault(i,set())|g.setdefault(j,set())
            assert len(used)<=6
            c=min(set(range(7))-used);g[i].add(c);g[j].add(c)
            hits+=1
print('pair incidences',hits)