"""R113: one compact eight-prime slice in the unchanged LD71 remainder.
Replay: py -3 -B round97/brainstorm-r113/attack113.py
Only Python stdlib. All decisions are fractions/integer floors.
"""
from fractions import Fraction as F
from hashlib import sha256
from math import comb, factorial
from pathlib import Path
import sys

r97 = Path(__file__).resolve().parents[1]
ld = r97 / "long-divisors"
pins = {
    ld / "reclaim52.py": "0375b378",
    ld / "six-credit.md": "4c191646",
    ld / "tagged.md": "eed686b7",
    ld / "partners.md": "f26558ec",
    r97 / "lead" / "smooth.md": "be0ca8eb",
    r97 / "literature" / "pair-square.md": "d7b22e06",
}
for p, pin in pins.items():
    assert sha256(p.read_bytes()).hexdigest().startswith(pin), p.name
sys.path.insert(0, str(ld))
from reclaim52 import DEN, GRID, K, floor_rough

def floor(x):
    return x.numerator // x.denominator

def ceil(x):
    return -floor(-x)

def deriv_certificate():
    # f=smoothing of 1-G0. Enclose the exact LD52 Y by integer intervals.
    w, covered = {}, 0
    for i in range(3050, 1999, -1):
        z = floor_rough(i)
        if z > covered:
            w[i] = F(z - covered, DEN)
            covered = z
    assert GRID == 10000 and K == F("3.243310")
    assert (len(w), min(w), max(w)) == (992, 2057, 3048)
    C = 10**25
    lo = hi = 0
    l = r = C
    sl = {}
    for i in range(4800):
        if i in w:
            l -= ceil(2 * w[i] * hi / K)
            r -= floor(2 * w[i] * lo / K)
        assert 4*C//5 < l <= r <= C and lo <= hi
        if i in (2500, 4799):
            sl[i] = l
        lo += l // GRID
        hi += (r + GRID - 1) // GRID
    delta = F(1, 10**12)
    c0 = F(C,lo)
    gmax = c0 / (1 - c0*delta/2)
    g25, gtail = F(sl[2500], hi), F(sl[4799], hi)
    assert gmax < F("2.246") and g25 > F("2.170") and gtail > F("1.873")
    return (ceil(gmax*10**10), floor(g25*10**10), floor(gtail*10**10))

def times(a, b):
    c = [F(0)] * (len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):
            c[i+j] += v*w
    return c

def certificate():
    # a=least coordinate. All seven large coordinates have same floor b.
    a0, a1, b = F(".026"), F(".100"), F(".1251")
    A, D = F(".125"), F(".250")
    W = 1-7*b
    assert 0 < a0 < a1 < A < b and a1 < W
    assert 2*b > D and 4*b > F(".48") and 1-6*b < D
    tail = F(".4799")
    assert 3*b+a1 < tail and 1-4*b-a0 < tail
    cap = 1-4*b-tail
    assert cap == F(".0197")

    # Q = a [(u-v)-6v + sum tags]; bound tags by one affine line.
    u,v = F("2.245"),F("1.728")
    Qmax = 7*v-u
    assert Qmax == F("9.851")
    tags = list(map(F, (".098",".289",".621",".395",".893")))
    slope = F("10.46")
    assert all(t <= tags[0]+slope*i/40 for i,t in enumerate(tags))
    h = Qmax-7*tags[0]-slope*A
    assert h == F("7.8575") and h+slope*a0 > 0

    # upper bound R <= -dec*a + debt from the exceptional end of the triple sums
    dec = 7*F("2.170")+35*F("1.873")-22*F("2.246")
    debt = comb(6,2)*cap*F("1.873")
    margin = (dec-Qmax)*a0-debt
    assert dec == F("31.333") and debt == F(".5534715") and margin == F(".0050605")

    # Integral of a*(h+slope*a)^2*(W-a)^6 * sum_{j=0}^6 C(6+j,6) a^j;
    # last polynomial is a LOWER bound of (1-a)^(-7), a>=0.
    pol = times([F(0), h*h, 2*h*slope, slope*slope],
                 [(-1)**j*comb(6,j)*W**(6-j) for j in range(7)])
    pol = times(pol, [comb(6+j,6) for j in range(7)])
    integral = sum(c*(a1**(j+1)-a0**(j+1))/(j+1) for j,c in enumerate(pol))
    J = F(7**7, factorial(6)*factorial(7)) * integral
    pay = K*J
    units = floor(pay*10**14)
    assert units > 3_300_000
    base = F("4.73557249735470")
    booked = F(units,10**14)
    upper = base-booked
    target = F("2.17586184757")
    assert upper < base and upper > target
    print("R margin:", margin)
    print("lower J8, lower KJ8, first-line cap, difference to goal; all units 1e-14:")
    print(floor(J*10**14), units, ceil(upper*10**14), ceil((upper-target)*10**14))
    print("Booked pay:", booked, "conservative first-line cap:", upper)

if __name__ == "__main__":
    print("g upper, g through .250 lower, g through .4799 lower, units 1e-10:")
    print(*deriv_certificate())
    certificate()
