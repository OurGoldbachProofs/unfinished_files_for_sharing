"""Extension to c=2/17. Just rational and integer arithmetic."""
from fractions import Fraction as F
from math import factorial as fac, comb,lcm,prod
from itertools import product
assert __debug__


def moments(delta,n):
    # Three maps from four barycentric coordinates and corresponding linear multipliers.
    basis=[[F(i==j) for j in range(4)] for i in range(4)]
    y=[[F(1,4-j) if j<=i else F(0) for j in range(4)] for i in range(4)]
    y2=[row[:3]+[(3*row[1]+row[3])/4] for row in y]
    t=1-(1+delta)/(4*delta)
    y3=[[t*F(i==j)+(1-t)*F(i==3) for j in range(4)] for i in range(4)]
    prices=[F(0)]*(n+1)
    for b,seed in ((y,[1+delta-4*delta*w for w in y[3]]),
                   (y2,[-delta*z/6 for z in basis[1]]),
                   (y3,[16*delta*t**4*z for z in basis[3]])):
        p=[[1-delta+4*delta*v for v in row] for row in b]
        mult=lcm(*(x.denominator for row in p+[seed] for x in row))
        p=[[int(x*mult) for x in row] for row in p]
        a={tuple(int(i==j) for i in range(4)):int(seed[j]*mult) for j in range(4)}
        for k in range(n+1):
            # 6*prod(e_i!)/(3+sum e)! on the standard simplex
            prices[k] += F(6*sum(v*prod(fac(j) for j in ind) for ind,v in a.items()),
                           fac(4+4*k)*mult**(4*k+1))
            if k<n:
                for row in p:
                    c={}
                    for ind,u in a.items():
                        for j,x in enumerate(row):
                            e=ind[:j]+(ind[j]+1,)+ind[j+1:]
                            c[e]=c.get(e,0)+u*x
                    a=c
    return [sum((-1)**j*comb(i,j)*prices[j] for j in range(i+1)) for i in range(n+1)]


def mass(c,n):
    d=1-4*c
    v=(1-d)**3*(1+3*d)
    mom=moments(d,n)
    lo=F(16,9)*d**3*sum(mom)
    hi=F(16,9)*d**3*(sum(mom[:-1])+mom[-1]/v)
    s6=36*(F(2,3)-5*c)**6/(fac(5)*fac(6)*c**5)
    s8=5*(1-8*c)**7/(fac(7)*fac(8)*c**8)
    print("c",c,"n",n,"I4",float(lo),float(hi),"I6-",float(s6),"I8-",float(s8))
    print("upper",float(F("3.57326")*(hi+s6+s8)))
    return lo,hi,s6,s8


def sign_check():
    total=[0]*9
    for n in range(6,72):
        # weakly increasing compositions of n, each part >2n/17
        def rec(a,m,r):
            if r==1:
                if m>=a:
                    yield m,
            else:
                for v in range(a,m//r+1):
                    for row in rec(v,m-v,r-1):
                        yield (v,)+row
        for k in (6,8):
            for row in rec(2*n//17+1,n,k):
                coeffs=[1]+[0]*n
                for v in row:
                    for j in range(n,v-1,-1):
                        coeffs[j] -= coeffs[j-v]
                z=sum(v*max(n-2*i,0) for i,v in enumerate(coeffs))
                floor=-5*n if k==8 else -4*max(3*row[-1]-n,0)
                assert z>=floor
                total[k]+=1
    print("compositions",total[6],total[8])


if __name__=="__main__":
    c=F(2,17)
    lo,hi,s6,s8=mass(c,7)
    assert lo>F(".13854261") and hi<F(".13859542")
    assert s6<F(".000004304") and s8<F(".000000001634")
    assert F("3.57326")*(hi+s6+s8)<F(".49525283")
    assert 1-5*c<F(1,2)<5*c
    assert 4*c+F(1,3)<1<4*c+F(2,3)
    assert 2*c+F(1,3)>F(1,2)
    sign_check()
    # A less tight upper also follows at degree 16, rather than 28.
    lo,hi,s6,s8=mass(c,4)
    assert F("3.57326")*(hi+s6+s8)<F(".498708")
