"""R97-L45. Exact integer / residue checks, no asymptotic assertions."""
from fractions import Fraction as F
from math import prod, isqrt
from collections import Counter
from itertools import product
X=(1<<15)+3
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
from math import log,pi
from cmath import exp
from bisect import bisect_left
from functools import lru_cache
from pathlib import Path
from hashlib import sha256
import sys
ld=Path(__file__).resolve().parents[1]/'long-divisors'
assert sha256((ld/'reclaim52.py').read_bytes()).hexdigest().startswith('0375b378')
sys.path.insert(0,str(ld))
from reclaim52 import floor_rough,K,GRID,DEN
# On arguments with [x,x+10^-12] wholly between knots the exact smoothing
# equals its midpoint value, since the unsmoothed profile is affine.
w={}; top=0
for i in range(3050,1999,-1):
    v=floor_rough(i)
    if v>top:
        w[i/GRID]=(v-top)/DEN
        top=v
knots=sorted(w)
assert len(knots)==992
A=[0.]; S=[1.]; T=[0.]
for t in knots:
    y=A[-1]+(t-T[-1])*S[-1]
    A.append(y); T.append(t); S.append(S[-1]-2*w[t]*y/float(K))
Y=A[-1]+(.48-T[-1])*S[-1]
knots.append(.48)
@lru_cache(None)
def f(d):
    x=log(d)/log(X)
    if x>=.48:return 0.
    i=bisect_left(knots,x)
    assert x+1.e-10<knots[i]
    y=A[i]+(x+5.e-13-T[i])*S[i]
    return (Y-y)/(Y-5.e-13)
def check(h,Q):
    rows=[]
    for n in range(X+1,2*X+1):
        b=lp[n]
        if lp[n+h]!=n+h or not Q<b<=2*Q:continue
        R=sum(mu(j)*f(j) for j in divs(n))
        a=(-1)**len(fac(n))*R**2
        rows.append((b,n,a))
    A=sum(a for b,n,a in rows)
    norm=alpha=beta=below=off=0.
    lines=0
    for q in range(Q+1,2*Q+1):
        if lp[q]!=q: continue
        D=sum(a for b,n,a in rows if b==q)
        C=sum(a for b,n,a in rows if n%q==0)
        v=[exp(2j*pi*d*h/q)+1/(q-1) for d in range(1,q)]
        E=[exp(2j*pi*t/q) for t in range(q)]
        V=Z=Z2=0j
        grid=[[0j]*q for _ in range(q)]
        for b,n,a in rows:
            for d in range(1,q):
                grid[b%q][d]+=a*E[d*(n+h)%q]
        ng=sum(abs(x)**2 for row in grid[1:] for x in row)*q
        # Direct nonzero (c,d) sum and orthogonal projections.
        block=[]
        for c in range(1,q):
            row=[sum(E[-b*c%q]*grid[b][d] for b in range(q)) for d in range(1,q)]
            Z+=sum(x*y.conjugate() for x,y in zip(row,v))
            V+=sum(y for y in v)
            av=sum(row)/(q-1)
            alpha+=(q-1)*abs(av)**2
            norm+=sum(abs(x)**2 for x in row)
            block.append([x-av for x in row])
        Z/=q*(q-2)
        assert abs(V)<1.e-9 and abs(Z-D-((A-D)/(q-1)-(C-D))/(q-2))<1.e-8
        beta+=abs(Z)**2*q*(q-2)
        cr=sum(abs(x-Z*y)**2 for row in block for x,y in zip(row,v))
        below+=cr; off+=ng
        assert cr<ng+1.e-6
        lines+=1
    assert abs(norm-alpha-beta-below)<1.e-7*max(1,norm)
    print(h,Q,len(rows),sum(a>0 for _,_,a in rows),sum(a<0 for _,_,a in rows),
          lines,*(round(x,5) for x in (A,norm,alpha,beta,below,off)))
for h in (-2,2):
    for Q in (4,8,16,32):
        check(h,Q)

