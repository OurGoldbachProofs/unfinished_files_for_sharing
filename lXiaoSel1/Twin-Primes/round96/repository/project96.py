"""R96r-B. Exact arithmetic; no compilation. Python >=3.10."""
from fractions import Fraction as F
from itertools import combinations,product
from math import prod,gcd,factorial
assert __debug__
def exp_partial(t,n):
    return sum(t**i/factorial(i) for i in range(n+1))
m=30
sd=sum(F(2**i,i*factorial(i)) for i in range(1,m+1))
sd+=2*F(2**(m+1),(m+1)*factorial(m+1))
assert sd < F('3.684')
assert exp_partial(F('7.4')-sd,m)*F('.0244')>1
assert F('.0375')/F('.0101')>F('3.7')
assert 4*F('.0375')==F('.30')/2
assert 1-4*F('.0051')==F('.9796')
assert 2*F('.0051')>F('.01')*F('1.01')
assert F('1.01')-F('.002')>F('1.005')>F('1.003')
res=F('.00093659')-F('.00088992')/(F('.9796')*F('.9756'))
assert res>F('.0000054')
print('fixed-power remaining lower',float(res))

low=(5,7,11);high=(13,17,19);axis=low+high
A=39;Z=104
def parts(P):
    return [frozenset(S) for k in range(len(P)+1) for S in combinations(P,k)]
ls=parts(low);hs=parts(high)
laws=[d for d in parts(axis) if prod(d)<=Z and prod(d.intersection(low))<=A]
assert frozenset([5,7]) in laws and frozenset([7,11]) not in laws
assert frozenset([7,13]) in laws and frozenset([7,17]) not in laws
g={p:F(1,p-1) for p in axis}
def law(P,d):
    return prod((g[p] if p in d else 1-g[p]) for p in P)
def odds(d):
    return prod(g[p]/(1-g[p]) for p in d)
H=sum(odds(d) for d in laws)
def B(hits):
    return (sum(prod((g[p]-int(p in hits))/(1-g[p]) for p in d) for d in laws)/H)**2
assert B(set())==1
U={l:H*sum(law(high,h)*B(l|h) for h in hs) for l in ls}
assert min(U.values())>=0 and sum(law(low,x)*v for x,v in U.items())==1
sq={}
for d in ls:
    for fixed in parts(sorted(d)):
        den=sum(law(low,x) for x in ls if x&d==fixed)
        num=sum(law(low,x)*v for x,v in U.items() if x&d==fixed)
        assert num<=4**len(d)*den
    un=sum(law(low,x)*v*prod(int(p in x)-g[p] for p in d) for x,v in U.items())
    sq[d]=un*un/prod(g[p]*(1-g[p]) for p in d)
    assert sq[d]<=64**len(d)*prod(g[p] for p in d)
assert sq[frozenset()]==1
M=prod(low);units=[a for a in range(M) if gcd(a,M)==1]
qs=[31,37,41,43,53,59,61,67,71,73,101]
for h in (-2,2):
    rows={q:[U[frozenset(p for p in low if (m*q+h)%p==0)] for m in units] for q in qs}
    assert all(sum(v)==len(units) for v in rows.values())
    count=0
    for q,r in product(qs,repeat=2):
        exact=sum(x*y for x,y in zip(rows[q],rows[r]))/len(units)
        corr={p:(F(1) if (q-r)%p==0 else -g[p]/(1-g[p])) for p in low}
        pred=sum(w*prod(corr[p] for p in d) for d,w in sq.items())
        assert exact==pred
        assert abs(exact-1)<=prod(1+64*g[p]*abs(corr[p]) for p in low)-1
        count+=1
    print('h, #divisors, H0, units, ordered pairs',h,len(laws),H,len(units),count)
