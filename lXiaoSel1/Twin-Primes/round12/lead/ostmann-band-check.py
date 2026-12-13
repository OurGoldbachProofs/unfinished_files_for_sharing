"""Rational lower enclosures for the Ostmann band transfer. No analytic claims tested."""
from fractions import Fraction as Q
def logq(x):
    assert 1 <= x <= 3
    t=(x-1)/(x+1)
    y=2*sum(t**(2*i+1)/(2*i+1) for i in range(80))
    return y,y+2*t**161/(161*(1-t*t))
def ps(a,u):
    lo,hi=logq(u/a)
    def p(log):
        return u*u-2*(u*u*log-2*u*(u-a)+(u*u-a*a)/2)
    return p(hi),p(lo)
cases=[(Q(7,40),4*logq(Q(13,7))[0]),(Q(7,40),Q('2.88049')),(Q('.258'),Q('.11561')),(Q('.265'),Q('.10525'))]
for a,c in cases:
    full=ps(a,Q(1,2))[0]
    high=full-ps(a,Q(1,3))[1]
    print(float(a),float(c),*(int(v*10**12)/10**12 for v in [full,high,full*c/2,high*c/2,high*c*c/2]))
    if a==Q('.175'):
        assert full*c/2>Q('.1927') and high*c/2>Q('.0707')
        if c==Q('2.88049'):
            assert full*c/2>Q('.2242') and high*c/2>Q('.0823')
    if a==Q('.258'):
        assert high*c*c/2>Q('.000732')
        assert high*(c-Q('.0016'))**2/2>Q('.00071')
    if a==Q('.265'):
        assert high*c*c/2>Q('.000622')
