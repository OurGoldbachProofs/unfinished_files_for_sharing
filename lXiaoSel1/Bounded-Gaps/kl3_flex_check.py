"""Deterministic extraction and exact margins for kl3-flex.md.
Stress tests are consistency checks of shape logic, not the analytic proof.
Coordinates use units 10^-7 (large bins width 10; small rounding 1000).
"""
from fractions import Fraction as F
from itertools import product
from random import Random
S=10**7
small=10000
width=10
down=lambda a,b:a-a%b
def pick(values,alpha):
    big=sorted(x for x in values if x>small)
    little=sorted(x for x in values if x<=small)
    c=down(sum(little),1000)
    lower=1630000+alpha
    inner_upper=1860000+alpha//2
    # subset DP in stress tests only: find the first attainable rounded total
    chosen={0:0}
    for z in big:
        chosen.update({a+down(z,width):v+z for a,v in chosen.items() if a+down(z,width)<=inner_upper})
    for a,v in sorted(chosen.items()):
        if a+c<lower:continue
        need=lower-a
        for z in little:
            if need<=0:break
            need-=z;v+=z
        assert need<=0 and v>=lower and v<=1870000+alpha//2
        return v
    return None
assert __debug__
for ss,aa,ts in product((5350000,5400000),(0,400000),(9990000,10010000)):
    for beta in (1630000+aa,1870000+aa//2):
        e1=2*ss+4000+F(aa-beta,2)
        e2=F(3*ss,4)+4000+F(ts+beta,2)-F(aa,4)
        assert e1<=9989000 and e2<=9994000
        assert 3*ss-ts-beta<ss-410000-aa
assert 1640000+400000<=1860000+200000
assert 1640000+400000+6220<1870000+200000
print('all endpoint exponents OK; worst total 9994/10000')
r=Random(261203693)
for _ in range(1000):
    alpha=r.randrange(400001)
    witness=r.randint(1640000+alpha,1860000+alpha//2)
    points=[0]+sorted(r.sample(range(1,witness),r.randint(0,7)))+[witness]
    sub=[b-a for a,b in zip(points,points[1:])]
    extra=[r.randint(1,small) for j in range(15)]
    values=sub+extra+[r.randint(2000000,3000000)]
    assert sum(values)<6220000 and pick(values,alpha) is not None
assert pick([2050000]*3,0) is None
assert pick([900000,900000,2050000,2050000],0)==1800000
print('1000 guaranteed witnesses selected; 2 explicit cases checked')
