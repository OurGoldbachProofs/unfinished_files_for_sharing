# py -3 -B ostmann-q-check.py
# All interval endpoints and bounds are rational. Decimal display only.
from fractions import Fraction as F
N = 4096
Z = 10**14
q = F(1, 2)
h = F(1, 3)
width = F(3, 40)

def up(t):
    return -((-Z*t)//1)

def down(t):
    return (Z*t)//1

def integrate(a,b,f,round_bound):
    step=(b-a)/N
    return step*sum(round_bound(f(a+i*step,a+(i+1)*step)) for i in range(N))/Z

def g(x):
    return ((q-x)**2 - max(0,h-x)**2)/2

def log_up(x):
    t=(x-1)/(x+1)
    assert 0 <= t < F(1,5)
    return 2*(sum(t**(2*k+1)/(2*k+1) for k in range(6))+t**13/(13*(1-t*t)))

for aa,TT,ll,mm in [(265,74529,590,584),(258,89994,793,787)]:
    a=F(aa,1000)
    T=F(TT,10**5)
    c=1-2*a
    def w(x):
        return min(1,(max(0,c-x)/width)**2)
    A=(q*q-h*h)/2-integrate(a,q,lambda x,y:g(x)/x,up)
    I=integrate(a,c,lambda x,y:w(y)/y,down)
    C=integrate(a,c,lambda x,y:w(x)**2/(x*g(y)),up)
    U=integrate(c-width,c,lambda x,y:(1-w(y))*F(10,3)*log_up((1-x-a)/a)/(x*(1-x)),up)
    assert 0 < A and 0 < I < 1 and 0 < C and 0 < U < T
    Z0=A*(T-U)**2/(A*C+(2-I)**2)
    Z1=A*(T-U-3*F(1,1000))**2/(A*C+(2-I)**2)
    print("a=",float(a),"lower A,I; upper C,U; lower Z(0),Z(.001):",
           *(f"{float(x):.12f}" for x in [A,I,C,U,Z0,Z1]))
    assert Z0>F(ll,10**5) and Z1>F(mm,10**5)
