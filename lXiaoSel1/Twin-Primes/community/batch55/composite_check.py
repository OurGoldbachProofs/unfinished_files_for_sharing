"""Exact finite CRT/Fourier checks for B55, not an analytic estimate."""
from fractions import Fraction as Q
from itertools import product
from math import gcd, lcm

def divpoly(a, b):
    a = list(a)
    out = [0] * max(1, len(a)-len(b)+1)
    for j in range(len(a)-len(b), -1, -1):
        z = a[j+len(b)-1]
        out[j] = z
        for i, coeff in enumerate(b):
            a[i+j] -= z*coeff
    return out, a

cache = {}
def cyclo(n):
    if n not in cache:
        a = [-1] + [0]*(n-1) + [1]
        for d in range(1, n):
            if n%d == 0:
                a, r = divpoly(a, cyclo(d))
                assert not any(r)
        cache[n]=a
    return cache[n]

def logs(l):
    n=l-1
    g=next(g for g in range(2,l) if len({pow(g,j,l) for j in range(n)})==n)
    return {pow(g,j,l):j for j in range(n)}

def circ(a,b):
    n=len(a)
    return list(sum(a[i]*b[(j-i)%n] for i in range(n)) for j in range(n))

def zeros_at_primitive(a):
    _,r=divpoly(a,cyclo(len(a)))
    return not any(r)

def local(l, xi, chi, B, M):
    n=l-1
    lg=logs(l)
    f=[0]*M
    for x in range(l):
        y=(x+B)%l
        if x and y:
            f[((-xi*lg[x]-chi*lg[y])*(M//n))%M]+=l
    if xi==chi==0:
        f[0]-=n*n
    return f

def check_local():
    counts={}
    for l in (5,7,11,13,17,19,23):
        n=l-1
        for i,j,B in product(range(n),range(n),range(l)):
            f=local(l,i,j,B,n)
            sq=circ(f,[f[-k%n] for k in range(n)])
            if not (i or j):
                want=(n if B==0 else 1)**2
                k="PP"
            elif not i or not j:
                want=0 if B==0 else l*l
                k="mixed"
            else:
                want= (l*n)**2*int((i+j)%n==0) if B==0 else l*l*(1 if (i+j)%n==0 else l)
                k="NN"
            sq[0]-=want
            assert zeros_at_primitive(sq), (l,i,j,B)
            counts[k,B==0]=counts.get((k,B==0),0)+1
    return counts

def residue_view(f, shape, S):
    m=len(shape)
    ret={}
    for x in f:
        z=Q(0)
        for mask in range(1<<m):
            if mask & ~S:
                continue
            averaged=(~S|mask)&((1<<m)-1)
            vals=[f[u] for u in f if all(u[i]==x[i] for i in range(m) if not (averaged>>i)&1)]
            z+=(-1)**mask.bit_count()*Q(sum(vals),len(vals))
        ret[x]=z
    return ret

def check_tensor():
    ell=(5,7)
    n=tuple(l-1 for l in ell)
    M=lcm(*n)
    L=[logs(l) for l in ell]
    U=list(product(*(range(1,l) for l in ell)))
    f={x:(7*x[0]+9*x[0]*x[1]+x[1])%13 for x in U}
    g={x:(x[0]+8*x[0]*x[1]+3*x[1])%17 for x in U}
    e=lambda xi,x: sum(i*lg[z]*(M//ni) for i,lg,z,ni in zip(xi,L,x,n))%M
    def charpoly(a,xi):
        res=[0]*M
        for x,v in a.items():
            res[e(xi,x)]+=v
        return res
    chars=list(product(*(range(ni) for ni in n)))
    cf={z:charpoly(f,z) for z in chars}
    cg={z:charpoly(g,z) for z in chars}
    by={m:[z for z in chars if sum((1<<i) for i,x in enumerate(z) if x)==m] for m in range(4)}
    A=(2,3)
    total=0
    for b in product(*(range(2) for _ in ell)):
        loc={(i,h,k):local(l,h,k,b[i],M) for i,l in enumerate(ell) for h in range(n[i]) for k in range(n[i])}
        for S,T in product(range(4),repeat=2):
            fl,gr=residue_view(f,n,S),residue_view(g,n,T)
            actual=Q(0)
            for x,y in product(U,repeat=2):
                a=Q(1)
                for i,l in enumerate(ell):
                    a*=l*int((A[i]*x[i]+b[i]-y[i])%l==0)-1
                actual+=a*fl[x]*gr[y]
            rhs=[0]*M
            for xi,ch in product(by[S],by[T]):
                z=circ(circ(circ(cf[xi],cg[ch]),loc[0,xi[0],ch[0]]),loc[1,xi[1],ch[1]])
                k=e(xi,A)
                rhs=[a+z[(j-k)%M] for j,a in enumerate(rhs)]
            rhs[0]-=actual*(n[0]*n[1])**2
            assert zeros_at_primitive(rhs),(S,T,b,actual,rhs)
            total+=1
    return total

def check_additive():
    checks=0
    for h,k in ((5,7),(5,11),(7,11)):
        d=h*k
        a=[i for i in range(d) if gcd(d,i)==1]
        for j in range(d):
            hist=[0]*d
            for ai in a:
                hist[(ai*j)%d]+=1
            hist[0]-=(h*int(j%h==0)-1)*(k*int(j%k==0)-1)
            assert zeros_at_primitive(hist)
            checks+=1
    return checks

beta=(Q(".004"),Q(".006"))
b=sum(beta)
assert 2*b+Q(".474")==Q(".494") and b < Q(".0158")
maxq=[]
for s in (beta[0],beta[1],b):
    xs=(Q("1.974")+2*s,Q("1.9201")+s,Q("1.9842"))
    maxq.append(max(xs))
assert max(maxq)==Q("1.994")
assert 2-min(beta)/2==Q("1.998")
print("local characteristic/principal cases:",check_local())
print("full tensor masks:",check_tensor(),"additive primitive fractions:",check_additive())
print("active max square:",*[str(x) for x in maxq],"low remainder power",Q("1.998"))
