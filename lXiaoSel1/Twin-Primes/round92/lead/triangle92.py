"""R92a, elementary exact checks and the genuine p=257 beta=0 row.
No external inputs. Roots of unity for the small checks are evaluated in
a splitting field (so those are congruences, not exact complex equalities).
The final row uses bounded integer recovery and cosine enclosures.
"""
import sys
from math import gcd, factorial, isqrt
from fractions import Fraction as F
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
from hashlib import sha256
from itertools import product
from collections import Counter
assert __debug__

def prime(q):
    return q>=2 and all(q%i for i in range(2,isqrt(q)+1))
def split(p):
    m=p-1
    q=next(k*p*m+1 for k in range(1,1000) if prime(k*p*m+1))
    z=next(t for i in range(2,q) if (t:=pow(i,(q-1)//p,q))!=1)
    return q,[pow(z,i,q) for i in range(p)]
def triangle(p,u,v,r,s):
    assert max(abs(t) for t in (u,v,r,s))**2*4<p and r*v!=u*s
    G=range(1,p);m=p-1
    q,Z=split(p)
    k=r*v-u*s
    a,b=7,-2
    def P(x,d): return pow(x,d,p)
    U,V,R,S=([0]+[P(x,h) for x in G] for h in (u,v,r,s))
    # Direct, unnormalized row Gram, conjugating by negating both exponents.
    A=[[ (a*U[x]*V[y]+b*R[x]*S[y])%p for y in G] for x in G]
    D=[[sum(Z[i-j] for i,j in zip(z,w))%q for w in A] for z in A]
    t1=sum(D[i][j]*D[j][l]*D[l][i] for i,j,l in product(range(m),repeat=3))%q
    reps={}
    for x in G: reps.setdefault(min(x*V[y]%p for y in G),x)
    assert len(reps)==gcd(m,v)
    roots={x:next((d,y) for d in reps.values() for y in G if x*V[y]%p==d) for x in G}
    cache={}
    def F0(h,w):
        if (h,w) not in cache: cache[h,w]=sum(Z[(h*V[y]+w*S[y])%p] for y in G)%q
        return cache[h,w]
    t2=0;nf=0
    for z in reps.values():
        for X in G:
            for Y in G:
                E=[(1,X),(X,Y),(Y,1)]
                coeff=[(a*U[z]*(U[x]-U[y])%p,b*R[z]*(R[x]-R[y])%p) for x,y in E]
                if all(h*w for h,w in coeff):
                    c=[(roots[h][0],w*S[roots[h][1]]%p) for h,w in coeff]
                    for j in [1,2]:
                        e0,e1=coeff[0],coeff[j];z0,z1=c[0],c[j]
                        assert P(z1[1],v)*P(z0[1],-v)%p==P(e1[1],v)*P(e0[1],-v)*P(z1[0],s)*P(z0[0],-s)*P(e0[0],s)*P(e1[0],-s)%p
                    nf+=1
                else:c=coeff
                h,i,j=c
                t2+=sum(F0(h[0],h[1]*t%p)*F0(i[0],i[1]*t%p)*F0(j[0],j[1]*t%p) for t in powers(p,k))
    assert t2%q==t1*len(reps)%q
    print('triangle',p,(u,v,r,s),'mod',q,t1,'nonzero lifts',nf)
def powers(p,k,_D={}):
    if (p,k) not in _D: _D[p,k]=[pow(t,k,p) for t in range(1,p)]
    return _D[p,k]
for data in [(19,1,1,2,-2),(37,1,2,-2,-1),(41,3,2,-1,1),(41,3,2,1,-2),
             (37,1,3,-1,-2),(37,1,2,1,-2),(41,-1,-1,-2,-1),(67,-2,3,4,-1)]:
    triangle(*data)

# The same beta zero LP,Lf' lists as R87a, without the two L factors.
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round87'/'lead'))
with redirect_stdout(StringIO()):
    import bias87 as a
p,m,Q,W,Z,U=a.p,a.m,a.Q,a.W,a.Z,a.U
assert (p,m)==(257,256)
E={(i,j) for i in range(1,m) for j in range(1,m)
   if (i-j)%4 and (i+j)%4 and (2*i-3*j)%4 and not (j%4==2 and i==(2*j)%m) and (i-j)%2==0}
assert len(E)==3968
# Invariance under all simultaneous odd multipliers.
assert all((k*i%m,k*j%m) in E for k in range(1,m,2) for i,j in E)
def atan(n):
    # Alternating sum from j=0 to 59; omitted term at most 1/(121*n^121).
    return sum(F((-1)**j,(2*j+1)*n**(2*j+1)) for j in range(60))
pi0=16*atan(5)-4*atan(239)
assert F(20,121*5**121)<F(1,10**80)
R=10**50
def cosint(j):
    # Absolute angle error < 2/R; Taylor remainder <=4^96/96! < 1/R.
    t=(2*pi0*j*R/p)//1
    assert 0<t<4*R and 4**96*R<factorial(96)
    v=F(t*t,R*R);c=F(1)
    for i in range(47,0,-1):c=1-v*c/((2*i-1)*(2*i))
    u=c*R//1
    return u-3,u+4
cs=[None]+[cosint(j) for j in range(1,m//2+1)]
def raw(h):
    b=[sum(W[j*i%m]*Z[-h*u%p] for j,u in enumerate(U))%Q for i in range(m)]
    P=[0]*m
    for i,j in E:P[(2*i+3*j)%m]+=a.Ahat[i]*a.Cbar[j]*b[(i-j)%m]%Q
    # Coefficient of e_p(1/z), integral by rescaling and label Galois.
    A=[0]*p
    for t,z in enumerate(U):
        A[pow(z,-1,p)]=a.lift(sum(y*W[t*s%m] for s,y in enumerate(P)))
    assert max(map(abs,A))<=a.ub and all(A[j]==A[-j] for j in range(1,p))
    zz=[sum(Z[pow(z,-1,p)]*W[s*t%m] for t,z in enumerate(U))%Q for s in range(m)]
    assert (sum(x*y for x,y in zip(zz,P))-sum(x*y for x,y in zip(A,Z)))%Q==0
    pieces=[(x*l,x*u) if x>=0 else (x*u,x*l) for x,(l,u) in zip(A[1:],cs[1:])]
    # w_s=(4/m) sum_z e_p(1/z) chi^s(z).
    tot=[F(8*sum(y),a.den*m*R) for y in zip(*pieces)]
    assert tot[1]-tot[0]<F(1,10**26)
    box=(tot[0]*10**12//1,-(-tot[1]*10**12//1))
    print('signed',h,'enclosure *1e12',box,'hash',sha256(','.join(map(str,A)).encode()).hexdigest())
    return A
assert raw(2)==raw(-2)
print('PASS')

