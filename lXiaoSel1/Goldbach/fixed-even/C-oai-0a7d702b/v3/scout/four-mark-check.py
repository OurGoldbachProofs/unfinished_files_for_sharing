"""Directed integer enclosure for four-mark-row.md. No network or proof assistant."""
from fractions import Fraction as Rat
from math import factorial
from itertools import product
import numpy as np

H = 20480
Z = 10**14
U = 12 * H
RHO = Rat(19, 96)
REF = Rat(299, 500)


def ceil_div(a, b):
    return -((-a) // b)


def table():
    # Each entry is a scaled lower or upper bound on the normalized function.
    low_F, high_F, low_f, high_f = ([0]*(U+1) for _ in range(4))
    err = ceil_div(Z, 2*H*H)
    for i in range(H, U+1):
        for upper, lower, delay_upper, delay_lower, start in (
            (high_F, low_F, high_f, low_f, 3*H),
            (high_f, low_f, high_F, low_F, 2*H),
        ):
            if i <= start:
                if start == 3*H:
                    upper[i] = ceil_div(Z*H, i)
                    lower[i] = Z*H//i
                continue
            j = i-H
            upper[i] = ceil_div(2*(i-1)*upper[i-1]+delay_upper[j-1]+delay_upper[j]+err, 2*i)
            lower[i] = max(0,(2*(i-1)*lower[i-1]+delay_lower[j-1]+delay_lower[j]-err)//(2*i))
    return tuple(np.array(a, dtype=np.int64) for a in (low_F, high_F, low_f, high_f))


FL, FH, fL, fH = table()


def cap(d, t, radius, high):
    # Arguments are *lower* endpoints on the scale d, cell width radius.
    # The mesh alignment keeps every open a-cell to one side of 25/128.
    a, b, c = t
    off = 0 if high else radius
    a0, b0, c0 = a+off, b+off, c+off

    def v(t0, count):
        lo, hi = t0, t0+count*radius
        if high:
            lo, hi = hi, lo
        return np.minimum((d+lo)//2, 57*d//64 - 3*hi//2)

    out = v(a, 1)
    if a >= 25*d//128:
        return out + 0*(b+c)
    for t0, count in [(a+b,2), (a+b+c,3)]:
        out = np.maximum(out, v(t0,count))
    out = np.maximum(out, 153*d//256 - 3*c0//8)
    for t0, wall in [(a+c, a0+2*b0+c0), (b+c, 2*a0+b0+c0)]:
        candidate = v(t0,2)
        ok = candidate >= wall if high else candidate > wall
        out = np.maximum(out, candidate*ok)
    return out


def three(m):
    assert m % 384 == 0 and 384 <= m <= 7680
    assert 2*m*Z < 2**62
    d, width = m*256, 256
    ref = ceil_div(REF.numerator*d, REF.denominator)
    low, end = ceil_div(m, 100), m*19//96
    assert sum(Rat(3**i,factorial(i)) for i in range(10)) > RHO*m/low
    grid_y, grid_z = np.tril_indices(end-low)
    grid_y, grid_z = grid_y+low, grid_z+low

    def upper_f(n):
        return np.where(n > U, FH[U], fH[np.clip(n,0,U)])

    total = 0
    for i in range(low, end):
        length = (i-low+1)*(i-low+2)//2
        j, k = grid_y[:length], grid_z[:length]
        a, b, c = width*i, width*j, width*k
        lower_cap = cap(d, (a,b,c), width, False)
        l, h = a+b, a+b+2*width
        all_positive = lower_cap-h >= 3*(c+width)
        all_zero = lower_cap-l <= 3*c
        # Increasing up to the second argument's kink, then decreasing.
        argument = np.where(all_positive, ceil_div((ref-h)*H,c+width)-H,
                       np.where(all_zero, ceil_div((ref-l)*H,c)-H,
                                2*H+ceil_div(3*(ref-lower_cap)*H,np.maximum(3*c,lower_cap-h))))
        other = np.where(all_positive, (lower_cap-h)*H//(c+width)-H, 0)
        delta = np.maximum(upper_f(argument)-fL[np.minimum(other,U)], 0)
        sym = np.where(i==k, 6, np.where((i==j)|(j==k), 2, 1))
        values = ceil_div(2*m*delta, i*j*k*k*sym)
        assert int(values.max())*length < 2**63
        total += int(values.sum())
    gap = Rat(int(FH[10*H]-fL[10*H]), Z)
    h0 = Rat(low,m)
    assert (RHO-h0)/h0 >= 10
    tail = 100*gap*h0*17/(RHO-h0)**2
    main = 2/REF*(1+(REF/RHO-3)**2/4)
    print("triple", m, "gap", gap, "small tail", tail, "interior", total, flush=True)
    return main+tail+Rat(total,Z)


def four(m):
    assert m % 128 == 0 and 256 <= m <= 1536
    d, w = m*256, 256
    first, end = ceil_div(m,500), m*25//128
    total = 0
    # Generate ordered disjoint cells, including any having lower index >= first.
    z, t = np.tril_indices(end-first, -1)
    z, t = z+first, t+first
    for i in range(first+3, end):
        pieces = []
        for j in range(first+2,i):
            last = min(j, (153*m//256-i-j)//3+1)
            if last < first+2:
                continue
            size = (last-first)*(last-first-1)//2
            pieces.append(np.array([np.full(size,j), z[:size], t[:size]]))
        if not pieces:
            continue
        y, z0, t0 = np.concatenate(pieces, axis=1)
        a, b, c = w*i, w*y, w*z0
        good = cap(d,(a,b,c),w,False) > a+b+3*c+5*w
        if not np.any(good):
            continue
        y, z0, t0 = y[good], z0[good], t0[good]
        b, c, h = w*y, w*z0, w*t0
        upper_cap = cap(d,(a,b,c),w,True)
        new = np.zeros_like(upper_cap)
        for flags in product((0,1),repeat=3):
            s = h
            for flag, value in zip(flags,(a,b,c)):
                if flag:
                    s = s+value
            packed = s+(1+sum(flags))*w
            level = np.minimum((d+s)//2, 57*d//64-3*packed//2)
            ok = level > upper_cap
            for flag, value in zip(flags,(a,b,c)):
                if not flag:
                    ok &= level > packed+2*(value+w)
                    packed = packed+value+w
            new = np.maximum(new, level*ok)
        better = new > upper_cap
        if not np.any(better):
            continue
        q = (a+b+c+h)[better]
        high = ceil_div((upper_cap[better]-q)*H,h[better])
        low = (new[better]-q)*H//h[better]
        assert min(int(high.min()), int(low.min())) >= H
        diff = np.maximum(np.where(high>U,fL[U],FL[np.minimum(high,U)])-FH[np.minimum(low,U)],0)
        denom = ((i+1)*(y+1)*(z0+1)*(t0+1)**2)[better]
        values = 2*m*diff//denom
        assert int(values.max())*len(values) < 2**63
        total += int(values.sum())
    print("fourth",m,"gain",total,flush=True)
    return Rat(total,Z)


if __name__ == '__main__':
    a = three(4992)
    b = four(1024)
    value = a-b
    print("three", a, float(a), "four",b,float(b), "upper",value,float(value))
    assert value < Rat(3392,1000)

