"""Finite checks for B58. No inference about any asymptotic prime estimate."""
from fractions import Fraction as F
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def root(p):
    return next(g for g in range(2, p)
                if len({pow(g, k, p) for k in range(p - 1)}) == p - 1)


def jacobi():
    ell, field = 13, 97
    m = ell - 1
    g = root(ell)
    z = pow(root(field), (field - 1) // m, field)
    powers = {pow(g, j, ell): j for j in range(m)}
    assert len({pow(z, j, field) for j in range(m)}) == m

    def ch(i, x):
        x %= ell
        return pow(z, (i * powers[x]) % m, field) if x else 0

    def J(i, j, c):
        return sum(ch(-i, x) * ch(-j, x + c)
                   for x in range(ell)) % field

    out = [0, 0, 0, 0]
    for c in range(1, ell):
        assert J(0, 0, c) == ell - 2
        out[0] += 1
        for i in range(1, m):
            assert (J(0, i, c) + ch(-i, c)) % field == 0
            assert (J(i, 0, c) + ch(-i, -c)) % field == 0
            assert J(i, -i, c) == field - 1
            out[1] += 1
            out[2] += 1
            out[3] += 1
    return out


def crt():
    rp, p, u, ell = 5, 7, 11, 13
    B = p * u
    K = rp * B
    period = 6 * K * ell
    rows = 17, 23, 29, 37, 43
    ct = [0, 0, 0, 0]
    totals = []
    for r in rows:
        delta = r - rp
        assert 0 < abs(delta) and gcd(r * delta, K * ell) == 1
        tau, c = [-2 * delta * pow(r, -1, m) % m for m in (K, ell)]
        summed = [0, 0]
        for t in range(5, period, 6):
            if gcd(t, K * ell) != 1:
                continue
            ct[0] += 1
            # Both sides scaled by the same positive local factor after
            # taking out wD0/(phi(r)S). Include the original r mod 3 cut.
            pre = int(t % K == tau) * (1 - (ell - 1) * (t % ell == c))
            pre *= r % 3 == rp % 3
            s, rem = divmod(t + 2, rp)
            if rem:
                post = 0
            else:
                assert rp * s % 6 == 1
                z0 = r * s - 2
                # The four integer congruences after subtracting 3M.
                post = (int(z0 % B == 0) - int(z0 % (3 * B) == 0)
                        - (ell - 1) * (int(z0 % (B * ell) == 0)
                                       - int(z0 % (3 * B * ell) == 0)))
                ct[1] += 1
                assert (r % 3 == rp % 3) == (z0 % 3 != 0)
            assert pre == post
            ct[2] += pre != 0
            # Toy genuine right product p' q', with disjoint prime ranges.
            W = sum(a for z, a in ((31, 2), (37, 3))
                    if t % z == 0 and t // z >= 101 and prime(t // z))
            if W:
                ct[3] += 1
                summed[0] += W * s * pre
                summed[1] += W * s * post
        assert summed[0] == summed[1]
        totals.append(summed[0])
    return ct, totals


def unit_models():
    rp, r, p, u, ell = 5, 17, 7, 11, 13
    B = p * u
    ph = (p - 1) * (u - 1)
    ct = [0, 0]
    sw = F(0)
    for s in range(1, 6 * B * ell):
        if rp * s % 6 != 1:
            continue
        left_B = F(int(gcd(r*s, B) == 1), ph)
        left_3B = F(int(gcd(r*s, 3*B) == 1), 2*ph)
        left_full = F(int(gcd(r*s, B*ell) == 1), ph*(ell-1))
        left_3full = F(int(gcd(r*s, 3*B*ell) == 1), 2*ph*(ell-1))
        z = left_full - left_3full - (left_B - left_3B)/(ell-1)
        u0 = -F(int(gcd(s, B) == 1 and s % ell == 0), 2*ph*(ell-1))
        assert z == u0
        sw += z*s
        ct[0] += 1
        ct[1] += z < 0
    # The prime-density and s-grid factors in (3); the log stays inside.
    assert (F(r,2*B) / (F(1,6*B)*(r-1))) == F(3*r,r-1)
    return ct, sw


def exponents():
    N, Rm, Sm = map(F, ('.015901', '.458002', '.0262'))
    c4 = (2*Rm+Sm, F(5,2)*N+Rm+F(5,2)*Sm,
          F(5,4)*N+F(3,2)*Rm+2*Sm)
    assert c4 == tuple(map(F, ('.942204', '.5632545', '.75927925')))
    assert N > F('.001') and max(c4) < F('.999')
    proper = (F('1.5')+Rm+F(3,2)*Sm,
              2-F('.1598')/2+Sm/2, 2-Sm/2)
    assert proper == tuple(map(F, ('1.997302', '1.9332', '1.9869')))
    kap = F('.473903')
    assert F('1.5')+kap+Sm == F('2.000103')
    assert 1+N+Rm+Sm == F('1.500103') < 2
    left = (-F('.0159'), N+2*Sm-F('.541998')/2, Sm-F('.541998')/6)
    assert max(left) == -F('.0159')
    assert 2*Sm-F('.5260') == -F('.4736')
    return c4, proper


if __name__ == '__main__':
    print('Jacobi: PP, PN, NP, NN-conjugate =', jacobi())
    print('CRT total, integer s, nonzero, genuine p\'q\' =', crt())
    print('unit-centre row counts, nonzero, weighted sum =', unit_models())
    print('C.4 and proper-conductor exponents =',
          [[float(x) for x in row] for row in exponents()])
