"""R97-L36. Exact integer / residue checks, no asymptotic assertions."""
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
from math import comb
def U(c,j):
    return prod(sum((-1)**k*comb(v,k) for k in range(2*(j+i)+1)) for i,v in enumerate(c))
def low(c,j):
    return U(c,j)-sum(comb(v,2*(j+i)+1)*U([0 if r==i else w for r,w in enumerate(c)],j) for i,v in enumerate(c))
count=0
for c in product(range(9),repeat=3):
    for F1,F2,F3 in ((0,6,36),(1,1,1),(0,0,150),(0,0,0)):
        t=int(not any(c))*F1
        l=low(c,3)*F3-U(c,1)*(F2-F1)-U(c,2)*(F3-F2)
        u=U(c,3)*F3-low(c,1)*(F2-F1)-low(c,2)*(F3-F2)
        assert l<=t<=u
        count+=1
print("two polynomial bounds",count)
P=(3,5,7,11)
def tail(p,k):
    return F(1,p**(k-1)*(p-1)) if k else F(1)
def pi(s,P):
    a=Counter(fac(s))
    return prod(tail(p,a[p])-tail(p,a[p]+1) for p in P)
def first(n,Z,B):
    s=1
    for p in fac(n):
        if p>Z:break
        s*=p
        if s>B:return s
    return 0
def prefix(s):
    p=fac(s)[-1];k=fac(s).count(p)
    return pi(s//p**k,[q for q in P if q<p])*tail(p,k)
for B in (1,7,15,35,61):
    crossed=sorted({first(n,11,B) for n in range(1,11*B+1,2) if first(n,11,B)})
    for Y in (2,3,5,7,11):
        part=sum(prefix(s) for s in crossed if lp[s]>Y)
        rest=sum(pi(s,P) for s in range(1,B+1,2) if all(Y<p<=11 for p in fac(s)))
        assert part+rest==pi(1,[p for p in P if p<=Y])
    print("prefix",B,len(crossed))
for h in (-2,2):
    c=Counter()
    for n in range(X+1,2*X+1):
        if lp[n+h]!=n+h:continue
        f=fac(n)
        for d in set(f):
            if not 180<d<=360:continue
            s=prod(p for p in f if p<=11)
            assert n%(d*s)==0 and all(p>11 for p in fac(n//(s*d)))
            a=first(n,11,7)
            if a:
                assert s%a==0 and min(fac(n//a),default=11)>=fac(a)[-1]
                c["large"]+=1
            c["small" if s<=7 else "cross"]+=1
            if s==1:c["empty"]+=1
    assert c["large"]==c["cross"]
    print("shift",h,dict(c))

