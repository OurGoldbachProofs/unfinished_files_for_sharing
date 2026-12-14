"""R97-L46: finite integer checks of (4), phase and order weights.  Not a limit test."""
from math import prod, factorial, sin, pi
from cmath import exp
from fractions import Fraction as Q
from sympy import isprime

def divisors(qs):
    a=[(1,1)]
    for q in qs:
        a.extend([(q*d,-s) for d,s in a])
    return a

mid=(3,7,11)
big=(17,19,23)
base=mid+big
N=prod(base)
Y,Z0,Z=2,5,13
for h in (-2,2):
    for scale, expected in [(4,-2),(81,2)]:
        num=0
        for d in range(N//scale,N//scale+2000):
            n=d*N
            if not (isprime(d) and isprime(n+h)):
                continue
            f=base+(d,)
            assert all(map(isprime,f)) and min(f)>Y and len(f)==len(set(f))
            assert [sum(u<p<=v for p in f) for u,v in [(Y,Z0),(Z0,Z),(Z,n)]]==[1,2,4]
            assert [p for p in f if p*p<n<(p*Z)**2]==[d]
            A=sum(s for t,s in divisors(f) if t*t<n)
            D=sum(s for t,s in divisors(mid) if t*t*d<N)
            assert A==-2*D==expected
            num+=1
        assert num>0
        print("h, A, # true shifted primes",h,expected,num)

M=4096
err=0.
for r in range(-9,10):
    vals=[]
    for t in range(M):
        x=2*pi*(t+.5)/M
        e=1-exp(-1j*x)
        chi=e.conjugate()/abs(e)
        y=chi**r*(1-exp(-1j*r*x))
        assert abs(y-2j*(-1j)**r*sin(r*x/2))<1e-11
        vals.append(y)
    exact=4j*(-1j)**r/(pi*r) if r%2 else 0.
    err=max(err,abs(sum(vals)/M-exact))
assert err<1e-5
for Nf in (1,2,3,8,17,65):
    peak=max(abs((4/pi)*sum((1-r/(Nf+1))*sin(2*pi*r*i/M)/r for r in range(1,Nf+1,2))) for i in range(M))
    assert peak<=1
print("harmonic #, max error, last Fejer peak",19,err,peak)

for m in range(0,41,2):
    z=sum(Q(3**i*4**j*5**(m-i-j),factorial(i)*factorial(j)*factorial(m-i-j)) for i in range(m+1) for j in range(m-i+1))
    assert z==Q(12**m,factorial(m))
print("multinomial orders",21)

