"""Finite sign/CRT diagnostic for B62, with exact elementary prime certificates."""
from fractions import Fraction as F
from math import gcd, isqrt, prod


CERT = {
    3495404369747: (2, (2, 362987, 4814779)),
    2081161437203: (2, (2, 1021, 1019177981)),
    1019177981: (2, (2, 2, 5, 50958899)),
    50958899: (2, (2, 25479449)),
    25479449: (3, (2, 2, 2, 1321, 2411)),
    13093551271374361: (11, (2, 2, 2, 3, 5, 109112927261453)),
    109112927261453: (2, (2, 2, 67, 85147, 4781587)),
}


def prime(n):
    if n < 10**7:
        return n > 1 and all(n % d for d in range(2, isqrt(n)+1))
    g, qs = CERT[n]
    assert n-1 == prod(qs) and all(prime(q) for q in set(qs))
    assert pow(g,n-1,n) == 1
    assert all(gcd(pow(g,(n-1)//q,n)-1,n)==1 for q in set(qs))
    # The order of g in the unit group is n-1; hence phi(n)=n-1.
    return True


def crt(pairs):
    Q = prod(q for a,q in pairs)
    return sum(a*(Q//q)*pow(Q//q,-1,q) for a,q in pairs)%Q, Q


def threshold():
    a, p, u, r, pp = map(F, ('.135','.159','.299','.0159','.1598'))
    left = p+u+a
    right = r+left
    length = 1-pp
    assert left == F('.593') and right == F('.6089')
    assert right-length/2 == F('.1888')
    assert right/length == F(6089,8402)
    assert left+p+u == F('1.051')
    assert left+p+u-r+2*r == F('1.0669')  # CRT on the right adds r'.
    assert 1-r == F('.9841')
    assert F(121,1000)-a == -F(14,1000)
    assert F(1,2)-p-u == F('.042')
    assert p+u+F('.542')/2 == F('.729')
    print("first powers:", float(-F('.014')), float(right),
          str(right/length), float(right/length), float(right-length/2),
          "CRT", float(left+p+u), float(left+p+u+r))


def finite():
    r, r1, rp = 947,953,1049
    p,u,a,b1 = 13,31,193,3495404369747
    p1,u1,ell,m,b2 = 17,37,11,19,2081161437203
    pp, qp = 23,13093551271374361
    assert all(prime(n) for n in (r,r1,rp,p,u,a,b1,p1,u1,ell,m,b2,pp,qp))
    M = p*u*a
    M1 = p1*u1*ell*m
    s0, modulus = crt(((2*pow(r,-1,M),M),(2*pow(r1,-1,M1),M1),
                       (pow(rp,-1,6),6),(2*pow(rp,-1,pp),pp)))
    assert (s0,modulus)==(644044928279,1411036906422)
    s = s0+203*modulus
    X = 20*rp*s//27
    assert s==287084536931945 and X==223075317956748374
    assert 13*X<10*rp*s<=14*X
    for R in (r,r1):
        assert 90*rp<100*R<=91*rp and R%3==rp%3
        assert s*(R-rp)**2>X and X<R*s-2<=2*X
    v,v1 = a*b1,ell*m*b2
    assert (r*s-2,r1*s-2,rp*s-2)==(p*u*v,p1*u1*v1,pp*qp)
    assert gcd(M,M1)==gcd(s,M*M1)==1
    assert all((rp*s-2)*R+2*(R-rp)==rp*(R*s-2) for R in (r,r1))
    assert all(gcd((rp*s-2),6*rp*K)==1 for K in (M,M1))

    # Original numeric D = X^.121, using integer comparisons only.
    assert 125**1000 <= X**121 < 126**1000
    assert a>125 and b1>125
    assert ell<=125 and m<=125 and ell*m>125 and b2>125
    # L=log X <45 (since e>5/2), and L^(1/6)<2.
    # Then eta*L+L^(1/6)<2.14<log(11). Use e<11/4 and
    # exp(.14) <= 1/(1-.14) to check the last comparison.
    assert X*2**45 < 5**45
    assert F(31,10000)*45+2 < F(214,100)
    assert F(11,4)**2 / (1-F('.14')) < 11
    # Both rows miss the original thin-mark interval, since every factor >= 11.
    # U_D(v)=1. U_D(v1)= -1+log(ell*m)/log(v1).
    assert ell*m < v1 and set((p,u,a,b1)).isdisjoint((p1,u1,ell,m,b2))
    print("CRT and true right:", M,M1,s, X, pp, qp, "D floor",125)
    print("negative/positive:", v, v1, "-1", f"log({b2})/log({v1})")


if __name__=="__main__":
    threshold()
    finite()
