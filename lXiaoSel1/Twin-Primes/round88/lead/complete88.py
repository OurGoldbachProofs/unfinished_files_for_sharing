"""R88a: true lists at beta=0; construct and rigorously verify a binary
completion. Greedy choice is a finite diagnostic, not an asymptotic algorithm.
Stdlib only. Raw DFT and exact field setup imported from the R87a test."""
from pathlib import Path
from contextlib import redirect_stdout
from io import StringIO
import sys,cmath
from math import isqrt
from hashlib import sha256
from fractions import Fraction
assert __debug__
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round87'/'lead'))
with redirect_stdout(StringIO()):
    import bias87 as a
p,m,Q,W,Z,U=a.p,a.m,a.Q,a.W,a.Z,a.U
gen=[10,66,98,70,22,106,62,110,102]
S=set(gen+[-s%m for s in gen])
assert (p,m,len(S))==(257,256,18)
Wc=[cmath.exp(2j*cmath.pi*j/m) for j in range(m)]
Zc=[cmath.exp(2j*cmath.pi*j/p) for j in range(p)]
def tform(v,sign):
    t=[sum(w*Zc[sign*x*u%p] for x,w in enumerate(v)) for u in U]
    return [sum(y*Wc[-sign*i*j%m] for j,y in enumerate(t)) for i in range(m)]
Ac=tform(a.A,1);Cc=tform(a.C,-1)
edges={(i,j) for i in range(1,m) for j in range(1,m)
      if (i-j)%4 and (i+j)%4 and (2*i-3*j)%4 and not (j%4==2 and i==(2*j)%m) and (i-j)%2==0}
target={e for e in edges if sum(e)%m in S}
def neg(e):return (-e[0]%m,-e[1]%m)
assert all(neg(e) in edges and neg(e)!=e for e in edges)
assert len(target)==1116 and len(edges)==3968
# Cosine enclosures in units 2^-320. From cos(pi/2)=0, halve 6 times.
K=2**320;lo=hi=0
for _ in range(6):
    lo,hi=isqrt((K+lo)*K//2),isqrt((K+hi)*K//2)+1
cs=[(K,K),(lo,hi)]
while len(cs)<m//2:
    products=[2*x*y for x in cs[1] for y in cs[-1]]
    cs.append((min(products)//K-cs[-2][1],-(-max(products)//K)-cs[-2][0]))
assert max(y-x for x,y in cs)<K//2**120
def exact(E,raw):
    assert all(neg(e) in E for e in E)
    vals={k:sum(raw[i*k%m,j*k%m] for i,j in E)%Q for k in range(1,m,2)}
    b=[a.lift(sum(W[-k*j%m]*y for k,y in vals.items())*pow(m//2,-1,Q)) for j in range(m//2)]
    assert max(map(abs,b))<=a.ub
    assert all(sum(v*W[j*k%m] for j,v in enumerate(b))%Q==y for k,y in vals.items())
    assert all(b[j]==-b[m//2-j] for j in range(1,m//2))
    nums=[(x*lo,x*hi) if x>=0 else (x*hi,x*lo) for x,(lo,hi) in zip(b,cs)]
    lower=Fraction(sum(v for v,w in nums),a.den*K)
    upper=Fraction(sum(w for v,w in nums),a.den*K)
    assert upper-lower<Fraction(1,10**28)
    return b,lower,upper
def show(name,E,raw):
    b,l,u=exact(E,raw)
    print(name,'edges',len(E),'basis0',b[0],'basis sha256',sha256(','.join(map(str,b)).encode()).hexdigest())
    print('  enclosure times 10^12:',l*10**12//1,-((-u)*10**12//1))
    return b,l,u
def row(h,extra=None):
    G=[sum(W[j*d%m]*Z[-h*u%p] for j,u in enumerate(U))%Q for d in range(m)]
    Gc=[sum(Wc[j*d%m]*Zc[-h*u%p] for j,u in enumerate(U)) for d in range(m)]
    raw={(i,j):a.Ahat[i]*a.Cbar[j]*G[(i-j)%m]%Q for i,j in edges}
    if extra is None:
        approx={(i,j):(Ac[i]*Cc[j]*Gc[(i-j)%m]).real/a.den for i,j in edges}
        value=sum(approx[e] for e in sorted(target))
        extra=set()
        for c,e in sorted((approx[e]+approx[neg(e)],e) for e in edges-target if e<neg(e)):
            if c<0 and -c<=value:
                value+=c;extra.update([e,neg(e)])
        print('greedy floating residual',value)
    assert not extra.intersection(target) and extra<=edges
    print('h',h,'extra sha256',sha256(';'.join('%d,%d'%e for e in sorted(extra)).encode()).hexdigest())
    b,l,u=show('target',target,raw)
    c,v,w=show('extra',extra,raw)
    d,x,y=show('completed',target|extra,raw)
    assert all(x+y==z for x,y,z in zip(b,c,d))
    assert 628774<l<=u<628775 and w<0
    assert len(extra)==80 and 1308531966683<x*10**12<=y*10**12<1308531966684
    for j,u in enumerate(U):
        assert (sum(G[i]**2*W[-i*j%m] for i in range(m))-m*sum(Z[-h*(v+u*pow(v,-1,p))%p] for v in U))%Q==0
    # Additional numerical diagnostic of identity (3), over all z mod 257.
    vals=[sum(Gc[i]**2*Wc[-i*j%m] for i in range(m))/m for j in range(m)]
    sums=[sum(Zc[-h*(v+u*pow(v,-1,p))%p] for v in U) for u in U]
    err=max(abs(x-y) for x,y in zip(vals,sums))
    maxi=max(map(abs,sums))
    print('Kloosterman floating checks:',err,maxi,'Weil',2*p**.5)
    assert err<1e-8 and maxi<2*p**.5
    return extra,(b,c,d)
E,t=row(2)
assert row(-2,E)==(E,t)
print('PASS')
