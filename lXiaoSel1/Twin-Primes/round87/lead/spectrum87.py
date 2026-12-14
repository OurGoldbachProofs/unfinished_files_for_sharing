"""R87b. Exact positive-spectrum lacunary tests, genuine lists.
No FFT quadrature: all full-circle moments here are rational."""
from math import isqrt
from fractions import Fraction as F
from functools import lru_cache
X=2**21
isp=bytearray([1])*(2*X+1)
isp[0:2]=b'\0\0'
for p in range(2,isqrt(2*X)+1):
    if isp[p]:isp[p*p::p]=bytes(2*X//p-p+1)
A=set(i for i in range(X+1,2*X+1) if isp[i])
C=dict.fromkeys(A,-2)
lo,hi,u,v=[X**i for i in (161,170,206,460)]
for p in range(2,isqrt(2*X)+1):
    if not isp[p]:continue
    r=p**1000
    if not (lo<r<=hi or r>u): continue
    for q in range(max(X//p,p)+1,2*X//p+1):
        if isp[q]:
            assert p*q not in C
            C[p*q]=1+(r>v)
weights=[dict.fromkeys(A,1),C]
mass=[sum(x*x for x in t.values()) for t in weights]
assert mass==[140336,4*140336+15177+146718+4*28523]
print('squared masses',mass)
@lru_cache(None)
def coeff(i,t):
    V=weights[i]
    return F(sum(x*V.get(n+t,0) for n,x in V.items()),mass[i])
s=[1,64,4096]
def run(i,j):
    def hat(t):return coeff(i,abs(t))*coeff(j,abs(t))
    assert hat(0)==1 and hat(1)==0
    M=len(s)
    first=sum(hat(a) for a in s)/M
    second=sum(hat(a-b)+hat(a+b) for a in s for b in s)/(2*M*M)
    print(i,j,'first',first,float(first),'second',second,float(second),'ratio',float(second*2*M))
    assert abs(first)<F(1,20) and F(1,7)<second<F(1,5)
for i in range(2):
    for j in range(i,2):run(i,j)
print('PASS. Three legal trial modes, not a test at asymptotic J.')

