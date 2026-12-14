"""R86 LD5 — finite exact checks; all band endpoints are toy values."""
from itertools import product,combinations
from collections import Counter
from fractions import Fraction as Q
from math import prod,isqrt

bands=((3,5),(7,11),(13,17),(19,23),(29,31),(37,41),(43,47),(53,59))
allp=sum(bands,())
U=set(range(len(bands)))
K=2
def units(n):
    return [p for p in range(3,isqrt(n)+1,2) if n%(p*p)==0 and p in allp]
def occ(n):
    return {i for i in U if any(n%p==0 for p in bands[i])}
def cnt(n,i):
    return sum(n%p==0 for p in bands[i])
def select(O):
    for c in range(4):
        L=sorted(i for i in O if i%4==c)
        if len(L)>=K:return tuple(L[:K])
    return ()
def assignments(d,m):
    n=d*m; b=select(occ(n))
    if not b:return Q(0)
    s=Q(0)
    for chosen in product(*(bands[i] for i in b)):
        for split in product((0,1),repeat=K):
            a=prod(p for p,j in zip(chosen,split) if j)
            c=prod(p for p,j in zip(chosen,split) if not j)
            if d%a or m%c:continue
            t=(d//a)*(m//c)
            assert select(occ(t)|set(b))==b
            if not units(n):
                assert mu(d)==(-1)**sum(split)*mu(d//a)
            s+=Q(1,prod(1+cnt(t,i) for i in b))
    assert 0<=s<=2**K
    if not units(n):assert s==1
    return s
def mu(n):
    p,j=2,1
    while p*p<=n:
        if n%p==0:
            n//=p;j=-j
            if n%p==0:return 0
        p+=1
    return j if n==1 else -j
def isp(n):
    return n>1 and all(n%d for d in range(2,isqrt(n)+1))
def ps(A):
    return [p for i in A for p in bands[i]]
def check_profile():
    coeffs=Counter()
    for k in range(len(U)+1):
        for I in combinations(U,k):
            if select(I):continue
            for i in range(k+1):
                for T in combinations(I,i):
                    coeffs[tuple(sorted((U-set(I))|set(T)))]+=(-1)**i
    assert sum(coeffs.values())==1
    for j in range(2**len(U)):
        I={i for i in U if (j>>i)&1}
        assert sum(c for S,c in coeffs.items() if not set(S)&I)==int(not select(I))
    for p in ps(U):
        assert (1-Q(1,p))/(1-Q(1,p-1))==1+Q(1,p*(p-2))
    print("profiles",2**len(U),"nonzero coalesced",sum(c!=0 for c in coeffs.values()))
def check_conv():
    for B in ({0},{0,3,5},U,set()):
        S=ps(B)
        def supported(u):
            for p in S:
                while not u%p:u//=p
            return u==1
        for t in range(1,501):
            assert sum(mu(t//u) for u in range(1,t+1) if not t%u and supported(u))==mu(t)*all(t%p for p in S)
    print("convolutions",4*500)
def check_end(X=2**14):
    for h in (-2,2):
        t=Counter();chk=Counter();seen=Counter()
        for d in range(isqrt(X)+1,2*X+1,2):
            if mu(d)==0:continue
            for m in range(X//d+1,(2*X)//d+1):
                n=d*m
                if m==1 or not isp(n+h):continue
                t[m]+=mu(d)
                kind="unmarked" if not select(occ(n)) else "square" if units(n) else "assigned"
                chk[kind,m]+=mu(d)*(assignments(d,m) if kind=="assigned" else 1)
                seen[kind,m<=17]+=1
        for m,v in t.items():
            assert sum(chk[k,m] for k in ("assigned","square","unmarked"))==v
        assert all(seen[k,b]>0 for k in ("assigned","square","unmarked") for b in (True,False))
        print("h",h,"with log m keys",dict(sorted(seen.items())))
if __name__=='__main__':
    check_profile()
    check_conv()
    assert assignments(3*5*29,31)==1
    assert assignments(3*29,3*31)<=2**K
    check_end()
