"""Finite checks of the extra row divisibility CRT and power budgets."""
from fractions import Fraction as R
from itertools import permutations
from math import gcd

def inv(a,b):
    return pow(a,-1,b)

def solve(N,a,b,D,j,i,s,n,y):
    A=N*(b-a)
    q=a*D*j
    f=(n-y)//q
    c=b*n*s
    z=y-n*s*inv(s,b)
    X=A*j*f*inv(z*i,c)%c
    X+=c*((N*inv(D*i,j)-X)*inv(c,j)%j)
    numerator=A+a*D*i*X
    assert numerator%(b*n)==0
    m=numerator//(b*n)
    assert (b*n*m-A)%(a*D*i)==(b*y*m-A)%(a*D*s)==0
    assert (N-n*m)%(a*j)==(N-y*m)%(a*j)==0
    # Clear the common denominator b*n*q*i*s in the phase at h=1.
    assert (b*n*m-A-a*D*i*j*A*f*inv(z*i,c)
            -a*D*i*c*N*inv(c*D*i,j))%(b*n*q*i*s)==0
    # Independently construct the simultaneous solution.
    first=A*inv(b*n,a*D*i)%(a*D*i)
    second=A*inv(b*y,a*D*s)%(a*D*s)
    assert (second-first)%(a*D)==0
    base=first+a*D*i*(((second-first)//(a*D))*inv(i,s)%s)
    assert (N-n*base)%a==0
    direct=base+a*D*i*s*(((N-n*base)//a)*inv(n*D*i*s,j)%j)
    assert (m-direct)%(q*i*s)==0

def test():
    counts=[0]*7
    for a,b in permutations((5,7,11),2):
        for N in (26,34):
            for i,s in permutations((3,13,19),2):
                for D in (1,i,s,i*s,23):
                    if gcd(a*D*i*s,b*N*(b-a))!=1:
                        continue
                    for j in (1,2,3,4,5,7,9,11,15,25,29):
                        if gcd(j,N*a*b*D*i*s)!=1:
                            continue
                        q=a*D*j
                        for n in range(1,72):
                            for f in (-2,-1,1,2):
                                y=n-q*f
                                if y<=0 or gcd(n,y)>1 or gcd(n,q*i)>1 or gcd(y,q*s)>1:
                                    continue
                                solve(N,a,b,D,j,i,s,n,y)
                                passes=(True,j>1,gcd(j,b-a)>1,n%b==0,
                                        D%(i*s)==0,f<0,j in (9,25))
                                for k,v in enumerate(passes):
                                    counts[k]+=v
    assert min(counts)>0
    print("CRT [total, j>1, (j,b-a)>1, b|n, is|D, f<0, j=9 or 25]:", counts)

def bounds(grouped,p0,p,d0,d,t0,t,u,w):
    d+=w
    lo,hi=p0-d+t0,p-d0+t
    hh=p+d+t-1
    assert 0<lo<=hi<R(4,100) and p0+d0+t0>1 and p+d<1
    assert t0>w and (not grouped or t0>u)
    theta=R(7,32)
    shift=0 if grouped else theta*u
    extra=u if grouped else 0
    base=2*u if grouped else 3*u
    level=base/2
    # base + positive_part(.5-j*t-level) is increasing in u.
    p0bound=p+d+6*t-2+base+max(0,R(1,2)-3*t0-level)
    p1bound=2*p+2*d+4*t-3+base+max(0,R(1,2)-2*t0-level)
    length=2*p+t+extra-1
    diag=length+2*w
    k0=hi+2*hh-p0+extra+2*w
    c0=p0bound+shift+max(theta*(1-p0-d0),length)+4*w
    c1=p1bound+shift+max(0,length)+4*w
    assert max(diag,k0,c0,c1)<0
    tag="Selberg" if grouped else "Jordan"
    print(tag, "Fmin Fmax determinant k0 distinct^2 repeated^2")
    print(*[str(v) for v in (lo,hi,diag,k0,c0,c1)])

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    test()
    def z(n):
        return R(n,10**6)
    bounds(True,*map(z,(382900,383100,500100,500300,144900,145100,41600,20800)))
    bounds(False,*map(z,(429900,430100,500050,500300,79900,80100,166300,3000)))
