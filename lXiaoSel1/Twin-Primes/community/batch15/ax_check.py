"""Finite AX checks and the one-redraw stress test. No arithmetic assertion."""
from itertools import combinations, product
from math import comb
from fractions import Fraction as Q
from collections import Counter
from functools import lru_cache
@lru_cache(None)
def slices(m,q,s):
    pts=list(product(range(q),repeat=m))
    rows=[]
    for I in combinations(range(m),s):
        sets={}
        for k,x in enumerate(pts):
            key=tuple(v for i,v in enumerate(x) if i not in I)
            sets.setdefault(key,[]).append(k)
        rows.extend(sets.values())
    return rows
def test(m,q,f,sharp=False):
    n=q**m
    assert len(f)==n
    r=f.count(1);b=f.count(-1);u=r+b
    lines=slices(m,q,1);planes=slices(m,q,2)
    mix=sum(sum(f[i]==1 for i in I)*sum(f[i]==-1 for i in I) for I in lines)
    dev=sum(sum(f[i] for i in I)**2 for I in planes)
    excess=n*(u*q*q+4*mix*q+dev)-m*u*u*q*q
    assert excess>=0
    if mix==dev==0:
        assert r==b and 2*m*r<=n
        if 2*m*r==n:
            assert m%2==0 and q%m==0
            assert all(sum(abs(f[i]) for i in I)==q//m for I in lines)
    if sharp:
        assert excess==0
    return mix,dev
m=3
g=Counter()
for f in product((-1,0,1),repeat=2**m):
    mix,dev=test(m,2,f)
    g[(mix==0,dev==0)]+=1
print('cube',sum(g.values()),'balanced and separated',g[True,True])
for m in range(3,8):
    pts=list(product(range(2),repeat=m))
    mix,dev=test(m,2,[(-1)**sum(x[:-1]) for x in pts],True)
    assert mix>0 and dev==0
m=4
mix,dev=test(m,2,[(-1)**sum(x[:2]) if not sum(x)%2 else 0 for x in product(range(2),repeat=4)],True)
assert dev>0 and mix==0
def sign(v):
    s=t=0
    for i,x in enumerate(v): s^=x;t^=i&x
    return 0 if s else (-1)**bin(t).count('1')
f=[sign(x) for x in product(range(m),repeat=m)]
assert test(m,m,f,True)==(0,0)
assert f.count(1)==f.count(-1)==m**(m-1)//2
for I in range(0,len(slices(m,m,1)),m**(m-1)):
    a=slices(m,m,1)[I:I+m**(m-1)]
    assert sum((2*sum(f[i]==1 for i in l))**2 for l in a)==2*len(a)
c=0
for m in (4,8,16,32,64):
    # Prescribed sum on a free pair and arbitrary offset from the other letters.
    for i,j in combinations(range(m),2):
        for s in range(m):
            assert sum((-1)**bin((i&t)^(j&(t^s))).count('1') for t in range(m))==0
            c+=1
print('balanced pairs',c)
proj=0
for m in range(2,65):
    for k in range(2,m+1):
        for j in range(m+1):
            assert 2*comb(j,2)<=(k-2)*j+m*(m-1)*comb(j,k)
            proj+=1
print('projection coefficients',proj)
m=3
p1,p2,p3=Q(1,16),Q(1,32),Q(1,64)
assert 2**m*max(p1,p2,p3)<1
for S in product((0,1),repeat=m):
    n=sum(S); a=b=c=d=t=0
    for bits in product((0,1),repeat=m*m):
        first=bits[:m]
        G=iter(bits[m:])
        second=[(first[i]+sum(next(G)*S[j] for j in range(m) if j!=i))%2 for i in range(m)]
        Z=2**m*p2*all(first)
        W=2**m*p3*all(second) if n else Z
        A=Z*p1+(1-Z)*2**m*p1*(1-p2)*(not any(first))
        a+=A;b+=Z;c+=W;d+=Z*p1 if not n else A*W;t+=1
    assert a==t*p1 and b==t*p2 and c==t*(p3 if n else p2)
    assert d==t*(p1*p2 if not n else 2*p1*p2*p3 if n==1 else p1*p3)
print('fingerprint trials',2**(m+m*m))
nc=0
for r in (5,7,11,13,17,19):
    # t,b,h units. Sum over t and t' separately for fixed b,h.
    U=range(1,r)
    c1=c2=c12=Q(0)
    for b,h in product(U,repeat=2):
        D1=Q(r,(r-1)**2)*sum((b*t*h+2)%r!=0 for t in U)
        D2=Q(r,(r-1)**2)*sum((b*t*(h+2)-2)%r!=0 for t in U)
        assert D1==1-Q(1,(r-1)**2)
        assert D2==D1*(Q(r-1,r-2) if h+2==r else 1)
        c1+=D1;c2+=D2;c12+=D1*D2
        nc+=1
    assert c12/(r-1)**2==D1**2*(1+Q(1,(r-1)*(r-2)))
print('unit pairs',nc)
