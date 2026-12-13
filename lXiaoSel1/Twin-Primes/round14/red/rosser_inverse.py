"""Directed integer checks for rosser-inverse.md. Standard Python, no packages.

Only lower integral sums enter the proof. The logarithm bounds follow
by truncating 2*atanh after 24 positive terms using downward arithmetic.
"""
from fractions import Fraction as F
from math import factorial

UNIT=10**16
N=8000
S0=531*N//250
assert 250*S0==531*N and __debug__
def logfloor(a,b):
    # Return a downward approximation at scale UNIT, with gap < 128 UNIT^-1,
    # for 1 <= a/b <= 2.
    assert b <= a <= 2*b
    u,v=a-b,a+b
    t=UNIT*u//v
    value=0
    for j in range(24):
        value+=2*t//(2*j+1)
        t=t*u*u//(v*v)
    return value
l2=logfloor(2,1)
def lo(a,b):
    assert b<=a<=64*b
    k=0
    while a>2*b:b*=2;k+=1
    return k*l2+logfloor(a,b)
def hi(a,b):
    return lo(a,b)+1024

def tail(J):
    # Sum lower bounds for R_2,...,R_{2J} at s0, from their own supports.
    assert J>=1
    r=[0]*(4*N+1)
    for i in range(2*N,4*N+1):
        r[i]=max(0,((i-4*N)*UNIT+3*N*lo(3*N,i-N))//i)
    sofar=r[S0]
    for k in range(2,2*J+1,2):
        if k>2:
            # r(i/N), i in [2N,kN]; cell [i/N,(i+1)/N].
            m=len(r)-1
            rr=[0]*(m+2*N+1)
            accum=accum_log=0
            for i in range(m+2*N,2*N-1,-1):
                j=i-2*N
                if 2*N<=j<m:
                    accum+=r[j+1]
                    accum_log+=r[j+1]*lo(j+N,N)
                rr[i]=max(0,(accum_log-accum*hi(i-N,N))//(UNIT*i))
            r=rr
            sofar+=r[S0]
        yield (k,F(sofar,UNIT))
def report():
    # Convex trapezoid for 1/t: H_n-log n-1/(2n) < gamma.
    h1000=sum(F(1,j) for j in range(1,1001))
    gam_upper=h1000-F(lo(1000,16)+4*l2,UNIT)
    gam_lower=h1000-F(hi(1000,16)+4*(l2+128),UNIT)-F(1,2000)
    assert gam_upper<F('.578')
    e_lo=sum(gam_lower**j/factorial(j) for j in range(15))
    assert 1/e_lo<F('.562')
    # The lower bound e^gamma enters h=1−(2e^gamma/s)log(s−1).
    s=F(531,250)
    h_hi=1-2*e_lo/s*F(lo(281,250),UNIT)
    beta=F(1,4)
    zeta=F(2344,10000)
    u0=F(1,100)
    logratio=F(hi(25,1),UNIT)
    print('h upper',float(h_hi))
    for k,sum_lo in tail(10):
        R=h_hi-sum_lo
        if k<6:continue
        u=F(531,1000)/(k+2)
        W=min(R,beta/u0*logratio**(k+2)/factorial(k+2)/(1-logratio**2/((k+3)*(k+4))))
        debit=2*F('.562')/beta*((R-W)/(zeta-u0)+W/(zeta-u))
        print('k',k,'R',float(R),'W',float(W),'debit',float(debit))
        if k==16:assert debit<F('.060684')
        if k==10:assert debit<F('.491')
if __name__=='__main__':report()
