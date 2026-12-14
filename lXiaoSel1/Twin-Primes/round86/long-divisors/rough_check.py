"""LD2 rational envelopes and finite exact divisibility certificates."""
from fractions import Fraction as F
from math import comb, factorial
from itertools import product
from ledger_check import divs, factors, mu, prime, phi

def bounds(u, r):
    t = F(u, 2) - 4*r - 7
    # Limiting e_{2r} ratio, and a geometric majorant of all subsequent ratios.
    b = F(7, 10)
    delta = 2*b**(2*r)/factorial(2*r) / (1 - b*b/((2*r+1)*(2*r+2)))
    # e^delta <= 1/(1-delta)
    rel = delta / (1-delta)
    # rho(t) <= 1/floor(t)!, integral tail <= 2/floor(t)!
    err = u*t*rel + (u-t+2)/factorial(t//1)
    print("u", u, "r", r, "s", t, "D exponent", t/u,
          "rel <=", float(rel), "normalized <=", float(err))
    return err

def block(n, k):
    return sum((-1)**j*comb(n, j) for j in range(k+1))

def check_envelopes():
    for counts in product(range(12), repeat=3):
        U = [block(n, 2*(1+i)) for i, n in enumerate(counts)]
        D = [comb(n, 2*(1+i)) for i, n in enumerate(counts)]
        upper = U[0]*U[1]*U[2]
        lower = upper - sum(D[i]*U[(i+1)%3]*U[(i+2)%3] for i in range(3))
        assert lower <= int(not any(counts)) <= upper

def cutoff(x, y, D, h):
    """Whole sum on rough n, formal coefficients of log p, not floats."""
    assert y*y < x
    short, debit, target = {}, {}, {}
    for n in range(x+1, 2*x+1):
        if not prime(n+h):
            continue
        f = factors(n)
        if min(f) <= y:
            continue
        if len(f)==1:
            p = next(iter(f))
            target[p] = target.get(p,0)+1
        for d in divs(f):
            m=n//d
            dst = short if d<=D else debit
            for p,v in factors(m).items():
                dst[p] = dst.get(p,0) + (1 if d<=D else -1)*mu[d]*v
    assert all(short.get(p,0)-debit.get(p,0)==target.get(p,0)
               for p in set(short)|set(debit)|set(target))
    print("finite", x, y, D, h, "Lambda hits", sum(target.values()),
          "short/debit coefficient sums",sum(short.values()),sum(debit.values()))

if __name__=="__main__":
    assert bounds(200,6) < F(1,10**6)
    assert bounds(160,5) < F(14,10**5)
    check_envelopes()
    for h in (-2,2):
        cutoff(10000,5,29,h)
    print("all checks OK")
