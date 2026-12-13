"""Exact directed checks for finite-cycles.md, standard library only."""
from fractions import Fraction as F
from math import factorial
def exp_bounds(x):
    x=F(x)
    assert 0<=x<=32
    n=160
    lo=sum(x**i/factorial(i) for i in range(n))
    return lo,lo+x**n/factorial(n)/(1-x/(n+1))

e,E=exp_bounds(1)
assert F("2.718")<e<E<F("2.719")
assert e*(e-2)-1>F(".95")
assert exp_bounds(E-2)[1]-1<F("1.06")
assert exp_bounds(F(".5"))[0]*(e*(e-2)-(E-1)/2+F(1,8))-1>F(".95")
assert exp_bounds(32)[1]<8*10**13 and F(86)/e<32
assert 50*(E-1)<86
s=F(1,500000)
r=F(1,25)
N=500
theta=F(23,25)
eps=F(2,10**15)
tau=F(".022")
cut_loss=(1+E/r)*(s/r)
assert cut_loss<F(".004")
assert exp_bounds(tau/r)[0]-1-cut_loss>F(".71")
assert e-2-cut_loss>F(".71")
assert F(".95")-cut_loss>F(".94")
assert F("1.42")*F("1.88")-F("2.12")>F(".5")
assert F("1.42")**3-F("2.12")>F(".5")
z0=(1-N*s)**(N-1)
tail=N*theta**(N-1)
assert tail<F(5,10**16) and z0-tail-3*eps>F(".60")
assert (1-tau)*(1-tau-N*s)**(N-1)>tail+3*eps
assert N*N*s<=F(".5")
rough=(3*F(".75")**N+tail+eps*F("2.12")**3)/F(".6")
assert rough<F(4,10**14)
print("z0 floor",float(z0),"upper loss",float(tail),"rough density error",float(rough))
b=F(1,4)
C=F("1.10")+(1-3*b)**2/(12*b**3)
assert exp_bounds("1.10")[0]>3 and C<F("1.5")
assert F(2,factorial(15))+F(".562")<F(".57")
assert F(2,factorial(40))*b/s**2<F(1,10**30)
R=F(".003028246")    # R14 red HANDOFF.md
cost=4*F("1.5")*F(".57")*R/b
assert F(".6863")-cost>F(".6448")
print("J16",float(F(".6863")-cost))
