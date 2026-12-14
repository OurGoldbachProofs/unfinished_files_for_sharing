"""Independent checks for the all-rank zero. Integer partitions, exact polynomials."""
from math import comb, factorial
from itertools import combinations
from fractions import Fraction as F
from collections import Counter
from decimal import Decimal as D, getcontext
assert __debug__

def parts(n,k=1):
    if n==0:
        yield ()
    for a in range(k,n+1):
        for r in parts(n-a,a): yield (a,)+r

def diff(p,m):
    # Expand one alternating subset sum by the elementary shift recurrence.
    b=[m-j for j in range(m)]
    for x in p:
        for h in range(m-x): b[h]-=b[h+x]
    return b[0]

def integer_zero(N=26, M=12):
    # n! times the coefficient of z^n, as a polynomial in s.
    # Total length n; active tent F(x)=(m-x)_+, x integral.
    # Unused coordinates have generating function (1-z)^s and cancel
    # the factor (1-z)^(-s); total active length never exceeds 2m-2.
    up=[[1]]
    for n in range(1,N+1):
        old=up[-1]
        up.append([a+(n-1)*b for a,b in zip([0]+old,old+[0])])
    pol=[[[0]*(n+1) for n in range(N+1)] for m in range(M+1)]
    np=0
    for d in range(N+1):
        for p in parts(d):
            den=1
            for a,j in Counter(p).items(): den*=a**j*factorial(j)
            w,r=divmod(factorial(d),den)
            assert r==0
            np+=1
            for m in range(1,M+1):
                pol[m][d][len(p)]+=w*(-1)**len(p)*diff(p,m)**2
    nz=nc=0
    for m in range(1,M+1):
        for n in range(2*m-2,N+1):
            out=[0]*(n+1)
            for d in range(n+1):
                for j,a in enumerate(pol[m][d]):
                    if a:
                        for i,b in enumerate(up[n-d]):
                            out[i+j]+=a*b*comb(n,d)
            if n==2*m-2:
                assert out[-1]==comb(n,m-1); nc+=1
            else:
                assert not any(out); nz+=1
    print("partitions",np,"zero-polynomials",nz,"sharp-neighbours",nc)
    
def second():
    # a=integral(kappa_1-1), b=K_2(1); compare in directed logarithm intervals.
    def ln(x):
        z=(x-1)/(x+1)
        l=sum(2*z**j/j for j in range(1,151,2))
        return l,l+2*z**151/(151*(1-z*z))
    a,A=ln(F(4,3));b,B=ln(F(2));c,C=ln(F(3))
    l=-4+15*a+2*b; u=-4+15*A+2*B
    p=-4+16*a+c; q=-4+16*A+C
    assert max(l,p)<min(u,q) and max(u,q)-min(l,p)<F(1,10**45)
    getcontext().prec=30
    print("integral(kappa_1 - 1) = K_2(1) ~",D(l.numerator)/D(l.denominator))
    
def chain():
    tot=0
    for i in range(2,16):
        for m in range(2,i+1):
            bad=0
            for pts in combinations(range(1,i),m-1):
                bad+=int(pts[0]!=1 or (pts+(i,))[1]!=2)
                tot+=1
            assert bad<=(2*comb(i-2,i-m-1) if i>m else 0)
    print("chains",tot)
    
if __name__=="__main__":
    integer_zero()
    second()
    chain()
