"""LD30. Exact rational Mellin-pair upper bounds, importing LD13's scalar checks."""
from fractions import Fraction as F
from math import factorial as fac,comb,prod
from collections import defaultdict
from pathlib import Path
from hashlib import sha256
import sys
assert __debug__
root=Path(__file__).resolve().parents[2]
path=root/'round90/long-divisors'
assert sha256((path/'energy_check.py').read_bytes()).hexdigest().startswith('222d012f')
sys.path.insert(0,str(path))
from energy_check import P,Q,sqrt_up,sin_lower,bound,exp_upper

E=10**24
def up(x):return F(-(-x.numerator*E//x.denominator),E)
def dn(x):return F(x.numerator*E//x.denominator,E)

def ratio(a,t,n=1800):
    # upper and lower bound for |Gamma(a+i*t)/Gamma(a)|^2
    # round each integer step; tail >= 1 - t^2/(a+n-1)
    den=a.denominator*t.denominator
    b=int(a*den)
    c=int(t*den)**2
    hi=lo=E
    for i in range(n):
        u=(b+i*den)**2
        lo=lo*u//(u+c)
        hi=-(-hi*u//(u+c))
    return F(lo,E)*(1-t*t/(a+n-1)),F(hi,E)

def kappa_lower(a,v):
    t=a*v
    # (cosh(pi*t)+cos(pi*a))/((1+v^2)(1+cos(pi*a)))
    assert Q*a<2
    x=P*a;y=Q*a
    low=sum((x**(2*j) if j%2==0 else -y**(2*j))/fac(2*j) for j in range(14))
    high=sum((y**(2*j) if j%2==0 else -x**(2*j))/fac(2*j) for j in range(13))
    assert -1<low<=high
    hyp=sum((P*t)**(2*j)/fac(2*j) for j in range(14))
    z=ratio(1-a,t)[0]
    ans=dn(z*(hyp+low)/((1+v*v)*(1+high)))
    assert 0<ans<1
    return ans

def reciprocal(a,t,u,N=28):
    h=1+2*sum(u**j*ratio(a,j*t)[1] for j in range(1,N+1))+2*u**(N+1)/(1-u)
    return up(h*(1+u*u)/(1-u*u))

def weighted_J(k,t,z,J=40):
    # coefficients in w^a,w^(i*t) of (1-w^a)*[(1-w^a)^2-z|1-w^(a+it)|^2]^m
    # z=0 reproduces unweighted integral
    a=F(4,k)
    b={(0,0):1,(1,0):-1}
    for _ in range(k//2):
        c=defaultdict(F)
        for (p,h),v in b.items():
            c[p,h]+=(1-z)*v;c[p+2,h]+=(1-z)*v
            c[p+1,h]-=2*v;c[p+1,h+1]+=z*v;c[p+1,h-1]+=z*v
        b=c
    assert all(b[p,-h]==v for (p,h),v in b.items())
    T=F(0)
    for j in range(J+1):
        s=F(0)
        for (p,h),v in b.items():
            if h<0:continue
            w=2*j+1+p*a
            s+=v*w*(2 if h else 1)/(w*w+(h*t)**2)
        assert s>0
        if z==0:
            assert s==fac(k)*a**k/prod(2*j+1+i*a for i in range(k+1))
        T+=up(comb(j+2,2)*s)
    return 64*(T+3*fac(k)*a**k/(2**(k+1)*(k-2)*J**(k-2)))

def check(k,v,u):
    a=F(4,k);m=k//2
    t=a*v;eta=2*u/(1+u*u)
    assert eta*(1+v*v)<1
    k0=kappa_lower(a,v)
    C=reciprocal(a,t,u)
    R,old=bound(k)
    # clipping at 1/2; outside the pair-free event keep only the extremal reciprocal
    R1=C**m*(1-(1-R)/k*(1+(k-1)/(C*(1+eta))))
    taper=weighted_J(k,t,eta*k0)
    new=sqrt_up(F(2**(2*k+2),6*fac(k)**2)/P**2*(Q/(4*a*sin_lower(a/2)))**k*R1*taper)
    assert 0<new<old
    print(k,*('%.12g'%x for x in (k0,C,new,new/old)))
    return new

def run():
    # small regression, no tilt
    weighted_J(7,F(1,3),0,J=3)
    total=F(0)
    K=23
    for k in range(7,K,2):
        v,u=(F(4,5),F(8,25)) if k==7 else (F(13,20),F(2,5)) if k<13 else (F(1,2),F(12,25))
        total+=check(k,v,u)
    t=exp_upper(4*Q/5)/P*(2/P)**K/(1-(2/P)**2)
    t+=2**(K+1)/(P*fac(K)*(K-2))/(1-F(4,(K+1)*(K+2)))
    total+=t
    cap=F(324331,200000)*(total+F('.01516'))
    assert total<F('.095220363') and cap<F('.178998867') and 4-cap>F('3.82100113')
    print("k>=7 absolute <=",float(total),"true upper",float(cap),"gate",float(4-cap),"net",float(F('.20905')-cap))
if __name__=='__main__':run()