"""Partition dual for the exponent-profile obstruction. Standard library only."""
from fractions import Fraction as Q
from math import factorial as fac
from itertools import combinations, product
from functools import lru_cache
from collections import Counter


@lru_cache(None)
def parts(n):
    if n == 0:
        return ((),)
    bit = 1 << (n - 1)
    out = []
    for pi in parts(n - 1):
        out.append(pi + (bit,))
        for i, b in enumerate(pi):
            out.append(pi[:i] + (b | bit,) + pi[i + 1:])
    return tuple(out)


def coeff(pi):
    z = 1
    for b in pi:
        k = b.bit_count()
        z *= (-1)**(k-1) * fac(k-1)
    return z


def atom_mask(blocks):
    return sum(blocks, 0)


def grade(pts, block):
    return sum(t for j, t in enumerate(pts) if block >> j & 1)


def dual_table(pts, k):
    # Group by the actual atom sets of the free slots and the full
    # partition of the multiplier; coefficients can see everything else.
    out = Counter()
    for pi in parts(len(pts)):
        if len(pi) < k:
            continue
        for toss in product(range(k + 1), repeat=len(pi)):
            if any(j not in toss for j in range(1, k+1)):
                continue
            mult = tuple(sorted(b for b, j in zip(pi, toss) if not j))
            free = tuple(atom_mask(b for b, j in zip(pi, toss) if j == a)
                         for a in range(1, k+1))
            if k == 1 and grade(pts, free[0]) * 2 < 759:
                continue
            if k >= 2 and grade(pts, atom_mask(mult))*10 > (2350,799,799)[k-2]:
                continue
            out[mult, free] += coeff(pi)
    assert all(v == 0 for v in out.values())
    return len(out)


def wo(pts):
    return int(len(pts) == 1) - sum((-1)**k
        for k in range(len(pts)+1) for z in combinations(pts,k) if sum(z)<500)


def z(pts):
    # Numerical probes have no atom <= .0799 and no subset in the
    # near-half band, so m=1 and the smooth slot values are binary.
    tot = 0
    for toss in product(range(3), repeat=len(pts)):
        sizes = [sum(v for v,j in zip(pts,toss) if j==a) for a in range(3)]
        tot += int(all(10 <= v < 490 for v in sizes))
    return Q(tot,3)


def check(pts):
    n = len(pts)
    assert sum(pts)==1000
    assert all(not 448 <= grade(pts, b) <= 552 for b in range(1<<n))
    hist = Counter()
    for pi in parts(n):
        ps = tuple(grade(pts,b) for b in pi)
        hist[len(pi),wo(ps),wo(ps)-z(ps)] += coeff(pi)
    goal = (-1)**(n-1)*fac(n-1)
    assert sum(c*a for (_,a,b),c in hist.items())==goal
    assert sum(c*b for (_,a,b),c in hist.items())==goal
    if n==4:
        assert wo(pts)-z(pts)==-6
    if n==5:
        assert wo(pts)==-6 and wo(pts)-z(pts)==-36
    print(pts, 'partitions', len(parts(n)), 'annihilator bins',
          [dual_table(pts,k) for k in range(1,n)], 'target', goal)
    print('  #blocks,odd,switched: signed count',
          {str((r,a,int(b))):v for (r,a,b),v in sorted(hist.items())})


a,l,m,h = map(Q,('.448','.3795','.235','.0799'))
assert 1-2*a+2*h>m and a-h<l and 1-l-a>h and 2*(1-l-a)>m
assert 1-2*a>h and 1-Q(3,2)*a > m and (4*a-1)/3<l
v4 = ((3*a-1-2*h)**3+(3*a-2+2*l)**3)/72
v5 = (5*a/2-1)**4/1080
assert 6*4**4*v4 > Q('.15664')
assert 24*5**5*v5 == Q('.0144')
print("ordered volumes:",v4,v5)
print("harmonic (AM-GM) prices:",float(6*4**4*v4),float(24*5**5*v5))

check((100,285,302,313))
check((221,222,223,334))
check((187,192,197,207,217))
for n in (4,5,7,9):
    assert sum(map(coeff,parts(n)))==0
    assert sum(abs(coeff(pi)) for pi in parts(n))==fac(n)
    print(n, len(parts(n)), "partitions, l1 =", fac(n))
