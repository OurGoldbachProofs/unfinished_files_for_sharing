"""Directed rational bounds for the signed complementary profile. No third party packages."""
from fractions import Fraction as F
from math import factorial, isqrt
from itertools import combinations
assert __debug__
R=F(3,2)
A=F(23,19)
eps=F(1,4400)
Q=10**11
def root(x):
    return F(isqrt((x*Q**2).numerator//(x*Q**2).denominator)+1,Q)
def poly(x,h):
    if x+h<1: return A-2*h,F(-2),F(0)
    if x+h<R: return F(12,19)*(h*h-R*R), F(24,19)*h,F(12,19)
    return F(0),F(0),F(0)
def square(u):
    k=sorted({x for x in (F(0),F(1),R,1-u,R-u) if x>=0})
    val=0
    for lo,hi in zip(k,k[1:]):
        a,b,c=[v-w for v,w in zip(poly(lo,0),poly(lo,u))]
        val+=sum(t*(hi**i-lo**i)/i for i,t in enumerate((a*a,2*a*b,b*b+2*a*c,2*b*c,c*c),1))
    assert val>=0
    return val
def gram(n):
    lim=root(F(100,19))
    t=lim
    for j in range(1,n):
        u=R*j*j/(n*n)
        f=root(square(u)/(u*u))
        t+=min(lim,f+lim*(1-F(j*j,(j+1)**2)))
    return 2*root(F(57,100)*R)*t/n
a,b=F('.144'),F('.272')
def W(x,y,z):
    v=1-x-y-z
    return 1/(6*x*y*z*v*(v-A*eps))
assert max(W(*p) for p in [(a,a,a),(a,a,b),(a,b,b),(1-3*b,b,b)])<174
u=1-2*a-2*b
assert a<u<b and 3*a+2*b<1<2*a+3*b
mx=sum(W(*p) for p in combinations((a,a,u,b,b),3))/10
assert mx<154
assert F(7,10)*174<154
assert sum(F('.57')**i/factorial(i) for i in range(5))*F('.57')>1
B=F('154')
c=[B]
for j in range(3,0,-1): c.insert(0,c[0]*(F(1,j+1)-A*eps))
assert c[2]>174-B
assert F('6.4167')>B/24
p=gram(2000)
assert p<F('3.14')
assert 44**2>4*6*10*R*F(100,19)
assert F('.10642')/(b-A*eps)<F('.392')
# Relative density at most C. Upper unlabelled and labelled costs separately.
for C,err,d in [(4,489,F(1,5400)), (F('3.269'),414,F(1,5000))]:
    small=F('44')*(C-1)*3*eps
    centered=C*F('3.14')/2
    debit=B*F(10,24)*(A+centered+small)+F('.392')*centered
    print("density, coefficient upper, chosen eps",float(C),float(debit),float(d))
    assert debit<err and d<=eps
    debit_gate=F('.03') if C==4 else F('.038')
    out=2*(2*F('.10639')-debit_gate-err*d-F('.00001'))
    print('gate at D=',-float(debit_gate),float(out))
    assert out>F('.182')
    if C!=4:
        alt=2*(2*F('.10639')-F('.1')-err*F('.00005')-F('.00001'))
        print('same top exponent gate at D=-.1',float(alt))
        assert alt>F('.184')
tail=3*(33*F(174,24)+174)*4*1100*7**38/factorial(38)
assert tail<F('.00001')
print("Gram bound, five-label average, tail",float(p),float(mx),float(tail))
