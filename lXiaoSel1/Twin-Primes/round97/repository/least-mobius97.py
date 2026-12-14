"""AP: rational bridge and finite true +2/-2 quotient identities. No asymptotic test."""
from fractions import Fraction as F
from pathlib import Path
from hashlib import sha256
from itertools import combinations
from math import prod
import sys

HERE=Path(__file__).resolve().parent
LD=HERE.parent/'long-divisors'
assert sha256((LD/'refund65.py').read_bytes()).hexdigest().startswith('2b3b2ff8')
sys.path.insert(0,str(LD))
from refund65 import curve, down, up

_, y=curve()
g=y[2500]; g13=(2*y[3333]+y[3334])/3
err=F(3,10**10)
p0,p1=F('.5602'),F('.17582')
assert g>p0 and 3*(g13+err)-2<p1
u=p0/p1
q=1+u*u+(1+u)**2/2
assert q>F('19.9') and 2*g-1>F('.1204')
d=F('.035072963856')/F('19.9')
assert d<F('.001762461')
scale=10**14
def br(x):return down(x*scale),up(x*scale)
print('directed 1e14: G(.25) lower, G(1/3) upper, ratio floor, threshold',
      br(g),br(g13+err),br(q),br(d))

X=2**18
L=[0]*(2*X+3)
for p in range(2,len(L)):
    if not L[p]:
        for n in range(p,len(L),p):L[n]=p
def sf(n):
    out=[]
    while n>1:
        p=L[n];n//=p
        if n%p==0:return ()
        out.append(p)
    return tuple(reversed(out))
pmin=next(p for p in range(2,X) if L[p]==p and p**500>X**103)
for h in (-2,2):
    ct=[[0]*5 for _ in range(3)]
    exc=[0,0,0]
    for n in range(X+1,2*X+1,2):
        if L[n+h]!=n+h:continue
        ps=sf(n)
        if not ps or len(ps)<2 or ps[0]<pmin:continue
        p=ps[0];m=n//p;k=len(ps)
        assert 2<=k<=4 and m>p and prod(ps[1:])==m
        band=0 if p**4<=X else 1 if p**3<=X else 2
        ct[band][k]+=1
        ell=[int(L[m]==m),int(k==3),int(k==4)]
        assert sum(ell)==1 and (-1)**k==ell[0]-ell[1]+ell[2]
        if band==1 and k<=3:assert (-1)**k==2*ell[0]-1
        if band==1 and k==4:assert all(X<z**4<=16*X for z in ps);exc[0]+=1
        if band==2 and k==3:assert all(X<z**3<=8*X for z in ps);exc[1]+=1
        if band==1 and k==3:
            sharp=sum((-1)**j for j in range(k+1) for t in combinations(ps,j) if prod(t)**2<n)
            balanced=ps[-1]**2<n
            assert sharp==-2*balanced
            if not balanced:
                assert X<p**4<2*X and X<ps[1]**4<4*X
                exc[2]+=1
    print('finite true shift, band/order counts, thin boundary counts',h,ct,exc)
