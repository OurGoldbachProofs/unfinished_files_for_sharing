"""R97p/p.2: finite identities + a numerical transition diagnostic (not a proof).
Run py -3 -B transition97.py. Needs mpmath only for the constants check.
"""
from itertools import combinations_with_replacement
from hashlib import sha256
from math import erfc, exp, factorial, fsum, lgamma, pi, sin, sqrt
import cmath
import mpmath as mp

def grid():
    out=sha256(); count=checks=0
    for j in range(1,8):
        for v in combinations_with_replacement(range(1,6),j):
            n=sum(v)
            C=[1]
            for y in v:
                C=[a-b for a,b in zip(C+[0]*y,[0]*y+C)]
            assert sum(C)==0
            # exact step Gram against itself, computed by interval and Green
            D=[sum(C[:i+1]) for i in range(n)]
            G=sum(a*a for a in D)
            assert 2*G==-sum(a*b*abs(i-k) for i,a in enumerate(C)
                             for k,b in enumerate(C))
            # sharp-step reflection off subset planes, plus removal of last axis
            Q=[1]
            for y in v[:-1]:
                Q=[a-b for a,b in zip(Q+[0]*y,[0]*y+Q)]
            def H(i):return sum(Q[:max(0,i+1)])
            for i,x in enumerate(D):
                assert x==(-1)**(j+1)*D[n-i-1]
                if j>1:
                    assert x==H(i)+(-1)**(j+1)*H(n-1-i)
                    checks+=1
            count+=1
            out.update((str(v)+':'+str(G)+';').encode())
    print('sharp',count,checks,out.hexdigest())

def constants():
    mp.mp.dps=64; err=mp.mpf(0); count=0
    for r in range(10):
        h=mp.fsum(1/mp.mpf(2*j+1) for j in range(r))
        q=mp.mpf(r)+mp.mpf('.5'); l=2*r+1
        C=mp.factorial(r)**2/(mp.pi*l)
        for k in range(1,32):
            a=mp.mpf(k)/32
            B=mp.factorial(r)**2*(a*(1-a))**(q-1)/(2*mp.pi*mp.gamma(q)*mp.gamma(q+1))
            radial=mp.factorial(r)**2/(mp.pi*l*mp.factorial(l-1))
            U=lambda z:C*z**(q-1)*(1-z)**q/(mp.gamma(q)*mp.gamma(q+1))
            E=-l*mp.euler+q*(mp.log(a*(1-a))-mp.digamma(q)-mp.digamma(q+1))
            err=max(err,abs(E-q*(mp.log(16*a*(1-a))-4*h)+1),
                    abs(B-q*(U(a)+U(1-a))),
                    abs(B-radial*(a*(1-a))**(q-1)/mp.beta(q,q)))
            count+=1
    assert err<mp.mpf('1e-55')
    print('constants',count,mp.nstr(err,5))

def quad(f,a,b,n):
    assert n%2==0
    h=(b-a)/n
    y=[f(a+j*h)*(1 if j==0 or j==n else 2+2*(j%2)) for j in range(n+1)]
    return h*complex(fsum(z.real for z in y),fsum(z.imag for z in y))/3

def original(r,l,c,z,n):
    # Direct numerical approximation to the t integral in (4), split at T.
    # Subtract its step part below T. For v>=0 integrate exp(+-i exp(v))
    # after shifting v to v+-i*pi/2 (vertical segment + decaying ray).
    lam=2*r+1; q=lam/2; T=l+c*sqrt(l)
    fac=lgamma(l)
    def p(t):
        return cmath.exp(-t+(l-1)*cmath.log(t-q*z)-fac)
    def h(v):return lam*p(T+lam*v)
    step=quad(lambda x:sqrt(l)*p(l+x*sqrt(l)),-12,c,4*n)
    neg=quad(lambda v:-2*h(v)*sin(exp(v)/2)**2,-min(20,T/lam),0,2*n)
    pos=0
    for s in (1j,-1j):
        pos+=s*quad(lambda t:h(s*t)*cmath.exp(s*cmath.exp(s*t)),0,pi/2,n)
        pos+=quad(lambda v:h(v+s*pi/2)*exp(-exp(v)),0,5,n)
    return step+neg+pos/2

def diag():
    euler=0.5772156649015328606
    cnt=0; check=0
    for l in (256,1024,4096):
        e1=e2=0
        for r in range(3):
            lam=2*r+1; q=lam/2
            for c in (-1.,0.,1.):
                for z in (0j, 0.4-0.6j,1.25+0.7j):
                    a=original(r,l,c,z,256);b=original(r,l,c,z,512)
                    check=max(check,abs(a-b))
                    Phi=erfc(-c/sqrt(2))/2;phi=exp(-c*c/2)/sqrt(2*pi)
                    first=cmath.exp(-q*z)*Phi
                    second=first+cmath.exp(-q*z)*phi/sqrt(l)*((1-c*c)/3-lam*euler-q*z)
                    e1=max(e1,abs(b-first));e2=max(e2,abs(b-second))
                    cnt+=1
        print('l=%d leading=%.10g corrected=%.10g l*error=%.8g'%(l,e1,e2,l*e2))
        assert e2<e1 and e2*l<8
    assert check<2e-8
    print('integrals',cnt,'mesh difference %.3g'%check)

if __name__=='__main__':
    assert __debug__
    grid();constants();diag()
