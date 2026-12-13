"""Finite checks of identities in six-cycle.md and six-switch.md.
Only standard library. The sheaf and limit arguments are not checked.
"""
from fractions import Fraction as F
from itertools import combinations,product
from math import gcd
assert __debug__
def param(s,r,l,h):
    return (-F(1,2)+s+r/3-l/4, -F(1,2)+s+r/2-l/3,
            -F(1,2)+5*s/6+r/2, -F(1,2)+5*s/6+r/3+h/24,
            -1+3*s/2+r,-1+3*s/2+r/2+h/2)
r=F('.1031')
h1=F('.28701')
l2,h2=F('.2856'),F('.28578')
assert h1-F('.0015')<l2<l2+F('.00015')<h2<F('.536')-F('.24999')+F('.0015')
blocks=[(s,s-F('.24999'),h1) for s in (F('.49999'),F('.536'))]
blocks +=[(s,l2,h2) for s in (F('.536'),F('.537'))]
top=F(-1)
for s,l,h in blocks:
    e=param(s,r,l,h);top=max(top,*e)
    print('s,beta lo,hi',*[float(u) for u in (s,l,h)],'worst exponent',max(e))
assert top==-F(1,30000)
# Six-mark codimension: each pair of ratio-difference characters is independent.
edges=[tuple((j==a)-(j==b+3) for j in range(6)) for b in range(3)
           for a in (b,(b+1)%3)]
chars=[tuple(x-y for x,y in zip(u,v)) for u,v in combinations(edges,2)]
assert len(chars)==15
for u,v in combinations(chars,2):
    assert any(a*d!=b*c for (a,b),(c,d) in combinations(zip(u,v),2))
print('independent pairs',len(list(combinations(chars,2))))
# Test (3) in the integral group ring, modulo the cyclotomic sum.
def raw(p):
    I=range(1,p)
    inv={x:pow(x,-1,p) for x in I}
    def add(f,g,sgn=1):return [x+sgn*y for x,y in zip(f,g)]
    def mul(f,g):
        r=[0]*p
        for i,x in enumerate(f):
            for j,y in enumerate(g):r[(i+j)%p]+=x*y
        return r
    def bar(f):return f[0:1]+f[:0:-1]
    def shift(f,h):return f[-h:]+f[:-h]
    def rawK(a,n):
        r=[0]*p
        for x in I:
            if n==2:r[(x+a*inv[x])%p]+=1
            else:
                for y in I:r[(x+y+a*inv[x]*inv[y])%p]+=1
        return r
    G={x:rawK(x,2) for x in I};H={x:rawK(x,3) for x in I}
    for A,B in product(I,repeat=2):
        left=[1]+[0]*(p-1);right=[0]*p
        for t in I:
            left=add(left,shift(mul(H[A*t%p],bar(H[B*t%p])),t))
            if t!=1:
                r=mul(G[B*t%p],G[A*t*inv[(1-t)%p]%p])
                right=add(right,[p*y for y in r])
        diff=add(left,right,-1)
        assert len(set(diff))==1
        assert left==bar(left)
    # T^3 and T coefficients with T at infinity, after z=1/t:
    # (1+c eta^2/(6 T^2))^-3 contributes -3/6;
    # combining 2 and 4 gives 3 for the T term.
    assert ((4-2*3*pow(6,-1,p))-3)%p==0
    # Geometric changes of variables: row ratio determinant and
    # transpose obstruction are cubic roots only in both directions.
    for a,b in product(I,repeat=2):
        c,d=b*inv[a]**2%p,a*inv[b]**2%p
        assert c*c*d%p==inv[a]**3%p and d*d*c%p==inv[b]**3%p
    return (p-1)**2
print('prime-field pairs and scaling',sum(raw(p) for p in (5,7,11,13)))
# Exponent version of (3) normalized by (1), all lengths as powers,
# sampled only; the uniform argument is in six-switch.
def probe(t):
    n=0
    for a,a2,b,c in product(range(t+1),repeat=4):
        if a+a2+b+c>t:continue
        for R,M in product(range(0,2*t+1,2),repeat=2):
            bound=max(-4*M,-2*t,2*t-4*R,3*t-4*R-4*M)
            raw=2*t-4*R+(a+a2+b)+2*c-2*min(M,b+c)-2*min(M,a+a2+b+c)
            raw+=2*max(R-t,-a-c)+2*max(R-t,-a2-c)
            assert raw<=bound
            n+=1
    return n
print('completion probes',probe(12))
