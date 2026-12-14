"""R97o. Exact finite algebra, not an estimate on the primes."""
from fractions import Fraction as Q
from math import comb, factorial as f
from itertools import combinations_with_replacement
from hashlib import sha256
from order97 import coeff, D


def products(n):
    for r in range(1,n+1):
        for j in range(r+1,r+5):
            for x in combinations_with_replacement(range(1,4),j):
                yield x,r


def integral(c,r):
    # On [i,i+1], each active atom gives (t+i-m)^r in local t.
    M = [0]*(2*r+1)
    for i in range(len(c)-1):
        a = [sum(c[m]*comb(r,k)*(i-m)**(r-k) for m in range(i+1))
             for k in range(r+1)]
        for u,z in enumerate(a):
            for v,w in enumerate(a):
                M[u+v] += z*w
    return sum(Q(m,i+1) for i,m in enumerate(M))


def check():
    h = sha256()
    sizes = {}
    for x,r in products(6):
        c = coeff(x)
        z = D(c,sum(x)+1,r)
        assert z == 0
        for t in range(sum(x)+1):
            assert D(c,t,r) == (-1)**(len(x)+r+1)*D(c,sum(x)-t,r)
        green = sum(a*b*abs(i-j)**(2*r+1) for i,a in enumerate(c) for j,b in enumerate(c))
        val = Q((-1)**(r+1)*f(r)**2*green,2*f(2*r+1))
        assert integral(c,r)==val>0
        h.update(str((x,r,val)).encode())
        sizes[r] = sizes.get(r,0)+1
    print('spline products vs Green:',sizes,h.hexdigest())


def atom_test():
    # Frequency average on a rational circle: Cesaro diagonals, no floating point.
    # n equally-spaced points with product collisions; exact sum of roots.
    cells = 0
    for n in range(2,45):
        for d in range(1, n+1):
            mass = [Q(0)]*n
            terms = [(d*i % n, Q((-1)**i,i+1)) for i in range(n)]
            for x,a in terms:
                mass[x] += a
            exact = sum(a*a for a in mass)
            collision = sum(a*b for x,a in terms for y,b in terms if (x-y)%n==0)
            assert exact == collision
            cells += 1
    print('diagonals:',cells)


def crossing():
    count = nonzero = other = cancellations = 0
    for y,r in products(4):
        Y = sum(y)
        A = 256
        eta = 32
        assert Y < eta
        q = A-(Y+1)//2
        for h in [100, 511, 265, 160, 255-q+eta]:
            # n has total 1024; q, u=h and the large complementary coordinate.
            v = 1024 - Y - q - h
            if v <= eta:
                continue
            x = y + (q,h,v)
            C = coeff(x)
            cy = coeff(y)
            acoef = {A:Q(11), 1024-A:Q(-4), 512:Q(3), 400:Q(-2)}
            for j in range(1,7):
                acoef[A+j] = Q((-1)**j,j+1)
            actual = sum(w*D(C,a,r) for a,w in acoef.items())
            pred = Q(0)
            for a,w in acoef.items():
                if a > 512:
                    a = 1024-a
                    w *= (-1)**(len(x)+r+1)
                # Inner small subset, proper outer divisor, q optional.
                pred -= w*D(cy,a-q,r)
                for i in (h,v):
                    pred += w*(D(cy,a-q-i,r)-D(cy,a-i,r))
            assert actual == pred
            simple = -(11-4*(-1)**(len(x)+r+1))*D(cy,A-q,r)
            count += 1
            nonzero += bool(pred)
            other += pred != simple
            cancellations += (pred == 0 and simple != 0)
    assert 0 < nonzero <= count and other > 0
    print('crossings / active / changes / exact cancellations:',count,nonzero,other,cancellations)


if __name__ == '__main__':
    check()
    atom_test()
    crossing()
