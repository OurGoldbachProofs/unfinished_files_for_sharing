"""Finite checks for R97n; no statistical/BV claim. Run: py -3 -B order97.py"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement as multisets
from math import isqrt
from hashlib import sha256

fingerprint = sha256()


def record(*args):
    fingerprint.update((repr(args) + "\n").encode("ascii"))


def coeff(y):
    c = [1]
    for h in y:
        prev = len(c)
        c += [0] * h
        for i in reversed(range(prev)):
            c[i+h] -= c[i]
    return c


def D(c, t, r=1):
    return sum(z * max(t-i, 0)**r for i, z in enumerate(c) if z)


def shape():
    n = 0
    for j in range(2, 9):
        for y in multisets(range(1, 6), j):
            a = sum(y)
            c = coeff(y)
            f = [D(c, t) for t in range(a+1)]
            assert f[0] == f[-1] == D(c, a+1) == D(c, -1) == 0
            assert f == [(-1)**j * u for u in f[::-1]]
            # 12 * integral D^2: affine interpolation vs fundamental solution.
            val = 4 * sum(u*u + u*v + v*v for u, v in zip(f, f[1:]))
            atom = sum(u*v*abs(i-k)**3 for i, u in enumerate(c)
                       for k, v in enumerate(c))
            assert val == atom > 0
            h = j-1
            assert all(D(coeff(y+(h,)), t) == D(c,t) - (-1)**j * D(c,a+h-t)
                       for t in range(a+h+1))
            n += 1
            record(y, val)
    return n


def ratios():
    # Relative to (2/3)^j/(18*pi). Integrate the binomial series termwise.
    N = 128
    for j in [4, 8, 16, 32]:
        s, a = Q(0), Q(1)
        for m in range(N+1):
            assert a <= (m+1)**2
            s += a * Q(3,3+2*m)**(j+1)
            a *= Q(5+2*m,2+2*m)
        e = 4*Q(3,2)**(j+1)*Q(1,(j-2)*N**(j-2))
        low, high = int((s-1)*10**12), -int((-(s+e-1)*10**12)//1)
        assert high >= low >= 0
        print("j, 1 + 1e-12 * interval:", j, low, high)
        record(j, low, high)


def dictcoef(y):
    c = {0: 1}
    for h in y:
        for s, z in list(c.items()):
            c[s+h] = c.get(s+h, 0) - z
    return c


def crossing():
    # Integer coordinates, not claims about primality. The interference test
    # is applied to all proper subsets of m, including equal-weight labels.
    B, eta, R0, total = 265, 30, 20, 1000
    weights = {B:7, total-B:-3, 400:4, 600:1, 500:8}
    breaks = set(min(a,total-a) for a in weights)
    good = bad = counter = retained_nonzero = 0
    for j in range(2, 6):
        for y in multisets(range(1,4), j):
            r = sum(y)
            cy = coeff(y)
            for z in range(B-r+1, B):
                rem = total-z-r
                for left in [(), (400,), (B,), (rem//2,),
                             (106, B-106), (52, 79, 177), (116, 65, 153)]:
                    m = left + (rem-sum(left),)
                    assert r < R0 < eta < min(m)
                    um = [0]
                    for h in m:
                        um += [u+h for u in um]
                    reject = any(0 <= a-u-t <= R0 for t in [0,z]
                                 for u in um[1:-1] for a in breaks)
                    x = y + (z,) + m
                    c = dictcoef(x)
                    real = sum(w*v*max(a-u,0) for a,w in weights.items()
                               for u,v in c.items())
                    predicted = -(7-3*(-1)**len(x))*D(cy,B-z)
                    if reject:
                        bad += 1
                        counter += (real != predicted)
                    else:
                        assert real == predicted
                        assert real**2 >= (4*D(cy,B-z))**2
                        good += 1
                        retained_nonzero += (real != 0)
                    record(x, reject, real, predicted)
    assert 0 < counter <= bad and 0 < retained_nonzero <= good
    return good, retained_nonzero, bad, counter


def finite():
    # Real prime endpoints. Grid surrogates, not the asymptotic H-scale.
    X = 1 << 16
    limit = 2*X+3
    P = bytearray(b"\x01")*limit
    P[:2] = b"\0\0"
    for i in range(2, isqrt(limit-1)+1):
        if P[i]:
            P[i*i:limit:i] = bytes(1+(limit-1-i*i)//i)
    for h in [-2,2]:
        rows = even_nonzero = odd_nonzero = 0
        for n in range(X+1, 2*X+1):
            if not P[n+h]:
                continue
            m, d = n, 2
            y = []
            while d*d <= m:
                if m%d == 0:
                    y.append((d**64).bit_length()-1)
                    m //= d
                    if m%d == 0:
                        y = []
                        break
                d += 1
            if m > 1:
                y.append((m**64).bit_length()-1)
            if len(y) < 3:
                continue
            c = dictcoef(y)
            a = sum(y)
            parity = (-1)**len(y)
            def value(t):
                return sum(v*max(t-2*u,0) for u,v in c.items())
            u,v,z = value(a),value(3*a//4),value(2*a-3*a//4)
            assert v == parity*z and (parity == 1 or u == 0)
            rows += 1
            even_nonzero += (parity == 1 and u != 0)
            odd_nonzero += (parity == -1 and v != 0)
            record(h,n,y,u,v)
        print("prime endpoint / grid:",h,rows,even_nonzero,odd_nonzero)


if __name__ == "__main__":
    print("splines:",shape())
    ratios()
    print("crossings: kept, active, rejected, failures if retained",crossing())
    finite()
    print(fingerprint.hexdigest())
