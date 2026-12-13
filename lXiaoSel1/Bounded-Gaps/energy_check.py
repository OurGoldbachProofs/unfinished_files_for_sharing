"""Averaged determinant method: exact power checks and collision spot tests."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import gcd,lcm
assert __debug__
s0,s1,s2=map(F,('.4999','.535','.53992'))
A=F('.5')
assert F('.459')+s2<1
assert 2*F('.05')+3*s2/2+max(0,A-s0)<1
v0,v1,v2=map(F,('.049','.15','.16'))
assert 3*F('.109')>F('.29')
assert s1-2*F('.13')-F('.2499')>F('.020')
assert 2*F('.020')<F('.109')
peak=0
for slo,shi,vl,vh,l,h in [
    (s0,s1,v0,v2,0,0),
    (s1,s2,v0,v1,0,0),
    (s1,s2,v1,v2,F('.020'),F('.109')),
]:
    e=f=0
    for s,v in product([slo,shi],[vl,vh]):
        assert A-v<s-h
        e=max(e,(s+A+h-v+1)/2)
        f=max(f,s+A+(s-l)/4-(A-v)/2)
    print('per-modulus powers',float(e),float(f))
    peak=max(peak,e,f)
for v in [v2,A/2]:
    e=s2+A-v/4
    f=s2+A+(s2-2*(A-v)-v)/4
    print('energy powers',float(v),float(e),float(f))
    peak=max(peak,e,f)
print('peak',peak)
assert peak==F('.99992')
for M,Z in [(4,3),(6,2),(8,2),(11,1)]:
    pairs=list(product(range(M,2*M),range(1,Z+1)))
    vals=[F(h,m) for m,h in pairs]
    freq=Counter(x-y for x in vals for y in vals)
    seen=0
    for (m,h),(n,k),(p,g),(r,f) in product(pairs,repeat=4):
        if h*n*p*r-k*m*p*r-g*m*n*r+f*m*n*p:continue
        denoms=[u//gcd(u,v) for u,v in [(m,h),(n,k),(p,g),(r,f)]]
        l=lcm(*denoms)
        assert (m*n*p*r)%(l*l)==0 and l<=4*M*M
        seen+=1
    assert seen==sum(c*c for c in freq.values())
    print('energy lcm PASS at',M,Z,'exact quadruples',seen)
