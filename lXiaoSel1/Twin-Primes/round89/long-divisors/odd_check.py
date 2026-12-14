"""R89 LD11. Finite true-shift checks, not a prime-distribution test."""
from fractions import Fraction as Q
from math import factorial, isqrt
from collections import Counter
from argparse import ArgumentParser


def atan(x):
    t = sum((-1)**i * x**(2*i+1)/(2*i+1) for i in range(50))
    return t, t + x**101/101


def prices():
    lo, hi = atan(Q(1, 5))
    l2, h2 = atan(Q(1, 239))
    pi0, pi1 = 16*lo - 4*h2, 16*hi - 4*l2
    lower = upper = Q(0)
    for k in (3, 5, 7, 9):
        sign = (-1)**((k+1)//2)
        p0, p1 = sorted(sign*p**(k-1)/factorial(k) for p in (pi0, pi1))
        lower += p0
        upper += p1
        print(k, float(p0), float(lower))
    assert Q(99779, 100000) < lower < upper < Q(99780, 100000)
    return lower, upper


def sieve(top):
    # zero = prime for odd n>1, otherwise a prime divisor
    from array import array
    a = array("I", [0])*(top+1)
    for p in range(3, isqrt(top)+1, 2):
        if not a[p]:
            for j in range(p*p, top+1, 2*p):
                a[j] = p
    return a


def terms(n, parts, a):
    # T=log(5/4), T+Delta=log(4/3), cut P^+(n) <= sqrt(X)*2/3.
    # Y=2. The chosen ramp equals (144*exp(2t)-225)/31 clipped to [0,1].
    den = 31*n
    k = len(parts)
    divisors = [(1, 1, 0)]
    for p in parts:
        divisors.extend([(d*p, -mu, j+1) for d, mu, j in divisors])
    W = short = long = pair = hit = 0
    for d, mu, j in divisors:
        m = n//d
        c = min(den, max(0, 144*d*d - 225*n))
        b = min(den, max(0, 144*m*m - 225*n))
        W += mu*(den - c + b)  # units 1/(2*den)
        if j == 2:
            pair += den+c-b    # W(-t)
            hit += int(b < den)
        if c or d*d*16 > 25*n:
            short += mu*c
            if d<n:
                isprime = int(a[m]==0)
                assert isprime == (k-j == 1)
                long += mu*(k*c - den*isprime)
    if k % 2 == 0:
        assert not W
    else:
        assert W == -2*short
    return W, long, pair, hit


def check(X):
    a = sieve(2*X+2)
    seen = {-2: Counter(), 2: Counter()}
    for n in range(X+1+(X%2), 2*X+1, 2):
        dirs = [h for h in seen if not a[n+h]]
        if not dirs:
            continue
        j, ps = n, []
        while j > 1:
            p = a[j] or j
            j //= p
            if not j%p:
                break
            ps.append(p)
        else:
            k = len(ps)
            P = max(ps)
            if k == 1:
                for h in dirs:
                    seen[h]["PP"] += 1
                continue
            # A giant p>=(4/3)sqrt(n) kills W identically, even when k odd.
            if 9*P*P >= 16*n:
                if n % 97 == 0:
                    assert not terms(n, ps, a)[0]
                continue
            W, long, pair, hit = terms(n, ps, a)
            if k % 2 == 0:
                for h in dirs:
                    seen[h]["even"] += 1
                continue
            if 9*P*P > 4*X:
                for h in dirs:
                    seen[h]["edge"] += 1
                continue
            assert -k*W == 2*long
            if k == 3:
                assert W == -4*31*n
            if k == 5:
                assert W == 12*31*n-2*pair
                assert hit <= 4 and (hit == 4 or W >= 0)
            for h in dirs:
                seen[h]["k%d"%k] += 1
                seen[h]["k%d:%s"%(k, ("0" if W==0 else "+" if W<0 else "-"))] += 1
    for h in seen:
        print("X", X, "h", h, sorted(seen[h].items()))
        assert seen[h]["PP"] and seen[h]["k3"] and seen[h]["k5"]


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--X", type=int, default=1<<22)
    params = parser.parse_args()
    prices()
    check(params.X)
