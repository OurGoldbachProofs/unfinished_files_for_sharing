"""Exact checks for four-compact.md. This is a numerical regression, not analytic verification."""
from fractions import Fraction as F
from collections import Counter
from math import gcd
from itertools import product
assert __debug__
s0,S=F('.4999'),F('.53992')
Dmax=F('.5365')
V0=F('.2295')
z,L,Y=F('.251'),F('.4635'),F('.235')
assert 4*z>1 and L+Dmax==1 and 3*L>1 and 1-2*L<Y
assert 2*(1-Y)-L>1 and z+L<1-Y and 2*z<1-Y
assert F('.459')+S<1
assert 2*F('.16')+F('.16')<=F('.48')
peak=0
for D0,D1,vmin in [(F('.459'),F('.48'),F('.15')),(F('.48'),Dmax,F('.16'))]:
    assert D0>=3*vmin and D0-vmin>z
    assert 3*(S+D1-1)<2*vmin and S+D1-1+D1/2<s0 and D1-vmin<s0
    e=S+3*D1/4+V0/4
    f=(3*S+D1+2-vmin)/4
    g=S+D1-(S+D1-1+V0)/4
    h=(4*S+D1+1+D1/2)/4
    peak=max(peak,e,f,g,h)
    print('D<=',float(D1),'minimum',float(vmin),'powers',list(map(float,[e,f,g,h])))
assert peak==F('.99994')
print('peak',peak)
# Collision count: distinct residue pairs imply identical rational fraction in the stated range.
for N,Z,R in [(7,4,59),(14,9,277),(21,17,727)]:
    assert 2*N*Z<R
    for q in [R,R+1,R+2]:
        pairs=[(n,h) for n,h in product(range(N,2*N),range(1,Z+1)) if gcd(n,q)==1]
        a=Counter(h*pow(n,-1,q)%q for n,h in pairs)
        b=Counter(F(h,n) for n,h in pairs)
        assert sorted(a.values())==sorted(b.values())
# Greedy grouping at all 1/1000 log scales against adversarial last crossing.
for D in range(459,537):
    t=150 if D<=480 else 160
    for partial in range(t):
        for atom in range(1,t):
            if partial+atom>=t:
                assert D-partial-atom>=t
print('sparse frequency collision and greedy crossing regressions PASS')