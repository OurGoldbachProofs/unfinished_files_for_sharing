"""R91r-D. Fixed-cut coupon perturbation: integer/rational audit."""
from math import comb,factorial
from fractions import Fraction as F
from cycle_barrier import mass,cap,interval
from coupon_barrier import density

K,M=14,768
a=F(467,1000)
weights={9:F(218362331,2*1891607760),10:F(1589397,2*37531900)}

def single(n,d):
    assert n*d<1 and 3*(a-d)>1-n*d
    return sum((-1)**i*comb(n,i)*max(0,1-n*d-i*(a-d))**(n-1)
               for i in range(3))

def endpoint(n,d):
    assert 2*(a-d)>1-a-(n-1)*d
    return (n-1)*sum((-1)**i*comb(n-1,i)*max(0,1-a-(n-1)*d-i*(a-d))**(n-2)
                     for i in range(2))

def double(n,d):
    return (1-n*d)**(n-1)*mass(n,(a-2*d)/(1-n*d))

def constants(d):
    c=(K*single(K,d)+sum(w*n*(3-n)*double(n,d)
       for n,w in weights.items()))/(M*single(M,d))
    assert c>0
    assert K*single(K,d)-M*c*single(M,d)==sum(
        n*(n-3)*w*double(n,d) for n,w in weights.items())
    D=single(K,d)+sum(2*w*double(n,d) for n,w in weights.items())-c*single(M,d)
    R=(1+c)/D
    for k in range(2,11):
        assert 0<=sum(w*cap(n,k) for n,w in weights.items())<=1
    assert R<1
    # Scale the fixed-pair density by Jacobian of the shifted simplex.
    val=K*endpoint(K,d)-c*M*endpoint(M,d)
    assert val>0
    val+=2*sum(w*comb(n,2)*(1-n*d)**(n-2)*density(n,(a-2*d)/(1-n*d))
               for n,w in weights.items())
    val*=a/D
    print('delta',d,'(times 10^12): c,D,1-R,1-R^2,coupon constant',
          *(interval(x) for x in (c,D,1-R,1-R**2,val)))
    return c,D,R,val

def cycles():
    # Ordered compositions of u, via EGF [z^u] (-log(1-z))^r/r!
    for z in [-2,-1,1,2]:
        m=[F(1)]
        for u in range(1,27):
            h=[F(0)]*27;h[0]=F(1)
            s=F(0)
            for r in range(1,u+1):
                h=[sum((h[t-b]*z/F(b*r) for b in range(1,t+1)),F(0)) for t in range(u+1)]
                s+=h[u]
            m.append(m[-1]*(u-1+z)/u)
            assert s==m[u]
            if z<0 and u>-z: assert not s
    print('direct coefficient checks 104')

if __name__=='__main__':
    assert __debug__
    cycles()
    for d in (F('1e-6'),F('1e-8')): constants(d)

