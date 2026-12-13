"""Rational upper Darboux check for the shared-q actual-hit bound, not data."""
from fractions import Fraction as F
import json


def ceil(x, scale=10**14):
    return -((-x.numerator * scale) // x.denominator)


def log_upper(x):
    # Atanh series 2*sum v^(2j+1)/(2j+1) and a geometric remainder.
    assert 1 <= x <= 4
    v = (x - 1)/(x + 1)
    v2 = v*v
    n = 10
    return (2*sum(v**(2*j+1)/(2*j+1) for j in range(n))
            + 2*v**(2*n+1)/((2*n+1)*(1-v2)))


def certify():
    a = F(7,40)
    h = F(13,49)
    # int_0^h log(1+x)/(2+x) dx, product of alternating upper polynomials
    J = sum((-1)**(k+1+j)*h**(k+j+1)/(k*2**(j+1)*(k+j+1))
            for k in range(1,14) for j in range(13))
    U = F(7,2)*(1+J)
    scale = 10**14
    # Rational upper sums; density decreases up to 1/2. Split at all knots.
    knots = [a,F(1,5),F(1,3),F(3,8),F(2,5),F(1,2)]
    S = [0]*5
    n = 4096
    for x,y in zip(knots,knots[1:]):
        step=(y-x)/n
        for i in range(n):
            l=x+i*step
            r=l+step
            c=1/(l*(1-l))
            k=log_upper((1-2*l)/l) if l<F(1,3) else 0
            f=max(F(10,3),4/(1+l),2/(1-r))
            g=F(10,3) if r<=F(1,3) else max(2/(1-r),10/(2+3*l))
            add = ((f-F(10,3))*c*(g+F(10,3)*k),
                   f*g*c, f*F(10,3)*k*c, c*g, c*F(10,3)*k)
            for j,val in enumerate(add):
                S[j] += ceil(step*val,scale)
    surcharge,ind2,ind3,m2,m3 = (F(t,scale) for t in S)
    bound=F(10,3)*U+surcharge
    assert U < F(355225,100000)
    assert surcharge < F(519,1000)
    assert bound < F(1236,100)
    assert ind2 < F(1808,100) and ind2+ind3 < F(2482,100)
    values = dict(BFI_total=U, BV_row_times_BFI_total=4*U,
                  surcharge=surcharge, true_moment=bound,
                  unrestricted_slot_E2=ind2, unrestricted_slot_E3=ind3,
                  sum_slot_contributions=ind2+ind3, unsigned_first_E2=m2,
                  unsigned_first_E3=m3)
    # Every printed decimal is rounded up.
    return {key:f"{ceil(v,10**10)//10**10}.{ceil(v,10**10)%10**10:010d}"
            for key,v in values.items()}


if __name__ == '__main__':
    print(json.dumps(certify(),indent=2))

