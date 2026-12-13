"""Exact finite checks for packet-primes.md. Python 3 without -O."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
assert __debug__
def x(s):return F(str(s))
def corners(d):
    for h in [x('.5')-d/4,x('.525')-10*d]:
        # Rational-in-d endpoint inequalities, including d=0 as limiting test
        assert x('.306')-d>=4*h-2+x('.2013')
        assert x('.306')<=2-3*h-x('.1008')
        assert x('.306')-d>=x('.30')
        for a in [x('.4685'),x('.5')]:
            assert h-a+d>=3*d/4
            assert 2*h-1+d>=d/2
            assert 6*h-x('2.5')*a+7*d<x('1.98')
            assert 6*x('.5001')-x('2.5')*a+7*d<x('1.84')
            assert h-a+2*d<=h-x('.300')
        for a in [x('.4'),x('.4685')]:
            u0=x('.5')-a-2*d; r0=h-a+d; G=4*h-2+9*d
            assert G>=8*d and u0>0 and r0-u0>=2*d
            assert r0+G+2*d<=h-x('.300')-28*d
            for du,dr,dg in product([0,d],repeat=3):
                u=u0+du;r=r0+dr;g=G+dg;q=h-r;z=q-g;v=r-u
                H=2*h-1+a-q; T=1-a+H+2*v-z
                assert q<=a-d and q+2*r<x('.66') and z>0
                assert v>=d and H>=d/2 and 2*v-H-(a-q)>=2*d
                assert H+2*v+z-a<=-d
                assert H+2*v+3*T/2-z-a<=-5*d/2
                assert H+2*v+T/2-a<=-d
for d in (F(0),F(1,10000)):corners(d)
def parts(n,l=1):
    if n==0:yield ();return
    for i in range(l,n+1):
        for r in parts(n-i,i):yield (i,)+r
def classify(xs):
    n=sum(xs)
    s=1
    for i in xs:s|=s<<i
    if any(s>>i&1 for i in range((2*n+4)//5,3*n//5+1)):return 'II'
    if max(xs)*5>3*n:return '0'
    big=[i for i in xs if 5*i>=n]
    assert len(big)==3 and all(5*i<2*n for i in big) and 10*sum(big)>9*n
    return 'III'
for n in [20,35,45]:
    c=Counter(classify(x) for x in parts(n))
    print('sum',n,'blocks',sum(c.values()),dict(c))
print('Affine endpoint and partition checks passed.')
