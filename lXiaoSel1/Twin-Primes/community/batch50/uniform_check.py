#!/usr/bin/env python3
"""Finite congruence/fraction checks for B50; no assertion about primes in APs."""
from fractions import Fraction as F
from itertools import permutations
from math import gcd, isqrt, lcm


def phi(n):
    x = n
    for d in range(2, isqrt(n) + 1):
        if n % d == 0:
            x -= x // d
            while n % d == 0:
                n //= d
        if n == 1:
            break
    return x - x // n if n > 1 else x


p, pp, f = 101, 103, 11 * 13 * 17
R = (5, 7, 19, 23, 29)
es = (1, 3, 5, 7, 19, 23, 29, 31, 15, 21, 57, 69,
      87, 93, 35, 95, 161, 551, 105, 1653)
valid = lifts = three = blocked = 0
for r, rp in permutations(R, 2):
    for e in es:
        d = p * rp * f * e
        b = gcd(e, 3)
        K, M = p * f * e, p * f * e // b
        m = lcm(6, d)
        assert K == b * M and m == 6 * rp * M
        assert F(phi(K), phi(M)) == phi(b)
        assert F(phi(m), phi(M) * phi(6 * rp)) == (
            F(rp, rp - 1) if M % rp == 0 else F(1))
        admissible = (
            gcd(r, M) == gcd(r - rp, M // gcd(M, rp)) == 1
            and (b == 1 or (r - 2 * rp) % 3 == 0)
        )
        reduced = []
        if gcd(r, d) == 1:
            t0 = (-2 * (r - rp) * pow(r, -1, d)) % d
            reduced = [t for t in range(t0, m, d)
                       if t % 6 == 5 and gcd(t, m) == 1]
        assert len(reduced) == int(admissible)
        if not reduced:
            blocked += 1
            continue
        t = reduced[0]
        qper = (t * pow(pp, -1, m)) % m + 2 * m
        t = pp * qper
        s = (t + 2) // rp
        assert (t + 2) % rp == 0 and gcd(s, 6) == 1
        assert (r * s - 2) % K == 0 and gcd(qper, m) == 1
        valid += 1
        lifts += int(M % rp == 0)
        three += int(b == 3)

cl = 0
for rp in R:
    for k in (1, 5, 7, 11, 23, 35, 77):
        if gcd(rp, k) != 1:
            continue
        for b in (1, 3):
            good = [a for a in range(b*k) if gcd(a, b*k) == 1
                    and (a-rp) % k == 0
                    and (b == 1 or (a-2*rp) % 3 == 0)]
            assert len(good) == 1 and phi(b*k) == phi(b)*phi(k)
            cl += 1
        zmod = 6 * rp * k
        ts = [t for t in range(zmod) if t % 6 == 5
              and (t + 2) % (rp*k) == 0 and gcd(t, zmod) == 1]
        ss = [(rp*s - 2) % zmod for s in range(6*k)
              if s % k == 0 and gcd(s, 6) == 1 and (rp*s-2) % 3 != 0]
        assert len(ts) == 1 and ts == ss

theta = F('.502')
eps = F('.001')
assert F(7,90) - eps - F('.016') > F('.06')
assert F(53,105) - eps - theta > F('.0017')
assert theta - F('.3944') == F('.1076')
assert theta - F('.3921') == F('.1099')
assert F(53,105) + F(1,2) - F(3,2)*F('.015') < F('.983')
assert 1 + F(53,105) + F('.008') < F('1.513')
assert F('.3940') + F('.1110') > F(53,105)
assert all((valid, lifts, three, blocked))
print(f"400 joint tests: {valid} compatible, {blocked} blocked,"
      f" {lifts} compatible lifts, {three} compatible 3-branches;"
      f" {cl} small-class checks")
