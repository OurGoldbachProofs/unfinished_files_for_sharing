"""Integer/rational checks for B64. No numerical claim on original asymptotic samples."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, lcm


def exponents():
    factors = [F('.159'), F('.299'), F('.135')]
    theta, sigma = sum(factors), F('.9841')
    frozen = [sum(z) for k in range(4) for z in combinations(factors,k)]
    checked = 0
    for f1,f2 in product(frozen,repeat=2):
        length = sigma-f1-f2
        powers = [2*(theta-f1),2*(theta-f2)]
        assert max(powers)-length == 2*theta-sigma+abs(f1-f2)
        assert sum(powers)/2-length==F('.2019')
        checked+=1
    assert sigma-2*factors[1]==F('.3861')
    assert theta-factors[1]-(sigma-2*factors[1])/2==F('.10095')
    assert F('.984099')-F('.299001')==F('.685098')
    assert 2*F('.303305')==F('.60661')<F('.685098')
    assert F('.299001')+F('.015901')==F('.314902')
    # ABL with constant c,d; only the first large geometric term.
    r,s=F('.6248'),F('.593')
    assert max(r+s,F('.2019'))==r+s
    assert (s+(r+s)+r)/2==F('1.2178')
    print("powers and frozen pairs:",checked,F('.685098'),F('.60661'),
          F('.2019'),F('.10095'),F('1.2178'))


def coherent():
    vals = [1, -2, 4, 7]
    ell = 5
    es = [0]*ell
    for i,j in product(range(len(vals)),repeat=2):
        for c in range(ell):
            es[(c*(i-j))%ell] += vals[i]*vals[j]
    assert es[0]-(ell*sum(v*v for v in vals)) == es[1]
    assert len(set(es[1:]))==1  # identity at an ell-th root
    # The c=0 return's Cauchy loss is attained on arbitrary equal coordinates.
    aa = [1]*4
    assert sum(aa)**2 == len(aa)*sum(a*a for a in aa)
    print("label Parseval and coherent return:", len(vals),ell)


def crt(a,b,m,n):
    return a + m*((b-a)*pow(m,-1,n)%n)


def fibres():
    # Core CRT periods, regardless of primality weights imposed afterwards.
    r1,r2,u1,u2=31,37,17,19
    p1,a1,p2,a2=5,7,11,13
    assert gcd(r1*r2*6,u1*u2*p1*a1*p2*a2)==1
    roots=[(2*pow(r,-1,u)-1)*pow(6,-1,u)%u for r,u in ((r1,u1),(r2,u2))]
    shift=crt(*roots,u1,u2)
    for j0 in (-123,0,17,342):
        j=shift+j0*u1*u2
        for v,r,p,a in ((u1,r1,p1,a1),(u2,r2,p2,a2)):
            assert (r*(1+6*j)-2)%v==0
            pa=p*a
            assert gcd(u1*u2,pa)==1
            expected=(2*pow(r,-1,pa)-1)*pow(6,-1,pa)%pa
            y=(expected-shift)*pow(u1*u2,-1,pa)%pa
            assert ((r*(1+6*j)-2)%pa==0)==(j0%pa==y)
    period=p1*a1*p2*a2
    assert lcm(p1*a1,p2*a2)==period
    pairs=0
    for M, Z, t, s, n in product((35,55),(143,323),(23,29),(31,37),range(-9,10)):
        # Only coprime permissible pairs; at constant c=2,d=3 the lift is exact.
        b=3*t*s*Z
        if gcd(M,b)!=1 or gcd(M,2)!=1:
            continue
        diff=s-t
        y=F(-2*diff*n*pow(2*b,-1,M),M)
        z=F(-2*diff*n*pow(b,-1,2*M),2*M)
        assert (y-z).denominator==1
        pairs+=1
    assert pairs>0
    print("dual fibre CRT and ABL constant-slot lifts:",period,pairs)


if __name__=="__main__":
    exponents()
    coherent()
    fibres()
