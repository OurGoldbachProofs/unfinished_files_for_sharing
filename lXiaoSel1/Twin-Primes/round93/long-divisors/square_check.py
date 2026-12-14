"""LD24. Finite identities/certificates, NOT a test of Hughes or an asymptotic."""
from fractions import Fraction as F
from itertools import combinations
from math import factorial, prod, log, exp, sinh, cosh, asinh, tanh, isclose
assert __debug__

def fac(n):
    d = {}
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31):
        while n % p == 0:
            d[p] = d.get(p, 0) + 1
            n //= p
    if n > 1: d[n] = 1
    assert n < 37**2
    return d

def powerset(p):
    for j in range(len(p)+1):
        yield from combinations(p, j)

bands = [(2,3), (5,7), (11,13), (17,19), (23,29)]
def check_mark(f, k):
    a = [[p for p in b if p in f] for b in bands]
    true = tuple(i for i, v in enumerate(a) if v)[:k]
    for T in combinations(range(len(bands)), k):
        if any(not a[i] for i in T): continue
        if any(a[i] and i not in T for i in range(max(T))): continue
        assert T == true
        from itertools import product
        mass = F(0)
        for selected in product(*(a[i] for i in T)):
            # Each selected repeated prime leaves one marked place in b.
            mass += prod(F(1, len(a[i]) + int(f[p] > 1))
                         for i, p in zip(T, selected))
        assert 0 <= mass <= 1
        if all(f[p] == 1 for i in T for p in a[i]):
            assert mass == 1
        return 1, int(mass < 1)
    assert len(true) < k
    return 0, 0

def calc(n, f):
    L = log(n)
    rad = prod(f)
    q = [(n//prod(d), (-1)**len(d)) for d in powerset(f)]
    T1 = -sum(m * log(v)/L * log(L/log(v)) for v, m in q if v > 1)
    if len(f) >= 2: assert T1*(-1)**len(f) > 0
    for t in (1., 2.5, 8., 31.):
        a = -t/L
        frozen = sum(m * v**a for v, m in q)
        split = (n//rad)**a * prod(p**a-1 for p in f)
        assert isclose(frozen, split, abs_tol=1e-13)
        slope = a * sum(m * log(v) * v**a for v, m in q)
        raw = prod(1-p**a for p in f)
        assert abs(slope) <= (1+len(f))*raw + 1e-12

withmark = repeated = 0
for n in range(2, 1301):
    f = fac(n)
    calc(n, f)
    for k in range(1, 4):
        a,b = check_mark(f, k)
        withmark += a
        repeated += b
assert repeated > 0
print('frozen', 4*1299, 'marked/repeated', withmark, repeated)

for r in range(1, 21):
    for j in range(1, 21):
        # r j x^(r-1) y^(j-1) on x+y <=1, compared with the half square
        triangle = r * sum((-1)**k * F(factorial(j),
                                factorial(k)*factorial(j-k)*(k+r))
                            for k in range(j+1))
        assert triangle == F(factorial(j)*factorial(r), factorial(j+r))
        assert triangle > F(1,2**(j+r))
assert (1 - F(1,4))/4 == F(3,16)
assert (1 + F(1,4))/4 == F(5,16)

# 1+cosh(1/2)-sqrt(3+cosh^2(1/2)) is increasing in cosh(1/2).
v = sum(F(1, 4**k * factorial(2*k)) for k in range(12))
w = v+F(2, 4**12 * factorial(24))
low, high = F(60855, 10**6), F(60856, 10**6)
assert (1+v-low)**2 > 3+v*v and (1+w-high)**2 < 3+w*w
u=asinh(.5*sinh(.5))
a=.5*(1+tanh(u))
def integ(x): return 1-a*exp(-x)-(1-a)*exp(x)
error=2*integ(u)-integ(.5)
assert float(low) < error < float(high)
assert isclose(2*sinh(u), sinh(.5)) and isclose(a*exp(-u),(1-a)*exp(u))
print('derivative moments',400,'two-point weight/error',a,error)
