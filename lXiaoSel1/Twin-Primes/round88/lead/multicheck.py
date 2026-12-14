"""R88b: arithmetic check for multiple affine prescriptions on the same true p-row.
Python stdlib only.  p=257 is *not* the asymptotic p in multislant.md.
The fourth-trace identities are checked in a certified prime field, no
numerical upper bound inferred. True signed scalars carry interval certificates."""
from contextlib import redirect_stdout
from io import StringIO
from collections import Counter,defaultdict
from itertools import combinations
from math import gcd
assert __debug__
with redirect_stdout(StringIO()):
    import complete88 as t
a,p,m,Q,U,W,Z=t.a,t.p,t.m,t.Q,t.U,t.W,t.Z
assert (a.X,p,m)==(2**21,257,256)
def pm(*s): return {z%m for k in s for z in (k,-k)}
bands=[(1,1,pm(10,22,66,98)),(1,2,pm(12,16,48,80)),(2,-3,pm(10,18,38,102))]
L={(i,j) for i in range(m) for j in range(m)}
T=[{(i,j) for i,j in L if (A*i+B*j)%m in S} for A,B,S in bands]
un=set.union(*T); shared=set.intersection(*T)
assert (8,2) in shared & t.edges
ex=Counter(e for V in T for e in V)
print('all and retained multiplicity histogram',Counter(ex.values()),Counter(ex[e] for e in un&t.edges))
for i,j in combinations(range(3),2):
    A,B,S=bands[i];C,D,H=bands[j]
    g=gcd(A,B,C,D); k=gcd(m,g)*gcd(m,(A*D-B*C)//g)
    pairs={(x,y) for x in range(m) for y in range(m) if (A*x+B*y)%m==0 and (C*x+D*y)%m==0}
    assert len(pairs)==k and len(T[i]&T[j])<=k*len(S)*len(H)
    print('pair',i,j,'ker',k,'intersection',len(T[i]&T[j]),'retained',len(T[i]&T[j]&t.edges))
# Untwisted and twisted 4-cycles via complete sums, unnormalised G.
G=[sum(W[j*x%m]*Z[u] for j,u in enumerate(U))%Q for x in range(m)]
H=[sum(W[-j*x%m]*Z[-u%p] for j,u in enumerate(U))%Q for x in range(m)]
assert all((x*y)%Q in (1,p) for x,y in zip(G,H))
def gram(V):
    by=defaultdict(list);top=defaultdict(int)
    for i,j in V: by[i].append(j)
    for i,row in by.items():
        for j in row:
            for k in row:
                top[j,k]+=G[(i-j)%m]*H[(i-k)%m]
    return sum((z%Q)*(top[k,j]%Q) for (j,k),z in top.items())%Q
def twist(A,B,S):
    g=gcd(A+B,m)
    vals=defaultdict(int)
    for s in S:
        for d in range(m):
            if (s+A*d)%m not in S:continue
            for e in range(m):
                if (s+B*e)%m not in S or (s+A*d+B*e)%m not in S:continue
                for k in range(g):
                    vals[d,e,k]+=W[k*s*(m//g)%m]
    out=0
    for (d,e,k),b in vals.items():
        if b%Q==0:continue
        out+=b*sum(H[x]*H[(x+d-e)%m]*G[(x+d)%m]*G[(x-e)%m]*W[k*B*x*(m//g)%m] for x in range(m))
    return out%Q
for V,(A,B,S) in zip(T,bands):
    v=gram(V)
    assert v==twist(A,B,S)
    print('single',A,B,'full and retained edges',len(V),len(V&t.edges),'trace residues',v)
print('union full and retained edges',len(un),len(un&t.edges),'trace residues',gram(un),gram(un&t.edges))
def true_row(h):
    G=[sum(W[j*d%m]*Z[-h*u%p] for j,u in enumerate(U))%Q for d in range(m)]
    raw={(i,j):a.Ahat[i]*a.Cbar[j]*G[(i-j)%m]%Q for i,j in t.edges}
    def get(name,V):
        b,l,u=t.show(name,V&t.edges,raw)
        return b
    part=[get('single %d'%j,V) for j,V in enumerate(T)]
    two=[get('pair %d %d'%(i,j),T[i]&T[j]) for i,j in combinations(range(3),2)]
    three=get('triple',shared)
    union=get('union',un)
    assert all(sum(s[k] for s in part)-sum(s[k] for s in two)+three[k]==union[k] for k in range(m//2))
    return part,two,three,union
print('h=2');plus=true_row(2)
print('h=-2');assert true_row(-2)==plus
print('PASS')

