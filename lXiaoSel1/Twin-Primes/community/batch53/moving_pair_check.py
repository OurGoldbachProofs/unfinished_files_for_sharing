"""Finite checks of moving_pair.zh.md, not asymptotic evidence."""
from fractions import Fraction as Q
from math import gcd, isqrt

def prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    return all(n % d for d in range(3, isqrt(n) + 1, 2))

p, pp, u, e, r, rp = 307, 311, 421, 359, 163, 181
assert all(prime(n) for n in (p, pp, u, e, r, rp))
assert Q(9, 10) < Q(r, rp) <= Q(91, 100) and (r - rp) % 3 == 0
K, d = rp*p*u, r-rp
a0 = (-2*d*pow(r, -1, K)) % K
a, = [a0+i*K for i in range(6) if (a0+i*K) % 6 == 5]
assert gcd(a, 6*K) == 1 and a == 42912383
for k, x, fake in ((3950, 410721309839, False),
                   (7391755, 768535812612661, True)):
    t = a + 6*K*k
    assert (t+2) % rp == t % pp == (r*t+2*d) % K == 0
    s, qp, v = (t+2)//rp, t//pp, (r*t+2*d)//K
    assert gcd(s, 6) == 1 and prime(qp)
    assert x < p*u*v == r*s-2 <= 2*x and x < pp*qp == rp*s-2 <= 2*x
    assert 13*x < 10*rp*s and 5*rp*s <= 7*x and s*d*d > x
    assert (p*u*v) % 3 == 2 and (p*u*v+2) % r == 0
    assert v % 2 == 1 and gcd(v, 6*r) == 1
    if fake:
        assert v%e == 0 and prime(v//e)
        assert (r*t+2*d) % (K*e) == 0
        assert gcd(t, 6*K*e) == 1
    else:
        assert prime(v)
    print("finite", "fake-first" if fake else "both-prime", s, v, qp)

p, pp, u, e, r = map(Q, (".159", ".1598", ".299", ".170", ".0159"))
v = 1-p-u
j = v-e
theta, right = p+u+e, r+p+u+e
assert r+p+u == Q(".4739") > (1-pp)/2 == Q(".4201")
assert theta == Q(".628") > Q(".6")-r/2
assert right == Q(".6439") and right+Q(".5")==Q("1.1439")
assert p+u+j == Q(".830") and j == Q(".372")
for l in (5, 7, 11, 13, 17):
    hp = [Q(l*int(z == 1)-1, (l-1)**2) for z in range(1, l)]
    assert sum(hp)/(l-1) == Q(1, (l-1)**3)
print("exponents", *(str(t) for t in (r+p+u,(1-pp)/2,theta,right,p+u+j)),
      "local means", 5)
