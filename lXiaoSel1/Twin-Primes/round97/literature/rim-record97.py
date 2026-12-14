"""R97-L41. Exact integer / residue checks, no asymptotic assertions."""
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
def tiny(n,Y): return prod(p for p in fac(n) if p<=Y)
def excess(n):
    return n//prod(set(fac(n)))
def li(n):return (-1)**len(fac(n))
for h in (-2,2):
    stats=Counter()
    for n in range(X+1,2*X+1):
        if lp[n+h]!=n+h or isqrt(n)**2==n:continue
        fn=fac(n); d=fn[-1]
        A=lambda a:sum(mu(e) for e in divs(n) if (e*a)**2<n)
        cn=excess(n)
        assert li(n)*A(1)==-li(cn)*A(cn)
        stats['reflect']+=1
        if cn!=1:stats['repeated']+=1
        if not (d*d<n<=(8*d)**2) or n%(d*d)==0:continue
        m=n//d
        for a in (1,cn):
            assert A(a)==-sum(mu(e) for e in divs(m) if (a*e*d)**2<n)-sum(mu(m//e) for e in divs(m) if (e*d)**2<a*a*n)
            stats['rim']+=1
        for Y in (3,7,11):
            b=tiny(n,Y)
            if max(fac(cn),default=1)>Y:continue
            assert b==tiny(m,Y) and cn==excess(b)
            if b==1:
                assert li(n)==-1 or A(1)==0
                stats['empty']+=1
            else:stats['other']+=1
    print('true',h,dict(stats))
for h in (-2,2):
    ct=0
    for p in (3,5,7,11):
        for j in range(0,4):
            b=p**j
            count=sum(r%p!=0 and (b*r+h)%p!=0 for r in range(p))
            assert F(count,p-1)==(1 if j else 1-F(1,p-1))
            ct+=1
    print('local',h,ct)
def ph(n):
    for p in set(fac(n)):n=n//p*(p-1)
    return n
for Y in (3,7,19):
    N=600
    M=[F(0)]
    MY=[F(0)]
    for i in range(1,N+1):
        M.append(M[-1]+F(mu(i)*(i%2),ph(i)))
        MY.append(MY[-1]+F(mu(i)*(i==1 or lp[i]>Y),ph(i)))
    coef={k:F(1,prod(p-1 for p in fac(k))) for k in range(1,N+1,2) if tiny(k,Y)==k}
    for n in range(1,N+1):
        assert sum((a*M[n//k] for k,a in coef.items() if k<=n),F(0))==MY[n]
    print('renewal',Y,len(coef),N)
print('rho integral multipliers 1,2',1,3-2*log(2))
