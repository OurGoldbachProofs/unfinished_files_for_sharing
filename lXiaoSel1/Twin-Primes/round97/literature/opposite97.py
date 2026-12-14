"""R97-L38. Exact integer / residue checks, no asymptotic assertions."""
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
from math import factorial
from itertools import combinations
for h in (-2,2):
    c=Counter(); z=Counter(); a=Counter()
    for n in range(X+1,2*X+1):
        if lp[n+h]!=n+h:continue
        d=fac(n)[-1];m=n//d
        if not d*d<n<=(120*d)**2 or m%d==0:continue
        b=prod(p for p in fac(m) if (p*d)**2<=n)
        if not mu(b):continue
        r=m//b
        D=sum(mu(a) for a in divs(b) if (d*a)**2<n)
        A=sum(mu(a) for a in divs(n) if a*a<n)
        k=len(fac(b))
        assert A==-(1+mu(m))*D
        if k==2:
            assert D==-int((b*d)**2>n)
        c[k]+=1
        z[k]+=int(D!=0);a[k]+=A
    print("shift",h,sorted((k,c[k],z[k],a[k]) for k in c))
P=(3,5,7);M=2*prod(P)**2
norm=2*prod(F(p,p-1) for p in P)
nr=0
for h,d,y in product((-2,2),(11,13),(1,2,3,4,5,7)):
    Y=[p for p in P if p<=y]
    V=prod(F(p-2,p-1) for p in Y)
    V2=V*prod(1-F(1,p*(p-1)) for p in P if p>y)
    c=Counter();z=Counter()
    for m in range(1,M,2):
        if any((d*m+h)%p==0 or (p<=y and m%(p*p)==0) for p in P):continue
        b=prod(p for p in Y if m%p==0)
        c[b]+=1
        z[b]+=all(m%(p*p)!=0 for p in P)
    for k in range(len(Y)+1):
        for s in combinations(Y,k):
            b=prod(s)
            mass=prod(F(p-1,p-2) for p in s)/b if s else F(1)
            assert (norm*c[b]/M,norm*z[b]/M)==(mass*V,mass*V2)
            nr+=1
print("CRT",nr)
# A formal coefficient check; independent exponential series vs log derivative.
from math import comb
Z=[F(0),F(0)]+[sum((F(1,j**k) for j in range(1,13)),F()) for k in range(2,15)]
I=[F(1)]
for k in range(1,len(Z)):
    I.append(-sum((Z[j]*I[k-j] for j in range(2,k+1)),F())/k)
def times(a,b):
    return [sum(a[j]*b[k-j] for j in range(k+1)) for k in range(len(a))]
a=[F(1)]+[F(0)]*(len(Z)-1)
for j in range(2,len(Z)):
    a=times(a,[F(0) if k%j else (-Z[j]/j)**(k//j)/factorial(k//j) for k in range(len(Z))])
assert I==a and I[4]==Z[2]**2/8-Z[4]/4
print("formal coefficients",len(I))
from mpmath import mp
mp.dps=40
I=[mp.mpf(1),mp.mpf(0)]
for k in range(2,31):
    I.append(-sum(mp.zeta(j)*I[k-j] for j in range(2,k+1))/k)
print("signed partial through 3",mp.nstr(-sum(I[:4]),25),"I4",mp.nstr(I[4],25),"sum30",mp.nstr(sum(I),12))
assert abs(I[4]-mp.zeta(4)/16)<mp.mpf('1e-37') and abs(sum(I))<mp.mpf('1e-17')

