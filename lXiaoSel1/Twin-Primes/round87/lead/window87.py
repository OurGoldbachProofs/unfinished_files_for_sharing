"""R87d. Same exact truth table and cuts as R87a/c, p=257. No external libraries."""
from math import gcd
from collections import Counter
from contextlib import redirect_stdout
from io import StringIO
from hashlib import sha256
from itertools import product
import cmath
assert __debug__
with redirect_stdout(StringIO()):
    import bias87 as a
p,m,Q,W,Z,U=a.p,a.m,a.Q,a.W,a.Z,a.U
assert (p,m)==(257,256)
S=sorted((2+4*i)%m for i in range(-10,10))
r=len(S)
assert all(m//gcd(m,s)==128 for s in S)
def energy(T):
    return sum(t*t for t in Counter(sum(v)%m for v in product(T,repeat=3)).values())
E3=energy(S)
assert E3**2>p**5 and r*r>p
print("labels",S,"E3",E3,"sqrt p",p**.5)
SS={(s+t)%m for s in S for t in S}
taper=Counter((s-t)%m for s in SS for t in S)
assert all(taper[s]==r for s in S) and len(taper)==3*r-2
for mult in [Counter(S),taper]:
    den=max(mult.values())
    assert all(mult[s]==mult[-s%m] for s in range(m))
    four=[sum(v*W[-k*s%m] for s,v in mult.items())*pow(m*den,-1,Q)%Q for k in range(m)]
    assert all(sum(W[k*s%m]*v for k,v in enumerate(four))%Q==
               mult[s]*pow(den,-1,Q)%Q for s in range(m))
    approx=sum(abs(sum(v*cmath.exp(-2j*cmath.pi*k*s/m) for s,v in mult.items())/(m*den))
               for k in range(m))
    print("weight support, divisor, Wiener diagnostic:",len(mult),den,approx)
    def run(h):
        G=[sum(W[j*d%m]*Z[-h*u%p] for j,u in enumerate(U))%Q for d in range(m)]
        bins=[0]*m;counts=[0]*m
        # matrix of M_{c z} T_{z^2}: physical multiplier transformed by DFT, then times W^(2ki)
        # DFT of the permuted additive phases is a cyclic shift of their coefficients.
        c=-h
        for k in (0,1,3,43,169,255):
            assert all(sum(W[j*d%m]*Z[c*u*U[k]%p] for j,u in enumerate(U))%Q==
                       W[-k*d%m]*G[d]%Q for d in range(m))
        for i in range(1,m):
            for j in range(1,m):
                if not ((i-j)%4 and (i+j)%4 and (2*i-3*j)%4):continue
                if j%4==2 and i==2*j%m:continue
                s=(i+j)%m;d=(i-j)%m
                assert (2*i-d)%m==s
                bins[s]+=a.Ahat[i]*a.Cbar[j]*G[d]
                counts[s]+=1
        imgs=[(u,sum(v*bins[u*s%m] for s,v in mult.items())%Q) for u in range(1,m,2)]
        deg=m//2
        V=tuple(a.lift(sum(W[-u*j%m]*b for u,b in imgs)*pow(deg,-1,Q)) for j in range(deg))
        assert 2*den*a.ub<Q and all(abs(t)<=den*a.ub for t in V)
        assert all(sum(c*W[u*j%m] for j,c in enumerate(V))%Q==b for u,b in imgs)
        assert all(V[j]==-V[deg-j] for j in range(1,deg))
        assert V[0]
        print("h,edges,denom,constant,digest",h,sum(counts[s] for s in mult),den*a.den,V[0],
              sha256(','.join(map(str,V)).encode()).hexdigest())
        print("real diagnostic",sum(c*cmath.exp(2j*cmath.pi*j/m) for j,c in enumerate(V)).real/(den*a.den))
        return V
    assert run(2)==run(-2)
print('PASS')
