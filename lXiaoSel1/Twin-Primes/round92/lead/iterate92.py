"""R92b: small exact path polynomials and the genuine p=257 signed row.
Only arithmetic interfaces; no numerical test can certify the uniform theorem.
Run without -O.  Uses the local R87a prime lists and splitting-field setup.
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
def walk(p,kmax=6):
    # P(x,y)=x^3/y - y/x + 2xy, multiple mixed powers.
    # No division by sqrt(p): use unnormalised phases.
    G=range(1,p);m=p-1
    P=[[(pow(x,3,p)*pow(y,-1,p)-y*pow(x,-1,p)+2*x*y)%p for y in G] for x in G]
    # First method: integer paths, accumulating additive exponents.
    # Record the p coefficients of every trace.
    T=[[0]*p for _ in range(kmax)]
    for start in range(m):
        v=[[0]*p for _ in range(m)]
        v[start][0]=1
        for step in range(2*kmax):
            nv=[[0]*p for _ in range(m)]
            for x,row in enumerate(v):
                for y,col in enumerate(nv):
                    phase=(-P[y][x] if step%2 else P[x][y])
                    for r,b in enumerate(row): col[(r+phase)%p]+=b
            v=nv
            if step%2:
                for r,b in enumerate(v[start]): T[step//2][r]+=b
    # Independent modular matrix route: test *every* Fourier frequency,
    # including the zero frequency. CRT product exceeds the exact count.
    primes=[];bound=1
    for i in range(1,10**5):
        q=1+i*p
        if not prime(q):continue
        primes.append(q);bound*=q
        if bound>m**(2*kmax):break
    assert bound>m**(2*kmax)
    for k,t in enumerate(T,1):
        assert sum(t)==m**(2*k)
        assert all(t[j]==t[-j] for j in range(1,p))
    for q in primes:
        z=next(t for i in range(2,q) if (t:=pow(i,(q-1)//p,q))!=1)
        for f in range(p):
            Z=[pow(z,j*f,q) for j in range(p)]
            D=[[sum(Z[i-j] for i,j in zip(u,v))%q for v in P] for u in P]
            R=D
            for k,t in enumerate(T):
                if k:
                    R=[[sum(a*b for a,b in zip(row,col))%q for col in zip(*D)] for row in R]
                assert (sum(R[j][j] for j in range(m))-sum(c*b for c,b in zip(t,Z)))%q==0
    print('walk',p,'kmax',kmax,'CRT',len(primes),'zero slots',*[t[0] for t in T])
for p0 in [5,7,11,13,17,19]:
    walk(p0)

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
    # The Legendre modulation is integer-valued. Keep each recovered
    # coefficient *before* summing over the fibres of Laurent F(z).
    A=[0]*p
    D=[]
    for t,z in enumerate(U):
        b=a.lift(sum(y*W[t*s%m] for s,y in enumerate(P)))
        assert abs(b)<=a.ub
        D.append((pow(z,3,p)+2*pow(z,-1,p))%p)
        A[D[-1]]+=(-1)**t*b
    assert all(A[j]==A[-j] for j in range(1,p))
    zz=[sum((-1)**t*Z[r]*W[s*t%m] for t,r in enumerate(D))%Q for s in range(m)]
    assert (sum(x*y for x,y in zip(zz,P))-sum(x*y for x,y in zip(A,Z)))%Q==0
    assert all(zz)
    pieces=[(x*l,x*u) if x>=0 else (x*u,x*l) for x,(l,u) in zip(A[1:],cs[1:])]
    # w_s=(1/m) sum_z chi^{m/2}(z)e_p(z^3+2/z) chi^s(z).
    tot=[F(A[0]*R+2*sum(y),a.den*m*R) for y in zip(*pieces)]
    assert tot[1]-tot[0]<F(1,10**26)
    box=(tot[0]*10**12//1,-(-tot[1]*10**12//1))
    print('signed',h,'F image',len(set(D)),'A0',A[0],'enclosure *1e12',box,'hash',sha256(','.join(map(str,A)).encode()).hexdigest())
    return A
assert raw(2)==raw(-2)
print('PASS')

