"""A rational certificate for the four directed capacities used in low-omega.md.
Run with Python 3, no floating point or external packages.
"""
from itertools import product
from collections import Counter

# The upper test slope is P/Q on non-corner cells. Each box has endpoints a_i / D, (a_i+1) / D.
P, Q = 6083, 5000
def one_edge(a, b, D):
    # u_i and 1 - u_{i+1} go through [a,a+1] and [b,b+1] / D resp.
    # Reverse the second basis so that its index grows with u_{i+1}.
    if 2*Q*(a+1)*(b+1) > P*D**2:
        return [[0]*3 for i in range(3)]
    def pairs(v):
        return [(2*v, v*v), (2*v+1, v*(v+1)), (2*v+2, (v+1)**2)]
    return [[P*P*D**4 - P*Q*D**2*u*v + 4*Q*Q*y*z
             for v,z in pairs(b)[::-1]] for u,y in pairs(a)]

def test(a,D):
    if all(8*j >= 3*D and 8*(j+1) <= 5*D for j in a):
        return 'central'
    for j in range(4):
        i,k,p,q=a[j:]+a[:j]
        if (16*(i+1)<=D and 16*k>=15*D and 2*p>=D and 8*(p+1)<=5*D
                and 8*q>=3*D and 2*(q+1)<=D):
            return 'corner'
    m = [one_edge(a[i], D-1-a[(i+1)%4], D) for i in range(4)]
    target=(2*P-Q)**2 * D**4
    for i,j in product(range(3), repeat=2):
        v = min(m[0][i][k]+m[1][k][j] for k in range(3))
        w = min(m[2][j][k]+m[3][k][i] for k in range(3))
        if v+w < target:
            return 'split'
    return 'bernstein'

def verify():
    pending=[((0,0,0,0),1)]
    count=Counter()
    while pending:
        a,D=pending.pop()
        reason=test(a,D)
        count[reason]+=1
        if reason=='split':
            if D>=2**16:
                raise ValueError(('not certified',a,D))
            pending.extend((tuple(2*j+r for j,r in zip(a,sub)),2*D)
                          for sub in product((0,1),repeat=4))
    assert count['central'] + count['corner'] + count['bernstein'] == 15*count['split']+1
    print('slope',P,Q,dict(count))

def numerical_checks():
    from fractions import Fraction as F
    a,b = F(44245599,10**8), F(44245601,10**8)
    assert (1+a)*(1-a)**3 > F(1,4) > (1+b)*(1-b)**3
    cmin = 2+((1-b)**4-F(1,4))/a**2
    cmax = 2+((1-a)**4-F(1,4))/b**2
    assert F(1216575,10**6) < cmin <= cmax < F(1216576,10**6) < F(P,Q)
    var = F(9,25)*F(1216575,10**6)-F(19,100)
    assert var > 3/F(121,10)
    print('slope bracket',float(cmin),float(cmax),'variance',float(var),
          'K cost',float(3/var))

if __name__=='__main__':
    verify()
    numerical_checks()

