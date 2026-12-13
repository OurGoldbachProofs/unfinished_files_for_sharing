"""Exact constants for endpoint-compensation.md. No arithmetic estimates."""
from fractions import Fraction as F
from math import factorial as fact
assert __debug__
rho=F('.296')
A=F('3.66')
d=F('.00022')
# alpha_35 < A follows by lower bounding exp(34 A /35) > 35
assert sum((34*A/35)**j/fact(j) for j in range(35)) > 35
# log(1/d) < 8.43
b=F('8.43')
assert sum(b**j/fact(j) for j in range(35)) > 1/d
g=rho-1/A;t=g+d/A
r=t**2/(2*d)+(rho-t)/A+(g/A)*b
assert t<F('.022837') and r<F('1.3123')
E=F('.0005781775')
assert E/r>F('.00044058')>F('.00043691')
print('angular cutoff up',-(-t*10**9//1),'resistance up',-(-r*10**9//1))
print('debit floor',E/r*10**12//1)
