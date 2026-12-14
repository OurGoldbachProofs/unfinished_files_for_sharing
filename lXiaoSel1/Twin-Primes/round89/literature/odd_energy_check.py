"""Check R89a fixed-layer constants, Sperner bounds, and real odd rows; no dependencies."""
from fractions import Fraction as F
from math import comb, factorial, isqrt
from itertools import combinations_with_replacement
from collections import Counter

def atan(x):
    v=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(24))
    return v,v+x**49/49
l1,u1=atan(F(1,5)); l2,u2=atan(F(1,239))
lo,hi=16*l1-4*u2,16*u1-4*l2
for k in (3,5,7,9,11,21,51):
    # The sum over odd m>=201 is less than the full integral from 200 to infinity.
    Z=sum(F(1,m**(k+1)) for m in range(1,201,2))
    J0=2**(k+2)*Z/(hi**2)
    J1=2**(k+2)*(Z+F(1,k*200**k))/(lo**2)
    I0,I1=sorted((-1)**((k-1)//2)*x**(k-1)/factorial(k) for x in (lo,hi))
    bound=J0/comb(k-1,k//2)
    print(k,'J',float(J0),float(J1),'L1>=',float(bound),
          'Upos>=',float((bound-I1)/2),'Uneg>=',float((bound+I0)/2))
    if k==3:assert J0<hi**2/3 and lo**2/3<J1
    if k==5:
        pos=(J0-6*I1)/8
        neg=pos+I0
        print('star cost lower',float(pos),'negative cost lower',float(neg))
        assert pos>F(101467,100000) and neg>F(182642,100000)
        assert F(1298787880452,10**11)<J0<J1<F(1298787880454,10**11)

def alt(x):
    # Odd total -> no subset sits on the tie.
    poly=[1]
    for xi in x:
        poly.extend([0]*xi)
        for j in range(len(poly)-1,xi-1,-1):poly[j]-=poly[j-xi]
    return sum(poly[:(sum(x)+1)//2])
for k in (3,5,7,9,11):
    C=comb(k-1,k//2)
    assert abs(alt((1,)*k))==C
    counts=Counter()
    for x in combinations_with_replacement(range(1,8),k):
        if sum(x)%2:
            v=alt(x)
            assert abs(v)<=C
            if k==5:assert -v in (-6,-4,-2,0,2)
            counts[v]+=1
    print('ordered toy simplices',k,sum(counts.values()),min(counts),max(counts))

# Fixed half threshold, no taper: integer sanity checks, not the asymptotic cutoff.
X=1<<18; N=2*X+4
pmin=list(range(N))
for p in range(2,isqrt(N)+1):
    if pmin[p]==p:
        for j in range(p*p,N,p):
            if pmin[j]==j:pmin[j]=p
rows={h:Counter() for h in (-2,2)}
for n in range(X+1,2*X+1,2):
    hits=[h for h in rows if pmin[n+h]==n+h]
    if not hits:continue
    m=n; ps=[]
    while m>1:
        p=pmin[m];m//=p
        if m%p==0:break
        ps.append(p)
    else:
        k=len(ps)
        if k<3 or not k%2:continue
        ds=[(1,1)]
        for p in ps:ds+=[(p*d,-s) for d,s in ds]
        v=sum(s for d,s in ds if d*d<n)
        assert abs(v)<=comb(k-1,k//2)
        if k==5: assert -v in (-6,-4,-2,0,2)
        if ps[-1]**2>n:assert not v
        for h in hits:rows[h][k,-v]+=1
for h,row in rows.items():print('true n+h prime, h',h,sorted(row.items()))
print('passed')
