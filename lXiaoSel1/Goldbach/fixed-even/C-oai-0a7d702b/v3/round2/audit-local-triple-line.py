"""Independent certificate for one linear rule at nu=0.14977.

Computes the incremental bound only.  The displayed total imports the published
one-sided C2 floor from local-triple-price.md as a conditional input.
No project imports.  All logarithm bounds and integrals use integer arithmetic.
"""
from fractions import Fraction

Q = 10**15
n = 384                    # per coordinate, u in [1/3, 2/3]
P = 512                    # right Riemann sum for the F3 contribution
H = 14                     # odd powers up to 27
D = 3 * 100000 * n**2      # common denominator for t, m, nu
a = 14977 * (D // 100000)
dt = (D//2 - 3*a)//n
assert dt*n == D//2 - 3*a and dt % (3*n) == 0
C2 = -362862921594


def ceildiv(b, c):
    return -(-b // c)


def logdown(b, c):
    assert 0 < c <= b <= 3*c
    z = Q*(b-c)//(b+c)
    result, v = 0, z
    for j in range(1, 2*H, 2):
        result += 2*v//j
        v = v*z*z//(Q*Q)
    return result


def logup(b, c):
    assert 0 < c <= b <= 3*c
    z = ceildiv(Q*(b-c), b+c)
    result, v = 0, z
    for j in range(1, 2*H, 2):
        result += ceildiv(2*v, j)
        v = ceildiv(v*z*z, Q*Q)
    return result + ceildiv(8*Q, 3*(2*H+1)*2**(2*H+1))


def Bup(t):
    # B = 1 + log((s-nu)/nu) + integral_{2nu}^{s-nu} log((v-nu)/nu)/v dv.
    s = D-t
    span = s-3*a
    total = Q+logup(s-a, a)
    for j in range(1, P+1):
        v = 2*a*P+span*j
        total += ceildiv(span*logup(v-a*P, a*P), v)
    return total


def endpoint(t):
    # Evaluate k A(t, h(t)) - B(t) from below, h(t) = 0.77 t - 0.2015.
    m = 1540*t-403*D
    return 3443*logdown(1000*D-m, 1000*D-2000*t+m)//1000 - Bup(t)


def line_increment():
    total = cells = 0
    for i in range(n):
        w = i*dt
        W = w+dt
        t, T = 3*a+w, 3*a+W
        cost = Bup(t)
        for j in range(n):
            # u in [(n+j)/(3n), (n+j+1)/(3n)].
            l = n+j
            m00 = a + l*(w//(3*n))
            m01 = a + (l+1)*(w//(3*n))
            m10 = a + l*(W//(3*n))
            m11 = a + (l+1)*(W//(3*n))
            if 2000*m01 > 1540*t-403*D or 2000*m11 > 1540*T-403*D:
                continue
            price = min(logdown(D//2-m01,D//2-t+m01),
                        logdown(D//2-m11,D//2-T+m11))
            delta = 3443*price//1000-cost
            if delta <= 0:
                continue
            density = min(logdown(m00,t-2*m00),logdown(t-m01-a,a))
            total += dt*w*D*density*delta//(n*(T-m10)*m11*(D-t)*Q)
            cells += 1
    return cells, total


if __name__ == "__main__":
    left, right = endpoint(3*a), endpoint(D//2)
    print("denominator", Q, "endpoint lower bounds", left, right)
    assert min(left, right) > 0
    cells, gain = line_increment()
    print("covered cells", cells, "increment floor", gain, "conditional total floor", C2+gain)
    assert Fraction(C2+gain, Q) > Fraction(35, 10**6)

