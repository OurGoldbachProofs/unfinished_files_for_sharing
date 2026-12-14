"""R89b. Same genuine p=257 row, beta=0. Integer moment identities
and certified intervals for the sum of per-label absolute values.
Use our own earlier row scripts for inputs, no external files."""
from contextlib import redirect_stdout
from fractions import Fraction as F
from io import StringIO
from math import isqrt
from pathlib import Path
import sys
assert __debug__
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round88'/'lead'))
with redirect_stdout(StringIO()):
    import complete88 as t
a,p,m,Q,U,W,Z=t.a,t.p,t.m,t.Q,t.U,t.W,t.Z
assert (a.X,p,m)==(2**21,257,256)
def moment(V,H):
    dual=[H[i]*H[-i]*(-1)**i%Q for i in range(1,m)]
    C=[sum(V[x]*V[x*z%p] for x in U) for z in U]
    total=sum(V[1:])
    l2=p*(m*C[0]-total**2)
    l4=p*p*(m*sum(x*x for x in C)-total**4)
    assert 0<l4<=l2*l2<Q and (sum(dual)-l2)%Q==0
    assert (sum(x*x for x in dual)-l4)%Q==0
    ipr=F(l4,l2**2)
    assert ipr**4*p**3<1
    print('participation',ipr,'effective count',float(1/ipr))
    return l2,ipr
sa,ia=moment(a.A,a.Ahat)
sb,ib=moment(a.C,a.Cbar)
assert a.base==F(sa*sb,4*m*m)
def cert(E,raw):
    # Cyclotomic ring Z[w]/(w^128+1). The three transforms lose
    # dependence on the additive root under simultaneous unit rescaling.
    values={k:sum(raw[k*i%m,k*j%m] for i,j in E)%Q for k in range(1,m,2)}
    b=[a.lift(sum(W[-k*j%m]*y for k,y in values.items())*pow(m//2,-1,Q))
       for j in range(m//2)]
    assert max(map(abs,b))<=a.ub
    assert all(sum(v*W[k*j%m] for j,v in enumerate(b))%Q==y for k,y in values.items())
    cs=t.cs+[(-y,-x) for x,y in t.cs]
    def dot(angles):
        z=[(v*l,v*h) if v>=0 else (v*h,v*l) for v,(l,h) in zip(b,angles)]
        return sum(l for l,h in z),sum(h for l,h in z)
    l,h=dot(cs)
    r,s=dot([cs[(m//4-k)%m] for k in range(m//2)])
    def min2(x,y):
        return 0 if x<=0<=y else min(x*x,y*y)
    lo=isqrt(min2(l,h)+min2(r,s))
    hi=isqrt(max(l*l,h*h)+max(r*r,s*s))+1
    return tuple(F(v,a.den*t.K) for v in (l,h,r,s,lo,hi))
def row(h):
    G=[sum(W[j*d%m]*Z[-h*u%p] for j,u in enumerate(U))%Q for d in range(m)]
    raw={(i,j):a.Ahat[i]*a.Cbar[j]*G[(i-j)%m]%Q for i,j in t.edges}
    out=[]
    for A,B,S in [(1,1,t.S),(1,2,{s%m for s in range(-36,37,4) if s}),(2,-3,t.S)]:
        parts=[{(i,j) for i,j in raw if (A*i+B*j)%m==s} for s in sorted(S)]
        E=set.union(*parts)
        assert len(S)==18 and len(E)==sum(map(len,parts)) and all(parts)
        z=[sum(column) for column in zip(*(cert(V,raw) for V in parts))]
        l,u,d,e,v,w=z
        assert d<=0<=e and max(u-l,w-v,e-d)<F(1,10**26)
        _,l0,u0=t.exact(E,raw)
        assert max(l,l0)<=min(u,u0)
        def box(l,h):return (l*10**12//1,-((-h)*10**12//1))
        print(h,A,B,len(E),'signed x10^12',box(l,u),'absolute x10^12',box(v,w))
        out.append(tuple(z))
    return out
assert row(2)==row(-2)
print('PASS')

