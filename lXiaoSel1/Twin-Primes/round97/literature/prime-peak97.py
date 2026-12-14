"""R97-L37. Exact integer / residue checks, no asymptotic assertions."""
from fractions import Fraction as F
from math import prod, isqrt
from collections import Counter
from itertools import product
X=1<<17
lp=list(range(2*X+3))
for i in range(2,isqrt(2*X+2)+1):
    if lp[i]==i:
        for j in range(i*i,len(lp),i):
            if lp[j]==j: lp[j]=i
def fac(n):
    f=[]
    while n>1:
        f.append(lp[n]); n//=lp[n]
    return f
def mu(n):
    f=fac(n)
    return (-1)**len(f) if len(set(f))==len(f) else 0
def divs(n):
    a=[1]
    for p,k in Counter(fac(n)).items():
        a=[d*p**e for d in a for e in range(k+1)]
    return a
for h in (-2,2):
    c=Counter()
    for n in range(X+1,2*X+1):
        if lp[n+h]!=n+h: continue
        fn=fac(n)
        found=False
        for d in set(fn):
            if not d*d<n<=(8*d)**2: continue
            m=n//d
            if (d*lp[m])**2<=n:continue
            c["labels"]+=1
            if m%d==0:c["d-square"]+=1;continue
            if d!=fn[-1]: c["nonmax"]+=1;continue
            assert not found
            found=True
            c["accepted"]+=1
            A=sum(mu(a) for a in divs(n) if a*a<n)
            assert A==-1-mu(m)
            c["A"+str(A)]+=1
        d=fn[-1]; m=n//d
        assert found==(n%(d*d)!=0 and d*d<n<=(8*d)**2 and (d*lp[m])**2>n)
    print("shift",h,dict(c))
P=(3,5,7)
M=2*prod(P)**2
norm=2*prod(F(p,p-1) for p in P)
nr=0
for h,d,y in product((-2,2),(11,13),(1,2,3,4,5,7)):
    V=prod(F(p-2,p-1) for p in P if p<=y)
    V2=V*prod(1-F(1,p*(p-1)) for p in P if p>y)
    a=b=0
    for m in range(1,M,2):
        if any((d*m+h)%p==0 or (p<=y and m%p==0) for p in P):continue
        a+=1
        b+=all(m%(p*p)!=0 for p in P)
    assert (norm*a/M,norm*b/M)==(V,V2)
    nr+=1
print("CRT",nr)
nconv=0
for n in range(1,4097):
    D=divs(n)
    for y in (1,2,3,5,11,23):
        t=max(y,2)
        assert sum(mu(n//b) for b in D if max(fac(b),default=1)<=t)==mu(n)*(n==1 or lp[n]>t)
        nconv+=1
print("convolutions",nconv)
def pick(c,start):
    for a in range(4):
        T=[i for i,v in enumerate(c) if i%4==a and i>=start and v][:2]
        if len(T)==2:return tuple(T)
    return ()
ct=0
for c in product(range(3), repeat=8):
    for start in (0,1,2,3,4):
        T=pick(c,start)
        if not T:continue
        b=[v-(i in T) for i,v in enumerate(c)]
        assert pick([v+(i in T) for i,v in enumerate(b)],start)==T
        assert prod(c[i] for i in T)*prod(F(1,b[i]+1) for i in T)==1
        ct+=1
print("eligible and multiplicities",ct)
for i in (5,25,40,49):
    beta=F(i,100)
    theta=(beta+F(1,2))/2
    k=min(beta,(theta-beta)/4,(1-2*theta)/3)/2
    assert 0<k<theta-beta
    print("beta / gap",float(beta),float(theta-beta-k))
