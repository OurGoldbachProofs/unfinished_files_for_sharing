"""R97-L11 finite products, exact parity sums and packet certificates.
No PNT, asymptotic lower bound, or prime-shift error is inferred here.
"""
from fractions import Fraction as Q
from math import prod,isqrt
from functools import lru_cache
from random import Random
assert __debug__
@lru_cache(None)
def fac(m):
    assert m%2==1 and m>0
    p=3
    out=[]
    while p*p<=m:
        while not m%p:out.append(p); m//=p
        p+=2
    if m>1:out.append(m)
    return tuple(out)
def lc(m):return (-1)**len(fac(m))
def pr(m):return len(fac(m))==1
def c(m):return prod(Q(p-1,p-2) for p in set(fac(m)))
def phi(m):return prod(p-1 for p in fac(m))
def sq(m):return len(fac(m))==len(set(fac(m)))
def b(m):return Q(int(sq(m)),prod(p-2 for p in fac(m)))
@lru_cache(None)
def divs(m):
    d=[1]
    for p in set(fac(m)):d.extend([a*p for a in d])
    return tuple(sorted(d))
Y=1536
E=[d for d in range(1,88,2) if sq(d)]
P=[p for p in E if pr(p)]
a={m:c(m)*(1-lc(m)) for m in range(Y+1,2*Y,2)}
model={d:sum(w for m,w in a.items() if not m%d) for d in E}
D0=prod(1+Q(1,p*(p-2)) for p in P)
tests=0
for d in E:
    assert Q(c(d),d)*prod(1+Q(1,p*(p-2)) for p in P if d%p)==D0/phi(d)
    z=Q()
    for j in range(1,2*Y//d+1,2):
        if d*j<=Y:continue
        assert c(d*j)==c(d)*sum(b(r) for r in divs(j) if not any(d%q==0 for q in fac(r)))
        for p in divs(j):
            if any(d%q==0 for q in fac(p)):continue
            z+=c(d)*b(p)*(1-lc(d)*lc(p)*lc(j//p))
            tests+=1
    assert z==model[d]
M0=sum(w for m,w in a.items() if pr(m))
assert M0>0
g=Random(8713)
num=odd=even=0
for r in range(32):
    u={d:g.randrange(-8,7) for d in E}
    u[1]=1
    if r==0:u={d:(1 if d==1 else d%9) for d in E}
    raw=sum(u[d]*model[d] for d in E)
    dual=debit=Q()
    for m,w in a.items():
        v=sum(u.get(d,0) for d in divs(m))
        dual+=w*v
        debit+=w*max(0,-v)
        if v<0:
            assert not pr(m)
            if lc(m)<0:odd+=1
            else:
                assert not w
                even+=1
        num+=1
    assert dual==raw
    assert dual+debit>=M0
    if not r:assert debit==0
assert even and odd
print(len(E),'Euler densities;',tests,'expanded terms;',num,'packet evaluations')
print('odd/even negative values',odd,even,'prime count',sum(pr(m) for m in a))

