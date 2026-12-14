"""Paper examples only. Exact integer exponent units. No PNT or distribution test."""
from itertools import product
from math import prod
from fractions import Fraction as F


def t2(v):
    return max([sum(v[:j]) + 2*x for j,x in enumerate(v)] or [0])


def allocate(v, a, b):
    for i,x in enumerate(v):
        assert max(a,b) >= x
        if a >= b: a -= x
        else: b -= x
    return a,b


def check():
    # units 10^-6
    a = (160000,100000,50000,30000,16000,9000,4000,2000)
    b = (130000,75000,46000,25000,4000)
    c = (130000,75000,45000,20000,10000,5000,1000)
    counts=0
    for seq,center,top,low,high in [(a,250000,374500,620000,624600),
                                      (b,250000,374500,523000,532000),
                                      (c,322500,300000,603000,615000)]:
        assert list(seq)==sorted(seq,reverse=True)
        for offsets in product([-10,10],repeat=1+len(seq)):
            p=center+offsets[0]
            r=tuple(x+e for x,e in zip(seq,offsets[1:]))
            assert t2(r)<top and low<p+sum(r)<high
            assert 3*p>625000
            counts+=1
    assert tuple(t2(v) for v in (a,b,c))==(374000,301000,295000)
    # all nearby u, allowing one unit beyond 1/3
    cnt=0
    for u in range(2,333336):
        x=u-1
        y=250100
        z=374600-x
        assert x>0 and z>0
        assert 2*u+y+2*z==999302 and 2*u+5*y+2*z==1999702
        for r in (a,b):
            u1,u2=allocate(tuple(s+10 for s in r),x,z)
            assert u1>=0 and u2>=0
            cnt+=1
    # bulk proof by grouping; full enumeration against the most liberal cut at X^.603
    # zero-cost epsilon, u = 0 disallowed by non-trivial lower bound on N.
    assert 2*199900+5*322400>2000000 and 2*199900+2*322400>1000000
    assert 1000000-2*199900<603000
    assert F(101,100)**5<2 and F(1005,1000)**5>1
    seen=0
    vals=(322500,)+c
    for bins in product(range(3),repeat=len(vals)):
        x,y,z=(sum(v for v,g in zip(vals,bins) if g==j) for j in range(3))
        for i in range(1,6):
            u=200000*i
            assert x>u or 2*u+y+2*z>1000000 or 2*u+5*y+2*z>2000000
            seen+=1
    print("neighbouring vertices",counts,"allocations",cnt,"excluded tests",seen)
    print("max square exponents ×10^6",*(t2(v) for v in (a,b,c)))


if __name__=="__main__":
    check()
