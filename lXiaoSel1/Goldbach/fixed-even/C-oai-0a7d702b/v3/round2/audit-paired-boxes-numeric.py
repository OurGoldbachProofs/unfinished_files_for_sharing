"""Audit 55. Independent scalar reconstruction, no NumPy or project imports.

The sorted gain also reports a supplementary density bound on the same cells.
"""
from fractions import Fraction as F
from itertools import accumulate

Q = 10**15
K = F(3443, 1000)
H = F(1, 2)


def ceil(q):
    return -((-q)//1)


def price(lo, hi):
    if lo < F(37,100) or hi > F(43,100):
        return 0
    level = min(1-hi, F(57,160)+F(3,5)*lo)
    return max(0, ((K-2/level)*10**6)//1)


def boxes(v, e=75):
    M = 100000
    max_weight = (M-5*v)//e-5
    min_sum = (M//2-3*v)//e+1
    p = [price(F(2*v+r*e,M), F(2*v+(r+2)*e,M))
         for r in range(max_weight+1)]
    q = [price(1-F(3*v+(r+3)*e,M), 1-F(3*v+r*e,M))
         for r in range(max_weight+1)]
    # Descend in coordinate position.  The last index to range is i.
    U = [v+(i+1)*e for i in range(max_weight//2+1)]
    power = M**5
    orbits = [0]*25
    hit = Z = density_total = 0
    for l in range(max_weight//2+1):
        for k in range(l+1):
            for j in range(k+1):
                imin = max(0, min_sum-j-k)
                imax = min(j, max_weight-2*l-k-j)
                if imin > imax:
                    continue
                fixed = max(p[j+k], p[j+l], p[k+l], q[j+k+l])
                prod = U[j]*U[k]*U[l]
                leftover = M-U[j]-U[k]-U[l]
                for i in range(imin, imax+1):
                    if i == l:
                        perm = 1
                    elif i == k or j == l:
                        perm = 4
                    elif i == j and k == l:
                        perm = 6
                    elif i == j or j == k or k == l:
                        perm = 12
                    else:
                        perm = 24
                    orbits[perm] += 1
                    gain = max(fixed, p[i+j], p[i+k], p[i+l],
                               q[i+j+k], q[i+j+l], q[i+k+l])
                    if gain:
                        hit += perm
                        Z += perm*gain
                        assert leftover-U[i] >= U[l]
                        density = power//(prod*U[i]*(leftover-U[i]))
                        assert density >= 3125
                        density_total += perm*gain*density
    count = sum(i*j for i,j in enumerate(orbits))
    scale = 6*F(e,M)**4/(24*10**6)
    print("boxes", v, "e", e, "orbits", [orbits[i] for i in (1,4,6,12,24)],
          "weighted", count, "positive", hit, "Z", Z, "Z-density", density_total, flush=True)
    return Z, scale*3125*Z, scale*density_total


def log_floor(x):
    assert x >= 1
    z = Q*(x-1)//(x+1)
    terms = [z]
    for _ in range(9):
        terms.append(terms[-1]*z*z//(Q*Q))
    return sum((2*v)//(2*i+1) for i,v in enumerate(terms))


def local(v, upper2, upper3, M):
    # Physical coordinates as rational numbers.  No lattice for the 128-grid.
    nu, n = F(v,100000), 128
    dt, du = (H-3*nu)/n, F(2,3*n)
    selected = total = 0
    for i in range(n):
        t, T = 3*nu+i*dt, 3*nu+(i+1)*dt
        s = 1-t
        idx = ceil(M*s)
        cost = Q + ceil(s*upper2[idx]/2) + ceil(s*upper3[idx]/6)
        for j in range(n):
            u = F(1,3)+j*du
            U = u+du
            m = nu+u*(t-3*nu)
            b = nu+U*(t-3*nu)
            c = nu+u*(T-3*nu)
            d = nu+U*(T-3*nu)
            ratio = min((H-b)/(H-t+b), (H-d)/(H-T+d))
            delta = K*log_floor(ratio)//1-cost
            if delta <= 0:
                continue
            selected += 1
            density = log_floor(min(m/(t-2*m), (t-b-nu)/nu))
            cell = 3*dt*du*(t-3*nu)*density*delta/((T-c)*d*s*Q)
            total += cell//1
    print("local", v, "selected", selected, "lower in 1e-15", total, flush=True)
    return selected, total


def star_bounds(M, a):
    # Extremize b, d, c and 1-c independently on each interval.
    up3 = down4 = up4 = 0
    for r in range(M//4+1, M-4*a+1):
        c = r-1
        blo, bhi = max(a, M//2-r), max(a, M//2-c)
        d = max(0,M-c-3*blo-a)
        D = max(0,M-c-4*blo)
        d0 = max(0,M-r-4*bhi)
        up3 += ceil(F(Q*M*d**3,36*c*blo**2*a*(blo+d)))
        up4 += ceil(F(Q*M*D**3,144*c*blo**3*(blo+D)))
        down4 += F(256*Q*M*d0**3,144*r*(M-c)**4)//1
    return F(up3,Q), F(down4,Q), F(up4,Q)


def layer_bounds(M, a, upper, need_local):
    # One direction at a time.  Sample integrals via prefix arrays indexed by
    # the number of complete mesh cells, truncating below each support.
    def lift(num, den):
        return -((-num)//den) if upper else num//den
    def cross(f,g,begin,end):
        return F(sum(x*y for x,y in zip(f[begin:end],g[M-end:M-begin][::-1])),
                 Q**2*M)
    F1 = [0]*a+[lift(Q*M,j+(not upper)) for j in range(a,M)]
    row, ends = F1, {}
    for r in range(2,7 if upper else 4):
        sums = list(accumulate(row[:M-a], initial=0))
        ends[r] = F(r*sums[-1],Q*M)
        if r == 6:
            break
        row = [0]*(r*a)+[lift(r*sums[j-a+int(upper)], j+int(not upper))
                        for j in range(r*a,M)]
        if r == 2:
            F2 = row
        if r == 3:
            F3 = row
    if upper:
        inc = local(a//4,F2,F3,M) if need_local else (0,0)
        return ends[3], ends[5], ends[6], cross(F3,F1,3*a,M//2)/6, inc
    return cross(F2,F1,2*a,M//2), cross(F3,F2,3*a,M//2)/6


def baseline(v):
    M, a = 400000, 4*v
    low_B_term, J = layer_bounds(M,a,False,False)
    f3, f5, f6, W4, inc = layer_bounds(M,a,True,v==14965)
    U3, L4, U4 = star_bounds(M,a)
    B = 1-f3/3+low_B_term
    shared = B-(K-1)*f5/20
    c1 = shared + (K-1)*J - 2*K*U4
    c2 = shared + F(3,2)*(K-1)*J - 3*K*(U3-2*L4) - W4-f6/72
    print("baseline",v,"C1",Q*c1//1,"C2",Q*c2//1,flush=True)
    if v == 14965:
        assert inc == (4459,382520259851)
        return c2+F(inc[1],Q)
    return c1 if v == 14975 else c2


if __name__ == "__main__":
    expected = {
        14975:(5018737533507,-1174229592111,1240593689618,66360000000),
        14970:(5013894707233,-1067948554952,1239396579851,171440000000),
        14965:(4964388963118,-1189649421593,1227159137001,37500000000),
    }
    for v, (target, base, gain, threshold) in expected.items():
        B = baseline(v)
        Z, G, sharper = boxes(v)
        assert (Z,Q*B//1,Q*G//1) == (target,base,gain)
        assert Q*(B+G) >= base+gain >= threshold
        assert sharper >= G
        print("row", v, "old/new gains", Q*G//1, Q*sharper//1,
              "sum of floors", base+gain, base+(Q*sharper//1),
              "floor of sums", Q*(B+G)//1, Q*(B+sharper)//1, flush=True)

