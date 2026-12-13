"""Explicit loose outward checks for composite-marker.md. python -B marker-check.py"""
from decimal import Decimal as D, getcontext
from math import factorial
getcontext().prec=60
one=D(1)
n=100000
harm=sum(one/j for j in range(1,n+1))
EL=(harm-D(n+1).ln()).exp()
EU=(harm-D(n).ln()).exp()
s=D('3.25')
m=8192
step=(s-2)/m
I=sum(step*(1+step*i).ln()/(2+step*i) for i in range(1,m+1))
pad=D('1e-35') # > accumulated errors of the 60-digit operations
assert D('1.7810') < EL-pad and EU+pad < D('1.7811')
assert I+pad<D('.2075')
b=D('.4675')
c=((1-b)/b).ln()
assert D('.13018')<c-pad<c+pad<D('.13019')
# Use only the loose outward bounds, not point estimates.
a=D('.34')
v=D('.43')
Ulo=(D('4.25')/D('1.7810')-2*s.ln())/v
Uhi=(2*(1+D('.2075'))-D('4.25')/D('1.7811'))/v
split=(1/a-1/v)*D(2)/factorial(7)
rest=D('1e-20')
errlo,errhi=Ulo+split+rest,Uhi+split+rest
blo=1-3*D('.13019')-errlo
bhi=1+D('.13019')+errhi
exlo=1+D('.13018')-errlo
assert blo-pad>D('.5417') and bhi+pad<D('1.1976') and exlo-pad>D('1.062')
for k in ('EL','EU','I','c','errlo','errhi','blo','bhi','exlo'):
    print(k,globals()[k])

