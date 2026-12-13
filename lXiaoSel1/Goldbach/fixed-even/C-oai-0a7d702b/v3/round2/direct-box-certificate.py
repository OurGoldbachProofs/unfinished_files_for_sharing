"""Three-factor prime progression test. Standard library, exact outward comparisons."""
from fractions import Fraction as F
from math import factorial
from itertools import product
def exp_lo(a):
    return sum(a**i/factorial(i) for i in range(10))
assert exp_lo(F(44,100)) > F(151,98)
assert exp_lo(F(1,10)) > F(301,274)
assert exp_lo(F(31,100)) > F(576,424)
total=F(31,100)
S,M=F(44,100),F(1,10)
for i,j,k in product(range(11),range(4),range(2)):
    if i+j+k<2 or i*98+j*274+k*424>1000: continue
    if not k and i*151+j*301<1000: continue
    H=F((i-1)*(i-2+j),2)
    assert H>=0
    mass=S**i*M**j/(factorial(i)*factorial(j))
    if k:
        mass/=max(F(424,1000),1-F(i*151+j*301,1000))
    else:
        mass*=i/S+j/M
    total+=mass*H
print('all residual composites',total)
assert total<F(449,1000)
# Every short-side exponent is covered with margins. Units are 1e-5.
z=[14900,15000,20120]
for l,u,mask in [(0,9800,(2,2,1)),(15100,23300,(0,2,1)),
                 (23300,27400,(2,1,0)),(30100,37500,(0,0,1)),
                 (37500,42400,(0,1,0))]:
    a,b,c=[sum(z[i]+1 for i in range(3) if mask[i]==j) for j in range(3)]
    slacks=[l-a,100000-2*u-b-2*c,178125-u-a-5*b-2*c,200000-2*u-a-4*b-3*c]
    print(l,u,(a,b,c),slacks)
    assert min(slacks[1:])>50 and (slacks[0]>50 or l==a==0)
assert F(23,10)*F(56,1000)/(6*F(23,10)+4*F(4,3))/F(521,100000)>F(5,4)
# Sharper bound uses total disjoint mass at the larger of the two rates.
assert F(56,1000)/(6*F(521,100000))>F(17,10)
assert 2*F(9067,100000)/F(4998,10000)>F(36,100)
