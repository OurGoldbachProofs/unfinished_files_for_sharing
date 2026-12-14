"""Standard-library exact check for gauss-graph.md; only local slanted_row.py is run.
Integer counts, then reduction of the two conjugate edges into F_769.
"""
from pathlib import Path
from math import isqrt
import runpy
s=runpy.run_path(str(Path(__file__).with_name('slanted_row.py')))
p=s['p']
A=s['a']
C=s['b']
m=p-1
g=3
assert p==257 and m==256 and pow(g,128,p)==p-1
dl={pow(g,j,p):j for j in range(m)}
assert len(dl)==m
r=769
assert all(r%i for i in range(2,isqrt(r)+1))
z=next(j for j in range(2,r) if pow(j,64,r)==r-1)
def val(x,k):
    return pow(z,k*dl[x%p],r) if x%p else 0
def edge(a,b,h):
    # chi=chi_0^(2a), xi=chi_0^(2b), chi_0(3)=exp(2pi i/256).
    x=sum(A[u]*val(u,a) for u in dl)
    y=sum(C[u]*val(u,-b) for u in dl)
    J=sum(val(u,-a)*val(1-u,b) for u in dl)
    return (p*val(-1,a)*val(-h,b-a)*x*y*J*pow(2*m**4,-1,r))%r
for h in [2,-2]:
    t=[edge(a,b,h) for a,b in [(2,1),(-2,-1)]]
    print('z,h,edges,sum mod 769',z,h,t,sum(t)%r)
    assert sum(t)%r!=0
# The boundary power d=1/20: log X = 21 log 2 < 14.56; this is a rational check.
from fractions import Fraction as F
u=F(1,3)
upper=2*sum(u**k/k for k in range(1,22,2))+2*u**23/(23*(1-u*u))
assert 21*upper<F(1456,100)
assert F(1456,100)**41 < F(m*m,p)**20

