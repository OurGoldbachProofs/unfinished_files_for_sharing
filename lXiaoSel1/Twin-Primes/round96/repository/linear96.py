"""R96r-F: directed Euler upper and random bin offset."""
from fractions import Fraction as F
from itertools import compress
from math import isqrt
import sys
assert __debug__
def prod_upper(z):
    D=10**15
    u=D
    r=isqrt(z)
    p0=[]
    for p in range(2,r+1):
        if all(p%q for q in p0 if q*q<=p):p0.append(p)
    n=0
    for lo in range(2,z+1,1<<20):
        hi=min(z+1,lo+(1<<20))
        a=bytearray(b'\x01')*(hi-lo)
        for p in p0:
            if p*p>=hi:break
            j=max(p*p,((lo+p-1)//p)*p)
            if j<hi:a[j-lo::p]=b'\x00'*(1+(hi-1-j)//p)
        for p in compress(range(lo,hi),a):
            u+=(u+p-2)//(p-1);n+=1
    print('pi(z), Euler inverse upper x 1e15',n,u)
    return F(u,D)
z=10**8
assert prod_upper(z)<F('32.9')
assert F(15,z-15)<F('1.501e-7')
t=F('1e-6')
u=F(8)*F('32.9')/F('.305')/F('1.32')
a=F('.000884')/u-t
assert a>0 and a*a>F('.824')*t*F('1.501e-7')
assert F('.00093659')-F('.000884')>F('.0000525')
cnt=0
for N in range(1,31):
    for K in range(1,16):
        b=[0]*(N*N)
        for start in range(K):
            for i in range(start,N-K+1,K):
                for x in range(i,i+K):
                    for y in range(x+1,i+K):b[N*x+y]+=1
        for x in range(N):
            for y in range(x+1,N):
                assert b[N*x+y]<=max(0,K+x-y)
                cnt+=1
print('complete bin checks',cnt)

