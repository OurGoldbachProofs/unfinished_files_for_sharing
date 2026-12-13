"""Exact coefficient certificate for R13 cycle-cap.md. Stdlib only, Python 3.10+.

The default unit is 1/20, atom cap 9/20. A simplex vertex lists
the k group masses. The barycentric polynomial coefficients are
integers after the common denominator is cleared. There is no
evaluation grid or floating point in the proof.
"""
from fractions import Fraction as F
from math import comb, lcm
from collections import defaultdict

cap = F(9, 20)
terms = ((12, F(1)), (6, -F(1, 8)), (3, F(7, 200)))
required = {2:F(7,10000),3:F(8,1000)}

def z0(N):
    return 1 - N*(1-cap)**(N-1) + comb(N,2)*(1-2*cap)**(N-1)

normal = sum(c*z0(N) for N,c in terms)

def lerp(x, y, t):
    return tuple((1-t)*a+t*b for a,b in zip(x,y))

def clip(vertices, index, cut, side):
    """Half-plane clip of an ordered convex polygon; skip zero-area duplicates."""
    out = []
    for x,y in zip(vertices, vertices[1:]+vertices[:1]):
        s,t = (x[index]-cut)*side, (y[index]-cut)*side
        if s >= 0:
            out.append(x)
        if s*t<0:
            out.append(lerp(x,y,s/(s-t)))
    return out

def pieces():
    bounds = [F(0),1-2*cap,cap,F(1,2)]
    assert bounds == sorted(bounds)
    for a,b in zip(bounds,bounds[1:]):
        yield [(a,1-a),(b,1-b)]
    polys = [[(F(0),F(0),F(1)),(F(0),F(1,2),F(1,2)),(F(1,3),)*3]]
    for i in range(3):
        for cut in (cap,2*cap):
            polys=[q for p in polys for side in (-1,1)
                   if len(q:=clip(p,i,cut,side))>=3]
    area=F(0)
    for p in polys:
        for i in range(1,len(p)-1):
            x,y,z=p[0],p[i],p[i+1]
            area+=abs((y[0]-x[0])*(z[1]-x[1])-(z[0]-x[0])*(y[1]-x[1]))/2
            yield [x,y,z]
    assert area == F(1,12)

def add(P,Q,c=1):
    out=defaultdict(int,P)
    for a,b in Q.items():
        out[a]+=c*b
    return {a:b for a,b in out.items() if b}

def mul(P,Q):
    out=defaultdict(int)
    for i,x in P.items():
        for j,y in Q.items():
            out[tuple(a+b for a,b in zip(i,j))]+=x*y
    return {a:b for a,b in out.items() if b}

def certificate(vertices):
    k=len(vertices)
    D=lcm(cap.denominator,*(v.denominator for u in vertices for v in u))
    one={(0,)*k:1}
    def linear(xs):
        return {tuple(int(i==j) for j in range(k)):int(x*D)
                for i,x in enumerate(xs) if x}
    def powers(base):
        out=[one]
        for j in range(12):
            out.append(mul(out[-1],base))
        return out
    total=powers(linear([F(1)]*k))
    A=[one]+[{} for _ in range(12)]
    for values in zip(*vertices):
        t=linear(values)
        V=powers(t)
        V[0]={}
        for i in (1,2):
            cut=i*cap
            assert max(values)<=cut or min(values)>=cut
            if min(values)<cut:
                continue
            adjusted=powers(linear([x-cut for x in values]))
            for j in range(i,13):
                V[j]=add(V[j],mul(t,adjusted[j-1]),(-1)**i*comb(j,i))
        nextA=[{} for _ in range(13)]
        for n in range(1,13):
            for j in range(1,n+1):
                nextA[n]=add(nextA[n],mul(A[n-j],V[j]),comb(n,j))
        A=nextA
    # All products have total homogeneous degree 12 after multiplying by
    # (D*sum beta_i)^(12-N).  Weighted sum is the nonconstant density.
    C=lcm(*(c.denominator for _,c in terms))
    phi={}
    for N,c in terms:
        phi=add(phi,mul(A[N],total[12-N]),int(C*c))
    assert set(phi)<=set(total[12])
    return min(normal-F(phi.get(a,0),C*b) for a,b in total[12].items())

def main():
    if not __debug__:
        raise RuntimeError("Run without optimization.")
    assert F(9,10)<normal<F(901,1000)
    assert sum(abs(c)*N*(N-1) for N,c in terms)/500000 < F(272,10**6)
    assert 1-4*F(3,4)**12+6*F(1,2)**12-4*F(1,4)**12 < F(88,100)
    print("normal =",normal)
    records=[(len(v),certificate(v)) for v in pieces()]
    for k in (2,3):
        entries=[c for kk,c in records if k==kk]
        print("k =",k,"cells =",len(entries),"minimum exact coefficient margin =",min(entries))
        assert len(entries)==(3 if k==2 else 6)
        assert min(entries)>required[k]
    print("all rational comparisons passed")

if __name__=="__main__":
    main()