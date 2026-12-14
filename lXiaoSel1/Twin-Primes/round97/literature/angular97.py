"""Independent finite checks of L19 including degree zero. Requires mpmath."""
from fractions import Fraction as F
from itertools import combinations_with_replacement as multisets
from math import comb
import mpmath as mp

def D(y,t,r):
    w={0:1}
    for v in y:
        for a,c in tuple(w.items()):
            w[a+v]=w.get(a+v,0)-c
    return sum(c*(t-a)**r for a,c in w.items() if a<t)

def finite():
    n=0
    for r in range(4):
        # Beta moments transformed by (s+t*.)^(-2q) give the Taylor series
        # of (s*(s+t))^(-q); plus exact central normalization.
        q=F(2*r+1,2)
        moment=transform=F(1)
        for k in range(1,32):
            moment*= (q+k-1)/(2*q+k-1)
            transform*= (q+k-1)/k
            assert moment*comb(2*r+k,k)==transform
        assert q*2*F(1,2)**(2*r)/q==2*F(1,4)**r
        for j in range(r+1,7):
            for y in multisets((2,4,6,8),j):
                total=sum(y)+10
                for t in range(1,total,2):
                    d=D(y+(10,),t,r)
                    v=D(y,t,r)
                    w=D(y,total-t,r)
                    assert d==v-(-1)**(j+r+1)*w
                    if 2*t==total and (j+r+1)%2==0:assert d==0
                    n+=1
    return n

def transform():
    s=mp.mpf(3)/2
    t=mp.mpf(2)/3
    errors=[]
    # K_2(v,tau v) integrates explicitly over the line simplex. Its two
    # indicator windows are concentric but may have opposite signs.
    for tau in (mp.mpf(1),mp.mpf(3)/2,mp.mpf(2)/3):
        def k2(v):
            if not 0<v<1 or not 0<v*tau<1:return 0
            e=max(min(v,1-v),min(v*tau,1-v*tau))
            if not 0<e<mp.mpf('.5'):return 0
            sign=mp.sign((1-2*v)*(1-2*tau*v))
            return sign*mp.log((1-e)/e)/(s+t*v)
        def kernel(u):
            if u==1:return 0
            z=t/2+1j*u/(1-u)
            w=mp.log(s+z)+mp.log(s+z.conjugate()/tau)
            w-=mp.log(s+z+z.conjugate()/tau)+mp.log(s)
            return (w**2).real/abs(z)**2/(1-u)**2
        bounds=sorted(set([mp.mpf(0),mp.mpf('.5'),mp.mpf('.5')/tau,1/(1+tau),min(1,1/tau)]))
        lhs=mp.quad(k2,bounds)
        rhs=mp.quad(kernel,[0,.5,.9,1])/(2*mp.pi)
        errors.append(abs(lhs-rhs))
        assert abs(lhs-rhs)<mp.mpf('1e-22'),(lhs,rhs)
        if tau==1: assert abs(mp.quad(lambda v:k2(v)*(s+t*v),bounds)-2*mp.log(2))<mp.mpf('1e-22')
    return mp.nstr(max(errors),4)

if __name__=='__main__':
    mp.mp.dps=32
    print('exact reflection checks',finite())
    print('mixed-transform max absolute discrepancy',transform())
    print('central sharp ordinary and true upper constants',
          mp.nstr(4/mp.pi**2,16),mp.nstr(4*mp.mpf('3.243310')/mp.pi**2,16))
    print('switch j=64/256, standardized distance -1/0/1: gamma CDF')
    for j in (64,256):
        print(j,*(mp.nstr(mp.gammainc(j+1,0,j+b*mp.sqrt(j),regularized=True),10) for b in (-1,0,1)))
