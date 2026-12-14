"""R97-L47. Directed rational exponent, finite products and true shifted primes."""
from math import prod, log, pi
from fractions import Fraction as Q
from cmath import exp
from sympy import isprime

def atan(x):
    a=sum((-1)**i*x**(2*i+1)/(2*i+1) for i in range(18))
    return a,a+x**37/37
def ln(x):
    assert 1<=x<16
    z=(x-1)/(x+1)
    y=2*sum(z**(2*i+1)/(2*i+1) for i in range(24))
    return y,y+2*z**49/(49*(1-z*z))
a,b=atan(Q(1,5))
c,d=atan(Q(1,239))
pl=16*a-4*d; pu=16*b-4*c
assert Q('3.14159265358979')<pl<pu<Q('3.14159265358980')
l,u=ln(Q(2))
sigma=Q('1.5891')
ml=2*l-Q(47,60); mu=2*u-Q(47,60)
# C_5 = 8 * 64/(15*pi)
cl=3*l+ln(64/(15*pu))[0]
iu=sigma*(5*mu-cl)
E=sigma*(1+ml-ln(sigma)[1])-1
El=(4/pu-1)*Q(1,100000)+E*Q(99997,100000)
assert iu<Q('.99996') and E>Q('.811245') and El>Q('.8112')
print("sigma I upper, E lower, transferred exponent lower",float(iu),float(E),float(El))

def subs(xs):
    out=[(1,1)]
    for x in xs:
        out+=[(y*x,-s) for y,s in out]
    return out
low=3; high=5; macro=31; Z=550
base=(low,high,macro,557,563,569)
assert all(map(isprime,base)) and low*high<macro<low*high*macro<Z
N=prod(base)
for h in (-2,2):
    for center,expected in [(40,2),(177,-2)]:
        count=0
        for d in range(N//(center*center),N//(center*center)+3000):
            n=N*d
            if not (isprime(d) and isprime(n+h)):continue
            assert [p for p in base+(d,) if p*p<n<(p*Z)**2]==[d]
            A=sum(s for y,s in subs(base+(d,)) if y*y<n)
            D=sum(s for y,s in subs(base[:3]) if y*y*d<N)
            assert A==expected==-2*D
            count+=1
        assert count
        print("h, A, # shifted prime tests", h,expected,count)

peak=0.; tests=0
for trial in range(1,51):
    xs=[exp(k+.01*trial).real for k in range(1,9)]
    def coef(t):
        return prod(1-exp(-1j*t*x) for x in xs)
    v=max((abs(coef(1+j/400)),1+j/400) for j in range(401))
    value,t=v
    B=coef(t)
    z=1-exp(-1j*t*log(low))
    chi=z.conjugate()/abs(z)
    term=0j
    for mask in range(1<<9):
        x=log(macro)+sum(u for k,u in enumerate(xs+[log(low)]) if mask>>k&1)
        term+=(-1)**(1+mask.bit_count())*exp(-1j*t*x)/(1j*t)
    term*=-4j*exp(1j*t*log(macro))*chi*B.conjugate()/abs(B)
    exact=4*value*abs(z)/t
    peak=max(peak,abs(term-exact));tests+=1
assert peak<1e-8
print("adaptive jump products, max absolute deviation",tests,peak)

