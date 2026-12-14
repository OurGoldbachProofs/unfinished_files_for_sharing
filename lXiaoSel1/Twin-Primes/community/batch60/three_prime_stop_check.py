"""B60: finite arithmetic checks. No inference about asymptotic prime pairs."""
from fractions import Fraction as F
from itertools import product
from math import gcd, isqrt


def prime(n):
    return n >= 2 and all(n % j for j in range(2, isqrt(n)+1))


def semiprime(n):
    for a in range(2, isqrt(n)+1):
        if n % a == 0:
            u = n//a
            if a != u and prime(a) and prime(u):
                return a, u
            return None
    return None


def numeric():
    nu = F('.0159')
    factors = tuple(map(F, ('.159', '.299', '.135')))
    eps = F('.000001')
    theta = sum(factors)
    assert theta == F('.593')
    ceilings = (F(5,9)*(1-nu), F(5,9)*(1-nu), F(3,5)-nu/2,
                F(3,5)-nu/2, F(3,5)-F(7,10)*nu)
    assert all(c < theta for c in ceilings)
    assert F(3,5)-F(2,5)*nu > theta  # (C.3) incomplete first/third only
    lo = 2*nu+2*theta-1
    hi = (2-2*nu-2*theta)/3
    weaker_hi = (2-F(39,25)*nu-2*theta)/3
    assert (lo,hi,weaker_hi)==(F('.2178'),F(97775,375000),F(986495,3750000))
    clashes = []
    for mask in product((0,1), repeat=3):
        s = sum(f*b for f,b in zip(factors,mask))
        # The whole tiny box, not merely the eight lower corners.
        assert s+sum(mask)*eps < lo or s > weaker_hi
        clashes.append((s, 2*nu+2*theta-s, 2*nu+2*theta+3*s))
    assert min(max(y-1,z-2) for s,y,z in clashes)==F('.0588')
    return [float(x) for x in ceilings], [[float(t) for t in row] for row in sorted(clashes)]


def witness():
    r, rp, p, k, pp = 163, 181, 13, 23, 19
    assert all(map(prime, (r,rp,p,k,pp)))
    PK = p*k
    base = 2*pow(r,-1,PK) % PK
    L = 6*PK*pp
    s0 = next(s for s in range(base,L,PK)
              if rp*s % 6 == 1 and (rp*s-2)%pp == 0)
    kinds = [[], []]
    for j in range(500, 950):
        s = s0+j*L
        q1 = (rp*s-2)//pp
        if not prime(q1):
            continue
        n = (r*s-2)//PK
        assert n*PK == r*s-2 and pp*q1 == rp*s-2
        assert r*pp*q1+2*(r-rp) == rp*PK*n
        if prime(n):
            kinds[0].append((j,s,n,q1))
        else:
            f = semiprime(n)
            if f is not None:
                kinds[1].append((j,s,n,q1,f))
    w0,w1 = min(product(*kinds),key=lambda z: abs(z[0][0]-z[1][0]))
    X = (10*rp*(w0[1]+w1[1]))//27
    for w in (w0,w1):
        s=w[1]
        assert 13*X < 10*rp*s <= 14*X
        assert 10*r*10 > 90*rp and 100*r <= 91*rp
        assert r % 3 == rp % 3 and s*(r-rp)**2 > X
        assert gcd(s,PK)==1
        assert (r-2*pow(s,-1,PK))%PK==0
    # Return both rows in one common X window. Each has its own
    # unchanged s, true p', true q', and the same retained pk.
    return [len(z) for z in kinds], (X,r,rp,p,k,pp,w0,w1)


if __name__ == '__main__':
    print('Fouvry five ceilings, Pascadi subset tests:', numeric())
    print('False-preservation vs real two-label quotient (genuine right):', witness())
