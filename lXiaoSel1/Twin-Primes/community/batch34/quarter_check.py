"""B34. Rational prices, elementary simplex moments and tiny integer diagnostics.
No web, no writes. Run with python -B quarter_check.py (assertions enabled).
"""
from fractions import Fraction as F
from itertools import product, combinations
from math import factorial, log, isqrt, prod
assert __debug__


def upper(z, terms=32):
    if z == F(1,5):
        return F("3.24331")
    assert F(1,7) <= z < F(1,5)
    y = F(3,5)/z - 2
    v = (y-1)/(y+1)
    assert 0 < v <= F(3,8)
    a = F(0)
    total = F(1)
    for j in range(1,terms+1):
        if j%2:
            a += F(2,j)
        total += a*v**(j+1)/(j+1)
    return F(10,3)*(total+2*v**(terms+2)/(1-v))


def h(z):
    return 4*z-8*z*z


def schedule(k):
    a,b=F(1,7),F(1,5)
    z=[a+(b-a)*j/k for j in range(k+1)]
    return [(a,h(a))]+[(x,h(y)-h(x)) for x,y in zip(z,z[1:])]+[(b,1-h(b))]


def simplex(*lin):
    """Mean of product of affine forms (specified by values at 4 vertices)."""
    return sum(prod(row[i] for i,row in zip(inds,lin)) *
               prod(factorial(inds.count(i)) for i in range(4))
               for inds in product(range(4),repeat=len(lin)))*F(6,factorial(3+len(lin)))


def moments(delta):
    assert 0 < delta <= F(1,3)
    z2=[0,1,0,0]
    y=[[F(1,4-j) if j <= i else F(0) for j in range(4)] for i in range(4)]
    p=[[1-delta+4*delta*w for w in row] for row in y]
    d=[1+delta-4*delta*w for w in y[3]]
    def average(*f):
        sub=[row[:3]+[(3*row[1]+row[3])/4] for row in f]
        return simplex(d,*f)-delta/6*simplex(z2,*sub)
    a=average()
    b=a-average(*p)
    v=(1-delta)**3*(1+3*delta)
    assert 0<a<=1 and 0<b and 0<v<1
    return a,b,F(16,9)*delta**3*(a+b),F(16,9)*delta**3*(a+b/v)


def main():
    w=F("1.27574556219")
    for k in (1,8):
        z=schedule(k)
        assert all(t>0 for _,t in z) and sum(t for _,t in z)==1
        c=sum(t*upper(x) for x,t in z)
        print(k,"upper",float(c))
    assert c < F("3.57326")
    c=F("3.57326")
    a,b,lo,hi=moments(F(1,8))
    assert (a,b,hi)==(F(55,64),F(400151,27525120),F(11094613,3651056640))
    assert c*hi < F(".01085822") and (c-w)*hi < F(".00698156")
    assert F(".007")-F(".00698156")==F(".00001844")
    print("moments",a,b,"I",lo,hi, float(lo),float(hi))
    print("T cost",float(c*hi),"excess",float((c-w)*hi),"margin",float(F(".007")-(c-w)*hi))
    a,b,lo,hi=moments(F(1,3))
    assert (a,b,hi)==(F(5,8),F(4147,68040),F(29347,612360))
    assert c*hi < F(".171247")
    print("broad",a,b,hi,float(c*hi))
    # Exact sign check via all ordered integral exponent shapes through 80.
    count=0
    for e in range(4,81):
        for i in range(7*e//32+1,e//4+1):
            for j in range(i,(e-i)//3+1):
                for k in range(j,(e-i-j)//2+1):
                    xs=(i,j,k,e-i-j-k)
                    u=sum((-1)**r*sum(max(0,e-2*sum(a)) for a in combinations(xs,r))
                          for r in range(5))
                    assert -u == e-max(abs(4*y-e) for y in xs) == min(4*i,2*e-4*xs[-1])
                    count += 1
    print("integral shapes",count)


def toy(X):
    # Products exactly in the indicated strip; all threshold tests integral.
    lim=isqrt(2*X)+1
    pr=bytearray(b'\1')*(lim+1)
    pr[:2]=b'\0\0'
    for i in range(2,isqrt(lim)+1):
        if pr[i]:
            pr[i*i::i]=bytes((lim-i*i)//i+1)
    ps=[p for p in range(2,lim+1) if pr[p]]
    small=[p for p in ps if p**32>X**7 and p**32<(2*X+2)**11]
    trials=hits=0
    for a,b,c,d in combinations(small,4):
        m=a*b*c*d
        if X+2<m<=2*X+2 and a**32>m**7:
            trials+=1
            n=m-2
            p=next((p for p in ps if n%p==0),None)
            if p is None or p**7<=X or p*p>=n:
                continue
            q=n//p
            if any(q%r==0 for r in ps if r*r<=q):
                continue
            hits+=1
            D=1-max(abs(4*log(r)/log(m)-1) for r in (a,b,c,d))
            Z=sum((-1)**len(s)*max(0,1-2*log(prod(s))/log(m))
                  for j in range(5) for s in combinations((a,b,c,d),j))
            assert abs(Z+D)<1e-12
            if p**7>n:
                t=log(p)/log(n)
                w=4*t*(1-t)-(min(4*t*t,.26) if p**7<=n*n else 0)
                u=sum(weight for z,weight in schedule(8) if p**z.denominator>X**z.numerator)
                assert w<=float(u)+1e-12
    print("toy",X,trials,hits)


if __name__=="__main__":
    main()
    for e in (18,22,25):
        toy(2**e)
