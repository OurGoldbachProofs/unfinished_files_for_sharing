"""Independent check of the composite terms in direct-box, sections 3 and 4.

Exact rational arithmetic.  No project import.  The product estimate (3) is
a hypothesis here, and the withdrawn comparison (2) is outside the check.
"""
from fractions import Fraction as F
from math import factorial


def log_ub(p,q):
    # Ten terms and an upward geometric bound starting at power 21.
    z = F(p-q,p+q)
    assert 0 < z < 1
    a = 2*sum(z**k/k for k in range(1,21,2)) + 2*z**21/(21*(1-z*z))
    return F(-((-a*10**9)//1),10**9)


def count(S,M,G):
    sums = [F(0),F(0),F(0)]
    rows = [[] for _ in sums]
    for n in range(2,11):
        for k in range(3):
            for j in range(n-k+1):
                i = n-k-j
                if 98*i+274*j+424*k > 1000:
                    continue
                if 151*i+301*j+1000*k < 1000:
                    continue
                weight = 1-i-F(j,2)+F(i*(i-1),2)+F(i*j,2)
                assert weight == F((i-1)*(i-2+j),2) and weight >= 0
                if weight == 0:
                    continue
                if k == 2:
                    assert i == 0 and j == 0
                    cost = G
                elif k == 1:
                    ll = max(424,1000-151*i-301*j)
                    cost = S**i*M**j*1000/(factorial(i)*factorial(j)*ll)
                else:
                    cost = F(0)
                    if i:
                        cost += S**(i-1)*M**j / (factorial(i-1)*factorial(j))
                    if j:
                        cost += S**i*M**(j-1) / (factorial(i)*factorial(j-1))
                sums[k] += weight*cost
                rows[k].append((i,j))
    for k in range(3):
        print("G-count", k, "nonzero (S,M)", rows[k], "upper at scale 1e12",
              -((-sums[k]*10**12)//1))
    total = sum(sums)
    print("ceiling at scale 1e12", -((-total*10**12)//1))
    return total


if __name__ == "__main__":
    loose = (F(44,100),F(10,100),F(31,100))
    tight = (log_ub(151,98),log_ub(301,274),log_ub(576,424))
    print("outward logs times 1e9", [int(v*10**9) for v in tight])
    assert all(a < b for a,b in zip(tight,loose))
    C = count(*loose)
    print("original exact sum", C)
    assert C < F(44851,100000)
    assert count(*tight) <= C

