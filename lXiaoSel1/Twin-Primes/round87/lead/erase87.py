"""R87e: exact integer interpolation and soft cover for one previous true table.
Tiny fixed degrees for algebra, not the asymptotic cut parameters. Standard library."""
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from math import gcd,isqrt
from fractions import Fraction as F
from hashlib import sha256
from itertools import product
import cmath
assert __debug__
with redirect_stdout(StringIO()):
    import bias87 as a
p,m,Q,W,Z,U=a.p,a.m,a.Q,a.W,a.Z,a.U
H=[10,66,98,70,22,106,62,110,102]
S=set(H+[-s%m for s in H])
r=len(S)
assert (p,m,r)==(257,256,18) and r*r>p
def conv(A,B):
    out=Counter()
    for x,u in A.items():
        for y,v in B.items():out[(x+y)%m]+=u*v
    return out
D=Counter(S);P2=conv(D,D);P3=conv(D,P2)
V=conv(P3,Counter({(-s)%m:k for s,k in P2.items()}))
e2=sum(t*t for t in P2.values());e3=sum(t*t for t in P3.values())
assert sum(V[s] for s in S)==e3 and sum(V.values())==r**5
assert max(V.values())**2<=e2*e3 and e2**2<=r*e3
a0=F(e3,2*r);B=isqrt(e2*e3)+1
def cheb(d,x):
    a,b=1,x
    for _ in range(d):a,b=b,2*x*b-a
    return a
def window(v):
    assert v<=B
    return 1-(cheb(3,(B+a0-2*v)/(B-a0))/cheb(3,(B+a0)/(B-a0)))**2
R={s for s in S if V[s]<a0}
assert sum(v*v for v in conv(conv(Counter(R),Counter(R)),Counter(R)).values())*2<=e3
P=[window(V[s]) for s in range(m)]
# The bad quotient in fixed column i=1 is 2-s=0 mod 4.
# At this test p the entire target set hits that single bad column.
x=[F(gcd(2-s,m).bit_length()-1,8) for s in range(m)]
T=[1-(1-v)**8 if v>F(1,8) else F(0) for v in x]
assert all((T[s]>0)==(s%4==2) for s in range(m))
# Make the heavy-column mask symmetric by doing the same for i=-1.
T=[1-(1-T[s])*(1-T[-s%m]) for s in range(m)]
C=[1-(1-P[s])*(1-T[s])*(s not in S) for s in range(m)]
assert all(0<=w<=1 and w==C[-s%m] for s,w in enumerate(C))
assert all(C[s]==1 for s in S)
print("r,E2,E3,maxV,cap,low",r,e2,e3,max(V.values()),B,sorted(R))
def rows(h):
    G=[sum(W[j*d%m]*Z[-h*u%p] for j,u in enumerate(U))%Q for d in range(m)]
    bins=[0]*m;cnt=[0]*m
    for i,j in product(range(1,m),repeat=2):
        if not ((i-j)%4 and (i+j)%4 and (2*i-3*j)%4):continue
        if j%4==2 and i==2*j%m:continue
        bins[(i+j)%m]+=a.Ahat[i]*a.Cbar[j]*G[(i-j)%m]
        cnt[(i+j)%m]+=1
    def pair(s):
        vals=[(k,(bins[s*k%m]+bins[-s*k%m])%Q) for k in range(1,m,2)]
        out=[a.lift(sum(W[-k*j%m]*y for k,y in vals)*pow(m//2,-1,Q)) for j in range(m//2)]
        assert all(abs(x)<=a.ub for x in out)
        assert all(sum(v*W[j*k%m] for j,v in enumerate(out))%Q==y for k,y in vals)
        assert all(out[j]==-out[m//2-j] for j in range(1,m//2))
        return out
    labels={s:pair(s) for s in range(2,m//2,4)}
    assert all(not C[k] or k%4==2 for k in range(m))
    result=[]
    for name,Bs in [("target",D),("merged",C)]:
        basis=[sum(F(Bs[s])*v[j] for s,v in labels.items())/a.den for j in range(m//2)]
        assert basis[0]
        digest=sha256(','.join(map(str,basis)).encode()).hexdigest()
        re=sum(complex(x)*cmath.exp(2j*cmath.pi*j/m) for j,x in enumerate(basis)).real
        print(h,name,"edges",sum(cnt[s] for s in range(m) if Bs[s]),"mass",float(sum(Bs[s] for s in range(m))))
        print("constant",basis[0],"digest",digest,"real diagnostic",re)
        result.append(basis)
    return result
assert rows(2)==rows(-2)
print("PASS")
