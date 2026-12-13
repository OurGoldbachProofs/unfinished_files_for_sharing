"""R14. Rational upper/lower sums for the rough mark expectation at v=2.
Run py -3 top_constants.py. Only Python standard library. No external data.
"""
from fractions import Fraction as F
from math import factorial

def constants():
    # atanh(1/3) = log(2)/2, with a majorant for the positive remainder.
    k = 20
    lo = sum(F(2, (2*j+1)*3**(2*j+1)) for j in range(k))
    hi = lo + F(2*9, 8*(2*k+1)*3**(2*k+1))
    n = 1024
    h = sum(F(1, j) for j in range(1,n+1))
    # 0 < gamma - (H_n-log n-1/(2n)) < 1/(12 n^2).
    g0 = h - 10*hi - F(1,2*n)
    g1 = h - 10*lo - F(1,2*n) + F(1,12*n*n)
    assert F(5772155,10**7) < g0 < g1 < F(5772158,10**7)
    E = lambda x,n: sum((-x)**j/factorial(j) for j in range(n+1))
    return lo,hi,E(F(5772158,10**7),15),E(F(5772155,10**7),16)

def mom(upper,grid=512,K=10,scale=10**12):
    # j/grid <= r <= (j+1)/grid; density dr/(1+r)
    # integral mass between 1/(grid+j+1) and 1/(grid+j).
    a = [((scale+grid+j-1)//(grid+j) if upper else scale//(grid+j+1))
         for j in range(grid)]
    b = [1]
    total = F(0)
    for k in range(1, K+1):
        v = [0]*(len(b)+grid-1)
        for i,x in enumerate(b):
            for j,y in enumerate(a):
                v[i+j] += x*y
        b = v
        if k<3:
            continue
        cutoff = (k-2)*grid - (0 if upper else k)
        value = sum(x*(cutoff-i) for i,x in enumerate(b[:cutoff]))
        total += F(value,2*grid*scale**k*factorial(k))
    if upper:
        ell = F(7,10)
        total += ell**(K+1)/(2*factorial(K)*(1-ell/(K+1)))
    return total

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    l0,l1,e0,e1 = constants()
    assert l1<F(7,10)
    a0,a1 = mom(False),mom(True)
    print("E[-theta]_+:",float(a0),float(a1))
    b0,b1=e0*(3-2*l1+2*a0),e1*(3-2*l0+2*a1)
    print("e^-gamma E|theta|:",float(b0),float(b1))
    print("1 - e^-gamma E|theta|:",float(1-b1), float(1-b0))
    assert F(91104,100000) < b0 < b1 < F(91117,100000)
    assert F(8883,100000) < 1-b1 < 1-b0 < F(8896,100000)
    print("exact rational checks PASS")
