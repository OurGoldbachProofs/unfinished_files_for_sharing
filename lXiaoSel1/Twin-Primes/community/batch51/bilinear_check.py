#!/usr/bin/env python3
"""Finite certificates for the algebra in B51; the analytic estimate is separate."""
from collections import defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import floor, gcd

n, R, S = map(F, ('.016', '.4000', '.1594'))
costs = (2*R+S, F(5,2)*n+R+F(5,2)*S, F(5,4)*n+F(3,2)*R+2*S)
assert costs == tuple(map(F, ('.9594', '.8385', '.9388')))
assert max(costs) < 1-F('.001')
assert R+S == F('.5594')
assert F('.502')-F('.3944') == F('.1076') > F('.165')-F('.079')
assert 1+n+R+S == F('1.5754')
assert 1+n/2+R+S == F('1.5674')

# For arbitrary signed test values of the discrepancy, match the original
# separated weight after subtracting the cross-slot collisions and imposing
# exactly the normalized modulus cut.
ps, vs1, vs2, vs3 = (29,31), (5,7), (11,13), (17,19)
es = {1:1, 3:-1, 5:-1, 7:-1, 11:-1, 13:-1, 17:-1, 19:-1, 29:-1,
      31:-1, 15:1, 21:1, 33:1, 39:1, 51:1, 77:1, 247:1}
cuts = (F(148501,2), F(137501,2), F(28999,3), F(4000000,3))
total = 0
for cut, b, j in product(cuts, (1,3), range(5)):
    gamma, xi = defaultdict(F), defaultdict(F)
    direct = bad = F(0)
    y = floor(b*cut)+F(1,2)
    delta = lambda K: F((K//5)%19-9, 1+K%31)
    for p,e,v3 in product(ps,es,vs3):
        if gcd(e,3)!=b or gcd(e,p*v3)!=1:
            continue
        d1 = p*e*v3
        w1 = F(es[e]*p, p+1) * F(p,100)**j * F(e,250)
        gamma[d1] += w1
        for v1,v2 in product(vs1,vs2):
            d2 = v1*v2
            K = d1*d2
            assert (K>y) == (K//b>cut)
            if K>y:
                w = w1*delta(K)
                if gcd(e,d2)==1:
                    direct += w
                else:
                    bad += w
            total += 1
    for v1,v2 in product(vs1,vs2):
        xi[v1*v2] += 1
    full = sum(g*x*delta(d1*d2) for d1,g in gamma.items()
               for d2,x in xi.items() if d1*d2>y)
    assert full-bad == direct

# Exact geometric remainder on rational surrogate log values within range.
vals = 0
for p,E,Z,J in product((F('.15'), F('.151')), (F('.1076'),F('.165')),
                       (F(1),F('1.01')), (1,4,11,23)):
    exact = 1-E/(Z-p)
    trunc = 1-E*sum(p**j/Z**(j+1) for j in range(J))
    assert trunc-exact == E/(Z-p)*(p/Z)**J
    assert abs(trunc-exact) <= 2*F('.151')**J
    vals += 1

# The new case p' in e: no simultaneous two rows modulo p' off the star
# when the short labels differ and their difference has magnitude < p'.
units = 0
for r,rp in permutations((5,7,11,13),2):
    for pp in (17,19,23,29,31,37,41,43,47):
        for s in range(pp):
            assert not ((r*s-2)%pp==0 and (rp*s-2)%pp==0)
            units += 1

print("C.4:",*[float(x) for x in costs])
print(f"signed cutoff/collision {total}, log series {vals}, new nonunit {units}")
