"""Finite interfaces only. No asymptotic statistics or external inputs."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, lcm

P_LO, P_HI = Q(".15"), Q(".16")
R_LO, R_HI = Q(".015"), Q(".02")
D, F, J = Q(".165"), Q(".162"), Q(".163")
BASE = 1 + 2*P_HI + R_HI
A, B, ORDER = Q(17, 4000), Q(49, 100), 32
Q_LO, Q_HI = 1-P_HI, 1-P_LO

def parameters():
    assert BASE + 2*(D+F) == Q("1.994")
    assert P_HI+R_HI+D == Q(".345") < Q_LO/2
    assert BASE+2*D == Q("1.670")
    assert D-2*D < 0 and 2*D < Q_LO
    assert F < J < D and J-F == Q(".001") and D-J == Q(".002")
    assert Q(".140")+R_HI == Q(".160") < F
    assert ORDER*A == Q(".136") < Q(".140")
    tail = 3-(ORDER+1)*B
    assert tail == Q("-13.17") and tail/2+2 == Q("-4.585")
    assert 1-2*B == Q(".02")
    assert 1-P_LO+Q(".0002") < 2-1  # exponent remaining after the outside factor X
    assert Q("1.85")+Q(".0002") == Q("1.8502")
    return BASE+2*(D+F), tail, 1-2*B

def local(p, pp, r, rr, f, g):
    base = 6*p*pp
    modulus = lcm(base, f, g)
    roots = [s for s in range(base) if s%6 in (1,5)
             and (r*s-2)%p == (rr*s-2)%pp == 0]
    assert len(roots) == 2
    assert f not in (p, pp) and g not in (p, pp)
    alls = [a+k*base for a in roots for k in range(modulus//base)]
    filt = [s for s in alls if ((r*s-2)//p)%f == ((rr*s-2)//pp)%g == 0]
    compat = f != g or (r-rr)%f == 0
    assert Q(len(filt), len(alls)) == (Q(1,lcm(f,g)) if compat else 0)
    hit = 0
    if filt:
        for t in set((f,g)):
            e1 = int(t == f or (t == g and (r-rr)%t == 0))
            e2 = int(t == g or (t == f and (r-rr)%t == 0))
            for s in filt:
                h1 = int(((r*s-2)//p)%t == 0)
                h2 = int(((rr*s-2)//pp)%t == 0)
                assert (h1,h2) == (e1,e2)
                for z,w in product((-2,0,1,3), repeat=2):
                    assert 1-h1*z-h2*w+h1*h2*z*w == (1-z)**e1*(1-w)**e2
                    hit += 1
    return len(filt), hit

def labelled_collisions(p,pp,r,rr):
    base = 6*p*pp
    roots = [s for s in range(base) if s%6 in (1,5)
             and (r*s-2)%p == (rr*s-2)%pp == 0]
    assert len(roots) == 2 and (rr-r)%p != 0 and (rr-r)%pp != 0
    coll = same = 0
    for s0 in roots:
        for j in range(p*pp):
            s = s0+j*base
            a, b = (r*s-2)//p, (rr*s-2)//pp
            assert a%pp != 0 and b%p != 0   # real cross-label collision impossible
            assert (a%p == 0) == ((r*s-2)%(p*p) == 0)
            coll += 2
            same += a%p == 0
    assert same == 2*pp                         # first-label square, not empty
    return coll,same

def bonferroni():
    count = 0
    for nu in range(202):
        poly = sum((-1)**(j+1)*comb(nu,j) for j in range(1,ORDER+1))
        err = int(nu>0)-poly
        if nu <= ORDER:
            assert err == 0
        else:
            assert err == (-1)**ORDER*comb(nu-1,ORDER)
            assert abs(err) <= comb(nu,ORDER+1)
            assert abs(err)**2 <= comb(201,ORDER+1)*comb(nu,ORDER+1)
        count += 1
    return count

def shapes():
    def single_q(logs):
        total = sum(logs)
        assert Q_LO < total < Q_HI
        return -sum((-1)**len(S)*(1-sum(S)/total)
                    for j in range(len(logs)+1) for S in combinations(logs,j)
                    if sum(S) <= D)
    x,y,z = tuple(map(Q,(".103",".123",".619")))
    assert R_HI < x < y <= F and x+y > D and single_q((x,y,z)) > Q(".7")
    assert (sum(R_HI < t <= F for t in (x,y,z)),1) == (2,1)
    assert single_q((Q(".29"),Q(".555"))) == -1
    aa,bb,cc = tuple(map(Q,(".1628",".1643",".5179")))
    assert F < aa < bb < D and single_q((aa,bb,cc)) > Q(".6")
    return single_q((x,y,z)),single_q((aa,bb,cc))

if __name__ == "__main__":
    print("CRT, norm, absolute witness exponents", *parameters())
    checks = [(13,17,7,11,19,23), (13,17,7,11,19,19),
              (29,31,13,23,5,5), (29,31,13,23,5,7),
              (29,31,13,23,7,5), (29,31,13,23,7,7)]
    print("forced lifts/polynomial values", [local(*v) for v in checks])
    print("cross-label checks/allowed same-label squares", *labelled_collisions(13,17,7,11))
    print("Bonferroni counts", bonferroni(), "signed log-factor witnesses", *shapes())
