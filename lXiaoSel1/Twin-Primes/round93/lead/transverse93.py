"""R92c/R93a: character-cube tests and beta=0 true lists.
No test of asymptotics, arithmetic input is from our own bias87.py.
Run with assertions enabled.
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

# The compact-group model: Heisenberg(F17), phase on its x-quotient.
# sigma(x,y,z)=(L*x,y,L*z) preserves the law xy' in the last coordinate.
q=17
L=3
N=6
I=range(1,N+1)
slopes=[0,1,-1]
assert len({pow(L,k,q) for k in range(16)})==16
def coeff(t,k):
    return (pow(t,2,q)+pow(t,-3,q))%q if k==0 else coeff(t*pow(L,k,q)%q,0)
def delta(a,h,f):
    return lambda k:(f(k+h)-pow(L,a*h,q)*f(k))%q
# Keep both phase powers 2 and -3. Check only cubes satisfying (3);
# the leading power alone survives ALL admissible cubes.
def cube():
    count=0; roots=set()
    for hh in product([h for h in range(1-N,N) if h],repeat=3):
        for k in I:
            if k+sum(h for h in hh if h<0)<1 or k+sum(h for h in hh if h>0)>N:continue
            count+=1
            power=[]
            for s in [2,-3]:
                z=pow(L,s*k,q)
                for a,h in zip(slopes,hh):z=z*(pow(L,s*h,q)-pow(L,a*h,q))%q
                f=lambda j:pow(L,s*j,q)
                for a,h in zip(slopes,hh):f=delta(a,h,f)
                assert f(k)==z
                power.append(z)
            assert power[0]!=0
            for t in range(1,q):
                f=lambda j:coeff(t,j)
                for a,h in zip(slopes,hh):f=delta(a,h,f)
                z=(power[0]*t*t+power[1]*pow(t,-3,q))%q
                assert f(k)==z
                if not z:roots.add(t)
    assert count>0
    print('cubes',count,'both powers: t excluded',len(roots),'of',q-1)
cube()
# One Cauchy step: compare the whole histogram at k+h,k after the
# re-indexing, not just its average.  Arbitrary nonlinear phases in F_j.
def action(g,t):
    x,y,z=g;u=pow(L,t,q)
    return (u*x%q,y,u*z%q)
def phi(j,g):
    x,y,z=g
    return (j*x*y+x*z+y*y*z+j*x+z*z)%q
def verify():
    points=list(product(range(q),repeat=3))
    old=Counter();new=Counter()
    a,d,b=1,-1,0
    for k,h in [(1,4),(4,-3)]:
        old.clear();new.clear()
        f=lambda j:pow(L,2*j,q)
        def value(t,g):
            w=action(g,-a*t)
            return (f(t)*w[0]+phi(1,action(w,d*t))+phi(2,action(w,b*t)))%q
        for g in points:
            old[(value(k+h,g)-value(k,g))%q]+=1
            u=delta(a,h,f)(k)*g[0]
            for j,c in [(1,d),(2,b)]:
                u+=phi(j,action(g,c*(k+h)))-phi(j,action(g,c*k+a*h))
            new[u%q]+=1
        assert old==new and sum(old.values())==q**3
    print('Cauchy histograms verified',2*q**3)
verify()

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
    # W_s = chi^s(2) g_1(s) g_3(2s); use w_s=W_s/sqrt(p).
    # First lift the integer coefficients D(t) before grouping by x+3y.
    D=[a.lift(sum(y*W[t*s%m] for s,y in enumerate(P))) for t in range(m)]
    assert all(abs(v)<=a.ub for v in D) and D[:m//2]==D[m//2:]
    A=[0]*p
    l=U.index(2)
    for i,x in enumerate(U):
        for j,y in enumerate(U):
            A[(x+3*y)%p]+=D[(l+i+2*j)%m]
    assert all(A[j]==A[-j] for j in range(1,p))
    # Independent modular factorization without changing variables.
    def g(b,s):
        return sum(Z[b*u%p]*W[j*s%m] for j,u in enumerate(U))%Q
    ww=[W[l*s%m]*g(1,s)*g(3,2*s)%Q for s in range(m)]
    assert all(ww)
    assert (sum(x*y for x,y in zip(ww,P))-sum(x*y for x,y in zip(A,Z)))%Q==0
    pieces=[(x*l,x*u) if x>=0 else (x*u,x*l) for x,(l,u) in zip(A[1:],cs[1:])]
    sr=isqrt(p*R*R)
    box0=[F(A[0]*R+2*sum(y),a.den*p*r) for y in zip(*pieces) for r in (sr,sr+1)]
    tot=(min(box0),max(box0))
    assert tot[1]-tot[0]<F(1,10**26)
    box=(tot[0]*10**12//1,-(-tot[1]*10**12//1))
    print('signed',h,'A0',A[0],'enclosure *1e12',box,'hash',sha256(','.join(map(str,A)).encode()).hexdigest())
    return A
assert raw(2)==raw(-2)
print('PASS')
