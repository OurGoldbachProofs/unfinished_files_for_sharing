"""R97-L48.  Exact lower price via directed integers. py -3 -B pair-square97.py.
No optimizer dependency: quantized coordinate moves only choose the coefficients."""
from pathlib import Path
from hashlib import sha256
from itertools import combinations
import sys
here=Path(__file__).resolve().parent
lib=here.parent/'long-divisors'
for p,h in [('refund65.py','2b3b2ff8'),('reclaim52.py','0375b378')]:
    assert sha256((lib/p).read_bytes()).hexdigest().startswith(h)
sys.path.insert(0,str(lib))
from refund65 import curve
from reclaim52 import F, up, down, lg
def ceil(p,q): return -(-p//q)
S=10**10; W=10**6; N=1000; A=125; D=250; K=324331
G=curve()[1]
G=[down(t*S) for t in G[::10]]+[S]*40
wt=[0,0,0,0,0,98,289,621,395,893]
lm=[0]+[down(S*lg(F(j+1,j))) for j in range(1,D+1)]
um=[z+1 for z in lm]
assert all(up(S*lg(F(j+1,j),True))<=um[j] for j in range(1,D+1))
ll=[sum(wt[j//25]*lm[j] for j in range(A,D-k))//N for k in range(D+1)]
hh=[ceil(sum(wt[j//25]*um[j] for j in range(A,D-k)),N) for k in range(D+1)]
def penalty(i,j):
    # [i,i+1] x [j,j+1] x [r,r+1], exponents in 1/N units.
    a,b=i+1,j+1
    l=max(0,i+j-A)*517
    p0=max(0,G[i]+G[j]-G[i+j]-4)
    p1=G[a]+G[b]-G[a+b]+8
    total=0
    vals=[0]*(A//2+1)
    for r in range(D-1,0,-1):
        d=G[r+1]-G[r]-G[a+b+r+1]+G[a+b+r]+16
        j0=G[i+r]+G[j+r]-G[r]-G[i+j+r]-d
        j1=G[a+r]+G[b+r]-G[r]-G[a+b+r]+d
        R=max(j1-p0,p1-j0,0)
        T=max(0,min(a,b,A-r,a+b+r+1-A))
        U=max(0,min(a,b,D-r,a+b+r+1-D))
        q=max(0,T*517+U*(1728-wt[r//25])-l)
        R=min(R,q*(S//10**6))
        total+=ceil(K*R*N,100000*r*(N-a-b-r-1))
        if r<len(vals): vals[r]=total
    return vals
fees={(i,j):penalty(i,j) for i in range(2,A-1) for j in range(i,A-1) if 2*i+j>A}
lookup={}
def line(k):
    # The following coordinate ascent may be stopped at will.
    pairs=[]
    for i in range(k+1,A-k-1):
        for j in range(max(i,A-k-i),A-k-1):
            L=517*(S//N)-hh[k]+ll[k+i+2]+ll[k+j+2]-fees[i,j][k]
            if L>0: pairs.append([i,j,L,0])
    deg=[0]*A; C=0
    for _ in range(5):
        for p in pairs:
            i,j,L,b=p
            den=S*S+(um[i]+um[j])*S*(1+(i==j))+um[i]*um[j]//(1+(i==j))
            z=L*W*S-(deg[i]+deg[j])*S-C-b*S*S
            h=max(0,b+z//den)
            d=h-b; p[3]=h
            C+=d*um[i]*um[j]//(1+(i==j))
            deg[i]+=d*um[j]
            if i!=j: deg[j]+=d*um[i]
    # Separate certificate, all quantities to common denominator 4 W^2 S^4.
    deg=[0]*A; C=cross=diagonal=count=0
    for i,j,L,h in pairs:
        if not h: continue
        assert 0<h<W and i<=j and i>k>=1 and j+k+2<=A and i+j+k>=A
        lookup.setdefault((i,j),[]).append((k,h))
        f=1 if i==j else 2
        cross+=4*L*h*lm[i]*lm[j]*f*W*S
        diagonal+=2*h*h*um[i]*um[j]*f*S*S
        deg[i]+=h*um[j]
        if i!=j: deg[j]+=h*um[i]
        C+=f*h*um[i]*um[j]
        count+=1
    return cross,diagonal,4*S*sum(d*d*u for d,u in zip(deg,um)),C*C,count
values=[line(k) for k in range(1,A//2+1)]
C,E,J,H,n=map(sum,zip(*values))
den=4*W*W*S**4*N
price=F(C-E-J-H,den)
print('slots, positive, directions +/- (units 1e-14):',len(fees),n,C*10**14//den,*[ceil(e*10**14,den) for e in (E,J,H)])
print('saving down; two caps up 1e-14',down(price*10**14),*[up((F(j,10**12)-price)*10**14) for j in (4753045909558,4748594742231)])
def test():
    # Prime neighbours in the full subfamily n=3*q*r*s, q=5 or 7; no floating logs.
    from math import isqrt
    from functools import lru_cache
    X=2**24
    P=bytearray(b'\x01')*(2*X+3); P[:2]=b'\0\0'
    for p in range(2,isqrt(2*X+2)+1):
        if P[p]:
            P[p*p::p]=bytes((2*X+2-p*p)//p+1)
    @lru_cache(None)
    def v(p): return ((p**125).bit_length()-1)//3
    def tag(i,j,r):
        return S//(N*W)*sum(t*min(max(r-k,0),1) for k,t in lookup.get((i,j),[]))
    for sign in (-2,2):
        count=pos=trip=neg=loss=0
        for q in (5,7):
            for r in range(q+1,isqrt(2*X//(3*q))+1):
                if not P[r]: continue
                t=3*q*r
                for s in range(max(r,X//t)+1,2*X//t+1):
                    if not (P[s] and P[t*s+sign]): continue
                    z=[v(p) for p in (3,q,r,s)]
                    if sum(z)<N: continue
                    count+=1
                    zs=[]
                    for i,j in combinations(range(4),2):
                        zs.append(tag(z[i],z[j],min(z[t] for t in range(4) if t!=i and t!=j)))
                    lev=sum(zs)
                    if not lev: continue
                    pos+=1; trip+=sum(t>0 for t in zs)>1
                    x,y,b,_=z
                    def T(t):
                        return max(0,min(x,y,t,x+y-t))
                    a=wt[b//25] if b<D else 0
                    Q=(517*(T(A)-T(A-b))+1728*T(D)+(a-1728)*T(D-b))*(S//10**6)
                    if b>=D:
                        assert Q>=0
                        continue
                    neg+=Q<0
                    R=G[x]+G[y]-G[x+y]+G[b]-G[b+x]-G[b+y]+G[b+x+y]
                    gap=min(R*R,Q*Q)-min(R*R,(Q+lev)**2)
                    loss+=gap>0
                    assert gap<=2*lev*min(abs(R),max(0,-Q))
        print('toy',sign,count,pos,trip,neg,loss)
if __name__=='__main__': test()
