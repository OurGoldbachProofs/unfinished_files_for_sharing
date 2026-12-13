"""Exact checks for smooth-numerator.md. No analytic or priority claim."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from functools import lru_cache
assert __debug__
def x(a): return F(str(a))
def corners():
    delta=F(1,10**6)
    n=0
    for s in map(x,('.52499','.52503')):
        assert 4*s-2+x('.2013')<=x('.30142')<=x('.306')-delta
        assert 2-3*s-x('.1008')>=x('.32411')>=x('.306')
        assert 6*s-x('2.5')*x('.4685')+7*delta<x('1.98')
        for ga in map(x,('.4','.40030','.4685')):
            u0=x('.5')-ga-2*delta; r0=s-ga+delta; G0=4*s-2+9*delta
            assert r0+G0+2*delta<=s-x('.299868')<s-x('.2998')
            assert r0>u0+delta and u0>0 and G0>0
            for z,y,w in product([0,delta],repeat=3):
                u,r,g=u0+z,r0+y,G0+w
                v,q=r-u,s-r
                d,H=q-g,2*s-1+ga-q
                A=H+2*v
                T=1-ga+A-d
                assert s>=ga+delta and q<=ga-delta
                assert H>=delta and q+2*r<x('.66') and 2*v-H-ga+q>=2*delta
                assert A+d-ga<=-delta
                if ga>=x('.40030'):
                    assert g<=2*ga-x('.6')-(4*s-2)-13*delta
                    assert A+3*T/2-d-ga<=-5*delta/2 and A+T/2-ga<=-delta
                if ga<=x('.40030'):
                    assert x('.299868')<=d<=x('.300330')
                    assert x('.099970')<=ga-d<=x('.100132')
                    assert A<=x('.100130')
                    assert 2*A-d<=-x('.099608')
                    assert 1-ga+3*A-3*d<=x('.000786')
                    assert T<x('.40030') and 2*(d-A)-x('.0001')>x('.39935')
                    assert ga-d-x('.00045')>x('.09945')
                    assert ga-d+A<x('.2004')
                if ga==x('.4') and s==x('.52503'): assert A+3*T/2-d-ga>0
                n+=1
    assert x('.000786')+x('.0001')<2*x('.00045')
    assert x('.09945')-x('.00445')>x('.0949')
    assert x('.39935')-x('.004')>x('.3952')
    N=x('.0949'); B=[x('.090'),x('.086'),x('.080')]
    h=[N-i-delta for i in B]
    lo=x('.3952')-sum(B)-3*delta;hi=x('.40030')-sum(B)
    assert lo>=x('.1391') and hi<=x('.14430')
    assert min([v/2**(i+1) for i,v in enumerate(h)]+[(N-hi/2)/8])>x('.00170')
    assert min(h[1],h[2],N-hi/2,lo/2)>x('.00889')
    assert x('.00889')/8>x('.0011')>x('.001')>x('.000786')
    print('exponent corners',n,'minimum direct shift savings',float(min(h[1:])/8))
@lru_cache(None)
def inv(a,q):return pow(a,-1,q)
def direct(q,A,h,v,b,c):
    """Integral coefficients of the phase, with conjugate first column."""
    ar=[0]*q
    for e in range(1,q):
        if gcd(e,q)>1:continue
        for j in range(q):
            i,k=e*(j+e*b)%q,e*(j+e*c)%q
            if gcd(i*k,q)>1:continue
            ar[(A*(inv(k,q)-inv(i,q))+h*e+v*j)%q]+=1
    return ar
def via_kl(p,A,h,v,b,c):
    ar=[0]*p;d=(c-b)%p
    if not d:
        ar[0]=1-p*((h-v*b)%p==0) if v%p else (p-1)*(p*(h%p==0)-1)
        return ar
    z=A*(h-v*b)*(h-v*c)*inv(d,p)%p
    for u in range(1,p):
        ar[(-A*d*inv(u,p)**2+v*u)%p]-=1
        for t in range(1,p):ar[(u+t+z*inv(u*t%p,p))%p]+=1
    ar[0]-=p*(h%p==v%p==0)
    return ar
def local_checks():
    n=0
    for p in [3,5,7]:
        for A in [1,2]:
            for h,v,b,c in product(range(p),repeat=4):
                a=direct(p,A,h,v,b,c);r=via_kl(p,A,h,v,b,c)
                # At prime order p, a relation iff all coordinates equal.
                assert len(set(i-j for i,j in zip(a,r)))==1
                # Derivative of (h-v*b)*(h-v*c)/(c-b) in b.
                assert ((-v*(h-v*c)*(c-b)+(h-v*b)*(h-v*c))-(h-v*c)**2)%p==0
                n+=1
    print('exact local phases',n)
def crt_checks():
    n=0
    for p,r in [(3,5),(3,7)]:
        q=p*r
        for A,h,v,b,c in product([1,2],[0,1,p,r],[0,2,p,r],[0,1,3],[0,4,7]):
            w=direct(q,A,h,v,b,c)
            uu=direct(p,A*inv(r,p),h*inv(r,p),v*inv(r,p),b,c)
            vv=direct(r,A*inv(p,r),h*inv(p,r),v*inv(p,r),b,c)
            res=[0]*q
            for i,a in enumerate(uu):
                for j,d in enumerate(vv):res[(r*i+p*j)%q]+=a*d
            assert w==res
            n+=1
    print('exact CRT phases',n)
if __name__=='__main__':
    corners();local_checks();crt_checks()
