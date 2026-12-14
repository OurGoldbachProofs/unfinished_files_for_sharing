"""Paper diagnostics for universal and near-degree; only Python standard library.
The Gauss tables use floating point to cross-check identities, never bounds in the proof.
"""
from cmath import exp, pi
from fractions import Fraction as F
from itertools import product
from math import sqrt
from collections import Counter
from random import Random

def verify(x,y,eps=4e-10):
    assert abs(x-y)<=eps*max(1,abs(x),abs(y)),(x,y)
def gauss(p):
    m=p-1
    a=next(i for i in range(2,p) if len({pow(i,t,p) for t in range(m)})==m)
    e=lambda t:exp(2j*pi*t)
    g=[sum(e(x*k/m+pow(a,k,p)/p) for k in range(m))/sqrt(p) for x in range(m)]
    for x in range(m): verify(abs(g[x]),1 if x else 1/sqrt(p))
    for c in range(1,p):
        j=pow(a,c,p)
        for x in range(m):
            v=sum(e(x*k/m+(j*pow(a,k,p)%p)/p) for k in range(m))/sqrt(p)
            verify(v,g[x]*e(-x*c/m))
    b=lambda u,x:g[x%m].conjugate()*g[(x-u)%m]
    def B(s,d,u):return 2*sum(b(u,x)*b(u,x+d).conjugate() for x in range(s%2,m,2))
    for u in range(1,m):
        for k in range(m):
            verify(abs(sum(b(u,x)*e(-x*k/m) for x in range(m))/m), int(k!=0)/sqrt(p))
        for h in (0,1):verify(abs(sum(b(u,x) for x in range(h,m,2))),m/(2*sqrt(p)))
    for d,u in product(range(1,m),repeat=2):
        verify(B(0,d,u)+B(1,d,u),-2*m/p)
    for d in range(1,m):
        for h,i in product(range(2),repeat=2):
            verify(abs(sum(B(h,u,d) for u in range(i,m,2))*2/m),m/p)
            verify(abs(sum(B(h,d,u) for u in range(i,m,2))*2/m),m/p)
    # Compare the direct matrix Gram fourth trace to all labelled rectangles.
    tests=0
    bb={(h,d,u):B(h,d,u) for h,d,u in product(range(2),range(m),range(m))}
    def direct(w):
        K=[[sqrt(p)/m*w[(i+j)%m]*g[(i-j)%m] for i in range(m)] for j in range(m)]
        gram=[[sum(K[k][j].conjugate()*K[k][i] for k in range(m)) for i in range(m)] for j in range(m)]
        exact=sum(abs(z)**2 for row in gram for z in row)
        s=sum(w[x]*w[(x+d)%m]*w[(x+u)%m]*w[(x+d+u)%m]*bb[x%2,d,u] for x,d,u in product(range(m),repeat=3))
        verify(exact,s*p**2/m**4)
        return exact
    if m<=6: samples=product(range(2),repeat=m)
    else:
        rand=Random(p)
        samples=[[(i//2)%2 for i in range(m)], [int(i*i%m<5) for i in range(m)]]
        samples += [[rand.randrange(2) for i in range(m)] for _ in range(3)]
    for w in samples:
        r=sum(w); trace=hit=0; seen=[]
        if r**4>p**3:continue
        for t in range(1,m,2):
            g2=[w[i]+w[(i-t)%m] for i in range(m)]
            k=sum(a==2 for a in g2)
            old=direct(g2); new=direct([int(a>0) for a in g2])
            trace+=old; hit+=k; tests+=2
            seen.append((k,old,new))
        assert hit<=r*r
        # Simultaneous Markov selection, comparing with the empirical means, no fitted asymptotic constant.
        assert any(k*m<=8*r*r and old*m<=8*trace+1e-7 for k,old,new in seen)
    return p,tests

def slopes():
    # All exponents of p written as alpha + beta*kappa, exact rationals.
    n=0
    for j in range(1,401):
        e=F(j,400); d=e/10
        angle=F(4)+3*d
        fcut=2+d
        block=3+5*d; neg=3+4*d
        assert angle/2>fcut and 1+fcut<neg<block<3+6*d<3+e
        assert 1+angle/2+d/4-neg==-9*d/4
        assert F(1,2)-fcut/4==-d/4
        assert 2*block<16 and d/4>e/60
        n+=1
    return n

def tree():
    # Equality patterns of bipartite walks, every edge repeated.
    def canonical(k,strand=()):
        if len(strand)==k:
            yield strand
            return
        for j in range(max(strand,default=-1)+2):
            yield from canonical(k,strand+(j,))
    total=0
    for k in range(1,6):
        for i,j in product(canonical(k),repeat=2):
            m=Counter((i[l],j[l]) for l in range(k))
            m.update((i[(l+1)%k],j[l]) for l in range(k))
            if min(m.values())<2:continue
            v=len(set(i))+len(set(j))
            assert v-1<=len(m)<=k
            total+=1
    return total

if __name__=='__main__':
    print("p and paired trace diagnostics", [gauss(p) for p in (3,5,7,11,13,17,19,23,29)])
    print("slope cases / nonzero walk patterns",slopes(),tree())
