"""R32: directed rational bounds for ZZ rough-divisor reduction."""
from fractions import Fraction as F
from math import factorial
assert __debug__
a, b, s, T = F('.144'), F('.272'), F('.003'), 22
assert b<1 and 1-F('2.5')*b==F('.32')
assert (F('.32')-a)/5*F('1.1')/3>F('.0125')
assert a+(F('.6')-a)/2==F('.372')
assert a+2*(F('.6')-a)/3==F('.448')
assert max(F('.6'),(1+F('.25'))/2,1-F('1.5')*F('.25'))==F('.625')
assert F('.42')+s*(2*10+6)<F('.499')
assert F('.24975')*2*a/F('.55') < F('.131')
assert F('1.72323') + F('.24975') < 2
# Late-block limits for the little-prime comparison: 2*(.7)^k/k!.
assert sum(F('.7')**i/factorial(i) for i in range(5)) > 2
r=F('.7')**11/factorial(11)
delta=2*r/(1-F('.7')**2/F(12*13))
assert delta/(1-delta)<F('2.1')*r
low=8*F('2.1')*r/s**2
assert low < F('.001')
# Upper step sums for integral from .003 and .0125 to 1 of exp(-22t) dt/t.
Q=10**18
v=Q
sums=[0,0]
for k in range(10000):
    if k>=30: sums[0]+=(v+k-1)//k
    if k>=125:sums[1]+=(v+k-1)//k
    v=(v*10000+10021)//10022
l1,l2=F('2.23'),F('.98')
assert F(sums[0],Q)<l1 and F(sums[1],Q)<l2
def expup(x):
    assert 0<=x<=22
    return sum(x**i/factorial(i) for i in range(81))+x**81/factorial(81)/(1-x/82)
def tail(x,n):
    assert 0<x<n+1
    return x**n/factorial(n)/(1-x/(n+1))
assert sum(F(1,factorial(i)) for i in range(6))>F('2.7')
A=F('1.724')*expup(T*(1-a))*tail(l1,23)
B=F(4,3)*F('.131')*max(expup(T*(1-F('.372')))*tail(l1+l2,23),
                        expup(T*(1-F('.448')))*tail(l1+l2,21))
high=6*(A+B)/(F('2.7')*T*s)
assert high < F('.001136')
A2=F('1.724')*expup(T*(1-a))*tail(l1,31)
B2=F(4,3)*F('.131')*max(expup(T*(1-F('.372')))*tail(l1+l2,31),
                        expup(T*(1-F('.448')))*tail(l1+l2,29))
high2=20_000_000*(A2+B2)/(F('2.7')*T*s)
assert high2<high
assert 3*(80+80*79*78//6)*80 < 20_000_000
assert low < F('.000925') and low+high<F('.0021')
assert sum(F('.639')**i/factorial(i) for i in range(6))>b/a
assert F('3.049255')+10*F('.639')/3<6
result=(F('1.72318')+F('.22762'))**2-F('.27')-low-high
assert result>F('3.533')
print('I bounds, low cost, high cost, gate',*[float(x) for x in (F(sums[0],Q),F(sums[1],Q),low,high,high2,result)])