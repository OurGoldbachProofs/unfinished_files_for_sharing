"""R87c exact finite witness; imports the already audited beta=0 local count machinery."""
from fractions import Fraction as F
from hashlib import sha256
from math import isqrt, gcd
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from itertools import product, permutations
assert __debug__
with redirect_stdout(StringIO()):
    import bias87 as a
p,m,Q,z,W,Z,om,U=a.p,a.m,a.Q,a.z,a.W,a.Z,a.om,a.U
assert p==257 and m==256
# 18 symmetric product labels with small 3-sum energy, all local order 128.
H=[58,66,74,78,94,98,106,114,126]
S=sorted(H+[-s%m for s in H])
r=len(S)
assert r*r>p and all(m//gcd(m,s)==128 for s in S)
def energy(T,j):
    B=Counter(sum(t)%m for t in product(T,repeat=j))
    return sum(n*n for n in B.values())
E=energy(S,3)
print('S, r, E2, E3', S,r,energy(S,2),E)
assert E==564636 and E**5<p**12
# Exact diagonal bound in our trace. Count all cycles by fixed s and one permutation.
def delta(pi):
    T=[[(2*sum(int(pi[t]==k)-int(t==k) for t in range(j))-int(k==j)) for k in range(3)] for j in range(3)]
    a,b,c=T
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
           +a[1]*(b[2]*c[0]-b[0]*c[2])
           +a[2]*(b[0]*c[1]-b[1]*c[0]))
ds=[delta(pi) for pi in permutations(range(3))]
assert all(x%2 for x in ds)
print('determinants',ds)
def diagonal(S):
    T=set(S)
    count=0
    for s in product(S,repeat=3):
        for u,v in product(S,repeat=2):
            t=(u,v,(sum(s)-u-v)%m)
            if t[2] not in T:continue
            A=[];B=[];d=0
            for x,y in zip(s,t):
                A.append((2*d-x)%m)
                B.append((2*d+y-2*x)%m)
                d+=y-x
            if sorted(A)==sorted(B):count+=1
    return count
n=diagonal(S)
print('balanced labels', n, 'over', E)
assert n<=6*r**3
# Exact scalar on the same sparse-deleted table, normalized as in bias87.py.
def run(h):
    G=[sum(W[j*d%m]*Z[-h*u%p] for j,u in enumerate(U))%Q for d in range(m)]
    bins=[0]*m
    count=[0]*m
    for i in range(1,m):
        for j in range(1,m):
            if not ((i-j)%4 and (i+j)%4 and (2*i-3*j)%4):continue
            if j%4==2 and i==2*j%m:continue
            bins[(i+j)%m]+=a.Ahat[i]*a.Cbar[j]*G[(i-j)%m]
            count[(i+j)%m]+=1
    assert len({count[s] for s in S})==1
    print('h,edges/sign',h,sum(count[s] for s in S))
    # Reconstruct the power basis of Q(zeta_256). Additive root relabellings
    # cancel; odd multiplicative root powers relabel the simultaneous indices.
    imgs=[(u,sum(bins[u*s%m] for s in S)%Q) for u in range(1,m,2)]
    deg=m//2
    V=tuple(a.lift(sum(W[-u*j%m]*b for u,b in imgs)*pow(deg,-1,Q)) for j in range(deg))
    assert all(abs(t)<=a.ub for t in V)
    assert all(sum(c*W[u*j%m] for j,c in enumerate(V))%Q==b for u,b in imgs)
    assert all(V[j]==-V[deg-j] for j in range(1,deg))
    assert V[0]!=0
    print('den, first coefficients, SHA256 of csv',a.den,V[:8],
          sha256(','.join(map(str,V)).encode()).hexdigest())
    import cmath
    print('real diagnostic',sum(c*cmath.exp(2j*cmath.pi*j/m) for j,c in enumerate(V)).real/a.den)
    return V
assert run(2)==run(-2)
print('PASS')
