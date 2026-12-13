"""Local and convolutional checks for rough-core.md; no input analytic theorem is verified."""
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import gcd,prod
from random import Random
assert __debug__
rng=Random(821941)
# Prime identities are distinguished by index; weights are thousandths of a half-percent.
# Scale 2000 gives the exact four cut points 927,928 and 468,470.
def c(v):return min(1,max(0,v-927))
def b(v):return min(1,max(0,F(470-v,2)))
def check(u,t):
    assert 2000<=sum(x*y for x,y in zip(u,t))<=2010
    zero=(0,)*len(u)
    def val(v):return sum(x*y for x,y in zip(u,v))
    def div(v):return product(*(range(y+1) for y in v))
    def sub(v,d):return tuple(x-y for x,y in zip(v,d))
    def mu(v):return prod([1,-1][x] if x<2 else 0 for x in v)
    def th(v):return prod([1,-2,1][x] if x<3 else 0 for x in v)
    def U(v):return 1-c(val(v))
    @cache
    def line(v):return sum(F(1,2)-c(val(d)) for d in div(v))
    @cache
    def UU(v):return sum(U(d)*U(sub(v,d)) for d in div(v))
    @cache
    def logU(v):
        if v==zero:return F(0)
        # log derivative: L U = U * L(log_* U).
        return F(val(v)*U(v)-sum(val(d)*logU(d)*U(sub(v,d)) for d in div(v) if d!=v),val(v))
    lam=F(1,t[0]) if len(t)==1 else F(0)
    explicit=lam-sum(mu(d)*c(val(sub(t,d))) for d in div(t))
    correction=sum(th(d)*b(val(d))*line(sub(t,d)) for d in div(t))
    W=explicit+correction
    assert W==logU(t)+F(1,2)*sum(th(d)*b(val(d))*UU(sub(t,d)) for d in div(t))
    p=sorted([x for x,y in zip(u,t) for _ in range(y)],reverse=True)
    if p[0]>=928 or sum(p[2:])<=468:assert W==0
    if len(u)==3 and t==(1,1,1) and max(p)<=928:
        g=[1-c(x) for x in u]
        assert W==2*prod(g)-2*sum(b(x)*prod(a for j,a in enumerate(g) if j!=i) for i,x in enumerate(u))
        if min(p)>=470 and max(p)<=927:assert W==2
    return W
n=0
for e in range(1,11):
    check((F(2000,e),),(e,))
    n+=1
for y in (F(927),F(1855,2),F(928),F(901),F(800),F(1531,2),F(766)):
    check((y,2000-2*y),(2,1));n+=1
for h in (467,468,469,470,510,600):
    for i in (600,700,765,799,926,927,F(1855,2),928):
        if 2000-h-i>0:check((h,i,2000-h-i),(1,1,1));n+=1
for r in range(2,8):
    for _ in range(38):
        cuts=sorted([0,2005]+rng.sample(range(1,2005),r-1))
        u=tuple(y-x for x,y in zip(cuts,cuts[1:]))
        check(u,(1,)*r);n+=1
print('Dirichlet log, cancellation, support and triples:',n,'profiles')
# Exact tilted Selberg calculation for all 32 random choices.
primes=(5,7,11,13,17)
alpha={p:F(p+3,p*p+3) for p in primes}
def subset(v):return (p for p in primes if v%p==0)
def a(d):return prod(alpha[p] for p in subset(d))
def ht(d):return prod(alpha[p]/(1-alpha[p]) for p in subset(d))
def mob(d):return prod(-1 for p in subset(d))
for choices in product((0,1),repeat=len(primes)):
    Q=prod(p for p,i in zip(primes,choices) if i)
    D=[d for d in range(1,110) if Q%d==0]
    G=sum(ht(d) for d in D)
    l={d:sum(mob(r//d)*mob(r)*ht(r) for r in D if r%d==0)/(G*a(d)) for d in D}
    assert l[1]==1 and all(abs(l[d])<=ht(d)/a(d) for d in D)
    assert sum(l[d]*l[e]*a(d*e//gcd(d,e)) for d in D for e in D)==1/G
print('Tilted Selberg quadratic form: 32 prime sets')
# Local CRT products for H_i and J_i; p>176 and k=37.
for p in (179,181,211,257,521):
    for erase in (False,True):
        k=36+erase
        for bit in (False,True):
            base=range(1,p) if not bit else [0]
            # Positions 1..36; erased label has no zero test.
            def val(j,t):return F(1-p*(t==j and j<=36),p-1) if j else F(1)
            S=F(0)
            for i,j,mul in [(0,0,1),(0,1,72),(1,1,36),(1,2,36*35)]+([(0,37,2),(37,37,1),(1,37,72)] if erase else []):
                S+=mul*abs(sum(val(i,t)*val(j,t) for t in base)/len(base))
            if bit:assert S==(1+F(k,p-1))**2
            else:
                aH=38 if erase else 36
                assert abs(S-1-F(aH,p))<F(5000,p*p)
print('Local second-moment contractions: 5 primes, 2 supports, 2 bits')