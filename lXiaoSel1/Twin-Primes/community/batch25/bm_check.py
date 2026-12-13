"""Private exact regressions (Python 3, no third-party dependencies).
These check identities and signs, not the large-X assertions or ND.
"""
from fractions import Fraction as Q
from math import comb, gcd, prod, isqrt
from itertools import product, combinations
from collections import defaultdict
from random import Random
assert __debug__

def partitions(n,l=1):
    yield (n,)
    for i in range(l,n//2+1):
        for t in partitions(n-i,i):
            yield (i,)+t

def B(X,j):
    return comb(sum(X),j)-sum(comb(x,j) for x in X)

def value(X,k):
    return Q((-1)**k*(1-len(X)+sum((-1)**j*B(X,j) for j in range(2,k+1))),B(X,k+1))

def colours():
    samples=merges=plates=0
    for n in range(3,19):
        for k in range(2,n):
            for t in partitions(n):
                r=len(t)
                if r==1: continue
                v=value(t,k)
                assert v==Q(comb(n-1,k)-sum(comb(x-1,k) for x in t),B(t,k+1))
                lo=value((1,)*(r-1)+(n-r+1,),k)
                hi=value(tuple((n+j)//r for j in range(r)),k)
                assert lo<=v<=hi<=1 and v>0
                assert (lo==v)==(n-r+1<=k or t[-1]==n-r+1)
                assert (hi==v)==(t[-1]-t[0]<=1 or t[-1]<=k)
                plates+=int(hi==lo)
                samples+=1
                if r==2:continue
                for a,b in set(combinations(t,2)):
                    t1=list(t);t1.remove(a);t1.remove(b);t1.append(a+b)
                    u=value(t1,k)
                    assert (u==v if a+b<=k else u<v)
                    merges+=1
    print("BM",samples,merges,plates)

def row(p):
    T=(1-prod(1-x for x,y in p))*(1-prod(1-y for x,y in p))
    N=1-prod(1-x for x,y in p)-prod(1-y for x,y in p)+prod(1-x-y for x,y in p)
    def excluded(i):
        return prod((1-x)*(1-y) for j,(x,y) in enumerate(p) if i!=j)
    A=sum(x*y*excluded(i) for i,(x,y) in enumerate(p))
    U=sum(a*b*c*d for (a,b),(c,d) in combinations(p,2))
    assert abs(T-N-A)<=U
    direct=Q(0)
    for labels in product(range(3), repeat=len(p)):
        if 1 in labels and 2 in labels:
            direct+=prod(-p[i][s-1] for i,s in enumerate(labels) if s)
    assert direct==N
    return T,N,A

def occupancy():
    c=d=0
    for n in range(1,5):
        for cells in product((0,1),repeat=2*n):
            p=list(zip(cells[::2],cells[1::2]))
            T,N,A=row(p)
            X=(sum(cells[::2]),sum(cells[1::2]))
            assert 0<=B(X,3)-(B(X,2)-T)<=B(X,4)
            j=sum(x*y for x,y in p)
            assert T-N==((-1)**(j+1) if j and all(x==y for x,y in p) else 0)
            c+=1
    for n in range(1,4):
        for cells in product((Q(0),Q(1,2),Q(1)),repeat=2*n):
            row(list(zip(cells[::2],cells[1::2])))
            d+=1
    assert row([(1,1),(1,1)])==(1,2,0)
    assert row([(1,1),(1,0)])==(1,1,0)
    print("mixed binary and fractional",c,d)

def prime(n):
    return n>1 and all(n%i for i in range(2,isqrt(n)+1))

def CRT():
    count=0
    for W in [1,2,3,6,12,15,30]:
        for d in [1,2,3,5,7,9,15,25,35]:
            q=W*d
            p=[t for t in range(2,q+1) if q%t==0 and prime(t)]
            A=sum(1 for a in range(q) if gcd(a*(a+2),q)==1)
            u=sum(gcd(a,q)==1 for a in range(q))
            assert Q(A*q,u*u)==prod(2 if l==2 else 1-Q(1,(l-1)**2) for l in p)
            count+=1
    rng=Random(73)
    for _ in range(500):
        x=rng.randrange(11,170); y=rng.randrange(1,x); Y=Q(x,y)
        w=lambda t:max(1-abs(t)/Y,0)
        H=sum(w(t) for t in range(-x,x+1) if t)
        assert 0<=H-Y+1<=1/(4*Y)
        d=rng.randrange(2,43);a=rng.randrange(1,d)
        h=sum(w(t) for t in range(-x,x+1) if (t-a)%d==0)
        assert abs(h-Y/d)<=d/Y
    print("CRT and triangles",count,500)

def true_examples():
    for X,q in [(200,30),(2000,210),(2000,990),(2000,630)]:
        p=set(n for n in range(X+1,2*X+1) if prime(n))
        rows=defaultdict(list)
        for n in range(X+1,2*X-1):
            rows[n%q].append((int(n in p),int(n+2 in p)))
        full=0;split=0;one=0;mix=0;rep=0
        for a,b in rows.items():
            x=sum(i for i,j in b); y=sum(j for i,j in b)
            j=sum(i*j for i,j in b)
            T=int(x*y>0);N=1-int(x==0)-int(y==0)+prod(1-i-j for i,j in b)
            A=int(j==1 and all(i==k for i,k in b))
            assert abs(T-N-A)<=comb(j,2)
            full+=T;split+=N;one+=A;mix+=x*y;rep+=j
        assert rep==sum(n+2 in p for n in p)
        assert mix==sum((m-n-2)%q==0 for n in p if n<=2*X-2 for m in p if m>X+2)
        print("toy X,q; T,N,one,M,twins",X,q,full,split,one,mix,rep)

if __name__=="__main__":
    colours();occupancy();CRT();true_examples()
