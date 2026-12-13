"""Independent integral enclosures for direct-minorant sections 2-3.

No imports from the original certificate.  All arithmetic is exact.
"""
from fractions import Fraction as F
from math import factorial
from functools import lru_cache

K = 10**12


def up(num, den):
    return -((-num)//den)


def upper_log(p, q, count):
    z = F(p-q,p+q)
    assert 0 <= z < 1
    return 2*sum(z**a/a for a in range(1,2*count,2)) + 2*z**(2*count+1)/((2*count+1)*(1-z*z))


def base(i, j):
    if i == 0:
        return 1-j
    return F((i-3)*j,3) - F((i-1)*(i-2)*(i-3),6)


def cases():
    for n in range(2,11):
        for k in range(3):
            for j in range(n-k+1):
                i = n-k-j
                if 98*i+274*j+424*k > 1000 or 151*i+301*j+1000*k < 1000:
                    continue
                assert base(i,j) <= max(0,k-1)
                if k == 2 and i+j == 0:
                    assert base(i,j) == 1
                    continue
                if k == 2:
                    assert i == 1 and j == 0
                yield i,j,k


def two_large(step, count):
    # mesh 1/(1000*step).  Integrand upper endpoints on each interval.
    return sum(upper_log(576*step-a,424*step,count)*F(1000*step,a*(1000*step-a-1))
               for a in range(98*step,151*step))


def original():
    S, R = F(433,1000), F(95,1000)
    assert upper_log(151,98,4)<S and upper_log(301,274,4)<R
    costs = [F(0)]*3
    for i,j,k in cases():
        h = k if 151*i+301*j+500*k>=1000 else max(0,k-1)
        if k == 0:
            mass = F(0)
            if i:
                mass += S**(i-1)*R**j/(factorial(i-1)*factorial(j))
            if j:
                mass += S**i*R**(j-1)/(factorial(i)*factorial(j-1))
        if k == 1:
            mass = S**i*R**j*1000/(factorial(i)*factorial(j)*max(424,1000-151*i-301*j))
        if k == 2:
            mass = two_large(1,1)
        costs[k] += mass*(h-base(i,j))
    return costs


def refined(step):
    M = 1000*step
    S = (98*step, 151*step)
    R = (274*step, 301*step)

    @lru_cache(None)
    def bins(i,j):
        # Coefficients indexed from their minimum attainable sum of bin indices.
        if i+j == 0:
            return 0,[1]
        if j:
            a,b = R
            z, prev = bins(i,j-1)
        else:
            a,b = S
            z, prev = bins(i-1,j)
        out = [0]*(len(prev)+b-a-1)
        for h in range(a,b):
            weight = up(K,h)
            for idx,num in enumerate(prev,h-a):
                out[idx] += weight*num
        return z+a,out

    def eliminate(i,j,a,b):
        first,poly = bins(i,j)
        # For sum left endpoint r, the other i+j coordinates can sum only
        # between r/M and (r+i+j)/M.  Include harmless endpoint contacts.
        return sum(v for r,v in enumerate(poly,first) if r <= M-a and r+i+j >= M-b)

    sums = [F(0)]*3
    for i,j,k in cases():
        if not k:
            num = 0
            if i:
                num += i*eliminate(i-1,j,*S)
            if j:
                num += j*eliminate(i,j-1,*R)
            sums[0] -= base(i,j)*F(num,K**(i+j-1)*factorial(i)*factorial(j))
        elif k == 1:
            z,poly = bins(i,j)
            num = 0
            for r,v in enumerate(poly,z):
                if r > M-424*step:
                    break
                bottom = max(424*step,M-r-i-j)
                h = int(bottom<=M//2)
                loss3 = (h-base(i,j))*3
                assert loss3 >= 0 and loss3.denominator == 1
                num += v*int(loss3)*up(M*K,bottom)
            sums[1] += F(num,3*K**(i+j+1)*factorial(i)*factorial(j))
        else:
            sums[2] += (2-base(i,j))*two_large(step,5)
    return sums


def report(tag, costs):
    total = sum(costs)
    print(tag,"upper by k in 1e-12",*[up(K*c.numerator,c.denominator) for c in costs],
          "upper total",up(K*total.numerator,total.denominator),
          "lower 1-total",K*(1-total)//1,flush=True)
    return total


if __name__ == "__main__":
    old = report("original",original())
    assert F(182703,10**6)<old<F(182704,10**6)
    for step in (1,5,10):
        updated = report(1000*step,refined(step))
        assert updated < old

