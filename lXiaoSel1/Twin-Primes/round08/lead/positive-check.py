"""A priori rational margins. No prime enumeration or use of a stochastic model."""
from fractions import Fraction as R
from math import factorial
def logbounds(q):
    assert 1 <= q <= 3
    v=(q-1)/(q+1)
    n=24
    s=2*sum(v**(2*j+1)/(2*j+1) for j in range(n))
    return s,s+2*v**(2*n+1)/((2*n+1)*(1-v*v))
L2,U2=logbounds(R(2))
L3,U3=logbounds(R(3))
z,Z=logbounds(R(47,24))
Ulo=2+4*(z+4*L2)
Uhi=2+4*(Z+4*U2)
c,C=logbounds(R(53,47))
assert Ulo>R('15.77872') and Uhi<R('15.77873')
assert c>R('.12014') and C<R('.12015')
assert 8*(1/R('1.7811')-R(2,factorial(7)))>R('4.48')
assert 8*(1/R('1.7810')+R(2,factorial(7)))<R('4.50')
N=256
I=sum(logbounds(1+R(i,N))[1]/(2+R(i,N)) for i in range(1,N+1))/N
assert 4*(1+I)<R('4.592')
assert 4*L3>R('4.39444')
Mlo=Ulo-R('4.50')+1+c
Mhi=Uhi-R('4.48')+1+C
Nlo=Ulo-4*(1+I)
required=Uhi+4*C-4*L3
assert Nlo>R('11.1867')
assert Nlo/Mhi>R('.9007')
assert required<R('11.86487')
assert R('.958')*Mlo-required>R('.013')
assert 4*L3-R('4.50')+1-3*C>R('.5339')
for s in ("Ulo","Uhi","c","C","Mlo","Mhi","Nlo","required"):
    v=globals()[s]
    print(s,(v*10**8).__floor__(),(v*10**8).__ceil__()," / 10^8")
print("all exact tests passed")
