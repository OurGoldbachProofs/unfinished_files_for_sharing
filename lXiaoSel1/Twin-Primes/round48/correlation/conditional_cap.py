"""Exact rational check for four conditional capacities; Python 3 stdlib."""
from fractions import Fraction as F

# Scale by k=16/5: mu=1/k. c is the linear test, R is (K-1)/n majorant.
MU=F(5,16)
C=F(11,10)
R=F(7,20)
GAP=F(1,1000)


def rebate(A,B):
    """maximum of B*t-A*t^2, 0<=t<=1/2, with A,B >= 0"""
    return B/2-A/4 if B>=A else B*B/(4*A)


def row(s0,s1,d0,d1):
    """Row contribution with +c*s/2 removed, s in [s0,s1], d in [d0,d1]."""
    A=(s0*s0+d0*d0)/2
    B=d1*max(abs(C-(1-R)*s0),abs(C-(1-R)*s1))
    return (1-2*R)*A/4-rebate(A,B)


def run():
    assert 0<R<F(1,2) and C>1
    target=4*((1-R)*MU**2-C*MU)
    stack=[(F(0),F(1),F(0),F(1),0)]
    worst=F(1)
    n=maxdepth=0
    while stack:
        s,t,d,e,depth=stack.pop()
        if d>t:
            continue
        g=row(s,t,d,e)+row(2-t,2-s,d,e)-C-target
        if g>GAP:
            worst=min(worst,g); n+=1; maxdepth=max(maxdepth,depth)
            continue
        if depth>=30:
            raise ValueError((s,t,d,e,g))
        a=(s+t)/2
        b=(d+e)/2
        stack.extend((l,u,i,j,depth+1) for l,u in ((s,a),(a,t)) for i,j in ((d,b),(b,e)))
    print('boxes',n,'depth',maxdepth,'certified lower bound',worst,'>',GAP)


if __name__=='__main__':
    run()
