"""Exact finite identities for B59, not a prime asymptotic or a Lean check."""
from fractions import Fraction as F
from math import gcd, isqrt, lcm


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def fact(n):
    out = {}
    for p in range(2, isqrt(n) + 1):
        while n % p == 0:
            n //= p
            out[p] = out.get(p, 0) + 1
        if n == 1 or p*p > n:
            break
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def mu(d):
    v = fact(d)
    return 0 if any(k > 1 for k in v.values()) else (-1)**len(v)


def divisors(n):
    ds = [d for d in range(1, isqrt(n) + 1) if n % d == 0]
    return set(ds + [n // d for d in ds])


def vec(n, D, lower):
    z = {p: 0 for p in fact(n)}
    for d in divisors(n):
        if (d <= D) != lower:
            continue
        for p, k in fact(n//d).items():
            z[p] += mu(d)*k
    return z


def mobius():
    ct = [0, 0, 0, 0]
    for n in range(2, 901):
        f = fact(n)
        for D in (3, 5, 11, 19):
            ct[0] += 1
            short, tail = vec(n, D, True), vec(n, D, False)
            expected = {p: int(len(f) == 1) for p in f}
            assert {p: short[p] + tail[p] for p in f} == expected
            if prime(n):
                assert tail == {n: 0}
                ct[1] += 1
            if len(f) == 1 and not prime(n):
                ct[2] += 1
            if len(f) == 2 and sum(f.values()) == 2 and min(f) > D:
                assert tail == {p: -1 for p in f}
                ct[3] += 1
    return ct


def roots(h):
    if h == 1:
        return 2, 1
    p = next(p for p in range(h+1, 1200, h) if prime(p))
    gen = next(x for x in range(2, p)
               if len({pow(x, j, p) for j in range(p-1)}) == p-1)
    z = pow(gen, (p-1)//h, p)
    assert len({pow(z, j, p) for j in range(h)}) == h
    return p, z


def proj():
    ct = [0, 0, 0, 0]
    rr = (5, 7, 11)
    for r in rr:
        step = 6*r
        for v0 in range(1, step):
            if gcd(v0, step) != 1 or v0 > 10:
                continue
            for h in range(1, 18):
                q, z = roots(h)
                for a in range(h):
                    if gcd(a, h) != 1:
                        continue
                    for d in range(1, 26):
                        period = lcm(d, h)
                        raw = sum(pow(z, (-a*j) % h, q)
                                  for j in range(period)
                                  if (v0 + step*j) % d == 0) % q
                        if gcd(d, step) != 1:
                            assert raw == 0
                            ct[0] += 1
                        elif d % h:
                            assert raw == 0
                            ct[1] += 1
                        else:
                            x = (-v0 * pow(step, -1, h)) % h if h > 1 else 0
                            assert raw == (period//d)*pow(z, (-a*x) % h, q) % q
                            ct[2] += 1
                            ct[3] += mu(d) != 0
    return ct


def crt_and_toy():
    # Here only the exact CRT, window, weighting sign and truth tests
    # are represented; finite parameters do not impersonate exponent boxes.
    p, u, a, pp = 13, 17, 7, 19
    B = p*u
    r, rp = next((r, rp) for rp in range(101, 500) if prime(rp)
                 for r in range(90*rp//100+1, 91*rp//100+1)
                 if prime(r) and r%3 == rp%3)
    assert gcd(r*rp, 6*B*a*pp) == 1
    base = (2 * pow(r,-1,B*a)) % (B*a)
    step = 6*B*a*pp
    s0 = next(s for s in range(base, step, B*a)
              if (rp*s-2) % pp == 0 and rp*s%6 == 1)
    accept, first = 0, None
    for j in range(1500):
        s = s0 + j*step
        t = rp*s-2
        v = (r*s-2)//B
        b1 = v//a
        q1 = t//pp
        assert B*a*b1 == r*s-2 and pp*q1 == t
        if not (prime(b1) and prime(q1) and b1 > 7 and q1 > 19):
            continue
        assert vec(v, 5, False) == {a: -1, b1: -1}
        X = (20*(t+2))//27
        assert 13*X < 10*(t+2) <= 14*X
        assert s*(r-rp)**2 > X
        accept += 1
        if first is None:
            first = (r,rp,s,a,b1,pp,q1)
    assert accept > 0
    return accept, first


def constants():
    p, u, nu, delta = map(F, ('.159001', '.299001', '.015901', '.121'))
    R, S = u+delta, p
    v = (2*R+S, F(5,2)*nu+R+F(5,2)*S,
         F(5,4)*nu+F(3,2)*R+2*S)
    assert v == tuple(map(F, ('.999003', '.857256', '.96787975')))
    assert max(v) < 1-F('.0004')
    assert (1-2*u-p)/2 == F('.1214985')
    assert F('.6')-F('.0159')/2 == F('.59205') < F('.593')
    assert 1+nu+p+u+F('.271') == F('1.744903')
    assert F('.5260')-delta-2*F('.0262') == F('.3526')
    k = 0
    for ell in range(5,300):
        if prime(ell):
            assert (1-F(1,(ell-1)**2))*(1+F(1,(ell-2)*(ell-1))) == 1+F(1,(ell-1)**3)
            k += 1
    return [float(t) for t in v], k


if __name__ == '__main__':
    print('Mobius rows, primes, proper powers, two long primes:', mobius())
    print('Projection incompatible, oscillating, incident, nonzero Mobius:', proj())
    print('Actual finite right p prime and q prime (left v composite):', crt_and_toy())
    print('C.4 exponents, exact local G factors:', constants())
