"""Finite tests for three-switch.md, no imports outside Python's standard library."""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement,product
from math import prod
from collections import Counter
assert __debug__
rho=F('.0799')
def gate(s,step):
    lo=4*s-2+2*rho+F('.0003')
    hi=2-3*s-rho-F('.0003')
    assert F('.28701')<=hi and lo+step<=hi
    assert lo-s+F('.24999')<F('.0355')+s-F('.537')
    if step==F('.0006'):
        assert s-F('.537')+F('.016')>=F('.013')
        assert s-F('.537')+F('.0055')>=F('.002')
    d=1-F(3,2)*s-rho/2-hi/2
    j=1-F(3,2)*s-rho
    o=F(1,2)-rho/2-s+lo/4
    assert d>=F('.00015') and j>=F('.1146') and o>=F('.000075')
    print("s,overshoot,slack d,j,o", s,step,d,j,o)
for lo,hi,d in [
    ('.49999','.534','.013'),('.534','.537','.0006')]:
    for s in (lo,hi): gate(F(s),F(d))

def boundary(v,lo,hi):
    if v<=lo:return F(0)
    if v>=hi:return F(1)
    # transition values can be arbitrary on the open interval;
    # test a rational surrogate, not the smoothness
    return F(v-lo,hi-lo)
def U(v):
    return boundary(v,100,200)*boundary(9800-v,0,16)
def chi(v):
    return 1-boundary(v,1480,1596)

def Z4(x):
    # Group exact slot counts, with 3! orders divided by 3.
    return (2*sum(U(x[i]+x[j])*prod(U(x[k]) for k in range(4) if k!=i and k!=j)
                 for i,j in combinations(range(4),2))
            -6*sum(chi(x[i])*prod(U(x[j]) for j in range(4) if j!=i)
                 for i in range(4)))
def formula(x):
    return 6*(sum(map(chi,x))-1)*prod(map(U,x))
def eligible(x):
    assert sum(x)==20000
    return max(x)<9783 and all(abs(a+b-10000)>217 for a,b in combinations(x,2))
def brute(x):
    # 0=m, 1,2,3 are the free slots.
    a=0
    for slots in product(range(4),repeat=len(x)):
        if not {1,2,3}<=set(slots):continue
        sums=[sum(i for i,j in zip(x,slots) if j==k) for k in range(4)]
        a+=(-3)**slots.count(0)*chi(sums[0])*prod(map(U,sums[1:]))
    return F(a,3)
for x,z in [([3600,3600,3600,9200],-6),([1000,5800,6400,6800],0),
            ([1000,1800,7800,9400],0),([1300,1400,7600,9700],6),
            ([150,1200,9200,9450],3)]:
    assert eligible(x) and -brute(x)==formula(x)==z
n3=0
for a,b in combinations_with_replacement(range(200,10000,200),2):
    x=(a,b,20000-a-b)
    if x[2]>=b and eligible(x):
        assert brute(x)==2
        n3+=1
tests=Counter()
for a,b,c in combinations_with_replacement([150,450,1520,1550]+list(range(200,9800,200)),3):
    x=(a,b,c,20000-a-b-c)
    if x[3]>0 and eligible(x):
        z=formula(x)
        assert z==-Z4(x)
        tests[int((z>0)-(z<0))]+=1
print("3-prime brute tests",n3,"4-prime paired tests",tests)
assert all(tests[k] for k in [-1,0,1])