"""R90b. Reuse our X=2^21 integer vectors, p=257, beta=0.
All edge selections use integer enclosures; no floats for decisions.
Only our own earlier pure-stdlib checks are imported."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import sys
assert __debug__
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'round89'/'lead'))
with redirect_stdout(StringIO()):
    import row89 as r
t,a,p,m,Q,U,W,Z=r.t,r.a,r.p,r.m,r.Q,r.U,r.W,r.Z
E=t.edges
S=t.S
def sig(i,j):return (2*i-3*j)%m
def quad(i,j):return (i*j+3*i+5*j)%m
def carrier():
    # Check the joint per-frequency factorization in the large prime field.
    g=4
    T=pow(5,(Q-1)//(g*m),Q)
    assert pow(T,g,Q)==W[1] and pow(T,g*m//2,Q)==Q-1
    tt=[pow(T,j,Q) for j in range(g*m)]
    def om(j):return tt[j%(g*m)]
    iv=pow(g,-1,Q)
    for d in (1,2,-1,127):
        lam=(d*pow(-3,-1,m))%m
        def carry(s,k):
            return iv*sum(om(lam*(s+m*u)**2-m*k*u) for u in range(g))%Q
        v=[[carry(s,k)*om(-k*s)%Q for k in range(g)] for s in range(m)]
        f=[[om(-lam*(2*i)**2+k*2*i+g*d*3*i) for k in range(g)] for i in range(m)]
        z=[[om(-lam*(-3*j)**2-k*3*j+g*d*5*j) for k in range(g)] for j in range(m)]
        for i in range(m):
            for j in range(m):
                s=sig(i,j)
                assert sum(v[s][k]*f[i][k]*z[j][k] for k in range(g))%Q==W[d*quad(i,j)%m]
    print('carry identities',4*m*m)
def box(l,u):
    assert u-l<F(1,10**25)
    return (l*10**12//1,-(-u*10**12//1))
def digest(V):return sha256(';'.join('%d,%d'%e for e in sorted(V)).encode()).hexdigest()
def best(V,raw):
    # Enumerate all distinct nonempty proper cyclic cuts on the occupied bins.
    D={}
    for i,j in V:D.setdefault(quad(i,j),set()).add((i,j))
    A=sorted(D)
    n=len(A)
    z=[r.cert(D[s],raw)[:2] for s in A]
    options=[(0,0,-1,0)]
    for l in range(n):
        x=y=F(0)
        for b in range(n if l==0 else n-1):
            u,v=z[(l+b)%n]
            x+=u;y+=v
            options.append((x,y,l,b+1))
    x,y,l,b=max(options)
    assert max((u for v,u,i,j in options if (i,j)!=(l,b)),default=-1)<x
    if b==0:return set(),(0,0),len(options)
    start=A[l]
    size=1+(A[(l+b-1)%n]-start)%m
    R={e for e in V if (quad(*e)-start)%m<size}
    assert R==set.union(*(D[A[(l+k)%n]] for k in range(b)))
    return R,(start,size),len(options)
def row(h,prior=None):
    G=[sum(W[j*d%m]*Z[-h*u%p] for j,u in enumerate(U))%Q for d in range(m)]
    raw={(i,j):a.Ahat[i]*a.Cbar[j]*G[(i-j)%m]%Q for i,j in E}
    print('row',h)
    def give(name,A):
        parts=[r.cert(V,raw) for V in A]
        B=set.union(*A)
        assert len(B)==sum(map(len,A))
        l,u,d,e,v,w=[sum(k) for k in zip(*parts)]
        print(name,len(B),'Re,Im,sum|labels| *10^12',box(l,u),box(d,e),box(v,w))
        return (l,u,d,e,v,w)
    parts=[{e for e in E if sig(*e)==s} for s in sorted(S)]
    base=give('all',parts)
    if prior is None:
        R,I,N=zip(*(best(V,raw) for V in parts))
        print('choices',sum(N),'intervals',list(zip(sorted(S),I)))
        print('sha256 adaptive',digest(set.union(*R)))
    else:R=prior
    opt=give('adaptive',R)
    levels=[(1,3,4),(1,1,36)]
    sets=[{(i,j) for i,j in E if pow(b*i+c*j,2,m)==d} for b,c,d in levels]+[set.union(*parts)]
    print('intersections',len(sets[0]&sets[1]),len(sets[0]&sets[2]),len(sets[1]&sets[2]),len(set.intersection(*sets)))
    terms=[give('raw'+str(l),[V]) for l,V in enumerate(sets)]
    hits=[]
    seen=set()
    for (b,c,_),V in zip(levels+[(2,-3,0)],sets):
        H=V-seen
        seen|=V
        for s in sorted({(b*i+c*j)%m for i,j in H}):
            hits.append({(i,j) for i,j in H if (b*i+c*j)%m==s})
    net=give('first',hits)
    print('naive Re *10^12',box(sum(v[0] for v in terms),sum(v[1] for v in terms)),'first-hit groups',len(hits))
    assert net[2]<=0<=net[3]
    return R,base,opt,terms,net
carrier()
one=row(2)
assert row(-2,one[0])==one
print('PASS')
