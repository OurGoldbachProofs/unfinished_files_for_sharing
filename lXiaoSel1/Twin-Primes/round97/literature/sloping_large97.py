"""R97-L10. Exact slope tests and a finite formal divisor lattice.

The exponent coordinates are discrete, not log data from prime samples.
For the lattice test the inner coefficients are truncated Moebius, since
collapse is algebraic for arbitrary coefficients supported on the radii.
The actual square and the orthogonality checks are in sloping_square97.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import prod
assert __debug__
N=10000
tests=Counter()
for k in range(4,61):
    for r in range(1,N//50+1):
        y=N//2-r
        for W in ( (2*k-1)*r, (2*k-2)*r ):
            # W is k times exponent of the small first modulus
            assert W+2*y*k <= N*k-r
            assert 12*W+7*y*k < 4*N*k
            assert 20*W+19*y*k < 10*N*k
            tests['budget']+=1
        assert F((k-1)*r,k) < y
        # Test the case e and the trigger consume the maximal radii.
        for e in (0,r//2,r,(2*k-2)*r//k,(2*k-1)*r//k):
            slack=(F((2*k-1)*r,k)-e)/2
            assert slack>=0 and e+slack/2==F((2*k-1)*r,k)-3*slack/2
            tests['slack']+=1

def powers(t):
    a=tuple(sorted(t))
    for j in range(len(a)+1):
        for s in combinations(a,j): yield frozenset(s)
def sign(t):return (-1)**len(t)

def lattice(k,weights):
    # Formal unit 1/N. The tiny trigger has size 1 and delta=2 units.
    # Every active support of such a row is generated inside these labels.
    n=frozenset(range(len(weights)))
    subs=list(powers(n)); one=subs[0]
    V={d:sum(weights[i] for i in d) for d in subs}
    assert V[n]==N and len(n)<=k+1
    sel={i for i,y in enumerate(weights) if 5<=N//2-y<=N//50}
    # 5/N is a fixed sub-window of allowed selection for all k>=4.
    R=lambda i:N//2-weights[i]
    h={};marked=set();sz=F(2*k-1,k)
    for d in subs[1:]:
        if len(d)>k:continue
        if not d&sel:
            if V[d]<=N//2-2:h[d]=N//2-V[d]
        elif len(d&sel)==1:
            q,=d&sel
            u=(sz*R(q)-V[d-{q}])/2
            if u>=2:h[d]=u;marked.add(d)
    for d in h:
        assert all(e==one or h[e]>=h[d] for e in powers(d))
        assert V[d]*100<=52*N
    # Model f. Build xi directly, by squaring the subset sum.
    f={d:sign(d)*max(0,N-2*V[d])**2 for d in subs}
    xi=Counter({one:N*N})
    for i,y in enumerate(weights):
        if y>N//2:continue
        if i not in sel:
            xi[frozenset((i,))]-=N*N
            continue
        us=[t for t in subs if k*V[t]<=(k-1)*R(i)]
        for a in us:
            for b in us:
                target=(a|b)|{i}
                assert target in marked
                xi[target]-=N*N*sign(a)*sign(b)
    if any(d and V[d]>N//2 and x for d,x in xi.items()):tests['overroot xi']+=1
    # Build child expansions and evaluate downward recursion.
    cc={};aa={};actual=Counter(f)
    for d in h:
        eligible=n-d
        g=next(i for i in range(k+1) if i not in d)
        # Trigger i is physical on this toy row only when its label has
        # the designated tiny weight and occurs in the complement.
        live=g in eligible and weights[g]==1
        c=Counter()
        js=[t for t in powers(eligible-{g} if live else eligible) if 4*V[t]<=h[d]]
        for a in js:
            for b in js:
                u=a|b;w=sign(a)*sign(b)
                c[u]+=w
                if live:c[u|{g}]-=(2*g+2)*w
        assert c[one]==1
        cc[d]=c
        aa[d]=f[d]-xi[d]-sum(aa[e]*cc[e][d-e] for e in powers(d) if e and e!=d)
        for j,w in c.items():
            l=d|j
            assert (l&sel)==(d&sel)
            assert l!=n
            if d in marked:
                i,=d&sel
                assert V[l-{i}]<=sz*R(i)
            else:assert V[l]<=N//2
            actual[l]-=aa[d]*w
    edges=set()
    for d in subs:
        if N//2-2<V[d]<=N//2:edges.add(d)
        if len(d&sel)==1:
            q,=d&sel
            if sz*R(q)-4<V[d-{q}]<=sz*R(q):
                tests['sloped edge']+=1
                edges.add(d)
        if d not in edges or d in h:
            assert actual[d]==xi[d]
        elif actual[d]!=xi[d]:tests['outside mismatch']+=1
    if not edges:
        assert sum(actual.values())==sum(xi.values())
        tests['exact full']+=1
    tests['lattice']+=1

for k in (4,5,6):
    for r in (20,50,100,150,199,200):
        for a in range(1,200,3):
            for b in (1, r//2, r-2, r+1):
                weights=(1,a,b,N//2-r,N//2+r-a-b-1)
                lattice(k,weights)
assert all(tests[w] for w in ('sloped edge','exact full','overroot xi'))
print(dict(tests))

