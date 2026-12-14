"""R97-L39. Exact integer / residue checks, no asymptotic assertions."""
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
from math import gcd,log
from itertools import combinations
for h in (-2,2):
    c=Counter()
    for n in range(X+1,2*X+1):
        if lp[n+h]!=n+h: continue
        fn=fac(n); top=fn[-1]
        A=sum(mu(a) for a in divs(n) if a*a<n)
        if top*top>n:
            assert A==int(len(fn)==1)
        for d in set(fn):
            if not d*d<n<=(8*d)**2 or n%(d*d)==0:continue
            m=n//d
            assert A==-sum(mu(e)+mu(m//e) for e in divs(m) if d*d*e*e<n)
            c["pair"]+=1
            if d==top:
                c["actual"]+=1;c["signed"]+=A
                continue
            p=top
            E=m//p
            assert d*p>isqrt(n) and d>E and p>E
            if E==1: assert A==0;continue
            assert A==-sum(mu(b) for b in divs(E) if (d*b)**2<n)-sum(mu(b) for b in divs(E) if (p*b)**2<n)
            c["overlap with E>1"]+=1
            c["overlap A"]+=A
    print("shift",h,dict(c))
maxerr=0
for n in range(2,1101):
    D=sorted((log(d),mu(d)) for d in divs(n) if mu(d))
    val=0;u=0;v=0
    for t,j in D:
        val+=v*v*(t-u)
        u=t;v+=j
    assert v==0
    bypairs=-sum(abs(t-x)*j*i for (t,j),(x,i) in combinations(D,2))
    maxerr=max(maxerr,abs(val-bypairs))
    assert abs(val-bypairs)<1e-11
print("jump integral",1099,maxerr)
def M(y):
    return sum(F(mu(d),sum(gcd(d,j)==1 for j in range(1,d+1))) for d in range(1,y,2))
assert M(3)==1 and M(15)==F(-1,10)
print("short signs",M(3),M(15))
def select(a,b):
    for j,t in enumerate((a,b)):
        T=tuple(i for i,n in enumerate(t) if n)[:2]
        if len(T)==2:return (j,T)
    return None
co=Counter()
for c in product(range(3), repeat=8):
    N=[list(c[:4]),list(c[4:])]
    choice=select(*N)
    if not choice:co["sparse"]+=1;continue
    j,T=choice
    tot=prod(N[j][i] for i in T)
    for i in T:N[j][i]-=1
    assert prod(1+N[j][i] for i in T)==tot
    for i in T:N[j][i]+=1
    assert select(*N)==choice
    co["e" if j==0 else "r"]+=1
print("two legs",dict(co))

