"""Finite exact stress checks only. No limiting constants are tested.
Run from project with py -3 -B round89/repository/central_check.py.
"""
from collections import defaultdict
from math import isqrt, gcd, prod
from itertools import product
from functools import lru_cache
assert __debug__
X, Y, bins = 1 << 18, 5, 8
N = 2*X+2
sp = list(range(N+1))
sp[1] = 1
for p in range(2,isqrt(N)+1):
    if sp[p]==p:
        for j in range(p*p,N+1,p):
            if sp[j]==j:
                sp[j]=p
def factors(n):
    while n>1:
        yield sp[n]
        n//=sp[n]
def z(n):
    a=1
    while 1<sp[n]<=Y:
        a*=sp[n]; n//=sp[n]
    return a
def prime(n):
    return n>=2 and sp[n]==n
half=isqrt(X)//2
wide=0
while (wide+1)**125<=X**38:
    wide+=1
assert half*half*4==X and wide**125<X**38<(wide+1)**125
# At a prime power, condition on an already fixed row n=u mod p^a.
# Sum over unit rows and compare to the local factor before Q is exposed.
def loc(p,a,b,c):
    assert b*c==0
    p0=p**a; s=p**(b+c); M=max(p0,s); T=p*M
    bins0=[0]*p0
    def vp(j):
        if not j:return max(a,b,c)+1
        v=0
        while j%p==0:
            v+=1; j//=p
        return v
    for j in range(T):
        if j%p and vp(j+2)==b and vp(j-2)==c:bins0[j%p0]+=1
    assert sum(bins0)==(T//s//p)*(p-(1 if b+c else 3))
    for u,k in enumerate(bins0):
        if not k:continue
        if not a and not b+c:assert k==p-3
        elif a>b+c: assert k==p
        else:assert k==p-1
    return T
print("local residue classes tested",sum(loc(p,a,b,c) for p,a,b,c in
        product((3,5,7),range(4),range(4),range(4)) if not b*c))
# row = total signed sum, absolute sum of coefficients per n,
#       number of inputs, first input, number of positive n, first positive n, d
central = {h:defaultdict(lambda:[0]*7) for h in (-2,2)}
symmetric = {(case,Q):defaultdict(lambda:[0]*7) for case in ("C","W-","W+") for Q in (1,9)}
def add(row,c,old,n,d):
    row[0]+=c;row[1]+=abs(c)
    if old:
        assert c==-2
        row[2]+=1;row[3]=row[3] or n
    if c>0:
        row[4]+=1
        if not row[5]:
            assert d>1 and n%d==0 and n//d>1
            assert len(list(factors(d)))%2==len(list(factors(n//d)))%2==0
            row[5],row[6]=n,d
def signs(ds,n,start,r,mu):
    sig=defaultdict(int); pos=0
    for d,sg in ds:
        if not start(d,n//d):continue
        b=min(z(d),z(n//d))
        sig[b]+=sg
        if sg>0:pos=d
    for v in sig.values():
        assert mu==1 or v==0
    if any(v>0 for v in sig.values()):assert mu==1
    return sig,pos
def log2win(d,k):return k<=4*d and d<=4*k
def balanced(d,k):return min(d,k)>half
def large(d,k):return min(d,k)>wide
rows=0
for n in range(X+1,2*X+1,2):
    fs=list(factors(n))
    if len(set(fs))<len(fs):continue # terms identically zero
    rows+=1
    ds=[(1,1)]
    for p in fs:ds+=[(d*p,-sg) for d,sg in ds]
    mu=(-1)**len(fs)
    B=(n-X-1)*bins//X
    r=z(n)
    sig,pos=signs(ds,n,log2win,r,mu)
    if sig:
        for h in (-2,2):
            s=z(n+h)
            for e in set(factors(n+h)):
                if 11<=e<=37:
                    for b,v in sig.items():
                        key=B,r,s,b,e
                        old=(len(fs)==2 and r==1)
                        add(central[h][key],v,old,n,pos)
    if r!=1:continue
    for case,win in [("C",balanced),("W-",large),("W+",large)]:
        if case!="C" and z(n+(2 if case=="W+" else -2))!=1:continue
        sg,d=signs(ds,n,win,1,mu)
        if not sg:continue
        old=(len(fs)==2 and (case=="C" or prime(n+(2 if case=="W+" else -2))))
        for Q in (1,9):
            if gcd(n,Q)==1:
                add(symmetric[case,Q][B,n%Q,z(n+2),z(n-2)],sg[1],old,n,d)
print("X Y bins odd-squarefree",X,Y,bins,rows)
def audit(table,case,Q=0):
    N=success=full=mass=0; ex=None
    for key,(v,b,old,n,pos,k,d) in sorted(table.items()):
        N+=old;full+=abs(v);mass+=b
        if not old or not pos:continue
        success+=old
        assert 0<abs(n-k)<=X//bins and z(k)==z(n)==1
        if Q:
            assert (k-n)%Q==0
            for h in (2,-2):assert z(n+h)==z(k+h)
        else:
            assert (k-n)%(key[-1]*z(n+case))==0 and z(n+case)==z(k+case)
        cand=(abs(n-k),n,k,d,k//d,key)
        if ex is None or cand<ex:ex=cand
    assert 0<success<=N and full<=mass
    print("row",case,Q,"inputs/matched/l1/absolute",N,success,full,mass,"short example",ex)
for h in (-2,2):audit(central[h],h)
for case,Q in symmetric:audit(symmetric[case,Q],case,Q)
print("PASS")
