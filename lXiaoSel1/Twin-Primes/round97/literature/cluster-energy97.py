"""R97-L29. Exact lattice intervals test the identities, not the asymptotic law."""
from collections import defaultdict
from fractions import Fraction as F
from random import Random
from math import exp,log,pi
rng=Random(9729)
def overlap(a,b):return bool(a) and bool(b)
def insert(arr,x,r):
    return arr.get(x,0)-arr.get(x-r,0)
def trial(vals,w,cut):
    # Intervals [base,base+w) represented on integral unit cells.
    D={i:1 for i in range(w)}
    U={i:1 for i in range(w)}
    sources=[]
    B={}
    S=[(0,1,0)]
    count=0
    for i,r in enumerate(vals):
        coords=set(U)|{z+r for z in U}
        for j,H in enumerate(sources):
            sources[j]={x:insert(H,x,r) for x in coords}
        H={x:(insert(D,x,r)-insert(B,x,r)) if i>=cut and overlap(U.get(x,0),U.get(x-r,0)) else 0 for x in coords}
        sources.append(H)
        nxt={x:insert(B,x,r)+H[x] for x in coords}
        D={x:insert(D,x,r) for x in coords}
        U={x:U.get(x,0)+U.get(x-r,0) for x in coords}
        S += [(x+r,-a,j|1<<i) for x,a,j in S]
        cover=defaultdict(list)
        for l,a,j in S:
            for x in range(l,l+w):cover[x].append((a,j))
        assert set(cover)==coords
        E=U2=R=N=0
        R2=F(0)
        for x,entries in cover.items():
            assert len(entries)==U[x] and sum(a for a,j in entries)==D[x]
            bad=len({j>>cut for a,j in entries})>1
            count+=bad
            assert nxt[x]==D[x]*bad==sum(s[x] for s in sources)
            E+=D[x]**2
            U2+=U[x]**2
            for a,j in entries:
                R+=a*D[x]
                N+=U[x]
                R2+=F(D[x]**2,U[x])
        assert E==R==R2 and U2==N
        B=nxt
    return count
nz=0
for t in range(120):
    w=rng.randint(2,10)
    vals=sorted(rng.sample(range(w+1,15*w+1),rng.randint(2,8)))
    for cut in range(len(vals)+1):
        nz+=trial(vals,w,cut)
assert nz>0
print('overlapping cells',nz)
gamma=.5772156649015328606
C=exp(-gamma)/pi
print('constants',C,2*exp(gamma)/pi,4/pi**2)
assert abs(2*C*2*exp(gamma)/pi-4/pi**2)<1e-12
assert 1.25*log(1.25)-.25>.028 and 1-1.25*log(2)>.13
print('occupancy exponents',1.25*log(1.25)-.25,1-1.25*log(2))
