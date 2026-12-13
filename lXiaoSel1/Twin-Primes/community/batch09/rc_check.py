"""Bounded tests only. The proofs and analytic enclosures are separate."""
from fractions import Fraction as F
from itertools import combinations,product
from collections import Counter
assert __debug__
def positive(u,v,x):
    return u*x if x>=0 else -v*x
def f(u,v,A,B,C,x,y):
    return (sum(a*positive(u,v,1-t) for a,t in zip(A,x))
        +sum(b*positive(u,v,t) for b,t in zip(B,y))
        +sum(C[i][j]*positive(u,v,z-t) for i,t in enumerate(x) for j,z in enumerate(y)))
def ratios(u,v,A,B,cs):
    n=len(A)
    C=cs[0]
    r=list(map(sum,C))
    c=list(map(sum,zip(*C)))
    assert all(list(map(sum,m))==r and list(map(sum,zip(*m)))==c for m in cs)
    def ratio(C,x,y):
        den=sum(a*abs(t) for a,t in zip(r,x))+sum(b*abs(z) for b,z in zip(c,y))
        return F(f(u,v,A,B,C,x,y)-u*sum(A),den)
    def sharp(sign):
        z=[]
        for vct in product([0,1],repeat=n+len(B)):
            if not any(vct):continue
            I=vct[:n];J=vct[n:]
            s=sum(a*i for a,i in zip(r,I));t=sum(b*i for b,i in zip(c,J))
            a=sum(a*i for a,i in zip(A,I));b=sum(b*i for b,i in zip(B,J))
            m=(-u*a+u*b+positive(u,v,t-s) if sign==1 else u*a+v*b+positive(u,v,s-t))
            z.append(F(m,s+t))
        return min(z)
    cert=(sharp(1),sharp(-1))
    test=[]
    for m in cs:
        w=[]
        for vct in product([-2,-1,0,1,3],repeat=n+len(B)):
            if not any(vct):continue
            w.append(ratio(m,vct[:n],vct[n:]))
        test.append(min(w))
    assert min(test)==min(cert)
    return cert,test
assert ratios(1,5,[1],[20],[[[1]]])[0]==(4,2)
p=ratios(1,1,[5,5],[3,15],[[[10,0],[0,10]],[[5,5],[5,5]],[[0,10],[10,0]]])
assert p[1][0]==-F(1,10)<0<p[1][1]
nr=0
for i,j in product((1,3,6),(1,2,5)):
    C=[[[t,i-t],[j-t,7-i-j+t]] for t in range(max(0,i+j-7),min(i,j)+1)]
    for u,v in [(1,1),(1,3),(4,1)]:
        for a,b in [(1,2),(3,5),(7,1)]:
            ratios(u,v,[a,b],[b+1,a],C);nr+=1
print('RC sets including edge cases:',nr+2)
# Chamber identity with exact total X-exponents. Only off the stated null faces.
def parts(n,k,a):
    if k==1:
        if n>=a:yield (n,)
        return
    for x in range(a,(n-k*(k-1)//2)//k+1):
        for tail in parts(n-x,k-1,x+1):
            yield (x,)+tail
def evaluate(xs,D,T,Q):
    n=len(xs)
    if any(x in (D,Q//2,T) for x in xs):return
    ps=[(x,y,x+y) for x,y in combinations(xs,2) if y<=D]
    if any(s in (D,Q//2,Q-D,Q-T) or y==Q-s for _,y,s in ps):return
    hi=sum(Q-D<s<Q-T and not T<y<Q-s for x,y,s in ps)
    first=sum(s<D or Q//2<s<Q-D for x,y,s in ps)
    B=sum(x<=D for x in xs)-first-2*hi
    M=n==2 and xs[0]>D
    G=n==3 and D<Q-xs[-1]<Q//2
    J=n==3 and xs[-1]<T
    K=hi*(n==4)
    W=n==5
    assert B==(n>1)-M+G+2*J-2*K-6*W
    if n==4:assert first==3
    if n==3 and xs[-1]<D and xs[-1]>T:
        assert hi==1
        assert [Q-s for x,y,s in ps if Q-D<s<Q-T and not T<y<Q-s]==[min(x for x in xs if x>T)]
    return n,B
for D,T in ((450,F(1,3)),(450,F('.34')),(446,F(1,3))):
    Q=400
    c=Counter()
    for k in range(1,6):
        for xs in parts(Q,k,75):
            m=evaluate(xs,D*F(Q,1000),T*Q,Q)
            if m is not None:c[m]+=1
    assert all(any(j==k for j,b in c) for k in range(1,6))
    assert (2,0) in c and (3,2) in c and (4,-1) in c and (5,-5) in c
    if T>F(1,3):assert (3,3) in c
    print('chambers:',D,T,sum(c.values()),sorted(c))
