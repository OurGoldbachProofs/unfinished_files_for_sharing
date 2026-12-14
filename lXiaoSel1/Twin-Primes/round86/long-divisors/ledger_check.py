"""Small checks for LD1 (no asymptotic assertions; standard library only)."""
from collections import Counter
from fractions import Fraction as F
from math import exp, fsum, isclose, isqrt, log

N = 200002
fac = [0] * (N + 1)
mu = [1] * (N + 1)
phi = list(range(N + 1))
for p in range(2, N + 1):
    if fac[p]:
        continue
    for j in range(p, N + 1, p):
        if fac[j] == 0:
            fac[j] = p
        mu[j] = 0 if (j // p) % p == 0 else -mu[j]
        phi[j] -= phi[j] // p


def factors(n):
    ans = Counter()
    while n > 1:
        p = fac[n]
        ans[p] += 1
        n //= p
    return ans


def divs(f):
    z = [1]
    for p, k in f.items():
        z = [v * p**a for v in z for a in range(k+1)]
    return z


def prime(n):
    return n > 1 and fac[n] == n


def formal(n):
    f = factors(n)
    z = divs(f)
    for p in f:
        a = f[p]
        want = 2 * int(len(f) == 1)
        for c2 in (0, 1, 2):
            assert sum(mu[d] * (c2*a - 2*factors(d)[p]) for d in z) == want
        assert sum((mu[d] - mu[n//d]) * (a - 2*factors(d)[p])
                   for d in z if d*d < n) == want


def close(a, b):
    assert isclose(a, b, rel_tol=1.e-11, abs_tol=1.e-8), (a, b)


def ledger(x, h):
    # T=.1 only for the finite tests; LD1 uses T=(log X)^.25 in the limit.
    T = 0.1
    star = int(x**0.5 * exp(T))
    last = [n for n in range(x+1, 2*x+1) if prime(n + h)]
    nr = sum(prime(n) for n in last)
    target = fsum(log(fac[n]) for n in last if len(factors(n)) == 1)
    for c in (0.5, 1.0):
        total = len(last)
        y = fsum(log(n) for n in last)
        raw, cent, main = [0.]*4, [0.]*4, [0.]*4
        switch = [0.]*4
        for d in range(1, 2*x+1, 2):
            if not mu[d]:
                continue
            group = 0 if d <= star else 3
            if group and d**500 <= x**259:
                f = factors(d)
                if any(x**65 < p**1000 <= x**71 for p in f):
                    group = 1
                elif any(x**37 <= u**1000 <= x**74 for u in divs(f)):
                    group = 2
            a = mu[d] * fsum(c*log(n) - log(d)
                             for n in range((x//d+1)*d, 2*x+1, d) if prime(n+h))
            b = mu[d] * (c*y-total*log(d))/phi[d]
            raw[group] += a
            main[group] += b
            cent[group] += a-b
            switch[group] += mu[d]*fsum(log(m) for m in range(3, 2*x//d+1, 2)
                                         if x < d*m and prime(d*m+h))
        close(target, fsum(raw))
        close(target, fsum(main) + fsum(cent))
        for a, b, z in zip(raw, main, cent):
            close(a-b, z)
        if c == 1.0:
            for a, t in zip(raw, switch):
                close(a, t)
            close(target, raw[0] + raw[1] + switch[2] + switch[3])
        print("X=%d h=%+d B_count=%d c=%.1f D*=%d exactΛ=%.8f rawShort=%.8f rawTail=%.8f"
              % (x, h, nr, c, star, target, raw[0], fsum(raw[1:])))


if __name__ == "__main__":
    for n in range(2, 8193):
        formal(n)
    print("formal integer identities: n=2..8192 OK")
    T, a, b = F(518, 1000), F(37, 1000), F(74, 1000)
    tests = [2*T-a, 7*T+5*b, 19*T+b]
    assert all(u < v-F(1, 10000) for u, v in zip(tests, [1, 4, 10]))
    assert 7*F(71, 1000) < F(1, 2) < T < 8*F(65, 1000)
    print("Maynard exponents:", tests)
    for x in (64, 100000):
        for h in (-2, 2):
            ledger(x, h)
